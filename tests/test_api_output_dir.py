# Copyright (C) 2023-2026 Sebastien Rousseau.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
# http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
# implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""The API writes generated XML to ``output_dir``, never beside a template.

Before the fix, both the synchronous and the asynchronous endpoint resolved
``output_dir`` and then discarded it, writing ``<version>.xml`` into
``acmt001/templates/<version>/`` under the working directory: in a source
checkout that overwrote the shipped sample.
"""

from __future__ import annotations

import hashlib
import shutil
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

import acmt001
from acmt001.api.app import app

VERSION = "acmt.007.001.05"
DATA = Path(__file__).parent / "gold_master" / "account_opening_full.json"


def _digests(directory: Path) -> dict[str, str]:
    return {
        p.name: hashlib.sha256(p.read_bytes()).hexdigest()
        for p in sorted(directory.iterdir())
    }


@pytest.fixture
def workspace(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> tuple[Path, dict[str, str]]:
    """A working directory with the version's templates and one data file.

    The API looks for ``acmt001/templates/<version>`` under the working
    directory.
    """
    templates = tmp_path / "acmt001" / "templates" / VERSION
    shutil.copytree(
        Path(acmt001.__file__).parent / "templates" / VERSION, templates
    )
    shutil.copy(DATA, tmp_path / "accounts.json")
    monkeypatch.chdir(tmp_path)
    return templates, _digests(templates)


def _request(**extra: object) -> dict[str, object]:
    return {
        "file_path": str(Path.cwd() / "accounts.json"),
        "data_source": "json",
        "message_type": VERSION,
        **extra,
    }


def test_generate_writes_into_output_dir(workspace) -> None:
    templates, before = workspace
    response = TestClient(app).post(
        "/api/generate", json=_request(output_dir="out")
    )
    assert response.status_code == 200, response.text
    expected = (Path.cwd() / "out" / f"{VERSION}.xml").resolve()
    assert response.json()["file_path"] == str(expected)
    assert expected.read_text(encoding="utf-8").lstrip().startswith("<")
    assert _digests(templates) == before


def test_generate_defaults_to_the_working_directory(workspace) -> None:
    templates, before = workspace
    response = TestClient(app).post("/api/generate", json=_request())
    assert response.status_code == 200, response.text
    expected = Path.cwd().resolve() / f"{VERSION}.xml"
    assert response.json()["file_path"] == str(expected)
    assert expected.is_file()
    assert _digests(templates) == before


def test_async_job_writes_into_output_dir(workspace) -> None:
    templates, before = workspace
    client = TestClient(app)
    submit = client.post(
        "/api/generate/async", json=_request(output_dir="jobs")
    )
    assert submit.status_code == 200, submit.text
    status = client.get(f"/api/status/{submit.json()['job_id']}").json()
    expected = (Path.cwd() / "jobs" / f"{VERSION}.xml").resolve()
    assert status["result"]["file_path"] == str(expected), status
    assert expected.is_file()
    assert _digests(templates) == before


def test_a_link_out_of_the_working_directory_is_refused(
    workspace, tmp_path_factory
) -> None:
    victim = tmp_path_factory.mktemp("other") / "victim.txt"
    victim.write_text("untouched", encoding="utf-8")
    (Path.cwd() / f"{VERSION}.xml").symlink_to(victim)
    response = TestClient(app).post("/api/generate", json=_request())
    assert response.status_code == 403, response.text
    assert victim.read_text(encoding="utf-8") == "untouched"
