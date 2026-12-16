---
title: The checks
---

A tie promises more than a name. At the school and undergraduate levels, the tied declaration must have a complete proof that uses only the three standard axioms of @def:tac-standard-axioms. Nobody can check this by reading 1398 declarations. Programs check it, on each change.

## Axioms and sorry

The program `lake exe checkaxioms` imports the libraries and collects the axioms of each declaration of the package. It fails when a declaration uses an axiom beyond `propext`, `Classical.choice` and `Quot.sound`. The axiom `sorryAx`, the trace of `sorry`, is allowed in one place only: in a declaration of `Exercises` that carries no label, that is, in a stub.

::: proposition prop:m3l-axioms-check (What checkaxioms accepts) {lean="none: a fact about a tool, not a statement in Lean"}
Let $d$ be a declaration of a main library or of `Solutions`. Then `checkaxioms` accepts $d$ exactly when each axiom that `#print axioms d` lists is one of `propext`, `Classical.choice` and `Quot.sound`.
:::

::: proof
The command `#print axioms` calls the function `collectAxioms` of Lean on $d$ and prints its result. The program `checkaxioms` calls the same function on $d$, in an environment that holds $d$ and all that $d$ uses, so it gets the same list. It then rejects $d$ when the list has an axiom $a$ that is not allowed. Outside `Exercises`, $a$ is allowed exactly when it is one of the three standard axioms. So $d$ is rejected exactly when the printed list has another axiom.
:::

The proposition is a fact about two programs, not about mathematics, so it has no Lean form. The test library has one theorem with `sorry` and one with an extra axiom, and on it the program reports these.

```text
Math3Test.double_ne_one (Math3Test) uses [Math3Test.fixtureAxiom]
Math3Test.fixtureAxiom (Math3Test) uses [Math3Test.fixtureAxiom]
Math3Test.open_case (Math3Test) uses [sorryAx]
checkaxioms: 26 declaration(s) checked, 3 use an axiom that is not allowed
```

An axiom depends on itself, so the axiom of the test is reported too. There are less obvious axioms. The tactic `native_decide` runs compiled code and trusts its answer, and Lean records this trust as an axiom.

```lean
theorem two_pow_ten : (2 : ℕ) ^ 10 = 1024 := by
  native_decide

#print axioms two_pow_ten
```

```text
'two_pow_ten' depends on axioms: [propext, two_pow_ten._native.native_decide.ax_1_1]
```

So `checkaxioms` rejects `native_decide`. The tactic `decide` proves the same fact in the kernel, with `propext` as its only axiom.

## Imports

The program `lake exe checkimports` reads the `import` lines of each file and checks them against `volumes.json`. It reads source text only, so it runs in a second and before any build. A file of a volume may import Lean, Mathlib, Core, its own volume, and the volumes that its volume requires, directly or through others. No file imports all of `Mathlib`, and no main library imports `Exercises` or `Solutions`. The tests hold three files that break these rules on purpose. On them the program reports 8 problems, among them these.

```text
Math3/A1/Bad.lean: import Mathlib: import the narrow Mathlib modules, not `Mathlib`
Math3/A1/Bad.lean: import Math3.A2.Basic: A1 does not require A2 in volumes.json
Math3/Core/Bad.lean: import Math3.F1.Basic: Math3.Core imports only Lean, Std, Batteries and Mathlib
```

## The golden test

The program `bookexport` itself needs a test. A *golden test* runs a program on a fixed input and compares its output with a file kept in the repository, the golden file. The input is the test module `Math3Test.Fixture`, with one declaration of each status, and the golden file is `tests/golden/fixture.json`. The program writes no time stamp and sorts its entries, so the same input gives the same file, byte for byte. A change of `bookexport` that changes the output fails the test until someone updates the golden file in the same pull request, on purpose.

## The script of the checks

**Continuous integration** is the practice of running all the checks of a project on each proposed change, on a clean machine, before the change is merged. In math3-lean one shell script, `scripts/ci.sh`, runs all checks in order and stops at the first failure. GitHub runs the script on each pull request, and the same script runs by hand on a server of the project. @fig:m3l-ci shows the steps.

::: figure fig:m3l-ci {fig=f4-m3l-ci width=1.0}
The steps of `scripts/ci.sh` in order, with the seconds that each step took in one run at the pin, with the compiled files of earlier runs in place. The first step searches the text for dashes and for escape hatches such as `sorry`, `axiom` and `native_decide` in the main libraries and in Solutions. The checks of axioms and imports also run once on files that must fail, so that a broken check cannot pass in silence.
:::

The main libraries build with `--wfail`, which turns each warning into an error. A file with `sorry` therefore fails the build, and so does a file that uses a deprecated name (Section 11.4).

The last step writes `book.json`. In the run of @fig:m3l-ci, `checkaxioms` checked 4948 declarations, and the `book.json` that the script wrote was equal, byte for byte, to the copy in the handbook. So anyone with the pinned commit can rebuild the file that the book uses and compare.

::: check chk:m3l-checks
1. A theorem of A1 is proved with `native_decide`. Which steps of the script reject it?
2. Why does the script run `checkaxioms` on the test module, where it must fail?
3. Why must `bookexport` write no time stamp?
:::
