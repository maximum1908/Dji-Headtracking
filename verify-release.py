"""Verify the distributor's signed OTA manifests and exact public release assets."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess

parser = argparse.ArgumentParser()
parser.add_argument("--releases", type=Path)
parser.add_argument("--verify-upload", type=Path)
args = parser.parse_args()
repo = "maximum1908/Dji-Headtracking"
if os.environ["GITHUB_REPOSITORY"].lower() != repo.lower():
    raise SystemExit("Unerwartetes Veröffentlichungsziel")
tag = Path("submission/tag.txt").read_text(encoding="ascii").strip()
if not re.fullmatch(r"v(?:0|[1-9][0-9]{0,4})(?:\.(?:0|[1-9][0-9]{0,4})){2}", tag):
    raise SystemExit("Stabiler Versionstag erforderlich")
def version(s):
    return tuple(map(int,s[1:].split(".")))
if max(version(tag)) > 65535:
    raise SystemExit("Ungültige Versionskomponente")

folder = Path("submission") / tag
digests = {}
notes = None
for profile in ("dio","opi"):
    fw = folder / f"c20t-{profile}.bin"
    manifest = folder / f"manifest-{profile}.txt"
    sig = folder / f"manifest-{profile}.txt.sig"
    if any(p.is_symlink() or not p.is_file() for p in (fw,manifest,sig)):
        raise SystemExit("Release enthält fehlende oder verlinkte Dateien")
    subprocess.run(["openssl", "dgst", "-sha256", "-verify", "release-public.pem",
                    "-signature", str(sig), str(manifest)], check=True)
    data = fw.read_bytes()
    marker = f"C20T-OTA-ID:c20t-esp32s3-v1:{profile}:{tag[1:]}".encode() + b"\0"
    if not 256 < len(data) <= 0x1f0000 or data[0] != 0xe9 or data[12:14] != b"\x09\0" or marker not in data:
        raise SystemExit("Ungültiges ESP32-S3-Image")
    sha = hashlib.sha256(data).hexdigest()
    lines = manifest.read_bytes().decode("utf-8").split("\n")
    expected = ["schema=1",f"version={tag[1:]}","board=c20t-esp32s3-v1",f"profile={profile}",
                f"size={len(data)}",f"sha256={sha}",f"url=https://github.com/{repo}/releases/download/{tag}/{fw.name}"]
    if len(lines) != 9 or lines[:7] != expected or not lines[7].startswith("notes=") or lines[8] != "":
        raise SystemExit("Signiertes Manifest passt nicht zum Firmware-Image")
    text = lines[7][6:]
    if len(text.encode()) > 240 or any(ord(c) < 32 or ord(c) == 127 for c in text) or (notes is not None and notes != text):
        raise SystemExit("Ungültige Release-Notizen")
    notes = text
    for p in (fw,manifest,sig):
        digests[p.name] = "sha256:" + hashlib.sha256(p.read_bytes()).hexdigest()
if {p.name for p in folder.iterdir()} != set(digests):
    raise SystemExit("Unbekannte Dateien im Release-Ordner")
(Path(os.environ["RUNNER_TEMP"]) / "release-notes").write_text(notes + "\n", encoding="utf-8")

index = args.releases or args.verify_upload
if index:
    releases = [item for page in json.loads(index.read_text()) for item in page]
    for item in releases:
        remote = item["tag_name"]
        if item["draft"] or item["prerelease"]:
            continue
        if re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+", remote) and version(remote) >= version(tag):
            raise SystemExit("Diese oder eine neuere Version ist bereits veröffentlicht")
    if args.verify_upload:
        drafts = [r for r in releases if r["tag_name"]==tag and r["draft"] and not r["prerelease"]]
        if len(drafts)!=1:
            raise SystemExit("Kein eindeutiger Release-Entwurf")
        actual = {a["name"]: a.get("digest") for a in drafts[0]["assets"] if a["state"]=="uploaded"}
        if actual != digests or len(drafts[0]["assets"]) != len(digests):
            raise SystemExit("GitHub-Asset-Prüfsummen stimmen nicht überein")
