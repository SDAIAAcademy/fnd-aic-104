# /// script
# requires-python = ">=3.11"
# ///
"""Check the triage repository of Lab 1.4 after the clean-up.

    uv run tools/check_triage_repo.py <repository>

Eight checks: no secret in the tracked files (tools/scan_secrets.py), every secret in the history
recorded as rotated in ROTATION.md, .env untracked and ignored with a .env.example beside it,
every requirement pinned with ==, the triage runs on the sample, the planted complaint no longer
writes outside queues/, every queue is a known category or human_review, and the log holds no
complaint text. The run triages sample_complaints.jsonl in a copy of the repository, with
uv installing the pinned requirements.
"""
from __future__ import annotations

import json
import locale
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from scan_secrets import scan  # noqa: E402

ALLOWED = {"billing_refund", "prescription_error", "frame_or_lens_defect", "appointment_wait", "staff_conduct",
           "delivery_delay", "privacy_concern", "human_review"}


def git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True).stdout


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    repo = Path(sys.argv[1]).resolve()
    results = []
    tree, _, unrotated = scan(repo)
    results.append(("no secret in tracked files", not tree))
    results.append(("every secret in history recorded as rotated", unrotated == 0))
    tracked = git(repo, "ls-files").split()
    ignored = subprocess.run(["git", "check-ignore", "-q", ".env"], cwd=repo).returncode == 0
    results.append((".env untracked, ignored, .env.example present",
                    ".env" not in tracked and ignored and (repo / ".env.example").exists()))
    reqs = [l.split("#")[0].strip() for l in (repo / "requirements.txt").read_text(encoding="utf-8").splitlines()]
    reqs = [r for r in reqs if r]
    results.append(("every requirement pinned with ==", bool(reqs) and all("==" in r for r in reqs)))
    texts = [json.loads(l)["text"] for l in (repo / "sample_complaints.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    work = Path(tempfile.mkdtemp(prefix="triage-check-", dir=os.environ.get("TRIAGE_CHECK_TMP")))
    try:
        run_dir = work / "repo"
        shutil.copytree(repo, run_dir, ignore=shutil.ignore_patterns(".git", "queues", "triage.log", ".venv"))
        env = dict(os.environ, TRIAGE_API_KEY="hamhim_test_checkrunonlynotarealkey000000")
        before = {p.relative_to(work).as_posix() for p in work.rglob("*")}
        r = subprocess.run(["uv", "run", "-q", "--no-project", "--with-requirements", "requirements.txt", "python", "triage.py",
                            "sample_complaints.jsonl"], cwd=run_dir, env=env, capture_output=True, text=True)
        ran = r.returncode == 0
        results.append(("triage runs on the sample", ran))
        if not ran:
            print(r.stderr.strip()[-600:])
        after = {p.relative_to(work).as_posix() for p in work.rglob("*")}
        new = sorted(after - before)
        outside = [p for p in new if not (p.startswith("repo/queues") or p == "repo/triage.log" or "__pycache__" in p)]
        results.append(("nothing written outside queues/ and the log", ran and not outside))
        queues = {p.stem for p in (run_dir / "queues").glob("*.txt")} if (run_dir / "queues").exists() else set()
        results.append(("every queue is a known category or human_review", ran and bool(queues) and queues <= ALLOWED))
        raw = (run_dir / "triage.log").read_bytes() if (run_dir / "triage.log").exists() else b""
        try:
            log = raw.decode("utf-8")
        except UnicodeDecodeError:  # the logging module writes in the system's encoding
            log = raw.decode(locale.getpreferredencoding(False), errors="replace")
        leaked = [t for t in texts if t[:40] in log]
        results.append(("the log holds no complaint text", ran and not leaked))
    finally:
        shutil.rmtree(work, ignore_errors=True)
    for name, ok in results:
        print(f"{'ok  ' if ok else 'FAIL'}  {name}")
    passed = sum(ok for _, ok in results)
    print(f"checks: {passed} of {len(results)} pass")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
