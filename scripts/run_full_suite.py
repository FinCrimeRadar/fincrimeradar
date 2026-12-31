#!/usr/bin/env python3
"""Run every automated check and exit non-zero if any fails.

`npm run ci` (and the content-quality workflow) covers only the Node tests and validators. The Python
page checks and browser tests are run by hand; this is that run, with a truthful exit code. A shell
loop that ends in another command reports that command's status and hides every failure.
Optional argument START:END runs that slice only, where memory is tight; a pass needs every slice.
Each command's full output is kept in reports/suite/ (git ignored); failures print their last lines.
"""
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PY = sys.executable
NPM = shutil.which("npm")

commands = [[NPM, "run", "ci"], ["node", "scripts/ad_activation.mjs", "check"],
            [PY, "scripts/check_ledger_base.py"], [PY, "scripts/check_ledger.py", "validate"],
            [PY, "scripts/experiment_cmp_tag.py", "--selftest"]]
commands += [[PY, p.relative_to(ROOT).as_posix()] for p in sorted(ROOT.glob("scripts/test_*.py"))]
commands += [[PY, p.relative_to(ROOT).as_posix()] for p in sorted(ROOT.glob("scripts/check_*.py")) if not p.name.startswith("check_ledger")]

LOGS = ROOT / "reports" / "suite"
LOGS.mkdir(parents=True, exist_ok=True)

start, end = (sys.argv[1].split(":") if len(sys.argv) > 1 else (0, len(commands)))
selected = commands[int(start):int(end)]

failed = []
for port, command in enumerate(selected, start=9800 + int(start)):
    name = " ".join(Path(command[0]).stem if i == 0 else part for i, part in enumerate(command))
    try:
        result = subprocess.run(command, cwd=ROOT, capture_output=True, timeout=600,
                                env={**os.environ, "CONSENT_DEBUG_PORT": str(port), "PYTHONIOENCODING": "utf-8"})
        code, output = result.returncode, result.stdout + result.stderr
    except subprocess.TimeoutExpired as expired:
        code, output = "timeout", (expired.stdout or b"") + (expired.stderr or b"")
    log = LOGS / f"{port - 9800:02d}-{Path(command[-1] if command[-1] != 'ci' else 'npm-ci').stem.lstrip('-')}.log"
    log.write_bytes(output)
    print(f"{'ok  ' if code == 0 else 'FAIL'} {name}", flush=True)
    if code != 0:
        failed.append(name)
        tail = output.decode("utf-8", "replace").strip().splitlines()[-15:]
        print("".join(f"     | {line[:220]}\n" for line in tail) + f"     full output: {log}", flush=True)

print(f"\n{len(selected) - len(failed)} passed, {len(failed)} failed of {len(selected)} run ({len(commands)} in the suite)")
sys.exit(1 if failed else 0)
