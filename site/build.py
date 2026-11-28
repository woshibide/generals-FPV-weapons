#!/usr/bin/env python3
"""Build the infantry catalog into _site for local previews and GitHub Pages."""

import json
from pathlib import Path
import posixpath
import re
import shutil
from tempfile import TemporaryDirectory

from jinja2 import Environment, FileSystemLoader, StrictUndefined, select_autoescape


SOURCE = Path(__file__).resolve().parent
ROOT = SOURCE.parent
OUTPUT = ROOT / "_site"
SITE = {
    "name": "Zero Hour Infantry Armory",
    "base_url": "https://woshibide.github.io/generals-FPV-weapons/",
    "repo_url": "https://github.com/woshibide/generals-FPV-weapons",
    "game_url": "https://github.com/woshibide/generals",
    "archive": "GeneralsXFirstPerson.big",
}


def by_id(records):
    index = {}
    for record in records:
        key = record["id"]
        if not re.fullmatch(r"[a-zA-Z0-9-]+", key) or key.lower() in index:
            raise ValueError(f"Invalid or repeated catalog ID: {key}")
        index[key.lower()] = record
    return index


def check_media(path):
    if Path(path).is_absolute() or ".." in Path(path).parts or not (ROOT / path).is_file():
        raise ValueError(f"Missing catalog file: {path}")


def load_catalog():
    catalog = json.loads((SOURCE / "catalog.json").read_text(encoding="utf-8"))
    factions = by_id(catalog["factions"])
    armies = by_id(catalog["armies"])
    models = by_id(catalog["items"])
    for key, faction in factions.items():
        faction["url"] = "misc/" if key == "campaign" else f"factions/{key}/"
    for key, army in armies.items():
        if army["faction"] not in factions:
            raise ValueError(f"Unknown faction for {key}")
        army["url"] = f"armies/{key}/"
    for key, item in models.items():
        item["url"] = f"units/{key}/"
        if item["faction"] not in factions or any(army not in armies for army in item["armies"]):
            raise ValueError(f"Unknown roster for {key}")
        for path in [item["model"], item["thumbnail"], *(image["src"] for image in item["images"])]:
            check_media(path)
    for image in catalog.get("extras", []):
        check_media(image["src"])
    expected = {path.name for path in (ROOT / "models").glob("*.glb")}
    listed = [Path(item["model"]).name for item in models.values()]
    if set(listed) != expected or len(listed) != len(expected):
        raise ValueError("Catalog must include every editable GLB exactly once")
    return catalog


def site_url(path, page):
    """Return a project-relative link that works at any hosting prefix."""
    target = str(path)
    result = posixpath.relpath(target.strip("/") or ".", start=page or ".")
    if not target or target.endswith("/"):
        return result + "/"
    return result


def build(out):
    catalog = load_catalog()
    env = Environment(loader=FileSystemLoader(SOURCE / "templates"),
                      autoescape=select_autoescape(["html"]), undefined=StrictUndefined,
                      trim_blocks=True, lstrip_blocks=True)
    factions = catalog["factions"]
    armies = catalog["armies"]
    items = catalog["items"]
    misc = next(faction for faction in factions if faction["id"] == "campaign")
    nav = [faction for faction in factions if faction is not misc]

    for faction in factions:
        faction["items"] = [item for item in items if item["faction"] == faction["id"]]
        faction["armies"] = [army for army in armies if army["faction"] == faction["id"]]
    for army in armies:
        army["items"] = [item for item in items if army["id"] in item["armies"]]
        if not army["items"]:
            raise ValueError(f"Army has no catalog entries: {army['id']}")

    def render(section, page, **context):
        destination = out / page / "index.html"
        destination.parent.mkdir(parents=True, exist_ok=True)
        content = env.get_template(section + ".html").render(
            site=SITE, page_url=SITE["base_url"] + page, nav_factions=nav, misc=misc, section=section,
            url=lambda path: site_url(path, page), extras=catalog.get("extras", []), **context)
        destination.write_text(content, encoding="utf-8")

    render("home", "", factions=nav, armies=armies, items=items)
    for faction in factions:
        section = "misc" if faction is misc else "faction"
        render(section, faction["url"], faction=faction, items=faction["items"], armies=faction["armies"])
        for army in faction["armies"]:
            render("army", army["url"], army=army, faction=faction, items=army["items"])
        for index, item in enumerate(faction["items"]):
            siblings = faction["items"]
            render("model", item["url"], item=item, faction=faction,
                   armies=[army for army in armies if army["id"] in item["armies"]],
                   prev_item=siblings[index - 1] if index > 0 else None,
                   next_item=siblings[index + 1] if index + 1 < len(siblings) else None)

    for folder in ("models", "captures", "references"):
        shutil.copytree(ROOT / folder, out / folder, ignore=shutil.ignore_patterns(".*", "*.md"))
    shutil.copytree(SOURCE / "static", out / "static", ignore=shutil.ignore_patterns(".*"))
    shutil.copy2(ROOT / SITE["archive"], out / SITE["archive"])
    (out / ".nojekyll").touch()


def main():
    with TemporaryDirectory(prefix=".catalog-", dir=ROOT) as scratch:
        destination = Path(scratch) / "_site"
        build(destination)
        if OUTPUT.exists():
            shutil.rmtree(OUTPUT)
        destination.rename(OUTPUT)
    print(f"Generated {sum(1 for _ in OUTPUT.rglob('index.html'))} pages in {OUTPUT}")


if __name__ == "__main__":
    main()
