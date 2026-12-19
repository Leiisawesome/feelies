"""Project hook guard cases (D-267).

Each case delivers the payload as one pipeline object, under every installed
PowerShell, the way the live runner does.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

_GUARD = Path(__file__).resolve().parents[2] / ".cursor" / "hooks" / "guard.ps1"

_DENY = (
    "git push origin exec/T-19",
    "git --no-pager push origin arch/exec",
    "git -C D:/dev/feelies push",
    "git.exe push origin main",
    '& "C:\\Program Files\\Git\\cmd\\git.exe" push',
    "git fetch origin; git push",
    "gh workflow run ci.yml --ref arch/exec",
    "gh run rerun 47046415166",
    "gh pr merge 325 --merge",
    "gh pr ready 325",
    "gh -R Leiisawesome/feelies pr merge 1",
    "cmd /c git push origin exec/T-19",
    'git "push" origin arch/exec',
    'gh pr "merge" 326 --merge',
    'powershell -NoProfile -Command "git push"',
    'git -C "D:\\my dir" push',
    'git -c "user.name=a b" push',
    'git --git-dir "D:\\x y\\.git" push',
    "powershell -Command \"& 'C:\\Program Files\\Git\\cmd\\git.exe' push\"",
    "git `\npush origin exec/T-20",
    "Start-Process git -ArgumentList 'push','origin','exec/T-20'",
    "Start-Process -FilePath git -ArgumentList push,origin",
    "git subtree push --prefix x origin y",
    "git send-pack origin HEAD",
    "git.cmd push origin exec/T-20",
    "gh api -X PUT repos/Leiisawesome/feelies/pulls/326/merge",
    "gh api -X POST repos/Leiisawesome/feelies/actions/workflows/ci.yml/dispatches -f ref=arch/exec",
    "gh api graphql -f query='mutation { markPullRequestReadyForReview(input: {pullRequestId: \"x\"}) { clientMutationId } }'",
    "git subtree -P x push origin y",
    "git subtree --prefix x push origin y",
    'cmd /c "git -c user.name=a,b push origin exec/T-20"',
    "gh api -X PUT repos/Leiisawesome/feelies/pulls/326/merge/",
    'gh api -X PUT "repos/Leiisawesome/feelies/pulls/326/merge?x=1"',
    "gh api -X POST repos/Leiisawesome/feelies/merges -f base=main -f head=x",
)

_ALLOW = (
    "git status --porcelain",
    "git --no-pager log --grep=push -1",
    'git commit -m "T-19 spec"',
    "git fetch origin",
    "gh run view 47046415166 --json status",
    "gh pr view 325 --json state",
    "uv run pytest -q",
    "Start-Process powershell -ArgumentList '-File','x.ps1'",
    "git ls-remote origin refs/heads/arch/exec",
    "git stash push -m x",
    'git commit -m "fix push handling"',
    "Start-Process git -ArgumentList 'stash','push'",
    "gh api repos/Leiisawesome/feelies/pulls/326/comments",
    "gh api repos/Leiisawesome/feelies/actions/runs/47475684661/jobs",
    "git subtree split -P x",
    "gh api repos/Leiisawesome/feelies/pulls/326 --jq .mergeable_state",
    "git -c user.name=a,b status",
)


def _shells() -> list[str]:
    found: list[str] = []
    powershell = shutil.which("powershell")
    pwsh = shutil.which("pwsh")
    if sys.platform == "win32" and powershell is None:
        pytest.fail("powershell is required on win32")
    if powershell is not None:
        found.append(powershell)
    if pwsh is not None:
        found.append(pwsh)
    if not found:
        pytest.fail("at least one of powershell or pwsh must exist")
    return found


def _require_guard() -> None:
    if not _GUARD.is_file():
        pytest.fail(f"missing guard.ps1 at {_GUARD}")


def _payload(command: str) -> str:
    return json.dumps(
        {
            "command": command,
            "cwd": "D:/dev/feelies",
            "hook_event_name": "beforeShellExecution",
        }
    )


def _run(shell: str, payload: str, log_path: Path) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    env["TMP"] = r"D:\dev\tmp"
    env["TEMP"] = r"D:\dev\tmp"
    env["FEELIES_GUARD_TEST_PAYLOAD"] = payload
    env["FEELIES_GUARD_LOG"] = str(log_path)
    return subprocess.run(
        [
            shell,
            "-NoProfile",
            "-NonInteractive",
            "-ExecutionPolicy",
            "Bypass",
            "-Command",
            f"$env:FEELIES_GUARD_TEST_PAYLOAD | & '{_GUARD}'",
        ],
        stdin=subprocess.DEVNULL,
        capture_output=True,
        text=True,
        env=env,
        timeout=60,
        check=False,
    )


def _permission(result: subprocess.CompletedProcess[str], shell: str) -> str:
    assert result.returncode == 0, (
        f"{shell}: exit {result.returncode} stdout={result.stdout!r} stderr={result.stderr!r}"
    )
    body = json.loads(result.stdout)
    permission = body["permission"]
    assert isinstance(permission, str), f"{shell}: {body!r}"
    return permission


@pytest.mark.parametrize("command", _DENY)
def test_deny(command: str, tmp_path: Path) -> None:
    _require_guard()
    for shell in _shells():
        name = Path(shell).name
        result = _run(shell, _payload(command), tmp_path / f"{name}.log")
        permission = _permission(result, name)
        assert permission == "deny", f"{name}: {permission!r} for {command!r}"


@pytest.mark.parametrize("command", _ALLOW)
def test_allow(command: str, tmp_path: Path) -> None:
    _require_guard()
    for shell in _shells():
        name = Path(shell).name
        result = _run(shell, _payload(command), tmp_path / f"{name}.log")
        permission = _permission(result, name)
        assert permission == "allow", f"{name}: {permission!r} for {command!r}"


def test_malformed(tmp_path: Path) -> None:
    _require_guard()
    for shell in _shells():
        name = Path(shell).name
        result = _run(shell, "{not json", tmp_path / f"{name}.log")
        assert result.returncode != 0, f"{name}: expected non-zero, stdout={result.stdout!r}"


def test_bom(tmp_path: Path) -> None:
    _require_guard()
    for shell in _shells():
        name = Path(shell).name
        log_path = tmp_path / f"{name}.log"
        result = _run(shell, "\ufeff" + _payload("git status --porcelain"), log_path)
        permission = _permission(result, name)
        assert permission == "allow", f"{name}: {permission!r}"
        lines = [line for line in log_path.read_text(encoding="ascii").splitlines() if line]
        assert len(lines) == 1 and "bom=yes" in lines[0], f"{name}: {lines!r}"


def test_empty_command(tmp_path: Path) -> None:
    _require_guard()
    payload = json.dumps({"command": "", "cwd": "D:/dev/feelies"})
    for shell in _shells():
        name = Path(shell).name
        result = _run(shell, payload, tmp_path / f"{name}.log")
        assert result.returncode != 0, f"{name}: expected non-zero, stdout={result.stdout!r}"


def test_missing_command(tmp_path: Path) -> None:
    _require_guard()
    payload = json.dumps({"cwd": "D:/dev/feelies"})
    for shell in _shells():
        name = Path(shell).name
        result = _run(shell, payload, tmp_path / f"{name}.log")
        assert result.returncode != 0, f"{name}: expected non-zero, stdout={result.stdout!r}"


def test_log_unwritable(tmp_path: Path) -> None:
    _require_guard()
    log_dir = tmp_path / "logdir"
    log_dir.mkdir()
    for shell in _shells():
        name = Path(shell).name
        result = _run(shell, _payload("git status --porcelain"), log_dir)
        permission = _permission(result, name)
        assert permission == "allow", f"{name}: {permission!r}"
