"""Repair a model whose small file is missing, and see whether the valid big file is rewritten."""
import hashlib, os, tempfile, httpx
from freefall.audio import local_speech as ls
data = {"big.onnx": b"a" * 5_000_000, "vocab.txt": b"b" * 10}
files = {n: (n, len(d), hashlib.sha256(d).hexdigest()) for n, d in data.items()}
ls.MODELS["whisper:small"] = ls.LocalModel("tiny", "org/tiny", "abc123", files, "whisper", "int8")
os.environ["FREEFALL_MODELS_DIR"] = tempfile.mkdtemp()
web = httpx.Client(transport=httpx.MockTransport(lambda r: httpx.Response(200, content=data[r.url.path.split("/")[-1]])))
folder = ls.model_dir("whisper:small"); folder.mkdir(parents=True)
big = folder / "big.onnx"; big.write_bytes(data["big.onnx"])
print("before repair: big.onnx valid, vocab.txt missing")
inode = big.stat().st_ino
ls.install("whisper:small", lambda p: None, http=web, copies=[])
print("installed:", ls.installed("whisper:small"))
print("valid big.onnx was", "left in place" if big.stat().st_ino == inode else "WRITTEN AGAIN as a second copy")
