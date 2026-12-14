# Workflow

This file decides how the work runs: the GitHub setup of the four repositories, milestones, issues, pull requests, releases, the servers, and the work with agents. Its rules are simple: one script runs every check, a doubt is written down the day it is found, and a build trusts only what it made itself.

## 1. The repositories

| Repository | Content | License | Visibility |
| --- | --- | --- | --- |
| tamnd/math3-handbook | content only: text, translations, registries, references, the figure programs, the docs for writers | CC BY-NC-SA 4.0 (figure programs and examples MIT) | public (17_execution.md, E7) |
| tamnd/math3-agent | all tooling: `mhb`, `figlib`, the Python package `math3fig`, templates, CI scripts, agent briefs | MIT | public |
| tamnd/math3-lean | the Lean package `Math3` | Apache 2.0 | public |
| tamnd/math3 | the website https://math3.tamnd.com: the shell of the site and the generated pages of released volumes | shell MIT, pages CC BY-NC-SA 4.0 | the site is public from the first release of a volume (section 7) |

All four repositories have `main` as the default branch, protected: changes come only through pull requests with squash merge, and the branch is deleted after the merge.

The handbook pins math3-lean in `EDITION`:

```yaml
lean_repo: tamnd/math3-lean
lean_commit: 4f1c2e9...          # a full commit hash
lean_tag: v0.4.0                 # the tag of math3-lean at that commit, when there is one
mathlib_tag: v4.36.0
lean_toolchain: leanprover/lean4:v4.36.0
```

`EDITION` also pins the tooling:

```yaml
agent_repo: tamnd/math3-agent
agent_version: v0.3.1           # a release tag of math3-agent; mhb refuses to run a release with another version
python: "3.13"                   # the Python of the figure environment, from math3-agent
```

A change of a pin is its own pull request, titled "Pin math3-lean vX.Y.Z" or "Pin math3-agent vX.Y.Z", with the result of `mhb check` against the new pin.

math3-agent has its own releases (`v0.x.y`), with the binary `mhb` for linux/amd64, linux/arm64 and darwin/arm64, and its own CHANGELOG. A change of the format ([content-format.md](../content-format.md)) or of a check is a minor release of math3-agent, and the handbook moves its pin in one pull request that also fixes the content for the change.

## 2. Labels

Same in both repositories where they apply.

| Group | Labels |
| --- | --- |
| Kind | `kind/chapter`, `kind/apparatus`, `kind/tool`, `kind/figure`, `kind/lean`, `kind/fix`, `kind/docs`, `kind/plan`, `kind/release` |
| Volume | `vol/F1`, `vol/A1`, `vol/A2`, `vol/N1`, `vol/N2`, `vol/D1`, `vol/P1`, more as volumes start |
| Shelf | `shelf/F`, `shelf/A`, `shelf/N`, `shelf/G`, `shelf/T`, `shelf/D`, `shelf/P`, `shelf/C`, `shelf/X` |
| State | `doubt` (a question about the mathematics), `blocked`, `review` (needs a second reading) |

## 3. Milestones and issues

- **One milestone for each volume**, named with its release: "v0.4.0 A1 Linear Algebra". Tool milestones in phase 0: "v0.1.0 Toolchain core", "v0.2.0 Lean link and figures", "v0.3.0 Sample chapter end to end".
- **One tracking issue for each milestone**, with a checklist of chapters and apparatus items, and a "Done when" list from [quality.md](../quality.md). The tracking issue in the handbook links its partner issue in math3-lean.
- **One issue for each chapter** only when the chapter needs discussion; otherwise the checklist line of the tracking issue is enough.
- **Doubt issues.** A doubt about the mathematics (a sign, a hypothesis, a definition that differs between sources) gets an issue with the label `doubt` on the same day it is found. A release lists the open doubts of its volume, and a volume cannot reach its minor release with an open doubt in its chapters.

## 4. Pull requests

### Branches and titles

- Branch names: `<kind>/<code>-<slug>`, as `chapter/A1-systems`, `lean/A1-systems`, `tool/mathml` (in math3-agent), `fix/A1-rank-sign`.
- Title: plain, without a prefix of type: "A1 Chapter 2: Systems of linear equations", "mhb: MathML for aligned displays".
- One chapter for each pull request in the handbook, and its Lean part in a pull request of math3-lean with the same chapter in its title. The Lean pull request merges first; the handbook pull request moves the pin.

### Body

The template `.github/pull_request_template.md`:

