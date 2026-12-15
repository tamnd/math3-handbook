---
title: Solutions
---

## Answers to the checks

::: answer chk:tac-state
1. Two: `?left : p` and `?right : q`, the arguments of `And.intro ?left ?right`. Each has the context `p q : Prop`, `hp : p`, `hq : q`, and Lean shows them as `case left` and `case right`.
2. An error. `exact` acts on the main goal, which is `p`, and `hq` has the type `q`. Lean does not look for another goal that `hq` would fit.
3. The statement is `∀ (p q : Prop), p → q → p ∧ q`, and the proof term is a function of `p`, `q`, `hp` and `hq`. The context of a goal lists every name that the term can use at that place, of any type, so the variables of type `Prop` are in it too.
:::

::: answer chk:tac-basic
1. Two goals, `p` and `q`, in this order: `apply h` writes `h ?m₁ ?m₂`.
2. Nothing. `use 3` leaves the goal `3 + 2 = 5`, and then tries `rfl`, which closes it, since `3 + 2` computes to `5`.
3. `obtain ⟨hp, hq⟩ | hr := h`. The bar splits the `∨`, and the brackets split the `∧` in the left case.
:::

::: answer chk:tac-terms
1. `fun h => Or.inl h.1`.
2. With the expected type `∃ n : ℕ, n > 3`, it is `Exists.intro x hx`, where `hx : x > 3`: a proof. With `{n : ℕ // n > 3}`, it is `Subtype.mk x hx`: a natural number with a proof that it is above $3$, a term of a type in `Type`.
3. From the expected type. Lean elaborates the brackets against `∃ z, x < z ∧ z < y`, with the witness `(x + y) / 2`. So the second part must have the type `x < (x + y) / 2 ∧ (x + y) / 2 < y`, and the first `by` block gets its left half.
:::

::: answer chk:tac-translate
1. Nowhere. `assumption` tried the hypotheses and found `hp` for the first goal and `hq` for the second. Only the hypotheses that it found go into the term.
2. A search takes time, and Lean does it again each time it checks the file. The suggestion also names the lemma, so a reader sees the reason for the step. And a later version of Mathlib could make the search find another lemma, or none.
3. The goals `p` and `r`, in this order. The brackets stand for `⟨?_, ⟨hq, ?_⟩⟩`.
:::

::: answer chk:tac-rewrite
1. The motive is `fun _a => f _a = f (2 * a)`, and the new goal is `f (2 * a) = f (2 * a)`, which `rfl` closes.
2. `rw [h]` looks for the left side `x` in the goal, and the goal has no `x`, so the rewrite fails with an error. `rw [← h]` rewrites `y` to `x`, and the goal becomes `x + 1 = 3`.
3. `a < d`. A `<` step among `=` and `≤` steps makes the chain a `<`.
:::

::: answer chk:tac-structure
1. With `have`, the fact comes first and the use comes after:

```lean
example (n : ℕ) (h : 3 ≤ n) : 9 ≤ n ^ 2 := by
  have h' : 3 * 3 ≤ n * n := Nat.mul_le_mul h h
  rw [sq]
  exact h'
```

2. `constructor <;> assumption` runs `assumption` on each of the goals that `constructor` made. In `constructor; assumption` the `;` only separates two tactics, as a new line does, so `assumption` acts on the first goal, and the second goal is left open.
3. `h : Even ((2 * k + 1) ^ 2)`. The pattern `rfl` put `2 * k + 1` in the place of `n` in all the hypotheses and in the goal.
:::

::: answer chk:tac-kernel
1. The tactic builds a term, and the kernel checks it when the declaration ends. The check fails, Lean reports an error at the declaration, and the theorem does not enter the environment. The bug costs a failed proof, not a false theorem.
2. A wrong term can have a type, but the wrong one. The term of `Trust` is a proof of $p \to q \to q$, not of $p \to q \to r$. A check that only asks whether the term has a type would accept a proof of another statement.
3. No. `#print axioms` lists the axioms of all the lemmas that the proof uses, and one lemma can use choice where a constructive proof exists. `F4.prime_97` is a computation by `decide`, but its list has `Classical.choice`, which comes from lemmas of Mathlib about primes. The list says what this proof uses, not what each proof of the statement must use.
:::

