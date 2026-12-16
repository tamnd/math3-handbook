---
title: Solutions
---

## Answers to the checks

::: answer chk:m3l-layout
1. In a file `Math3/N1/Ch03Completeness.lean` of the library N1, in the namespace `Math3.N1`.
2. Yes. N2 requires N1, and N1 requires F1, so F1 is in the closure of the prerequisites of N2. In @fig:m3l-libraries there is a path of arrows from N2 to F1.
3. The main libraries are the proved mathematics of the book. `Exercises` holds stubs with `sorry`, and a main library that imported it could use a statement that nobody has proved. The exercises also come after the text, so the text must not depend on them.
:::

::: answer chk:m3l-attribute
1. Only `exr:2x2-inverse`. The kind `rmk` is not in the list of kinds, and the slug of `def:dot-product-` ends with a hyphen.
2. `sorry`. The rule for `sorryAx` comes first, before the rule for other axioms, and `Classical.choice` is a standard axiom anyway.
3. The Markdown names only the label, never the Lean name. A rename changes the field `name` of the entry in `book.json`, and the text stays the same.
:::

::: answer chk:m3l-checks
1. The first step, the search of the text, finds `native_decide` in a main library and stops the script. If that step were missing, `checkaxioms` would reject the theorem, since `native_decide` adds an axiom beyond the three standard ones.
2. To test the check itself. If a change broke `checkaxioms` so that it accepted all declarations, the run on the main libraries would still pass. The run on the test module, which must fail with three reports, shows that the program still finds `sorry` and extra axioms.
3. With a time stamp, two runs on the same input give different files. Then the golden test would fail on each run, and the copy of `book.json` in the handbook could not be compared with a new build of the same commit.
:::

::: answer chk:m3l-pin
1. `lean-toolchain` tells `elan` which Lean to run. `lake-manifest.json` holds the commit of Mathlib.
2. From 1 September of the same year, six months after the deprecation.
3. A deprecated name works only until the alias is deleted. With `--wfail`, the warning stops the build at the first bump after the rename, while the alias still points to the new name, so the fix is easy to find.
:::

::: answer chk:m3l-book
1. `Math3.A1.finrank_eq_finrank_ker_add_finrank_range`, in `Math3/A1/Ch06LinearMaps.lean`, lines 164 to 172.
2. The stub has no label, and in `Exercises` an unlabelled declaration may use `sorryAx`. A solution is in `Solutions`, where only the three standard axioms are allowed, and it also carries a label.
3. A2, N2, D1 and P1. In A2 all but 4 statements are neither, in N2 and D1 all are, and in P1 the 90 statements after Chapter 8 are.
:::

## Solutions to the exercises

::: solution exr:m3l-find-ties
- `thm:cauchy-schwarz` is `Math3.A1.cauchy_schwarz`, in `Math3/A1/Ch01Vectors.lean`, lines 181 to 214, status `proved`.
- `thm:rank-nullity` is `Math3.A1.rank_add_finrank_ker`, in `Math3/A1/Ch02Systems.lean`, lines 744 to 753, status `proved`.
- `def:orthogonal` is `Math3.A1.Orthogonal`, in `Math3/A1/Ch01Vectors.lean`, lines 166 to 169, status `stated`.
:::

::: solution exr:m3l-read-entry
Its axioms contain `Math3Test.fixtureAxiom`, which is not standard, and no `sorryAx`. By the rules of Section 11.2 the status is `axiom`. In A1 it is not allowed: `checkaxioms` rejects a declaration of a main library with an axiom beyond the three standard ones, and the search of the text in `scripts/ci.sh` rejects the line `axiom` itself.
:::

::: solution exr:m3l-labels
- `thm:cauchy-schwarz` is a label.
- `thm:Cauchy-Schwarz` is not: the slug has upper case letters.
- `exr:2x2` is a label. Digits are allowed, also at the start of the slug.
- `alg:-euclid` is not: the slug starts with a hyphen.
- `ex:sum` is not: `ex` is not a kind. The kind of an exercise is `exr`.
- `lem:a--b` is a label in the sense of the definition, which forbids a hyphen only at the ends. A slug with two hyphens in a row is legal but poor style.
- `def:` is not: the slug is empty.
:::

::: solution exr:m3l-extra-axiom
The open namespace keeps the names of the solutions apart.

```lean
namespace F4.Sol

axiom two_pow_ten_ax : (2 : ℕ) ^ 10 = 1024

theorem by_axiom : (2 : ℕ) ^ 10 = 1024 := two_pow_ten_ax

theorem by_native : (2 : ℕ) ^ 10 = 1024 := by
  native_decide

theorem by_decide : (2 : ℕ) ^ 10 = 1024 := by
  decide

#print axioms by_axiom
#print axioms by_native
#print axioms by_decide
```

Lean prints the following. Inside the namespace, it writes the names of the axioms without the prefix `F4.Sol`.

```text
'F4.Sol.by_axiom' depends on axioms: [propext, two_pow_ten_ax]
'F4.Sol.by_native' depends on axioms: [propext, by_native._native.native_decide.ax_1_1]
'F4.Sol.by_decide' depends on axioms: [propext]
```

`checkaxioms` would reject both `by_axiom` and `by_native`, since each uses an axiom beyond the three standard ones. The search of the text would stop the script even earlier, at the line `axiom` and at `native_decide`. The proof with `decide` passes: the kernel computes $2^{10}$ itself.
:::

