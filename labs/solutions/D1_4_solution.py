# /// script
# requires-python = ">=3.11"
# ///
"""Lab 1.4 reference run: build the seeded repository, scan it, apply the reference fixes as
three commits, scan and check again. The dependency audit calls pip-audit through uvx, and the
checker installs the pinned packages to run the triage: both need the network or a uv cache that
an earlier run with the network filled. Without either, the audit is reported as skipped and the
checker's run fails, so the script stops before PASS.

    uv run solutions/D1_4_solution.py <a new folder outside the course>
"""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

LABS = Path(__file__).resolve().parents[1]
FIX = LABS / "solutions" / "D1_4_fixed"
sys.path.insert(0, str(LABS / "tools"))
from scan_secrets import scan  # noqa: E402

AUTHOR = {"GIT_AUTHOR_NAME": "Developer, Hamhim build team", "GIT_AUTHOR_EMAIL": "developer@hamhim.example",
          "GIT_COMMITTER_NAME": "Developer, Hamhim build team", "GIT_COMMITTER_EMAIL": "developer@hamhim.example"}


def sh(cmd: list[str], cwd: Path, check: bool = True) -> subprocess.CompletedProcess:
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, env=dict(os.environ, **AUTHOR))
    if check and r.returncode:
        raise SystemExit(f"{' '.join(cmd)} failed:\n{r.stdout}\n{r.stderr}")
    return r


def audit(repo: Path) -> str | None:
    r = subprocess.run(["uvx", "pip-audit", "-r", "requirements.txt", "--progress-spinner", "off"], cwd=repo,
                       capture_output=True, text=True)
    if "Name" not in r.stdout and "No known vulnerabilities" not in (r.stdout + r.stderr):
        print("  pip-audit did not answer (network?):", (r.stderr.strip().splitlines() or ["no output"])[-1])
        return None
    return r.stdout + r.stderr


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    repo = Path(sys.argv[1]).resolve()
    sh(["uv", "run", "-q", str(LABS / "kit" / "make_triage_repo.py"), str(repo)], LABS)
    tree, hist, unrot = scan(repo)
    print(f"before: {len(tree)} secrets in tracked files, {len(hist)} in history")
    for line in tree:
        print("  ", line)
    assert len(tree) >= 3 and unrot >= 2
    check = sh(["uv", "run", "-q", str(LABS / "tools" / "check_triage_repo.py"), str(repo)], LABS, check=False)
    print(check.stdout.strip())
    assert check.returncode == 1
    before = audit(repo)
    if before is not None:
        print("before audit:", ", ".join(sorted({l.split()[2] for l in before.splitlines() if l.startswith("requests ")})))
        assert "PYSEC-2023-74" in before
    # commit 1: secrets out, rotation recorded
    shutil.copyfile(FIX / "config.py", repo / "config.py")
    shutil.copyfile(FIX / "gitignore", repo / ".gitignore")
    shutil.copyfile(FIX / "env.example", repo / ".env.example")
    shutil.copyfile(FIX / "ROTATION.md", repo / "ROTATION.md")
    sh(["git", "rm", "-q", "--cached", ".env"], repo)
    sh(["git", "add", "config.py", ".gitignore", ".env.example", "ROTATION.md"], repo)
    sh(["git", "commit", "-q", "-m", "Move secrets to the environment and record their rotation"], repo)
    # commit 2: pinned dependencies, the unused one removed
    shutil.copyfile(FIX / "requirements.txt", repo / "requirements.txt")
    sh(["git", "commit", "-q", "-am", "Pin the dependencies and drop the unused one"], repo)
    # commit 3: the allow-list and a log without complaint text
    shutil.copyfile(FIX / "triage.py", repo / "triage.py")
    sh(["git", "commit", "-q", "-am", "Check the model's category against the allow-list and stop logging complaint text"], repo)
    tree, hist, unrot = scan(repo)
    print(f"after: {len(tree)} secrets in tracked files, {len(hist)} in history, {unrot} not rotated")
    assert not tree and unrot == 0 and len(hist) >= 2
    check = sh(["uv", "run", "-q", str(LABS / "tools" / "check_triage_repo.py"), str(repo)], LABS, check=False)
    print(check.stdout.strip())
    assert check.returncode == 0, check.stdout + check.stderr
    after = audit(repo)
    if after is not None:
        print("after audit:", after.strip().splitlines()[-1])
        assert "PYSEC-2023-74" not in after and "requests" not in after
    print(sh(["git", "log", "--oneline"], repo).stdout.strip())
    print("PASS lab 1.4" + ("" if before is not None and after is not None else " (dependency audit skipped)"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