## Solutions

::: solution exr:tac-ten-facts
In tactic mode:

```lean
example (p q : Prop) (hp : p) (hq : q) : q ∧ p := by
  constructor
  · exact hq
  · exact hp
example (p q : Prop) (h : p ∧ q) : p := by
  obtain ⟨hp, _⟩ := h
  exact hp
example (p q : Prop) (hp : p) : p ∨ q := by
  left
  exact hp
example (p q : Prop) (h : p ∨ q) : q ∨ p := by
  rcases h with hp | hq
  · right
    exact hp
  · left
    exact hq
example (p q r : Prop) (h : p → q) (h' : q → r) : p → r := by
  intro hp
  exact h' (h hp)
example (p q : Prop) (h : p → q) (hnq : ¬q) : ¬p := by
  intro hp
  exact hnq (h hp)
example (p : Prop) (hp : p) : ¬¬p := by
  intro hnp
  exact hnp hp
example (p q : Prop) : p ∧ q ↔ q ∧ p := by
  constructor
  · rintro ⟨hp, hq⟩
    exact ⟨hq, hp⟩
  · rintro ⟨hq, hp⟩
    exact ⟨hp, hq⟩
example (P : ℕ → Prop) (h : ∀ n, P n) : P 5 := by
  exact h 5
example (P Q : ℕ → Prop) (h : ∃ n, P n ∧ Q n) : ∃ n, Q n := by
  obtain ⟨n, _, hq⟩ := h
  exact ⟨n, hq⟩
```

As terms:

```lean
example (p q : Prop) (hp : p) (hq : q) : q ∧ p := ⟨hq, hp⟩
example (p q : Prop) (h : p ∧ q) : p := h.1
example (p q : Prop) (hp : p) : p ∨ q := Or.inl hp
example (p q : Prop) (h : p ∨ q) : q ∨ p := h.elim Or.inr Or.inl
example (p q r : Prop) (h : p → q) (h' : q → r) : p → r := fun hp => h' (h hp)
example (p q : Prop) (h : p → q) (hnq : ¬q) : ¬p := fun hp => hnq (h hp)
example (p : Prop) (hp : p) : ¬¬p := fun hnp => hnp hp
example (p q : Prop) : p ∧ q ↔ q ∧ p :=
  ⟨fun ⟨hp, hq⟩ => ⟨hq, hp⟩, fun ⟨hq, hp⟩ => ⟨hp, hq⟩⟩
example (P : ℕ → Prop) (h : ∀ n, P n) : P 5 := h 5
example (P Q : ℕ → Prop) (h : ∃ n, P n ∧ Q n) : ∃ n, Q n :=
  let ⟨n, _, hq⟩ := h
  ⟨n, hq⟩
```

The fourth term uses `Or.elim` with the two injections in the other order. In the last term, `let` with a pattern takes the place of `obtain`.
:::

::: solution exr:tac-read-state
(a) The tactic `induction n with`, in the case `succ k ih`. The statement was `∀ n : ℕ, 2 ∣ n * (n + 1)`, and the goal is the statement for `k + 1`. (b) The type of `ih` is the statement for `k`. It is the induction hypothesis: the step of the recursor gets the proof for `k` as an argument. (c) One goal, the case `succ`. The case `zero` is closed, or it is in its own block of `induction n with`, and Lean shows only the goals of the block that the cursor is in. (d) It fails. The type of `ih` is about `k * (k + 1)`, and the goal is about `(k + 1) * (k + 1 + 1)`, and the two types are not definitionally equal. A proof first writes the goal as a sum:

```lean
example (n : ℕ) : 2 ∣ n * (n + 1) := by
  induction n with
  | zero => simp
  | succ k ih =>
    have h : (k + 1) * (k + 1 + 1) = k * (k + 1) + 2 * (k + 1) := by ring
    rw [h]
    exact dvd_add ih (dvd_mul_right 2 _)
```
:::

