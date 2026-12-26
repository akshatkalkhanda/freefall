"""Run docs/install.sh over an existing app, and make the final move fail. Test folders only."""
import os, sys, tempfile
from pathlib import Path
sys.path.insert(0, "tests")
from test_install_script import DMG, run, sha256, write_sums
tmp = Path(tempfile.mkdtemp()); rel = tmp / "release"; rel.mkdir(); apps = tmp / "Apps"
(rel / DMG).write_bytes(b"fake disk image"); write_sums(rel, {DMG: sha256(rel / DMG)})
(apps / "Freefall.app" / "old-version").mkdir(parents=True)
bin_ = tmp / "bin"; bin_.mkdir()
for name, body in {
    "sw_vers": "echo 14.0",
    "hdiutil": 'if [ "$1" = attach ]; then mkdir -p "$7/Freefall.app/new-version"; fi',
    "ditto": 'cp -R "$1" "$2"',
    "mv": 'case "$1" in *.installing.*/Freefall.app) exit 1;; esac; exec /bin/mv "$@"',
}.items():
    (bin_ / name).write_text(f"#!/bin/sh\n{body}\n"); (bin_ / name).chmod(0o755)
print("installed before the update:", [p.name for p in (apps / "Freefall.app").iterdir()])
r = run(tmp, rel, apps, FREEFALL_OS="Darwin", PATH=f"{bin_}:{os.defpath}:{os.environ['PATH']}")
print("installer exit code:", r.returncode)
print((r.stderr.strip().splitlines() or [""])[-1].replace(str(tmp), ""))
app = apps / "Freefall.app"
print("installed after the failure:", [p.name for p in app.iterdir()] if app.exists() else "NOTHING, the old app is gone")
