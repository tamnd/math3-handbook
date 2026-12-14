# The first milestones

This file lists the first milestones of Math 3.0 with their issues, ready to create on GitHub. It covers phase 0 (tools, v0.1.0 to v0.3.0) and phase 1 (the pilot, v0.4.0 and v0.5.0), and gives the outline of phase 2. Each issue has a title, labels, a body in the format of 12_workflow.md, and a "Done when" list. The issue numbers are not fixed; the setup step creates the issues in the order of this file.

## 0. Setup (before v0.1.0)

Done once, by hand, from the Mac with `gh`:

1. Create the private repositories `tamnd/math3-handbook` (content), `tamnd/math3-agent` (tooling), `tamnd/math3-lean` (Lean) and `tamnd/math3` (the website) (D1, D17). Default branch `main`, squash merge only, delete branches after merge.
2. Create the labels of 12_workflow.md, section 2, in all four repositories (the volume labels for the seven first year volumes only).
3. Create the milestones below in math3-handbook, and the matching milestones in math3-agent and math3-lean. The tracking issue of each milestone lives in math3-handbook and links the issues in the other repositories.
4. Create the tracking issues and the issues below.
5. Copy 00, 03, 06, 07, 13 and 16 of this plan into `docs/plan/` of math3-handbook in the first pull request.
6. On server1 and server3: install Go 1.27.x (latest patch), Tectonic and `uv`; on server3 and server4: install `elan` with the toolchain `leanprover/lean4:v4.36.0`. Create `~/math3/` on each host.

## Milestone v0.1.0 Toolchain core

**Goal:** math3-agent exists, and `mhb` parses the format of [content-format.md](../content-format.md), numbers it, checks it, and writes a PDF of a tiny test volume through Tectonic.

All issues of this milestone, except the tracking issue, are in math3-agent. The test volume Z0 lives in `testdata/` of math3-agent; math3-handbook gets only its first `EDITION`, `series.yaml` and `docs/plan/`.

| Issue | Labels | Done when |
| --- | --- | --- |
| Tracking: v0.1.0 Toolchain core | `kind/tool`, `kind/release` | All lines ticked; release v0.1.0 made |
| Go module and repository layout | `kind/tool` | `go.mod` of `github.com/tamnd/math3-agent` at `go 1.27`; `cmd/mhb`, `internal/...` as in the design of the toolchain in tamnd/math3-agent; `scripts/ci.sh` runs `go vet` and `go test` on server1; README for writers and tool authors |
| Parser of the content format | `kind/tool` | The own parser of the design of the toolchain in tamnd/math3-agent; front matter, headings, paragraphs, lists, tables, fenced code, math, fenced divs with kind, label, name and attributes, spans, concept references, cross references, citations; a fault for every form not in 07; golden tests on a corpus of 30 or more small files |
| YAML schemas | `kind/tool` | `series.yaml`, `volume.yaml`, `chapter.yaml`, `concepts/<shelf>.yaml` (with terms by language, [languages.md](../languages.md)), `notation/registry.yaml`, `refs/<key>.yaml`, `style/banned.yaml`, `i18n/languages.yaml`; check S003 |
| Numbering and labels | `kind/tool` | Counters of 07, section 5; label table; R001, R002, R003 with `.mhb/labels-released.txt` |
| Checks: structure, style, budgets estimate | `kind/tool` | S001 to S006, W001 to W006, B001 and B002 from the estimate; each check with a code, a message with file and line, and `mhb:allow` |
| Checks: concepts and notation | `kind/tool` | C001 to C009 on a test registry; the concept graph and its reading order |
| LaTeX writer and PDF | `kind/tool` | `mhb build Z0` writes LaTeX with the class in `tex/` and runs Tectonic on server1; the test volume `Z0` (two chapters of nonsense mathematics with all forms) builds to a PDF |
| Strings for each language from the start | `kind/tool` | No fixed word in Go code or templates; all from `i18n/en/strings.yaml`; `internal/i18n` with states and hashes, tested on a fake language |

