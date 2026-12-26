"""Doctor's data folder report, with damaged notes and a profile path containing '#'."""
import sqlite3, tempfile
from pathlib import Path
from freefall import datadir
root = Path(tempfile.mkdtemp())
bad = root / "damaged"; (bad / "runs").mkdir(parents=True)
(bad / "app-notes.json").write_bytes(b"\xff")
print("1. app-notes.json is not valid UTF-8")
try:
    print("\n".join("   " + l.replace(str(root), "") for l in datadir.report(bad)))
except Exception as exc:
    print("   doctor's report stops:", type(exc).__name__)
odd = root / "Profile #1"; odd.mkdir()
db = sqlite3.connect(odd / "tasks.sqlite"); db.execute("CREATE TABLE tasks (id INTEGER)"); db.close()
print("2. a healthy task store in 'Profile #1'")
print("   problem:", datadir.stores(odd)[0].problem or "none")
print("   extra files created:", [p.name for p in root.iterdir() if p not in (bad, odd)] or "none")