```markdown
Part of #N.

## Changes

- ...

## Checks

- `mhb check`: 0 faults, 0 warnings
- `mhb build A1`: PDF 431 pages, EPUB ok
- Lean: `lake build A1` on server3, 0 sorry, axioms: propext, Classical.choice, Quot.sound
- Host: server3, commit abc1234

## Measures

| Measure | Value | Budget |
| --- | --- | --- |
| Pages of the chapter | 31 | 32 |
| Exercises | 18 (6, 7, 4, 1) | 15 |
| Figures | 14 | |
| Formal statements tied | 23 of 23 | |

## Doubts

None. (Or links to the doubt issues.)
```

The body follows the writing rules (D13): plain English, no dashes, one paragraph on one line.

### Merge

- Squash merge with the subject "TITLE (#N)", then a comment on the tracking issue with the line ticked and the measures.
- A pull request that changes a released label, a concept home or a volume code needs a note "Breaking:" in its body and a line in the CHANGELOG.

## 5. CI

GitHub Actions is not always available, so checks must never depend on it. Math 3.0 makes the checks one script for each repository, `scripts/ci.sh` (for the handbook it comes from math3-agent), that runs the same on a server and in Actions.

- **math3-agent:** `go vet ./...`, `go test ./...`, the Python lint and tests of `math3fig` with `uv`, the lock check (each dependency has wheels for the pinned Python), and a build of the test volume Z0. Actions runs it on `ubuntu-latest` with Go 1.27.x, `uv` and Tectonic.
- **math3-handbook:** installs the `mhb` release named in `EDITION`, then `mhb check` and `mhb build --all --draft`. The job caches the figure cache and the Tectonic bundle; Python runs only when a figure changed.
- **math3-lean:** `lake build`, `lake exe checkaxioms`, `lake exe checkimports`, `lake exe bookexport`; the job uploads `book.json` as an artifact, and a tag uploads it to the release. Its CI runs on self-hosted runners on server3 and server4 only, with the Mathlib cache (`lake exe cache get` runs there, never on the Mac), so that D16 holds also for CI ([lean.md](../lean.md)).
- When Actions is not available, `scripts/ci.sh` runs on server3 (Lean and the books) or server1 (Go only), and the pull request body names the host and the commit. A pull request without a check line is not merged.

## 6. Releases

- **Patch release** `v0.x.y` after a few chapter pull requests, with the draft PDF and EPUB of the volume in progress.
- **Minor release** `v0.x.0` when the milestone of a volume closes: the PDF and EPUB of all released volumes, the release notes with the measures of each volume, the open promises, and the commit of math3-lean.
- math3-lean has its own tags with the same numbers at the times of the handbook releases, and `book.json` in each release.
- Files: `<code>-<slug>-<version>.pdf` and `.epub` (D4), plus `math3-<version>-all.zip`.
- `mhb release vX.Y.Z` builds from a clean clone at the tag on a server, writes the notes from the CHANGELOG and the measures, and uploads with `gh release create`. It refuses to run with a dirty tree or a cache that the build has not created itself.
- **v1.0.0**: the seven first year volumes, each with its second reading done ([quality.md](../quality.md)), math3-handbook and math3-lean made public on the same day.

## 7. The website

The web edition is at https://math3.tamnd.com (D17). It is a static site: no server code and no database.

### What the repository holds

```
math3/
  CNAME                       math3.tamnd.com
  shell/                      written by hand
    index.html                the landing page: what Math 3.0 is, the shelves, the reading paths, the released volumes
    layout/                   page templates that `mhb web` fills
    css/math3.css             the style of the site, the same type scale as the EPUB
    js/search.js              search over the JSON index, no framework
    js/lean.js                opens the Lean statement of a formal statement in place
    fonts/                    the web fonts of the book (Q3 of 14_risks.md)
  site/                       generated by `mhb web`, never edited by hand
    A1/                       one folder for each released volume
      index.html              the contents of the volume
      02-systems/row-reduction/index.html
      ...
    c/<concept>/index.html    one page for each concept: the definition, its home, its prerequisites, where it is used
    paths/                    the reading paths from the concept graph
    search.json               the search index
    lean.json                 the Lean statements of the released volumes, from book.json
    downloads/                links to the PDF and EPUB files of each release
  .github/workflows/deploy.yml
```

### Addresses

