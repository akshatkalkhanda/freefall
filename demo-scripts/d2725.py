"""Start Live with the offline fake backend and drop its event stream."""
import asyncio, sys
from unittest.mock import AsyncMock
sys.path.insert(0, "tests")
from test_live import local_session
from freefall.live.fake import FakeLiveBackend
async def dropped(self):
    for event in ():
        yield event
    raise OSError("socket closed")
async def run():
    s, _ = local_session()
    s.emit = AsyncMock()
    works, FakeLiveBackend.events = FakeLiveBackend.events, dropped
    await s.live_start()
    await asyncio.wait({s.live.loops[0]}, timeout=2)
    FakeLiveBackend.events = works
    print("event stream has failed")
    print("Live is still on:", s.live is not None)
    print("last live.state sent to the app:", s.emit.await_args.kwargs)
    old = s.live
    await s.live_start()
    print("a new Live session can start:", s.live is not None and s.live is not old)
    await s.live_stop()
asyncio.run(run())
