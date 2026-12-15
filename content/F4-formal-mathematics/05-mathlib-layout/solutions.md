---
title: Solutions
---

## Answers to the checks

::: answer chk:mlib-what
1. Lean makes declarations of its own for many commands, such as the auxiliary definitions of a `match` and the equations of a recursive definition. No person wrote them, and counting them would make the library look larger than it is.
2. A definition is useful only with the facts about it. Each new notion comes with many small lemmas: how it acts with addition, with order, with each map and each special case.
3. Other changes are merged while a pull request waits, and two changes that each build on their own can break the library together. Bors builds on top of the current master branch, so the master branch always builds.
:::

::: answer chk:mlib-folders
1. Continuous functions are in `Topology`, derivatives in `Analysis` (in `Analysis/Calculus`), and the prime numbers in `Data/Nat/Prime`, with the deeper theory in `NumberTheory`.
2. Lean reports the error `Unknown constant` when it elaborates the command, so the `#eval` never runs: the double backquote checks the name at that time. The name `nat.prime` is of mathlib3; Mathlib 4 writes `Nat.Prime`.
3. The determinant needs sums over permutations and the facts about them. `Data/Matrix` holds the basic data so that many files can import it at a low cost, and the theory of permutations would make it expensive.
:::

::: answer chk:mlib-imports
1. `Mathlib.Logic.Basic` keeps depth 0 and `Mathlib.Order.Basic` keeps depth 1. `Mathlib.Algebra.Group` now imports a file of depth 1, so its depth is 2, and `Mathlib.Algebra.Order` imports files of depths 1 and 2, so its depth is 3.
2. The depth of each would be one more than the depth of the other, at least, so it would be larger than itself. No number has this property. The program stops with the error `import cycle through ...`, and Lean rejects the second import.
3. The file itself only. No file is above it in the graph, so no other file depends on it.
:::

::: answer chk:mlib-namespaces
1. It means `F4.double`. Outside the namespace you write `F4.double`, or `double` after `open F4`.
2. `Function.Injective.comp hf hg`, since the type of `hf` has the head `Function.Injective`. The theorem says that `f ∘ g` is injective when `f` and `g` are.
3. The type of `h` is `LT.lt a b`, so Lean looks up `LT.lt.trans`, which is an alias of `lt_trans`. The writer needs to know only that `h` is a strict inequality.
:::

::: answer chk:mlib-naming
1. `mul_comm`, and `add_nonneg`. Both exist in Mathlib with these statements.
2. `m < n.succ ↔ m ≤ n`: the left side has `lt` and `succ` in this order, and `iff` follows.
3. `a / a = 1`. It needs `a ≠ 0`, since `0 / 0 = 0` in Lean. The output of `#check div_self` shows the hypothesis `(h : a ≠ 0)`.
:::

::: answer chk:mlib-style
1. A warning lets the build go on, so faults would pile up. As an error, a fault stops the build in CI, and the pull request cannot be merged until the author repairs it or marks the declaration with `@[nolint ...]` and a reason.
2. `simp` rewrites `x * 1` to `x` by `mul_one` first, so the left side never occurs when `simp` looks for it. The rule should be stated for `x`.
3. A removal would break at once each project that uses the name. The alias gives each project time to move, and the warning tells it the new name.
:::

## Solutions

::: solution exr:mlib-guess-ten
```lean
#check add_comm
#check mul_assoc
#check add_zero
#check mul_zero
#check sub_self
#check lt_trans
#check le_antisymm
#check abs_nonneg
#check add_pos
#check lt_irrefl

example (a b : ℝ) (ha : 0 < a) (hb : 0 < b) : 0 < a + b := add_pos ha hb
```

All ten names exist. Two of them have a surprise. `mul_assoc` states `a * b * c = a * (b * c)`: Lean reads `a * b * c` as `(a * b) * c`, so the theorem goes from the left grouping to the right one, the other way round from the fact as given. And `add_pos` at the pin has a more general statement, `b < c → 0 < a → b < c + a`. The fact as given is its case $b = 0$, and `add_pos ha hb` proves it, since Lean finds this case by unification.
:::

