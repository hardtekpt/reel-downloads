#!/usr/bin/env python3
"""Puts a finished download and its signed update file into a checkout of the public downloads repository.
Usage: UPDATE_KEY=<long random text> publish_update.py <system> <package> <downloads checkout>
       UPDATE_KEY=<long random text> publish_update.py --public    prints the public half
The signing key is made from the text in UPDATE_KEY, so a secret is only something random to paste, at least 40 characters.
Installed copies of Reel only accept update files signed with the key whose public half is shell/reel/update-key.txt."""
import argparse, base64, hashlib, json, os, pathlib, re, shutil, sys
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://raw.githubusercontent.com/hardtekpt/reel-downloads/main/"

def notes(version, changelog=ROOT / "CHANGELOG.md"):
    """The points under this version's heading in CHANGELOG.md."""
    m = re.search(rf"^## {re.escape(version)}\n(.*?)(?=^## |\Z)", changelog.read_text(encoding="utf-8"), re.M | re.S)
    return re.findall(r"^- (.+)$", m.group(1), re.M) if m else []

def key_from(secret):
    secret = secret.strip()
    if len(secret) < 40:
        sys.exit("UPDATE_KEY is missing or shorter than 40 characters.")
    return Ed25519PrivateKey.from_private_bytes(hashlib.sha256(b"Reel updates\0" + secret.encode()).digest())

def public_text(key):
    return base64.b64encode(key.public_key().public_bytes(Encoding.Raw, PublicFormat.Raw)).decode()

def publish(system, package, folder, key, version, base=BASE, points=None):
    folder, body = pathlib.Path(folder), pathlib.Path(package).read_bytes()
    target = folder / version / pathlib.Path(package).name
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.resolve() != pathlib.Path(package).resolve():
        shutil.copyfile(package, target)
    data = json.dumps({"version": version, "url": f"{base}{version}/{target.name}", "size": len(body),
                       "sha256": hashlib.sha256(body).hexdigest(), "notes": points if points is not None else notes(version)}, indent=1)
    signature = base64.b64encode(key.sign(data.encode())).decode()
    (folder / f"update-{system.lower()}.json").write_text(json.dumps({"data": data, "signature": signature}, indent=1) + "\n")

if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--public", action="store_true", help="print the public half of UPDATE_KEY and stop")
    cli.add_argument("system", nargs="?", choices=["Windows", "macOS", "Linux"])
    cli.add_argument("package", nargs="?")
    cli.add_argument("folder", nargs="?", help="the checkout of the downloads repository")
    # Where the private repository is not at hand, these replace what is read from it.
    cli.add_argument("--version")
    cli.add_argument("--changelog", type=pathlib.Path, default=ROOT / "CHANGELOG.md")
    cli.add_argument("--public-key", type=pathlib.Path, default=ROOT / "shell/reel/update-key.txt")
    a = cli.parse_args()
    key = key_from(os.environ.get("UPDATE_KEY", ""))
    if a.public:
        print(public_text(key))
        sys.exit()
    if not a.folder:
        cli.error("give the system, the package and the downloads checkout")
    if public_text(key) != a.public_key.read_text().strip():
        sys.exit("UPDATE_KEY does not match update-key.txt, so installed copies would refuse this update.")
    version = a.version or json.loads((ROOT / "extension/manifest.json").read_text())["version"]
    publish(a.system, a.package, a.folder, key, version, points=notes(version, a.changelog))
    print(f"Reel {version} for {a.system} is ready to publish.")
