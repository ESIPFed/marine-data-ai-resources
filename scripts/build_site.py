#!/usr/bin/env python3
"""Build the static catalog in _site/ using Python's standard library."""

import json
import shutil
import subprocess
from pathlib import Path
from urllib.parse import quote

from catalog import ROOT, load_catalog, render_readme, README


def build_site():
    data = load_catalog()
    if render_readme(README.read_text(encoding="utf-8"), data) != README.read_text(encoding="utf-8"):
        raise ValueError("Regenerate the README tables with python3 scripts/catalog.py before building.")
    output = ROOT / "_site"
    if output.is_symlink():
        raise ValueError("_site must not be a symbolic link")
    if output.exists():
        shutil.rmtree(output)
    output.mkdir(exist_ok=True)
    for source in (ROOT / "site").iterdir():
        if source.is_file() and source.suffix in (".html", ".css", ".js"):
            shutil.copy2(source, output / source.name)
    shutil.copy2(ROOT / "data-facilities/catalog.json", output / "catalog.json")
    for item in data["resources"]:
        if item["profile_path"]:
            target = output / item["profile_path"]
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / item["profile_path"], target)
    try:
        ref = subprocess.check_output(["git", "rev-parse", "--abbrev-ref", "HEAD"], cwd=ROOT, text=True).strip()
        if ref == "HEAD":
            ref = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    except (OSError, subprocess.CalledProcessError):
        ref = "main"
    config = {"profileBase": f"https://github.com/ESIPFed/marine-data-ai-resources/blob/{quote(ref, safe='')}/"}
    (output / "config.json").write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")
    (output / ".nojekyll").touch()
    print(f'Built {len(data["resources"])} catalog records in {output}')
    print("Preview: python3 -m http.server 8765 --bind 127.0.0.1 --directory _site")


if __name__ == "__main__":
    try:
        build_site()
    except (ValueError, OSError) as error:
        raise SystemExit(f"Site build failed: {error}")