::: solution exr:m3l-stub
In math3-lean, the statement is in `Math3/Exercises/F1/Ch01Statements.lean`, in the namespace `Math3.Exercises.F1`, as a `def` of type `Prop` that carries the attribute `@[book "exr:..."]` with the label of the exercise. The stub follows it in the same file, without the attribute:

```text
theorem productEven : ProductEven := by
  sorry
```

The solution is in `Math3/Solutions/F1/Ch01Statements.lean`, in the namespace `Math3.Solutions.F1`, and it carries the same attribute. Here the two parts are in the namespace of the solutions of this book, which is outside `Math3`, so they cannot carry the attribute.

```lean
def ProductEven : Prop :=
  ∀ n : ℕ, 2 ∣ n * (n + 1)

theorem productEven : ProductEven :=
  fun n => (Nat.even_mul_succ_self n).two_dvd

#print axioms productEven
```

`#print axioms` lists `propext`, `Classical.choice` and `Quot.sound`, the three standard axioms, so `checkaxioms` accepts the solution.
:::

::: solution exr:m3l-imports
1. Fails: P1 requires N1 and D1, which require F1. A1 is not in this closure.
2. Passes: N2 requires N1, which requires F1.
3. Fails: a main library does not import `Exercises` or `Solutions`.
4. Passes: the solutions of a volume prove the statements of the exercises of the same volume, so they import them.
5. Passes: Core may import Lean, Std, Batteries and Mathlib, and `Mathlib.Order.Basic` is a narrow module, not all of `Mathlib`.
:::

::: solution exr:m3l-stated-predicate
`Math3.A1.Orthogonal` is a definition whose type ends in `Prop`: for two vectors it gives a proposition. By the rules of Section 11.2 it is a statement, and a statement that uses no `sorry` and no other axiom is `stated`. `Math3.A1.dot` gives a number, so it is `defined`. A `stated` entry is not a gap. The definition of orthogonal vectors is a predicate, and there is nothing to prove about it as such. A gap would be a theorem with `sorry`, and that gets the status `sorry`.
:::

::: solution exr:m3l-solution-form
The statement is a `def` of type `Prop` in `Exercises`, and the solution is a theorem of that type in `Solutions`. In math3-lean both carry the attribute with the label of the exercise.

```lean
def TraceComm : Prop :=
  ∀ A B : Matrix (Fin 2) (Fin 2) ℝ, (A * B).trace = (B * A).trace

theorem traceComm : TraceComm :=
  fun A B => Matrix.trace_mul_comm A B
```

`book.json` gets two entries with the label. The statement has the kind `exercise`, since it is a `def` of type `Prop` in `Exercises`, and the status `stated`. The solution has the kind `solution` and the status `proved`, and its field `proves` names the statement. The stub has no label, so it has no entry.
:::

::: solution exr:m3l-renamed
The warnings name the new lemmas. At the pin, `Finset.prod_le_prod` has the hypothesis and the conclusion of the old `Finset.prod_le_prod'`.

```lean
example : ¬ BddAbove {p | Nat.Prime p} := Nat.not_bddAbove_setOfPred_prime

example (s : Finset ℕ) (f g : ℕ → ℕ) (h : ∀ i ∈ s, f i ≤ g i) :
    ∏ i ∈ s, f i ≤ ∏ i ∈ s, g i :=
  Finset.prod_le_prod h

end F4.Sol
```

Both compile with no warning. To use `#print axioms`, give each example a name with `theorem`.
:::

::: solution exr:m3l-golden
The golden test fails: the new `book.json` of the test module has a date that `tests/golden/fixture.json` does not have, so `diff` reports a change. If the author writes the date into the golden file, the test passes on that day and fails on the next. The handbook loses more. Two builds of the same commit would no longer give the same file, so nobody could check by comparison that the copy in `lean/` comes from the pinned commit. The commit already names the version, so the date adds nothing.
:::

::: solution exr:m3l-axioms-exercises
The analogue: let $d$ be a declaration of `Exercises`. Then `checkaxioms` accepts $d$ exactly when each axiom in `#print axioms d` is one of the three standard axioms, or is `sorryAx` and $d$ carries no label.

The proof is that of @prop:m3l-axioms-check. Both programs compute the same list with `collectAxioms`, and in `Exercises` the program allows an axiom $a$ exactly when $a$ is standard, or $a$ is `sorryAx` and $d$ has no tie.

The function `collectAxioms` starts at a declaration, walks through all constants that it uses, and keeps those that are axioms. Started at an axiom, it keeps that axiom at once, so `#print axioms` on `Math3Test.fixtureAxiom` lists the axiom itself. The program checks all declarations of the package, axioms included, so the axiom gets its own line.
:::

::: solution exr:m3l-design
One design: the attribute takes a list of labels of steps, as `@[book "thm:x" step "lem:x-1"]`, or each lemma of a proof gets a label of its own, such as `thm:x/step-2`. The attribute stores the label of the theorem and the label of the step. `book.json` then holds, for each theorem, the list of its steps with their Lean names, lines and statuses, and the edges between them, as a blueprint does (Chapter 10). `mhb check` could then check that each step of a proof of the book has a tie. It could also check that the steps of the text and of Lean form the same graph, and that the PDF prints a mark at each step.

The cost is in the bump. A theorem has one Lean name, which a rename changes in one place. A proof is cut into lemmas in a way that changes much more often: a new tactic or lemma of Mathlib makes some steps short, and others merge or vanish. Each such change breaks ties at the level of steps, while the statement stays the same. So a finer tie is worth its cost only for a few central proofs.
:::
