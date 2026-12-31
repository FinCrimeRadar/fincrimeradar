#!/usr/bin/env python3
"""Run every automated check and exit non-zero if any fails.

`npm run ci` (and the content-quality workflow) covers only the Node tests and validators. The Python
page checks and browser tests are run by hand; this is that run, with a truthful exit code. A shell
loop that ends in another command reports that command's status and hides every failure.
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

failed = []
for port, command in enumerate(commands, start=9800):
    name = " ".join(Path(command[0]).stem if i == 0 else part for i, part in enumerate(command))
    try:
        result = subprocess.run(command, cwd=ROOT, capture_output=True, timeout=600,
                                env={**os.environ, "CONSENT_DEBUG_PORT": str(port), "PYTHONIOENCODING": "utf-8"})
        code = result.returncode
    except subprocess.TimeoutExpired:
        code = "timeout"
    print(f"{'ok  ' if code == 0 else 'FAIL'} {name}", flush=True)
    if code != 0:
        failed.append(name)

print(f"\n{len(commands) - len(failed)} passed, {len(failed)} failed of {len(commands)}")
sys.exit(1 if failed else 0)