**Release v0.1.0:** math3-agent v0.1.0 with the binary `mhb` for linux/amd64, linux/arm64 and darwin/arm64, and the PDF of Z0; math3-handbook v0.1.0 pins it.

## Milestone v0.2.0 Lean link and figures

**Goal:** math3-lean exists with its skeleton, `book.json` flows into `mhb check`, and the first figures are drawn by Go programs.

| Issue | Repository | Labels | Done when |
| --- | --- | --- | --- |
| Tracking: v0.2.0 Lean link and figures | handbook | `kind/release` | All lines ticked; release v0.2.0 in both repositories |
| Lake package `Math3` | lean | `kind/lean` | `lakefile.toml` ([lean.md](../lean.md)) with `Math3.Core` and the libs `F1`, `A1`, `A2`, `N1`, `N2`, `D1`, `P1` (empty modules), Mathlib pinned at v4.36.0, `lean-toolchain` at v4.36.0; `lake build` on server3 with the Mathlib cache |
| The `book` attribute and `bookexport` | lean | `kind/lean` | `@[book "label"]` in `Math3.Core`; `lake exe bookexport` writes `book.json` with name, kind, statement, file, line, axioms and proof state (D9); tests on sample declarations |
| Checks of math3-lean | lean | `kind/lean` | `checkaxioms` (only `propext`, `Classical.choice`, `Quot.sound`), no `sorry` on main, `checkimports` (a volume imports only its prerequisites, D8); CI script for server3 and Actions |
| Lean exercises layout | lean | `kind/lean` | The libraries `Exercises` and `Solutions` of [lean.md](../lean.md); the check that allows `sorry` only in `Exercises` |
| `mhb lean fetch` and checks L001 to L006 | agent | `kind/tool` | `EDITION` pin; fetch from a release or from server3; the Lean box; the formal statements appendix |
| `figlib` core and the TikZ and SVG backends | agent | `kind/tool`, `kind/figure` | Scenes with points, lines, curves, polygons, arrows, labels in the notation of the book, axes and grids; TikZ for the PDF and SVG for the EPUB from one scene (D11, 10_figures.md); text through the string table |
| Python figure package `math3fig` | agent | `kind/tool`, `kind/figure` | `python/` with `pyproject.toml` and `uv.lock`; Matplotlib with the fonts of the book, PDF and SVG output; the lock check for wheels (R18); `mhb figs` runs Python scripts only for changed hashes |
| Figure cache and parallel drawing | agent | `kind/tool`, `kind/figure` | Content hash cache that the build only reads unless asked to write; goroutines; F001 to F005 |
| References: records and checks | agent | `kind/tool` | `refs/` schema, `mhb refs check` with Crossref, Open Library, arXiv and URLs on a server, the cached report, R005 and R006, the print style of [refs/README.md](../../refs/README.md) |

## Milestone v0.3.0 Sample chapter end to end

**Goal:** one real chapter of A1 goes through the whole system: text, concepts, notation, Lean with proofs, figures, exercises with solutions, PDF, EPUB and a web page. This proves the design before the pilot.

