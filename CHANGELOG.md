# Changelog

All notable changes to the handbook are recorded in this file. The versions follow the releases of the handbook: a patch release `v0.x.y` after some pull requests, a minor release `v0.x.0` at the end of a milestone. A change to a released label, a concept home or a volume code is marked "Breaking:".

## Unreleased

### Added

- The repository files: README, CONTRIBUTING, the licenses, SECURITY, this changelog, the templates for pull requests and issues, Dependabot, `.editorconfig` and `.gitignore`.
- `content/series.yaml` with the seven volumes of the first edition, `EDITION` with the pin of math3-agent v0.1.0 (the Lean pins wait for the first release of math3-lean), the banned list `style/banned.yaml`, the languages in `i18n/languages.yaml`, and the empty registries in `concepts/`, `notation/` and `refs/`.
- `roadmap.yaml`, the catalogue of the 302 volumes of the roadmap, with `tools/roadmap_export.py` that exports and checks it, and `docs/roadmap.md` that explains it.
- The docs for writers in `docs/`: the content format, the writing standard, the quality checks and review, the languages, and how a statement ties to Lean; the plan of Math 3.0 in `docs/plan/` with the roadmap shelf files.
- `scripts/ci.sh`, which installs the `mhb` pinned in `EDITION` (or one from a local checkout in `MHB_SRC`) and runs the checks, and the workflow `.github/workflows/ci.yml` that runs it.

### Changed