::: solution exr:mlib-find-files
```lean
open Lean in
/-- The module that declares the constant `n`. -/
def F4.moduleOf (n : Name) : CoreM Name := do
  let env ← getEnv
  let some i := env.getModuleIdxFor? n | throwError "{n} is not imported"
  return env.header.moduleNames[i.toNat]!

#eval F4.moduleOf ``Finset.card
#eval F4.moduleOf ``Real.sqrt
#eval F4.moduleOf ``Matrix.det
#eval F4.moduleOf ``Nat.gcd
#eval F4.moduleOf ``ZMod
```

```text
`Mathlib.Data.Finset.Card
`Mathlib.Analysis.Real.Sqrt
`Mathlib.LinearAlgebra.Matrix.Determinant.Basic
`Init.Data.Nat.Gcd
`Mathlib.Data.ZMod.Defs
```

The square root is in `Analysis`, since Mathlib defines it from the order and the completeness of the real numbers, with the tools of analysis. `Nat.gcd` is in Lean itself, in `Init`, since Lean needs it for its own arithmetic.
:::

::: solution exr:mlib-read-header
(a) `Mathlib.Algebra.Order.Ring.Lemmas`, `Mathlib.Data.Nat.Prime.Defs` and `Mathlib.Tactic.NormNum`, together with all the files that these import.

(b) `B` can use the public declarations of the file itself, and those of the two files that it imports with `public import`. The plain import of `Mathlib.Tactic.NormNum` serves this file only, so `B` must import it itself to use it.

(c) One more than the largest depth of its imports: $55 + 1 = 56$.
:::

::: solution exr:mlib-dot-read
```lean
section

