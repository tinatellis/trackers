# Canadian workplace law trackers

Province-by-province trackers of Canadian workplace rules, with an official source behind every entry.

| Tracker | Question it answers |
|---|---|
| [Pay Transparency Tracker](pay-transparency/) | What do employers have to disclose about pay in each province? |
| [AI in Hiring Tracker](ai-hiring/) | Do employers have to tell you when AI is involved in hiring? |

Each tracker has a tile map, a profile for each jurisdiction, a timeline, a sortable comparison table, a methods section, and downloadable data (`data.json`, `data.csv`).

## How it works

- `*/data.json` holds all content: statuses, explanations, dates and source links. The page reads it at load time.
- `*/index.html` is a shared, dependency-free template (plain HTML, CSS and JavaScript).
- `make_csv.py` rebuilds `data.csv` from `data.json`: `python make_csv.py pay-transparency/data.json pay-transparency/data.csv`

## Updating a tracker

1. Edit the jurisdiction's entry in `data.json` (status `yes`, `coming`, `proposed` or `no`, plus text and an official `src` link).
2. Bump `meta.version` and `meta.reviewed`.
3. Run `make_csv.py`, commit and push. GitHub Pages republishes automatically.

## Credit and corrections

Set `meta.author`, `meta.email` and `meta.linkedin` in each `data.json` to show a byline and a corrections address.

General information, not legal advice. Built with Claude.