- README and CONTRIBUTING describe the self-learner who studies with others, and say that the repositories are public and open to issues. `refs/README.md` has the rules for sources.
- `EDITION` pins math3-lean v0.2.0 (commit `12b45a24345e6423e212aae7b8a54177250c15ea`), Lean `leanprover/lean4:v4.36.0` and Mathlib `v4.36.0`, and `lean/book.json` is the `book.json` of that release.
- A1 Chapter 6 has its `::: lean` boxes. `EDITION` pins math3-lean main at `2ccd6be64d72b55e57aba78b05dcf7e9c8f73fa2`, which adds the 30 ties of the chapter, and `lean/book.json` is the export of that commit.
- F1 Chapter 1 has its `::: lean` boxes. `EDITION` pins math3-lean main at `5ac48d0b1106bcc18d9364a08f204a08994f3a62`, which adds the 13 ties of the chapter and two Lean exercises, and `lean/book.json` is the export of that commit.
- F1 Chapter 4 has its `::: lean` boxes. `EDITION` pins math3-lean main at `956e9240e0190dad80f9c67cc64b48f69b55d09b`, which adds the 21 ties of the chapter and two Lean exercises, and `lean/book.json` is the export of that commit.
- `EDITION` pins math3-lean v0.2.1 (commit `5803f5d2367c6bd90b1e12f506b3a4d339363970`), which has A1 Chapter 6 and F1 Chapters 1 and 4, and `lean/book.json` is the `book.json` of that release.
- N1 Chapter 1 has its `::: lean` boxes. `EDITION` pins math3-lean main at `d4bafa3ee4e55338810475d9f79c717596faf69b`, which adds the 24 ties of the chapter, and `lean/book.json` is the export of that commit.
- A1 Chapter 12 has its `::: lean` boxes. `EDITION` pins math3-lean main at `250b3c3afb026199bb51b9add2b88b16b0bc7249`, which adds the ties of A1 Chapters 8, 10, 11 and 12 and F1 Chapters 2, 3 and 5, and `lean/book.json` is the export of that commit.
- A1 Chapter 11 has its `::: lean` boxes, for the 17 ties that math3-lean main at `250b3c3afb026199bb51b9add2b88b16b0bc7249` adds.
- F1 Chapter 2 has its `::: lean` boxes, for the 7 ties that math3-lean main at `250b3c3afb026199bb51b9add2b88b16b0bc7249` adds.
- F1 Chapter 5 has its `::: lean` boxes, for the 24 ties that math3-lean main at `250b3c3afb026199bb51b9add2b88b16b0bc7249` adds.
- A1 Chapter 8 has its `::: lean` boxes, for the 28 ties that math3-lean main at `250b3c3afb026199bb51b9add2b88b16b0bc7249` adds.
- A1 Chapter 10 has its `::: lean` boxes, for the 30 ties that math3-lean main at `250b3c3afb026199bb51b9add2b88b16b0bc7249` adds.
- F1 Chapter 3 has its `::: lean` boxes, for the 10 ties that math3-lean main at `250b3c3afb026199bb51b9add2b88b16b0bc7249` adds.
- `EDITION` pins math3-lean v0.2.2 (commit `267b0577e4c56dd2091804eae08826b7c7d3143a`), which has N1 Chapters 1 to 6, A1 Chapters 8 to 14 and F1 Chapters 2, 3, 5 and 6, and `lean/book.json` is the `book.json` of that release.
- N1 Chapter 2 has its `::: lean` boxes, for the 15 ties that math3-lean v0.2.2 adds.
- N1 Chapter 3 has its `::: lean` boxes, for the 21 ties that math3-lean v0.2.2 adds.
- N1 Chapter 4 has its `::: lean` boxes, for the 25 ties that math3-lean v0.2.2 adds.
- N1 Chapter 5 has its `::: lean` boxes, for the 22 ties that math3-lean v0.2.2 adds.
- N1 Chapter 6 has its `::: lean` boxes, for the 16 ties that math3-lean v0.2.2 adds.
- A1 Chapter 9 has its `::: lean` boxes, for the 22 ties that math3-lean v0.2.2 adds.
- A1 Chapter 13 has its `::: lean` boxes, for the 14 ties that math3-lean v0.2.2 adds.
- A1 Chapter 14 has its `::: lean` boxes, for the 10 ties that math3-lean v0.2.2 adds.
- F1 Chapter 6 has its `::: lean` boxes, for the 23 ties that math3-lean v0.2.2 adds.
- `EDITION` pins math3-lean v0.2.4 (commit `eeb3bc538a9ba893fa3895094bc1443601540dc3`), which adds F1 Chapters 7 to 11, and `lean/book.json` is the `book.json` of that release.
- F1 Chapter 7 has its `::: lean` boxes, for the 27 ties that math3-lean v0.2.4 adds.
- F1 Chapter 8 has its `::: lean` boxes, for the 27 ties that math3-lean v0.2.4 adds.
- F1 Chapter 9 has its `::: lean` boxes, for the 24 ties that math3-lean v0.2.4 adds.
- F1 Chapter 10 has its `::: lean` boxes, for the 30 ties that math3-lean v0.2.4 adds.
- F1 Chapter 11 has its `::: lean` boxes, for the 16 ties that math3-lean v0.2.4 adds.
- `EDITION` pins math3-lean v0.2.5 (commit `4af81dc8b443f22ae65bad1f5c5a5c918c26b8e1`), which adds N1 Chapters 7 to 11, and `lean/book.json` is the `book.json` of that release.
- N1 Chapter 7 has its `::: lean` boxes, for the 13 ties that math3-lean v0.2.5 adds.
- N1 Chapter 8 has its `::: lean` boxes, for the 19 ties that math3-lean v0.2.5 adds.
- N1 Chapter 9 has its `::: lean` boxes, for the 12 ties that math3-lean v0.2.5 adds.
- N1 Chapter 10 has its `::: lean` boxes, for the 24 ties that math3-lean v0.2.5 adds.
- N1 Chapter 11 has its `::: lean` boxes, for the 12 ties that math3-lean v0.2.5 adds.
- `EDITION` pins math3-lean v0.2.6 (commit `f8fc2bf59acf8c5b9fd05df34c754dcd90898ef7`), which adds N1 Chapters 12 to 16, and `lean/book.json` is the `book.json` of that release.
- N1 Chapter 12 has its `::: lean` boxes, for the 15 ties that math3-lean v0.2.6 adds.
- N1 Chapter 13 has its `::: lean` boxes, for the 24 ties that math3-lean v0.2.6 adds.
- N1 Chapter 14 has its `::: lean` boxes, for the 23 ties that math3-lean v0.2.6 adds.
- N1 Chapter 15 has its `::: lean` boxes, for the 22 ties that math3-lean v0.2.6 adds.
- N1 Chapter 16 has its `::: lean` boxes, for the 35 ties that math3-lean v0.2.6 adds.
- `EDITION` pins math3-lean v0.2.7 (commit `063d6fe8d5ce5fd18edc682a84cab1cfc814a80a`), which adds N1 Chapter 17 and P1 Chapters 1 to 4, and `lean/book.json` is the `book.json` of that release.
- N1 Chapter 17 has its `::: lean` boxes, for the 14 ties that math3-lean v0.2.7 adds.
- P1 Chapter 1 has its `::: lean` boxes, for the 19 ties that math3-lean v0.2.7 adds.
- P1 Chapter 2 has its `::: lean` boxes, for the 14 ties that math3-lean v0.2.7 adds.
- P1 Chapter 3 has its `::: lean` boxes, for the 21 ties that math3-lean v0.2.7 adds.
- P1 Chapter 4 has its `::: lean` boxes, for the 17 ties that math3-lean v0.2.7 adds.
- `EDITION` pins math3-lean v0.2.8 (commit `58fce46914a4e237680aecf00e44d60c7614a55e`), which adds P1 Chapters 5 to 8, and `lean/book.json` is the `book.json` of that release.
- P1 Chapter 5 has its `::: lean` boxes, for the 17 ties that math3-lean v0.2.8 adds.
- P1 Chapter 6 has its `::: lean` boxes, for the 20 ties that math3-lean v0.2.8 adds.
- P1 Chapter 7 has its `::: lean` boxes, for the 30 ties that math3-lean v0.2.8 adds.
- P1 Chapter 8 has its `::: lean` boxes, for the 16 ties that math3-lean v0.2.8 adds.
- `EDITION` pins math3-lean v0.2.9 (commit `509eec1c6f09bca7382a50fb07998b5a11e18435`), which adds P1 Chapters 9 to 11 and D1 Chapter 1, and `lean/book.json` is the `book.json` of that release.
- P1 Chapter 9 has its `::: lean` boxes, for the 17 ties that math3-lean v0.2.9 adds.
- P1 Chapter 10 has its `::: lean` boxes, for the 15 ties that math3-lean v0.2.9 adds.
- P1 Chapter 11 has its `::: lean` boxes, for the 12 ties that math3-lean v0.2.9 adds.
- D1 Chapter 1 has its `::: lean` boxes, for the 14 ties that math3-lean v0.2.9 adds.
- D1 Chapter 1: part 2 of the product rule (`thm:product-rule`) now asks that the set $S$ of lists is nonempty. Without this hypothesis the empty set satisfies the hypothesis for any numbers $n_1, \dots, n_k$, and the statement is false. The proof now says where it uses the hypothesis. The vi copy has the same fix.
- `EDITION` pins math3-lean v0.2.10 (commit `48f86a9d6aa2021c430cb91ba0efd6cfae2535c2`), which adds D1 Chapters 2 to 5 and the fix of the D1 product rule, and `lean/book.json` is the `book.json` of that release.
- D1 Chapter 2 has its `::: lean` boxes, for the 16 ties that math3-lean v0.2.10 adds.
- D1 Chapter 3 has its `::: lean` boxes, for the 19 ties that math3-lean v0.2.10 adds.
- D1 Chapter 4 has its `::: lean` boxes, for the 15 ties that math3-lean v0.2.10 adds.
- D1 Chapter 5 has its `::: lean` boxes, for the 16 ties that math3-lean v0.2.10 adds.
- P1 Chapter 11 has a budget of 34 pages, not 30, in `chapter.yaml`, its vi copy and the plan: its eight Lean boxes and `exr:clt-lean` take 4 pages, and the PDF build counts 38 pages (B001 was a fault at 27 percent over).
- D1 Chapter 4 has a budget of 21 pages, not 19, in `chapter.yaml`, its vi copy and the plan: its six Lean boxes take 2 pages, and the PDF build counts 24 pages (B001 was a fault at 26 percent over).
- `EDITION` pins math3-lean v0.2.11 (commit `b2ad90c0239e8562698efdb108cf8bb4981e6867`), which adds D1 Chapters 6 to 8 and P1 Chapter 12, and `lean/book.json` is the `book.json` of that release. Its statements are shorter, in lines of at most 80 columns, so the `::: lean` boxes are easier to read.
- D1 Chapter 6 has its `::: lean` boxes, for the 20 ties that math3-lean v0.2.11 adds.
- P1 Chapter 12 has its `::: lean` boxes, for the 37 ties that math3-lean v0.2.11 adds.
- D1 Chapter 7 has its `::: lean` boxes, for the 23 ties that math3-lean v0.2.11 adds.
- D1 Chapter 8 has its `::: lean` boxes, for the 18 ties that math3-lean v0.2.11 adds.
- P1 Chapter 12 has a budget of 38 pages, not 34, in `chapter.yaml`, its vi copy and the plan: its eight Lean boxes take 4 pages, and the PDF build counts 44 pages (B001 was a fault at 29 percent over).
- `EDITION` pins math3-lean v0.2.13 (commit `d0791946ffedbba778779e64d9c786f1095d4363`), which adds D1 Chapters 9 to 16, P1 Chapter 13 and A2 Chapters 1 to 4, and `lean/book.json` is the `book.json` of that release. v0.2.12 is not pinned, because `mhb check` found 8 L002 faults in it.
- D1 Chapter 9 has its `::: lean` boxes, for the 25 ties that math3-lean v0.2.13 adds.
- D1 Chapter 10 has its `::: lean` boxes, for the 24 ties that math3-lean v0.2.13 adds.
- D1 Chapter 11 has its `::: lean` boxes, for the 22 ties that math3-lean v0.2.13 adds.
- D1 Chapter 12 has its `::: lean` boxes, for the 14 ties that math3-lean v0.2.13 adds.
- D1 Chapter 13 has its `::: lean` boxes, for the 17 ties that math3-lean v0.2.13 adds.
- D1 Chapter 14 has its `::: lean` boxes, for the 17 ties that math3-lean v0.2.13 adds.
- D1 Chapter 15 has its `::: lean` boxes, for the 31 ties that math3-lean v0.2.13 adds.
- D1 Chapter 16 has its `::: lean` boxes, for the 26 ties that math3-lean v0.2.13 adds.
- P1 Chapter 13 has its `::: lean` boxes, for the 22 ties that math3-lean v0.2.13 adds.
- A2 Chapter 1 has its `::: lean` boxes, for the 21 ties that math3-lean v0.2.13 adds.
- A2 Chapter 2 has its `::: lean` boxes, for the 17 ties that math3-lean v0.2.13 adds.
- A2 Chapter 3 has its `::: lean` boxes, for the 21 ties that math3-lean v0.2.13 adds.
- A2 Chapter 4 has its `::: lean` boxes, for the 17 ties that math3-lean v0.2.13 adds.
- `EDITION` pins math3-lean v0.2.14 (commit `e8d01eff25338931984a8e92c46e805f2204e77a`), which adds A2 Chapters 5 to 14 and the new library D11 (Chapters 1 to 12), and `lean/book.json` is the `book.json` of that release.
- `EDITION` pins math3-lean v0.2.15 (commit `a2120f7d8b67044fa9c368a4550becf3469f9016`), which adds the new libraries F2 (Chapters 1 to 11) and F3 (Chapters 1 to 11), and `lean/book.json` is the `book.json` of that release.
- `EDITION` pins math3-lean v0.2.16 (commit `a4a57951cee3767a1fbce7cf048ad57e802a746d`), which completes N2 (Chapters 1 to 16) and adds the new libraries F4 (Chapters 1 to 11), A3 (Chapters 1 to 10), A4 (Chapters 1 to 11) and N3 (Chapters 1 to 14), and `lean/book.json` is the `book.json` of that release.
- D11 Chapters 1 to 12 have their `::: lean` boxes, 38 in English and 38 in Vietnamese, for the D11 ties that math3-lean v0.2.14 adds.
- F2 Chapters 1 to 11 have their `::: lean` boxes, 171 in English and 171 in Vietnamese, for the F2 ties that math3-lean v0.2.15 adds.
- F3 Chapters 1 to 11 have their `::: lean` boxes, 201 in English and 201 in Vietnamese, for the F3 ties that math3-lean v0.2.15 adds. The 15 boxes of Chapter 11 are for its Lean exercises.
- A4 Chapters 1 to 11 have their `::: lean` boxes, 207 in English and 207 in Vietnamese, for the A4 ties that math3-lean v0.2.16 adds.
- A2 Chapters 5 to 10 and 12 to 14 have their `::: lean` boxes, 41 in all, for ties that math3-lean v0.2.14 adds. Chapter 11 has no boxes, because it is over its page budget.