variable (a b c : ℝ) (h : a ≤ b) (h' : b ≤ c) (p : ℕ) (hp : p.Prime)

#check h.trans h'
#check h.antisymm
#check hp.two_le
#check hp.pos
#check p.succ

end
```

```text
LE.le.trans h h' : a ≤ c
LE.le.antisymm h : b ≤ a → a = b
Nat.Prime.two_le hp : 2 ≤ p
Nat.Prime.pos hp : 0 < p
p.succ : ℕ
```

`h.trans h'` is `LE.le.trans h h'`, a proof of `a ≤ c`. `h.antisymm` is `LE.le.antisymm h`, which still waits for a proof of `b ≤ a` and then gives `a = b`. `hp.two_le` and `hp.pos` are `Nat.Prime.two_le hp` and `Nat.Prime.pos hp`. `p.succ` is the number `Nat.succ p`, which Lean prints as `p.succ`.
:::

::: solution exr:mlib-names-to-statements
`mul_self_nonneg a : 0 ≤ a * a`. `Nat.lt_succ_iff : m < n.succ ↔ m ≤ n`. `neg_add_cancel a : -a + a = 0`. `abs_sub_comm a b : |a - b| = |b - a|`. `Nat.le_of_lt_succ : m < n.succ → m ≤ n`. Each one matches the output of `#check`, in Section 5.5 or below:

```lean
#check abs_sub_comm
#check Nat.le_of_lt_succ
```

```text
abs_sub_comm.{u_1} {α : Type u_1} [Lattice α] [AddGroup α] (a b : α) : |a - b| = |b - a|
Nat.le_of_lt_succ {m n : ℕ} : m < n.succ → m ≤ n
```
:::

::: solution exr:mlib-import-chain
One chain has seven steps:

```text
Mathlib.LinearAlgebra.Dimension.Finrank
→ Mathlib.LinearAlgebra.Dimension.Basic
→ Mathlib.Data.Set.Card
→ Mathlib.SetTheory.Cardinal.Finite
→ Mathlib.Data.ZMod.Defs
→ Mathlib.Data.Nat.ModEq
→ Mathlib.Data.Int.GCD
→ Mathlib.Order.Basic
```

No chain is shorter: a search of the import graph from the first file gives seven as the least number of steps. The depths give a weaker bound. `Dimension.Finrank` has depth 69 and `Order.Basic` has depth 20. Each step lowers the depth by at least one (@prop:mlib-depth), but a step can lower it by more, so the depths on their own allow a chain of one step. They give an upper bound on the length of the longest chain: 49 steps.
:::

::: solution exr:mlib-namespace-file
```lean
namespace F4.Seq

/-- The sum of the first n odd numbers. -/
def oddSum : ℕ → ℕ
  | 0 => 0
  | n + 1 => oddSum n + (2 * n + 1)

theorem oddSum_eq_sq (n : ℕ) : oddSum n = n ^ 2 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [oddSum, ih]
    ring

end F4.Seq

example : F4.Seq.oddSum 10 = 100 := F4.Seq.oddSum_eq_sq 10

open F4.Seq in
example : oddSum 7 = 49 := oddSum_eq_sq 7
```
:::

::: solution exr:mlib-section-variables
```lean
section

variable {α : Type*} [LinearOrder α] (a b c : α)

theorem F4.min_le_left' : min a b ≤ a := min_le_left a b

theorem F4.min_comm' : min a b = min b a := min_comm a b

theorem F4.max_le_iff' : max a b ≤ c ↔ a ≤ c ∧ b ≤ c := max_le_iff

end

#check F4.min_le_left'
#check F4.min_comm'
#check F4.max_le_iff'
```

```text
F4.min_le_left'.{u_1} {α : Type u_1} [LinearOrder α] (a b : α) : min a b ≤ a
F4.min_comm'.{u_1} {α : Type u_1} [LinearOrder α] (a b : α) : min a b = min b a
F4.max_le_iff'.{u_1} {α : Type u_1} [LinearOrder α] (a b c : α) : max a b ≤ c ↔ a ≤ c ∧ b ≤ c
```

The first two theorems take `α`, the instance, `a` and `b`, and not `c`, since their statements do not use it. The third takes all three.
:::

::: solution exr:mlib-lint-repair
There are four faults. The definition `sq` has no docstring, and `sq_pos` has the unused argument `m`. The simp rule `sq_add_zero` has the left side `sq (n + 0)`, which `simp` rewrites to `sq n` by `add_zero` first. And `sq_le` has the unused hypothesis `h`, since `n ≤ n * n` holds for each natural number, $0$ included. The repaired file follows; the report of `#lint` counts all the declarations of the file of these solutions.

```lean
namespace F4

/-- The square of a natural number. -/
def sq (n : ℕ) : ℕ := n * n

theorem sq_pos (n : ℕ) (h : 0 < n) : 0 < sq n := by
  unfold sq
  exact Nat.mul_pos h h

@[simp] theorem sq_eq (n : ℕ) : sq n = n * n := rfl

theorem sq_le (n : ℕ) : n ≤ sq n := Nat.le_mul_self n

end F4

#lint only docBlame unusedArguments simpNF
```

```text
-- Found 0 errors in 10 declarations (plus 8 automatically generated ones) in the current file with 3 linters


-- All linting checks passed!
```
:::

::: solution exr:mlib-folder-count
`NumberTheory` has 254 files and 79 557 lines at the pin. To count theorems, add a field `Theorems` to `File`, set it in `Read` to the number of lines that start with `theorem ` or `lemma `, and sum it in `Folders`. Among the folders with at least 40 files, the most theorem lines for each thousand lines are in `SetTheory` (126), `Basic` (113), `Data` (111), `Order` (103) and `Logic` (95). These folders hold many short lemmas about basic objects. The fewest are in `Tactic` (16) and `CategoryTheory` (45), whose files hold programs and long constructions.

A line that starts with `theorem` is not a theorem in all cases. A theorem can start with `protected theorem`, `private theorem` or `@[simp] theorem` on one line, and these are missed. The attribute `to_additive` makes a second theorem from one line. And a line inside a comment can start with the word.
:::

::: solution exr:mlib-rename
`positive_product` is `mul_pos`; `SquareNonneg` is `mul_self_nonneg`, in `snake_case` and with the words of `a * a`; `le_from_lt` is `le_of_lt`; `prime_ge_2` is `Nat.Prime.two_le`, with `le` in place of `ge` and in the namespace of its hypothesis. All four exist. For `two_times`, the left side is `n + n`, so a name would start with `add_self`. Mathlib does not have this form: it states `two_mul : 2 * n = n + n`, and a proof uses `(two_mul n).symm` or rewrites with `← two_mul`.
:::

::: solution exr:mlib-reverse-closure
Reverse each edge: make a map from each file to the files that import it. Then a breadth-first search from $b$ over the reversed edges visits each file that imports $b$ directly or through others, and the count is the number of files visited, $b$ left out. On `tiny`, the counts are 3 for `Mathlib.Logic.Basic`, 1 for `Mathlib.Order.Basic` and `Mathlib.Algebra.Group`, and 0 for `Mathlib.Algebra.Order`. At the pin the search gives 7933 and 1673, as in the text.

A change to a file makes each file above it compile again, so the cost of the change grows with the count. The depth of a file measures the chain below it, which must be compiled before it, and that work is not redone when the file changes. The file `Order.Basic` has depth 20 and a count of 7933; the deepest file, at depth 178, has a count of 0.
:::

::: solution exr:mlib-depth-proof
(a) Start at any vertex and follow edges out as long as you can. Since the graph has no cycle, no vertex comes twice, so the walk ends after fewer steps than there are vertices, at a vertex with no edge out.

(b) By induction on the number of vertices. Put first a vertex $v$ with no edge out, from (a). The graph without $v$ has no cycle, so by induction its vertices have such a list; put it after $v$. Each edge of the whole graph either is in the smaller graph, where it goes from later to earlier, or ends at $v$, which comes first; no edge starts at $v$.

(c) List the vertices by increasing depth, in any order within one depth. By @prop:mlib-depth, an edge $a \to b$ has $\operatorname{depth}(a) > \operatorname{depth}(b)$, so $a$ comes later than $b$. Compile the files in this order: each file comes after all the files that it imports.
:::

::: solution exr:mlib-one-library
Two reasons for one library. First, the parts fit: a theorem about groups is stated with the same definitions as the theorem about rings that uses it, so no translation is needed between projects. The paper of 2020 says that the authors "integrated their projects with each other and with mathlib itself" [@mathlib2020]. Second, a change of a basic definition is made once, in one pull request, and CI shows at once each file that breaks, so the whole library moves together.

Two costs. First, the build: 7933 files depend on `Order.Basic`, and a change there compiles almost the whole library again, so changes to low files need care and review. Second, the review: about 1500 pull requests are open at a time, and each one waits for a reviewer of its area. A separate project would not wait for anyone. The long chains of the import graph, with a mean depth of 77.7, show that the areas depend on one another. This is the gain and the cost of one library at once.
:::

::: solution exr:mlib-port
A file can be ported only after the files that it imports, since the translated file must compile against them. So the port went upwards through the import graph, from depth 0, and at each time the files that could be ported were those whose imports were all done. The depth bounds how fast this can go. A file at depth $d$ waits for a chain of $d$ files below it, so the longest chain sets a lower bound on the time, whatever the number of people. Many people could work at once on the wide middle of @fig:mlib-import-depth, and the files of large depth waited for their chains.

Lean 4 brought new case conventions. In mathlib3 all names were in `snake_case`: the prime numbers were `nat.prime`, and the theorem was `nat.prime.two_le`. In Mathlib 4, types and propositions are in `UpperCamelCase` and namespaces follow them, so the names are `Nat.Prime` and `Nat.Prime.two_le`.
:::
