"""Load the public model list, switch to a custom server that is offline, load again."""
import os, tempfile, httpx
from freefall import catalog
from freefall.config import Config
cfg = Config(data_dir=tempfile.mkdtemp())
row = {"id": "public-model", "name": "Public", "architecture": {"input_modalities": ["text", "image"], "output_modalities": ["text"]}}
online = httpx.MockTransport(lambda r: httpx.Response(200, json={"data": [row]}))
offline = httpx.MockTransport(lambda r: httpx.Response(503))
print("default server:", [m.id for m in catalog.load("openrouter", cfg, transport=online).models])
os.environ["FREEFALL_OPENROUTER_BASE_URL"] = "https://custom.example/v1"
print("now using https://custom.example/v1, which is offline")
try:
    print("listed for the custom server:", [m.id for m in catalog.load("openrouter", cfg, transport=offline).models])
except catalog.CatalogError as exc:
    print("CatalogError:", exc)
