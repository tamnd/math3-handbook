# The roadmap file

`roadmap.yaml` at the root of the handbook is the catalogue of all volumes of Math 3.0: their codes, titles, levels, budgets and prerequisites. The toolchain reads it to check the prerequisites of each `volume.yaml`, the budgets and the reading paths, and the website reads it to show the map of the shelves.

## Where it comes from

The roadmap is written as Markdown in `docs/plan/roadmap/`: one shelf file for each shelf (`S-school.md`, `F-foundations.md`, ..., `X-frontiers.md`). Each volume in a shelf file is a level-3 heading with the code and the title, then one YAML block, then the plan of the volume in prose. `roadmap.yaml` holds the YAML blocks of all shelf files and nothing else.

Do not edit `roadmap.yaml` by hand. Change the shelf file, then export again:

```sh
uv run --with pyyaml python tools/roadmap_export.py export
```

and check that the file is current and the graph is sound:

```sh
uv run --with pyyaml python tools/roadmap_export.py check
```

Both commands read `docs/plan/roadmap/` by default; give another folder as an argument. `check` fails on a block with a missing field, an unknown level or status, a code given twice, a code or title that differs from its heading, a prerequisite that does not exist or that has a higher level (or, inside the undergraduate level, a later year), a cycle, and a `roadmap.yaml` that differs from the shelf files. The other checks of the roadmap (redundant prerequisites, the coverage of the branches of mathematics, the reading paths) belong to `mhb roadmap check` in tamnd/math3-agent.

A change to the map is one pull request that changes the shelf file and `roadmap.yaml` together.

## The fields

The file has three keys: `shelves` (the letter and the name of each shelf, in shelf order), `levels` (the six levels, in order) and `volumes` (one entry for each volume, in shelf order and then by number).

| Field | Meaning |
| --- | --- |
| `code` | The letter of the shelf and a number, as `A1`. A code never changes after the first release of its volume |
| `title` | The plain name of the subject, as "Linear Algebra" |
| `slug` | The name of the volume folder after the code: `content/A1-linear-algebra/` |
| `shelf` | The letter of the shelf: S, F, A, N, G, T, D, P, C or X |
| `level` | One of `elementary`, `middle`, `high`, `undergraduate`, `graduate`, `research` |
| `year` | Undergraduate volumes only: the usual year of study, 1 to 4 |
| `grades` | School volumes only: the school years that the volume covers, 1 to 12 |
| `budget` | The page budget of the volume. `mhb check` warns at 10 percent over and fails at 25 percent over |
| `prerequisites` | The codes of the direct prerequisites. The volume assumes these and the volumes that they need, and nothing else |
| `msc` | The classes of the Mathematics Subject Classification (MSC2020) that the volume covers |
| `status` | One of `planned`, `writing`, `review`, `released`, `redirect`, `withdrawn`. `planned`: the volume has no folder yet. `writing`: a chapter is missing. `review`: every chapter is written, but the latest release does not have them all. `released`: the latest release has every chapter. `scripts/roadmap_status.py` of math3-agent sets these four |
| `state` | Research volumes only, once their plan is written: the month (`YYYY-MM`) when the survey of the literature was closed |

The field names follow `volume.yaml` (`docs/content-format.md`, section 2): the shelf files say `pages` and `prereqs`, and the export writes `budget` and `prerequisites`.

## The numbers

The roadmap has 302 volumes and 122,724 pages of budget.

| Level | Volumes | Pages |
| --- | --- | --- |
| elementary | 8 | 1,546 |
| middle | 6 | 1,640 |
| high | 11 | 3,610 |
| undergraduate | 54 | 22,846 |
| graduate | 86 | 37,482 |
| research | 137 | 55,600 |
| total | 302 | 122,724 |

The order of the levels is a rule: a prerequisite of a volume has a level at most the level of the volume. The plan of the map, its rules for growth and its reading paths are in `docs/plan/roadmap/README.md`.