::: solution exr:tac-intro-apply
```lean
theorem F4.ex_s (p q r : Prop) : (p → q → r) → (p → q) → p → r := by
  intro hpqr hpq hp
  apply hpqr
  · exact hp
  · apply hpq
    exact hp
#print F4.ex_s
theorem F4.ex_all (P Q : ℕ → Prop) (h : ∀ n, P n → Q n) (hP : ∀ n, P n) : ∀ n, Q n := by
  intro n
  apply h
  exact hP n
#print F4.ex_all
theorem F4.ex_neg (p q : Prop) (h : p → ¬q) : q → ¬p := by
  intro hq hp
  apply h hp
  exact hq
#print F4.ex_neg
```

```text
theorem F4.ex_s : ∀ (p q r : Prop), (p → q → r) → (p → q) → p → r :=
fun p q r hpqr hpq hp => hpqr hp (hpq hp)
theorem F4.ex_all : ∀ (P Q : ℕ → Prop), (∀ (n : ℕ), P n → Q n) → (∀ (n : ℕ), P n) → ∀ (n : ℕ), Q n :=
fun P Q h hP n => h n (hP n)
theorem F4.ex_neg : ∀ (p q : Prop), (p → ¬q) → q → ¬p :=
fun p q h hq hp => h hp hq
```

In `F4.ex_s`, `intro` wrote `fun hpqr hpq hp =>`, `apply hpqr` wrote `hpqr ?_ ?_`, the first `exact` filled the first hole with `hp`, and `apply hpq` with its `exact` filled the second hole with `hpq hp`. In `F4.ex_neg`, the goal `¬p` is `p → False`, so `intro` takes `hp` too, and `apply h hp` writes `h hp ?_`, with a hole of type `q`.
:::

::: solution exr:tac-rcases
```lean
example (P Q : ℕ → Prop) (h : ∃ x, P x ∧ Q x) : ∃ x, Q x ∧ P x := by
  obtain ⟨x, hp, hq⟩ := h
  exact ⟨x, hq, hp⟩
example (p q r : Prop) (h : (p ∧ q) ∨ (p ∧ r)) : p := by
  obtain ⟨hp, _⟩ | ⟨hp, _⟩ := h
  · exact hp
  · exact hp
example (h : ∃ n : ℕ, 0 < n ∧ n < 1) : False := by
  obtain ⟨n, h0, h1⟩ := h
  omega
```

In the last proof, `omega` finds that no natural number $n$ has $0 < n$ and $n < 1$. Chapter 7 tells how it does this.
:::

::: solution exr:tac-show-term
Lean prints these five terms.

```text
Try this:
  [apply] exact And.casesOn h fun hp hq => ⟨hq, hp⟩
Try this:
  [apply] exact fun a => hq
Try this:
  [apply] exact Or.casesOn h (fun h1 => absurd h1 hp) fun h2 => h2
Try this:
  [apply] exact Eq.refl (n + 0)
Try this:
  [apply] exact Eq.mpr (id (congrArg (fun _a => b = _a) h)) (Eq.refl b)
```

(1) `obtain` wrote `And.casesOn h fun hp hq =>`, and `exact` wrote the pair. (2) `intro _` wrote `fun a =>`, with a name that Lean made, and `exact` wrote `hq`. (3) `rcases` wrote `Or.casesOn h` and the two functions, and each `exact` wrote the body of one function. (4) `rfl` wrote `Eq.refl (n + 0)`: the kernel accepts it because `n + 0` reduces to `n`. (5) `rw [h]` wrote all of the term. The motive is `fun _a => b = _a`, and after the rewrite the goal `b = b` was closed by `Eq.refl b`.
:::