- A section: `/A1/02-systems/row-reduction/`. A statement: the same page with the label as the anchor, `#thm:rank-nullity`. A short form `/l/thm:rank-nullity` redirects to it, so that a label is a permanent address even if its section moves.
- A concept: `/c/basis/`. A volume: `/A1/`. A release: `/v/0.4.0/` keeps the pages of past minor releases, so that a citation of a version keeps working.
- Other languages: the same tree under `/vi/`, `/zh-cn/`, `/ja/` ([languages.md](../languages.md), section 7), with `hreflang` links between the versions of a page. `mhb web --lang all` builds all languages that have released volumes.
- Addresses never change after a release; a moved page leaves a redirect (R003 of [quality.md](../quality.md) covers the labels).

### Build and deploy

1. `mhb web --out ../math3/site` builds the pages of the released volumes from math3-handbook at a release tag, with the pinned `book.json`.
2. `mhb web --check` checks the output: each internal link resolves, each page is valid XHTML, each formula is MathML, each figure is an SVG with a text alternative.
3. `mhb release vX.Y.0` runs these two steps on a server after the release is made, commits the new `site/` to tamnd/math3 on a branch `release/vX.Y.0`, and opens a pull request. Its merge deploys the site.
4. The deploy workflow publishes `shell/` and `site/` together. The host is GitHub Pages with the custom domain math3.tamnd.com from the file `CNAME` (a DNS `CNAME` record for `math3` points to `tamnd.github.io`). If GitHub Pages cannot serve the repository while it is private, the workflow deploys to Cloudflare Pages with the same domain instead (Q13 of 14_risks.md).
5. Between minor releases the site does not change, except for errata in patch releases, which use the same steps.

A preview of a volume in progress is built with `mhb web --draft` on a server and viewed there; it is never deployed to math3.tamnd.com.

## 8. Servers

| Host | Use | Limits |
| --- | --- | --- |
| Mac | edit, view PDFs, run `gh` | no Go build, test or vet, no Lean (D16) |
| server1 | Go builds and tests of `mhb`, small checks | 4 cores, 5 GB RAM |
| server2 | small jobs, mirror of release files | 5 GB free disk |
| server3 | Lean builds of math3-lean, full book builds, releases | main build host |
| server4 | second host for Lean and books | shared with other sessions: own folder `~/math3/`, `lake build -j 4` at most |

- Each host has the clones under `~/math3/math3-handbook`, `~/math3/math3-agent`, `~/math3/math3-lean` and, on the release host, `~/math3/math3`, with its own caches. Python figures need `uv` on the host; `uv` keeps the environment in `~/math3/math3-agent/python/.venv`.
- The Mac pushes a branch, the server fetches it and runs `scripts/ci.sh`, and the output comes back to the Mac. The helper `scripts/remote.sh <host> <repo> <branch>` in math3-agent does these steps.
- No rented hosts.

## 9. Work with agents

Math 3.0 writes most chapters with agents in parallel, with the structure below.

- **One agent for each chapter**, with a brief from `agents/brief.md` of math3-agent ([writing.md](../writing.md), section 13). The brief names the files to write and the files not to touch.
- **Agents work in their own worktree** on their own branch, so that parallel chapters never write to the same files. Shared files (the concept registry, the notation registry, `refs/`) are changed by an agent only in the lines of its chapter; the merge of the pull request resolves the rest.
- **Registry first.** Before the chapters of a volume start, one pull request adds all the concepts and symbols of the volume to the registries, with their homes, from the volume plan. Chapter agents then use the registry and do not invent terms.
- **Lean agents** write the math3-lean part of a chapter from the list of formal statements of the chapter; they run Lean only on server3 or server4. A Lean agent reports each statement that needs a change of the text (for example a missing hypothesis), and the change goes into the chapter before its merge.
- **Report format.** Each agent reports: the files written, the counts (pages, exercises by level, figures, formal statements), the result of `mhb check` on its branch, and the doubts. The report goes into the pull request body.
- **Review by another agent.** The second reading of a chapter is done by an agent that did not write it, with the checklist of [quality.md](../quality.md), before the merge.
- **At most six writing agents at a time**, so that the reviews keep up.

## 10. Planning documents

- This plan lives in `docs/plan/` of math3-handbook, and the parts that a writer needs every day are in `docs/` (the content format, the writing standard, quality, languages and Lean). This copy is the one that changes, through pull requests with the label `kind/plan`.
- The roadmap is reviewed once a year, and when a volume closes. A review is a pull request that changes the shelf files of `docs/plan/roadmap/` and the generated `roadmap.yaml`, with the label `kind/plan`; the yearly review also updates the "Recent research" of each research volume (roadmap/README.md, rule 5).
