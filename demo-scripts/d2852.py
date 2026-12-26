"""A fake microphone loses samples in the middle of a request."""
import asyncio, sys
from types import SimpleNamespace as NS
mic = {}
class Stream:
    def __init__(self, *, callback, **_): self.cb = callback; mic["s"] = self
    def __enter__(self): return self
    def __exit__(self, *_): pass
    def say(self, word, lost=False): self.cb(word, 1, None, NS(input_overflow=lost))
sys.modules["sounddevice"] = NS(RawInputStream=Stream)
from freefall.audio.sources import mic_chunks
async def run():
    chunks = mic_chunks(); first = asyncio.ensure_future(anext(chunks)); await asyncio.sleep(0)
    mic["s"].say(b"delete "); heard = [(await first)[0].decode()]
    print("spoken:  'delete the copies, but keep all my photos'")
    print("the microphone loses the middle part")
    mic["s"].say(b"all my photos", lost=True); await asyncio.sleep(0)
    try:
        heard.append((await anext(chunks))[0].decode())
        print("passed on as one request:", repr("".join(heard)))
    except RuntimeError as exc:
        print("RuntimeError:", exc)
    await chunks.aclose()
asyncio.run(run())