::: solution exr:tac-calc
```lean
example (a b : ℝ) : (a + b) ^ 2 ≤ 2 * (a ^ 2 + b ^ 2) := by
  calc (a + b) ^ 2 = 2 * (a ^ 2 + b ^ 2) - (a - b) ^ 2 := by ring
    _ ≤ 2 * (a ^ 2 + b ^ 2) := by
      have h := sq_nonneg (a - b)
      linarith
example (a b : ℝ) (ha : 0 ≤ a) (h : a ≤ b) : a ^ 3 ≤ b ^ 3 := by
  have hb : 0 ≤ b := ha.trans h
  calc a ^ 3 = a * a * a := by ring
    _ ≤ b * b * b := by gcongr
    _ = b ^ 3 := by ring
```

In the second proof, `gcongr` needs $0 \le b$ and $0 \le b \cdot b$ for the step, because a product of two inequalities holds only for factors that are not negative. Without the line `have hb`, it leaves these two side goals open.
:::

::: solution exr:tac-ext
```lean
example (f : ℕ → ℕ) (A B : Set ℕ) : f ⁻¹' (A ∩ B) = f ⁻¹' A ∩ f ⁻¹' B := by
  ext x
  constructor
  · rintro ⟨ha, hb⟩
    exact ⟨ha, hb⟩
  · rintro ⟨ha, hb⟩
    exact ⟨ha, hb⟩
```

After `ext x`, the goal is `x ∈ f ⁻¹' (A ∩ B) ↔ x ∈ f ⁻¹' A ∩ f ⁻¹' B`. Both sides unfold to `f x ∈ A ∧ f x ∈ B`, so the two directions have the same proof. The proof on paper of F1 has the same two directions.
:::

::: solution exr:tac-rw-term
```lean
example (a b : ℕ) (h : a = b) : a * 2 = b * 2 :=
  Eq.mpr (congrArg (fun x => x * 2 = b * 2) h) rfl
example (a b : ℕ) (h : a = b) : a * 2 = b * 2 := by
  show_term rw [h]
```

```text
Try this:
  [apply] exact Eq.mpr (id (congrArg (fun _a => _a * 2 = b * 2) h)) (Eq.refl (b * 2))
```

The two terms have the same motive, with another name for the variable. The term of `rw` has an extra `id`, and it closes the goal `b * 2 = b * 2` with `Eq.refl (b * 2)` in place of `rfl`.
:::

::: solution exr:tac-structure
```lean
example (p q r : Prop) (h : p ∧ (q ∨ r)) : (p ∧ q) ∨ (p ∧ r) := by
  obtain ⟨hp, hq | hr⟩ := h
  · left
    exact ⟨hp, hq⟩
  · right
    exact ⟨hp, hr⟩
example (p q r : Prop) (h : p ∧ (q ∨ r)) : (p ∧ q) ∨ (p ∧ r) :=
  match h with
  | ⟨hp, .inl hq⟩ => .inl ⟨hp, hq⟩
  | ⟨hp, .inr hr⟩ => .inr ⟨hp, hr⟩
```

The dots show that `obtain` made two goals and that each case has a proof of two lines. The `match` shows the same two cases as patterns.
:::

::: solution exr:tac-term-or-tactic
```lean
example (p q r : Prop) : (p ∧ q → r) → p → q → r := by
  intro h hp hq
  exact h ⟨hp, hq⟩
example (P : ℕ → Prop) (h : ∀ n, P n → P (n + 1)) (h0 : P 0) : P 2 :=
  h 1 (h 0 h0)
```

The term of the first statement is shorter, and it says all of the proof on one line: make the pair, and apply `h` to it. The term of the second is also short, but the reader must find the arguments `1` and `0`, which `apply` found by unification. For a long chain of such steps, the tactic proof is easier to read, because each step shows its goal.
:::

::: hint exr:tac-push-neg
After `push Not`, the hypothesis is `y < x`. Apply `h` to half of the gap, $(x - y)/2$.
:::

::: solution exr:tac-push-neg
On paper: suppose $x > y$. Let $\varepsilon = (x - y)/2 > 0$. Then $x \le y + (x - y)/2$, so $x - y \le (x - y)/2$, and this is false for $x - y > 0$.

```lean
example (x y : ℝ) (h : ∀ ε > 0, x ≤ y + ε) : x ≤ y := by
  by_contra hxy
  push Not at hxy
  have h1 := h ((x - y) / 2) (by linarith)
  linarith
```

