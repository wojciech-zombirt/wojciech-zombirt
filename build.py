"""Builds README.md from projects.json. To add a project: add an entry there,
put its picture in cards/<repo>.webp and run: python build.py
Smaller university work goes in "coursework" and needs no picture."""
import json
from pathlib import Path

ROOT = Path(__file__).parent
URL = "https://github.com/wojciech-zombirt/"


def card(p, wide):
    name = f"cards/{p['repo']}"
    alt = f"{p['title']}, {p['language']}: {p['line']}"
    if wide:
        img = (f'<picture><source media="(max-width: 600px)" srcset="{name}.webp">'
               f'<img src="{name}-wide.webp" width="820" alt="{alt}"></picture>')
    else:
        img = f'<img src="{name}.webp" width="408" alt="{alt}">'
    return f'<a href="{URL}{p["repo"]}">{img}</a>'


def details(p):
    facts = "\n".join(f"- {fact}" for fact in p["details"])
    return (f"<details>\n<summary><b>{p['title']}</b>: {', '.join(p['stack'])}</summary>\n\n"
            f"{facts}\n\n[Open the code]({URL}{p['repo']})\n</details>")


data = json.loads((ROOT / "projects.json").read_text(encoding="utf-8"))
projects = data["projects"]
shown = [p for p in projects if (ROOT / f"cards/{p['repo']}.webp").exists()]
for p in projects:
    if p not in shown:
        print("No picture yet:", p["repo"])

# With an odd number of cards the first one is wide, so no card is left alone.
odd = len(shown) % 2 == 1
if odd and not (ROOT / f"cards/{shown[0]['repo']}-wide.webp").exists():
    raise SystemExit(f"Missing wide picture: {shown[0]['repo']}")

cards = "\n".join(card(p, odd and i == 0) for i, p in enumerate(shown))
banner = data["banner"]
parts = [
    f'<p align="center"><img src="{banner["file"]}" width="820" alt="{banner["alt"]}"></p>',
    "<br>\n".join(data["intro"]),
    "### Projects\nClick a card to see the code.",
    f"<p align=\"center\">\n{cards}\n</p>",
    "### How they work",
    *map(details, projects),
    "### University coursework",
    *map(details, data["coursework"]),
]
(ROOT / "README.md").write_text("\n\n".join(parts) + "\n", encoding="utf-8")
print("README.md built with", len(projects), "projects")
