"""Verify the snapshot against an independently trusted publisher key."""
import base64
import hashlib
import json
import os
from pathlib import Path

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey


def encode(value):
    return json.dumps(value, ensure_ascii=False, allow_nan=False, separators=(",", ":"), sort_keys=True).encode()


base = Path(__file__).resolve().parent
pinned = os.environ.get("FIELDMIND_HUB_PUBLIC_KEY") or (base / "publisher.pub").read_text().strip()
doc = json.loads((base / "index-v2.json").read_text(encoding="utf-8"))
catalog = doc["catalog"]
key = Ed25519PublicKey.from_public_bytes(base64.b64decode(pinned, validate=True))
key.verify(base64.b64decode(doc["signature"], validate=True), encode(catalog))
if catalog["format"] != "field.hub-catalog/2" or type(catalog.get("revision")) is not int:
    raise ValueError("Unknown catalog format or revision")
for digest, item in catalog["releases"].items():
    if digest != hashlib.sha256(encode(item)).hexdigest() or digest in catalog["revoked"]:
        raise ValueError("Invalid or revoked release")
print("Verified", len(catalog["releases"]), "releases at revision", catalog["revision"])