| Issue | Repository | Labels | Done when |
| --- | --- | --- | --- |
| Tracking: v0.3.0 Sample chapter end to end | handbook | `kind/release` | All lines ticked; release v0.3.0 |
| A1 registry pull request | handbook | `kind/chapter`, `vol/A1` | All concepts and symbols of A1 in the registries with homes, from 04_pilot_linear_algebra.md |
| A1 Chapter 2 (systems of linear equations) as the sample | handbook | `kind/chapter`, `vol/A1` | The full anatomy of [writing.md](../writing.md); at least 15 exercises with solutions and hints; figures; within budget; second reading done |
| A1 Chapter 2 in Lean | lean | `kind/lean`, `vol/A1` | Each formal statement tied, with complete proofs; the book's own definitions tied to Mathlib (D7) |
| MathML converter | agent | `kind/tool` | The table of allowed LaTeX commands; each formula of the sample chapter converts; a test corpus of formulas from A1 and N1 plans |
| EPUB writer | agent | `kind/tool` | EPUB 3 with XHTML, MathML, SVG figures, the fonts, navigation, the index; passes EPUBCheck on a server |
| `mhb web` first pages | agent | `kind/tool` | The sample chapter as web pages with the addresses of 12_workflow.md, section 7; `mhb web --check`; viewed on a server, not deployed |
| Fonts and the page design | agent | `kind/tool` | Decide Q3 and Q12 with sample pages of the PDF and the EPUB; the cover template with "Math 3.0" and the author (D4) |
| Measure the cost of Lean | handbook | `kind/plan` | The hours of Lean for the sample chapter recorded; the plan of A1 corrected if needed (R2) |

**Release v0.3.0:** the PDF and EPUB of the sample chapter, and a written review of the sample against [quality.md](../quality.md).

## Milestone v0.4.0 A1 Linear Algebra

**Goal:** the volume A1, complete, with full Lean coverage, and the website live with it.

| Issue | Repository | Labels | Done when |
| --- | --- | --- | --- |
| Tracking: v0.4.0 A1 Linear Algebra | handbook | `kind/release`, `vol/A1` | The checklist of chapters from 04_pilot_linear_algebra.md, the apparatus items of D12, the reading of the volume; release v0.4.0 |
| One line for each chapter of A1 | handbook and lean | `kind/chapter` or `kind/lean`, `vol/A1` | The definition of done of a chapter ([quality.md](../quality.md), section 4) |
| A1 apparatus | handbook | `kind/apparatus`, `vol/A1` | Introduction, notation appendix, index, glossary, formal statements appendix, "How to read Lean", bibliography, the prerequisite graph of the chapters (Q7) |
| A1 reading of the volume | handbook | `review`, `vol/A1` | [quality.md](../quality.md), section 3 |
| Website live | math3 | `kind/tool` | Decide Q13; the shell of the site; the deploy workflow; math3.tamnd.com serves A1 with search, concept pages and Lean statements; DNS set by the author |
| Release tooling | agent | `kind/tool` | `mhb release` builds from a clean clone on server3, writes the notes with the measures, uploads with `gh`, and opens the pull request in tamnd/math3 |

## Milestone v0.5.0 A2 Advanced Linear Algebra

Same structure as v0.4.0, with the chapters of A2 from 04_pilot_linear_algebra.md, plus:

| Issue | Labels | Done when |
| --- | --- | --- |
| Review of the pilot | `kind/plan` | The measures of A1 and A2 against the plan; the cost of Lean per chapter; changes to 03, 05, 06, 07 and 13 made in `docs/plan/` before phase 2 |

## Phase 2 outline

| Milestone | Volume | Notes |
| --- | --- | --- |
| v0.6.0 | F1 Proofs | Placed first in the reading path (Q10) |
| v0.7.0 | N1 Calculus | |
| v0.8.0 | N2 Multivariable Calculus, D1 Discrete Mathematics | Two volumes in one milestone if the pilot shows the pace allows it; else v0.8.0 and v0.8.5 are split into two milestones and P1 moves to v0.9.0 |
| v0.9.0 | P1 Probability | |
| v1.0.0 | Review | Second reader for each of the seven volumes; math3-handbook and math3-lean become public |

The chapter lists of these volumes are in 05_year_one.md. Their milestones and issues are created at the review of the pilot, not before, so that they use what the pilot taught.

## The first week

1. Setup steps 1 to 6.
2. Pull request in math3-agent: the Go module and layout, with `scripts/ci.sh`.
3. Pull request in math3-agent: the parser on the corpus.
4. Pull request in math3-lean: the Lake package with empty libraries, built on server3.
5. Pull request in math3-agent: the schemas and the test volume Z0.
