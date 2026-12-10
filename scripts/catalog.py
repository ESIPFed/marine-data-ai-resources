#!/usr/bin/env python3
"""Validate catalog records and generate the marked README tables (stdlib only)."""

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "data-facilities/catalog.json"
README = ROOT / "data-facilities/README.md"
KINDS = {"facility": "Marine Data Facilities", "discovery": "Discovery resources"}
STATUSES = {
    "needed": "Profile needed",
    "scope-needed": "Scope needed",
    "pilot-completed": "Skill pilot completed",
    "draft": "Draft",
    "community-contributed": "Community-contributed",
    "facility-reviewed": "Facility-reviewed",
    "cluster-tested": "Cluster-tested",
}


def load_catalog(path=CATALOG, root=ROOT):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    validate_catalog(data, root)
    return data


def validate_catalog(data, root=ROOT):
    if not isinstance(data, dict) or data.get("schema_version") != 1:
        raise ValueError("catalog.json must declare schema_version: 1")
    records = data.get("resources")
    if not isinstance(records, list) or not records:
        raise ValueError("resources must be a nonempty list")
    seen = set()
    for item in records:
        if not isinstance(item, dict):
            raise ValueError("Each resource must be an object")
        identifier = item.get("id", "")
        if not isinstance(identifier, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", identifier):
            raise ValueError(f"Invalid resource id: {identifier!r}")
        if identifier in seen:
            raise ValueError(f"Duplicate resource id: {identifier}")
        seen.add(identifier)
        if item.get("kind") not in KINDS or item.get("profile_status") not in STATUSES:
            raise ValueError(f"{identifier}: unknown kind or profile_status")
        for field in ("name", "description", "status_note"):
            value = item.get(field)
            if not isinstance(value, str) or (field != "status_note" and not value.strip()):
                raise ValueError(f"{identifier}: {field} must be text")
        links = item.get("links")
        if not isinstance(links, list) or not links:
            raise ValueError(f"{identifier}: at least one official link is required")
        for link in links:
            if not isinstance(link, dict) or not isinstance(link.get("label"), str) or not link["label"].strip():
                raise ValueError(f"{identifier}: every link needs a label")
            url = link.get("url")
            if not isinstance(url, str) or any(c.isspace() for c in url):
                raise ValueError(f"{identifier}: invalid link URL")
            parsed = urlsplit(url)
            if parsed.scheme not in ("http", "https") or not parsed.netloc or parsed.username or parsed.password:
                raise ValueError(f"{identifier}: links must be public HTTP(S) URLs")
        if "profile_path" not in item:
            raise ValueError(f"{identifier}: use null for an absent profile_path")
        profile = item["profile_path"]
        if profile is not None:
            if not isinstance(profile, str) or not profile.strip() or "\\" in profile:
                raise ValueError(f"{identifier}: invalid profile_path")
            path = Path(profile)
            if path.is_absolute() or ".." in path.parts or path.parts[0] != "data-facilities" or path.suffix != ".md":
                raise ValueError(f"{identifier}: profile_path must name a Markdown file in data-facilities/")
            resolved = (root / path).resolve()
            if root.resolve() not in resolved.parents or not resolved.is_file():
                raise ValueError(f"{identifier}: profile does not exist: {profile}")
    return data


def cell(value):
    """Escape plain catalog text for a GitHub Markdown table cell."""
    return re.sub(r"([\\`*_{}\[\]<>|])", r"\\\1", " ".join(value.split()))


def table(data, kind):
    heading = "Facility" if kind == "facility" else "Resource"
    rows = [f"| {heading} | Official website | Description | Profile status |", "|---|---|---|---|"]
    for item in data["resources"]:
        if item["kind"] != kind:
            continue
        links = "; ".join(f'[{cell(link["label"])}](<{link["url"]}>)' for link in item["links"])
        status = STATUSES[item["profile_status"]]
        if item["profile_path"]:
            relative = Path(item["profile_path"]).relative_to("data-facilities").as_posix()
            status = f"[{status} profile](<{relative}>)"
        if item["status_note"]:
            status += "; " + cell(item["status_note"])
        rows.append(f'| {cell(item["name"])} | {links} | {cell(item["description"])} | {status} |')
    return "\n".join(rows)


def render_readme(text, data):
    for kind in KINDS:
        start, end = f"<!-- catalog:{kind}:start -->", f"<!-- catalog:{kind}:end -->"
        if text.count(start) != 1 or text.count(end) != 1 or text.index(start) >= text.index(end):
            raise ValueError(f"README needs one correctly ordered {start} / {end} pair")
        before, remainder = text.split(start)
        _, after = remainder.split(end)
        text = before + start + "\n\n" + table(data, kind) + "\n\n" + end + after
    return text


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if the README tables need regeneration")
    args = parser.parse_args()
    try:
        data = load_catalog()
        original = README.read_text(encoding="utf-8")
        generated = render_readme(original, data)
        if args.check and original != generated:
            print("Catalog tables are out of date. Run: python3 scripts/catalog.py", file=sys.stderr)
            return 1
        if not args.check and original != generated:
            README.write_text(generated, encoding="utf-8")
        print(f'{len(data["resources"])} valid records; README tables {"checked" if args.check else "generated"}.')
        return 0
    except (ValueError, OSError) as error:
        print(f"Catalog error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
