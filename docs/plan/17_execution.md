# Execution

This file records how the plan is carried out, and the changes to the plan that make the work faster. Where this file and an older file disagree, this file wins until the older file is updated.

## E1. The toolchain is Python

The toolchain `mhb` in tamnd/math3-agent is written in Python, with tests. Its source format is the format of [content-format.md](../content-format.md): fenced divs with a kind and a label, `@label` references, `::: solution` and `::: hint` blocks, `{.idx}` index spans, the Notation, Solutions and Index appendices, and the glossary. Beyond the parser and the writers it has:

- volume codes (`A1`), `series.yaml`, `volume.yaml` and `chapter.yaml` of 07;
- the concept registry and `[[concept]]` references (D5), the Link sections, the bold term check against the registry;
- the Lean ties from `book.json` and the Formal statements appendix (D9);
- `mhb web`, which writes the web pages with pandoc HTML5 and MathML (D17);
- the cover and the PDF metadata with "Math 3.0" and the author (D4);
- strings for each language from the start (D18).

This replaces D10 and the Go library `figlib` of D11. Python 3.14 with `uv`, pandoc and Tectonic are the engines. Figures are Python programs with Matplotlib (and other packages where they give a better image), with a content hash cache. A port to Go stays possible later and is not planned.

The Go listings of 07, section 9 stay: `examples/<code>/` holds Go code that the text prints, and its tests run on a server.

## E2. The website deploys to Cloudflare Pages

tamnd/math3 holds the shell of the site and the generated pages. It deploys to the Cloudflare Pages project `math3` with the custom domain math3.tamnd.com in the zone tamnd.com, with `wrangler pages deploy` and the setup script that creates the project, the domain and the DNS record. The credentials are `CLOUDFLARE_API_TOKEN` and `CLOUDFLARE_ACCOUNT_ID` in `$HOME/data/.env`, and the same names as repository secrets. GitHub Actions does not start jobs for private repositories on this account, so each deploy also runs from the Mac or a server with the same script.

## E3. CI

Each repository has GitHub Actions workflows that follow current practice: pinned action versions, `permissions: contents: read` by default, `concurrency` groups, caches for `uv`, Tectonic and Mathlib, Dependabot for actions and packages. Because Actions does not run on this account for private repositories, `scripts/ci.sh` runs the same steps on a server or on the Mac (Python only), and each pull request body names the host and the commit.

## E4. Milestones keep their numbers

The milestones keep the numbers of 15_first_milestones.md (v0.1.0 Toolchain core, v0.2.0 Lean link and figures, v0.3.0 Sample chapter end to end, v0.4.0 A1, v0.5.0 A2, v0.6.0 to v0.9.0 the first year). E1 makes v0.1.0 to v0.3.0 shorter: pandoc and Tectonic do much of the work that a Go toolchain would have to write itself.

## E5. The plan lives in the handbook

The files of this plan are kept in `docs/plan/` of math3-handbook, and this copy is the one that changes. A change of the plan is a pull request with the label `kind/plan`. The writer docs in `docs/` (content format, writing standard, quality, languages, Lean) hold the parts of the plan that a writer needs every day, and win over the plan where the two differ.

## E6. Lean

math3-lean pins the newest Lean and Mathlib that build on server3 at the time of setup, and records the versions in `lean-toolchain`, `lake-manifest.json` and `EDITION`. Lean runs only on server3 and server4.

## E7. The repositories are public

All four repositories are public from the setup (2026-12-14), by the decision of the author. This replaces "private until v1.0.0" of D1 and 12_workflow.md section 1. GitHub Actions runs for public repositories, so the workflows are the primary CI. No self-hosted runner serves a public repository for pull requests from forks; Lean CI runs on GitHub-hosted runners with the Mathlib cache, and on server3 by hand.