The first `linarith` proves $(x - y)/2 > 0$ from `hxy`, and the second finds the contradiction in `hxy` and `h1`.
:::

::: solution exr:tac-odd-sum
```lean
theorem F4.odd_sum (n : ℕ) : ∑ i ∈ Finset.range n, (2 * i + 1) = n ^ 2 := by
  induction n with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, ih]
    ring
```

The tree has the same shape as @fig:tac-goal-tree. `induction` makes two goals. `simp` closes the case `zero`, where the sum is empty. In the case `succ`, the rewrite turns the goal into `k ^ 2 + (2 * k + 1) = (k + 1) ^ 2`, and `ring` closes it.
:::

::: hint exr:tac-bernoulli
In the step, multiply the hypothesis of induction by $1 + x \ge 0$. The extra term $k x^2$ is not negative.
:::

::: solution exr:tac-bernoulli
```lean
theorem F4.bernoulli (x : ℝ) (hx : -1 ≤ x) (n : ℕ) : 1 + n * x ≤ (1 + x) ^ n := by
  induction n with
  | zero => simp
  | succ k ih =>
    have h1 : 0 ≤ 1 + x := by linarith
    have h2 : 0 ≤ (k : ℝ) * x ^ 2 := by positivity
    calc 1 + ((k + 1 : ℕ) : ℝ) * x ≤ (1 + k * x) * (1 + x) := by
          push_cast
          nlinarith
      _ ≤ (1 + x) ^ k * (1 + x) := by gcongr
      _ = (1 + x) ^ (k + 1) := by ring
```

The first step is $1 + (k+1)x \le 1 + (k+1)x + kx^2 = (1 + kx)(1 + x)$. `push_cast` turns the cast of `k + 1` into `k + 1` in `ℝ`, and `nlinarith` uses `h2`. The second step multiplies `ih` by $1 + x$, and `gcongr` uses `h1` for the side goal.
:::

::: solution exr:tac-axioms
```lean
#print axioms Nat.mul_comm
#print axioms Finset.sum_range_succ
#print axioms Nat.exists_infinite_primes
#print axioms funext
#print axioms Set.ext
```

```text
'Nat.mul_comm' does not depend on any axioms
'Finset.sum_range_succ' depends on axioms: [propext, Classical.choice, Quot.sound]
'Nat.exists_infinite_primes' depends on axioms: [propext, Classical.choice, Quot.sound]
'funext' depends on axioms: [Quot.sound]
'Set.ext' depends on axioms: [propext, Quot.sound]
```

`Nat.mul_comm` is a proof by induction from the definitions, so it needs no axiom. `funext` is a theorem in Lean, proved from `Quot.sound`: a function is the same as its class under the relation of equal values. `Set.ext` uses `funext` for the predicates, and `propext` to make two equivalent propositions equal. The other two use lemmas of Mathlib that use `Classical.choice` somewhere. A proof of each without choice exists, but `#print axioms` shows what this proof uses, as in @chk:tac-kernel.
:::

::: hint exr:tac-diaconescu
For (a), split both `U u` and `V v`. If `u = True` and `v = False`, then `u ≠ v`. In each other case, `p` holds. For (b), after `U = V`, the two terms of `Classical.choose` differ only in a proof, and two proofs of one proposition are equal.
:::

::: solution exr:tac-diaconescu
```lean
theorem F4.em' (p : Prop) : p ∨ ¬p := by
  let U (x : Prop) : Prop := x = True ∨ p
  let V (x : Prop) : Prop := x = False ∨ p
  have exU : ∃ x, U x := ⟨True, Or.inl rfl⟩
  have exV : ∃ x, V x := ⟨False, Or.inl rfl⟩
  have u_def : U (Classical.choose exU) := Classical.choose_spec exU
  have v_def : V (Classical.choose exV) := Classical.choose_spec exV
  have not_uv_or_p : Classical.choose exU ≠ Classical.choose exV ∨ p := by
    rcases u_def with hut | hp
    · rcases v_def with hvf | hp
      · left
        rw [hut, hvf]
        exact true_ne_false
      · exact Or.inr hp
    · exact Or.inr hp
  have p_implies_uv : p → Classical.choose exU = Classical.choose exV := by
    intro hp
    have hpred : U = V := by
      funext x
      exact propext ⟨fun _ => Or.inr hp, fun _ => Or.inr hp⟩
    have h₀ : ∀ eU eV, @Classical.choose _ U eU = @Classical.choose _ V eV := by
      rw [hpred]
      intros
      rfl
    exact h₀ _ _
  rcases not_uv_or_p with hne | hp
  · exact Or.inr (fun hp => hne (p_implies_uv hp))
  · exact Or.inl hp
#print axioms F4.em'
```

