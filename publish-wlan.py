"""Publish a verified binary-only release without redirecting the 1.12 latest feed."""
import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path
CHANNEL = "maximum1908/Dji-Headtracking"


def gh(*args):
    return subprocess.check_output(["gh", *args], text=True)


def verify(tag, assets, public_key):
    if not re.fullmatch(r"wlan-r[1-9][0-9]*", tag):
        raise ValueError("Ungültiger WLAN-Tag.")
    prefix = "C20T-WLAN-R" + tag.removeprefix("wlan-r")
    expected = {"manifest.json", "manifest.json.sig", prefix + "-DIO.c20t", prefix + "-OPI.c20t", prefix + "-Mac-Installer.zip"}
    if {p.name for p in assets.iterdir()} != expected:
        raise ValueError("Unerwartete Release-Dateien.")
    if any(f.is_symlink() or not f.is_file() for f in assets.iterdir()):
        raise ValueError("Ungültige Release-Datei.")
    manifest_path = assets / "manifest.json"
    subprocess.run(["openssl", "dgst", "-sha256", "-verify", public_key,
                    "-signature", assets / "manifest.json.sig", manifest_path], check=True)
    metadata = json.loads(manifest_path.read_text())
    rev = int(tag.removeprefix("wlan-r"))
    if (metadata["version"], metadata["revision"], metadata["hardware"], metadata["partition"]) != (
            tag, rev, "C20T-Bridge ESP32-S3", "no_fs"):
        raise ValueError("Manifest passt nicht zur Freigabe.")
    profiles = metadata["profiles"]
    if [p["profile"] for p in profiles] != ["DIO", "OPI"]:
        raise ValueError("Flashprofile unvollständig.")
    for profile in profiles:
        name = prefix + "-" + profile["profile"] + ".c20t"
        data = (assets / name).read_bytes()
        if len(data) != profile["size"] or hashlib.sha256(data[122:]).hexdigest() != profile["app_sha256"]:
            raise ValueError("App passt nicht zum Manifest.")
    entries = [(p, prefix + "-" + p["profile"] + ".c20t") for p in profiles]
    entries.append((metadata["mac_installer"], prefix + "-Mac-Installer.zip"))
    base_url = f"https://github.com/{CHANNEL}/releases/download/{tag}/"
    for entry, name in entries:
        if entry["url"] != base_url + name or hashlib.sha256((assets / name).read_bytes()).hexdigest() != entry["sha256"]:
            raise ValueError("Signierte Prüfsumme oder Adresse ungültig: " + name)
    return expected


def publish(tag, assets, expected):
    repo = json.loads(gh("api", "repos/" + CHANNEL))
    if repo["visibility"] != "public":
        raise ValueError("Downloadkanal ist nicht öffentlich.")

    def lookup():
        pages = json.loads(gh("api", "--paginate", "--slurp", f"repos/{CHANNEL}/releases?per_page=100"))
        return next((r for page in pages for r in page if r["tag_name"] == tag), None)

    release = lookup()
    if release is not None and not release["draft"]:
        raise ValueError("Der Tag ist bereits veröffentlicht.")
    if release is None:
        gh("release", "create", tag, "--repo", CHANNEL, "--target", repo["default_branch"], "--draft",
           "--title", f"DJI Head Tracking Gimbal · {tag}",
           "--notes", "Mac-Installer zur USB-Ersteinrichtung. Für das Modell-WLAN das zum ESP passende DIO- oder OPI-Paket wählen.")
    gh("release", "upload", tag, "--repo", CHANNEL, "--clobber", *[str(assets / f) for f in sorted(expected)])
    uploaded = lookup()
    if not uploaded or not uploaded["draft"] or {a["name"] for a in uploaded["assets"]} != expected:
        raise ValueError("Release-Entwurf unvollständig.")
    for asset in uploaded["assets"]:
        content = (assets / asset["name"]).read_bytes()
        digest = "sha256:" + hashlib.sha256(content).hexdigest()
        if asset["state"] != "uploaded" or asset["digest"] != digest or asset["size"] != len(content):
            raise ValueError("Upload-Prüfung fehlgeschlagen: " + asset["name"])
    gh("release", "edit", tag, "--repo", CHANNEL, "--draft=false", "--latest=false")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tag")
    parser.add_argument("assets", type=Path)
    parser.add_argument("--public-key", type=Path, default=Path("Herausgeber.pem"))
    parser.add_argument("--verify-only", action="store_true")
    args = parser.parse_args()
    expected = verify(args.tag, args.assets, args.public_key)
    if not args.verify_only:
        publish(args.tag, args.assets, expected)
