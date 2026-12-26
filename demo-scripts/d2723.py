"""Run `freefall notes --json add` twice; the disk is full the second time."""
import os, sys, tempfile
os.environ["FREEFALL_DATA_DIR"] = tempfile.mkdtemp()
os.chdir(tempfile.mkdtemp())
sys.tracebacklimit = 0
from freefall import app_notes
from freefall.cli import main
print("first note, exit code", main(["notes", "--json", "add", "Mail", "Sign with Sam"]))
def full(*_):
    raise OSError(28, "No space left on device")
app_notes.os.replace = full
print("\nsecond note, disk full:")
print("exit code", main(["notes", "--json", "add", "Mail", "Use short sentences"]))