```text
'F4.em'' depends on axioms: [propext, Classical.choice, Quot.sound]
```

In (b), `rw [hpred]` turns `U` into `V` in the statement `h₀`, which is about all proofs `eU` and `eV`. After that, both sides are `Classical.choose` of `V` with two proofs of `∃ x, V x`, and `rfl` closes the goal by the definitional equality of proofs. For (c): if `u ≠ v`, then `p` fails, because `p` gives `u = v`. Lean's own proof of `Classical.em` follows the same plan.
:::

::: solution exr:tac-native-decide
```lean
theorem F4.prime_nd : Nat.Prime 1000003 := by native_decide
theorem F4.prime_nn : Nat.Prime 1000003 := by norm_num
#print axioms F4.prime_nd
#print axioms F4.prime_nn
```

```text
'F4.prime_nd' depends on axioms: [propext, Classical.choice, Quot.sound, F4.prime_nd._native.native_decide.ax_1_1]
'F4.prime_nn' depends on axioms: [propext, Classical.choice, Quot.sound]
```

With `decide`, Lean stops:

```text
error: maximum recursion depth has been reached
use `set_option maxRecDepth <num>` to increase limit
use `set_option diagnostics true` to get diagnostic information
```

`decide` asks the kernel to reduce the test of primality to `true` by its rules of definitional equality. The test tries many divisors one by one. Each step is slow on the terms of the kernel, and the reduction passes the limit of recursion. `native_decide` compiles the test to machine code and runs it. The kernel cannot check that run: it sees only a new axiom, here `F4.prime_nd._native.native_decide.ax_1_1`, which says that the test gave `true`. To accept the proof, you must trust the compiler of Lean, the code that it calls, and the machine. `norm_num` builds a proof from lemmas of Mathlib and small steps of arithmetic, and the kernel checks all of it. So its list has only the three usual axioms.
:::

::: solution exr:tac-goal-engine
The tactic searches the hypotheses from the last to the first, as Lean's `assumption` does.

```go file=examples/F4/goals/goals.go region=assumption
// Assumption closes the first goal with a hypothesis whose type is the
// target. It searches the context from the last hypothesis to the first.
func (s *State) Assumption() error {
    g, err := s.first()
    if err != nil {
        return err
    }
    for i := len(g.Hyps) - 1; i >= 0; i-- {
        if stlc.Equal(g.Hyps[i].Type, g.Target) {
            s.fill[g.Hole] = stlc.Var(g.Hyps[i].Name)
            s.Goals = s.Goals[1:]
            return nil
        }
    }
    return fmt.Errorf("assumption: no hypothesis has type %s", g.Target)
}
```

```go file=examples/F4/goals/goals_test.go region=assumption-run
target := stlc.Arrow(stlc.Prod(p, q), stlc.Arrow(p, p))
s := Start(target)
s.Intro("h")
s.Intro("hp")
err := s.Assumption()
term, _ := s.Term()
a, _ := stlc.Check(stlc.Context{}, term)
fmt.Println(err, Show(term), stlc.Equal(a, target))
```

```text
<nil> fun h => fun hp => hp true
```

The engine does not need a proof that `Assumption` is correct, because the last step checks the term with `stlc.Check`. If `Assumption` put a wrong name in the hole, the check would fail or give another type, as in the test `trust` of @sec:tac-kernel.
:::
