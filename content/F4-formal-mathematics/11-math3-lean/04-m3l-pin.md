---
title: The pin
---

Lean and Mathlib change every month. A proof that compiles today may fail with the next version, and a statement printed in a book must not change under the reader. So math3-lean, and the book with it, fix the versions they use.

## Three files fix the versions

The file `lean-toolchain` of math3-lean holds one line, `leanprover/lean4:v4.36.0`. The tool `elan` reads it and runs that version of Lean in the folder, and it downloads the version first if needed [@elan2026]. The block `[[require]]` of `lakefile.toml` asks for Mathlib at the tag `v4.36.0`. The file `lake-manifest.json`, which Lake writes, holds the exact commit of Mathlib and of each package that Mathlib needs. These are four lines of the entry of Mathlib:

```text
   "rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
   "name": "mathlib",
   "manifestFile": "lake-manifest.json",
   "inputRev": "v4.36.0",
```

The handbook does not build Lean. Its file `EDITION` names one commit of math3-lean with its versions, and the folder `lean/` of the handbook holds the `book.json` of that commit.

```yaml
lean_repo: tamnd/math3-lean
lean_commit: 58fce46914a4e237680aecf00e44d60c7614a55e
lean_tag: v0.2.8
mathlib_tag: v4.36.0
lean_toolchain: leanprover/lean4:v4.36.0
```

::: definition def:m3l-toolchain-pin (Toolchain pin) {lean="none: a set of version numbers in files, not a Lean object"}
A **toolchain pin** of a Lean project is a choice of one version of Lean and one commit of each package that the project uses, written in files of the project. With it, each checkout of one commit of the project builds with the same versions. The pin of an edition of this book is the commit of math3-lean in `EDITION`, together with the pin of math3-lean at that commit.
:::

The tool `mhb check` of the handbook compares `EDITION` with the fields `commit`, `toolchain` and `mathlib` of `lean/book.json`, and fails when they differ.

## The monthly bump

Lean has had a release about each month: v4.35.0 on 12 October 2026, v4.36.0 on 16 November 2026 and v4.37.0 on 14 December 2026 [@leanreleases2026]. Mathlib makes a tag with the same name for each release. The rule of the project is that the pin is never more than two releases behind. At the time of writing it is one release behind.

A bump is its own pull request in math3-lean. It changes `lean-toolchain` and the tag in `lakefile.toml`, runs `lake update` to write the new manifest, runs `lake exe cache get` to fetch the compiled Mathlib, and then runs `scripts/ci.sh`. When all checks pass, a new tag of math3-lean follows. A second pull request in the handbook moves `EDITION`, copies the new `book.json`, and passes `mhb check`.

## What a bump breaks

Most breaks come from renamed lemmas. When Mathlib renames a lemma, it keeps the old name for a while as a deprecated alias, a second name that points to the new one and carries the date of the rename [@mathlibstyle2026]. For example, Mathlib renamed `Nat.infinite_setOf_prime` to `Nat.infinite_setOfPred_prime` on 9 July 2026:

```text
@[deprecated (since := "2026-07-09")] alias infinite_setOf_prime := infinite_setOfPred_prime
```

A proof that uses the old name still compiles, with a warning.

```text
warning: `Nat.infinite_setOf_prime` has been deprecated: Use `Nat.infinite_setOfPred_prime` instead
```

Lean adds a hint with the new name. Under `--wfail` the warning fails the build, so the deprecation shows up in the first bump after the rename. The fix is to use the new name.

```lean
example : {p | Nat.Prime p}.Infinite :=
  Nat.infinite_setOfPred_prime
```

The style guide of Mathlib allows the alias to be deleted after six months. A project that skipped the warning then meets an error: the old name is an unknown constant, and the error no longer names the new one. @fig:m3l-pin-bump shows the three stages. This is one reason for the rule of two releases.

::: figure fig:m3l-pin-bump {fig=f4-m3l-pin-bump width=1.0}
A renamed lemma across versions of Mathlib. Before the rename, the old name is the lemma. After it, the old name is a deprecated alias: the proof compiles with a warning, and `--wfail` stops the build. When the alias is deleted, the proof fails. The fix, in teal, works at each stage after the rename.
:::

Other breaks are rarer: a tactic such as `simp` uses a changed set of lemmas, an instance moves, or a proof becomes slower. The labels never move. A renamed Lean declaration of math3-lean changes the field `name` in `book.json`, and nothing in the text.

::: check chk:m3l-pin
1. Which file tells `elan` which Lean to run, and which file holds the commit of Mathlib?
2. A proof uses a lemma that Mathlib deprecated on 1 March. From which date may Mathlib delete the old name?
3. Why does a project build with `--wfail`, although a deprecated name still works?
:::
