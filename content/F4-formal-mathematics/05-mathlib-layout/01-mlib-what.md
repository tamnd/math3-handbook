---
title: What Mathlib is
---

A proof assistant without a library can check proofs, but each user must first define the real numbers, prove the laws of arithmetic, and build linear algebra from the start. A library does this work once, for all users.

**Mathlib** is the library of mathematics of Lean 4. It is one repository on GitHub, written and reviewed by a community of volunteers, and it holds definitions, theorems with their proofs, and tactics. The project math3-lean of this book depends on Mathlib at a fixed version, the pin: tag `v4.36.0`, commit `fc4f59e5` of 2026-11-16. Each number in this chapter was counted at the pin.

## How large it is

A Lean program can read the environment, the table of all declarations that the imports bring in. The program below counts the declarations of the modules whose names start with `Mathlib`, and skips the names that Lean makes for its own use, such as the auxiliary definitions of a `match`:

```lean
open Lean in
#eval show CoreM Unit from do
  let env ← getEnv
  let mut thms := 0
  let mut defs := 0
  let mut other := 0
  for (n, c) in env.constants.map₁.toList do
    if n.isInternalDetail then continue
    let some i := env.getModuleIdxFor? n | continue
    unless (`Mathlib).isPrefixOf env.header.moduleNames[i.toNat]! do continue
    match c with
    | .thmInfo _ => thms := thms + 1
    | .defnInfo _ => defs := defs + 1
    | _ => other := other + 1
  IO.println s!"theorems {thms}, definitions {defs}, other {other}"
```

```text
theorems 272821, definitions 76734, other 13664
```

The other declarations are inductive types, constructors, recursors and axioms, and an instance counts as a definition. Of the 11125 modules of the environment, 8713 belong to Mathlib: the 8712 files of the folder `Mathlib` and the file `Mathlib.lean`, which imports all the others. The files have 2 368 060 lines, with comments and blank lines. The git history of Mathlib up to the pin has commits under 877 author names.

## How it grew

Mathlib started in the summer of 2017, when much of the core library of Lean 3 moved out of the repository of the system into a new repository. Mario Carneiro and Johannes Hölzl, at Carnegie Mellon University, led it at first [@mathlib2020]. Two years later it had 140 000 lines of code without comments and blank lines, 73 contributors and 11 maintainers.

Lean 4 is not compatible with Lean 3, so the library had to move. The community wrote a tool, mathport, that translated the Lean 3 files, and people corrected its output file by file. This became a coordinated effort in the autumn of 2022 [@baanen2025], and the port was declared complete on 2023-07-16 [@mathlibport2023]. After the port, the work went on in Mathlib 4, and the Lean 3 library, now called mathlib3, was archived. @fig:mlib-growth shows the two libraries.

::: figure fig:mlib-growth {fig=f4-mlib-growth width=0.8}
Lines of Lean in mathlib3 and in Mathlib 4, with comments, from 2017 to the pin, counted every six months from the git history of the two repositories. The band is the port. The two curves overlap there, since the files existed in both libraries.
:::

## One library

A library can be a small core with many separate projects on top. Mathlib took the other way. The authors of the first paper on Mathlib write that, rather than build their projects on a generic core library, the mathematicians "integrated their projects with each other and with mathlib itself" [@mathlib2020]. A new result about groups goes into the folder of groups, not into a separate package.

One library has a cost and a benefit. The cost: each change must keep all 8712 files correct, and a change to a basic file makes Lean check thousands of files again (Section 5.3). The benefit: each lemma is in one place with one name, and a proof in linear algebra can use a lemma of topology without a bridge between two libraries. Section 5.6 returns to this rule.

## How a change gets in

A change to Mathlib follows the path of @fig:mlib-review. The author works on a branch and opens a pull request on GitHub. A program of continuous integration, CI, builds the whole library with the change, runs the linters of Section 5.6, and runs the tests. Reviewers comment, and the author changes the branch until they agree. A maintainer then approves the change. In 2025 Mathlib had about 30 maintainers, each for some areas, and a reviewer who is not a maintainer can write "maintainer merge" to ask one to look [@baanen2025]. The last step is a bot, bors, which builds the change again on top of the current master branch and merges it only if the build succeeds.

::: figure fig:mlib-review {fig=f4-mlib-review width=1.0}
The path of a change to Mathlib. CI builds the library and runs the linters and tests on each version of the pull request. A request for changes sends the author back to the branch. After a maintainer approves, the bot bors builds the change on top of master once more, and merges it.
:::

The paper of 2025 counts about 1500 open pull requests at a time [@baanen2025]. Each waits for a reviewer, so a small pull request that follows the conventions of this chapter gets in sooner.

## The pin

Mathlib changes each day, and a lemma that you use today can get a new name next month. A project therefore fixes one version, as math3-lean does with its pin, and moves to a new one when it chooses. The listings of this book compile at the pin. With a later version, most still compile, and the others fail with a message that names the change (Section 5.6).

::: check chk:mlib-what
1. Why does the program of this section skip the names for which `isInternalDetail` is true?
2. The count of theorems is about 3.5 times the count of definitions. Give a reason from the way a library of mathematics is built.
3. Why does bors build a change again after CI has built it?
:::
