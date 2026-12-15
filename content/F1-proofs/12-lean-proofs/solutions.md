---
title: Solutions
---

## Answers to the checks

::: answer chk:lp-read
1. For all $f \colon A \to B$ and $g \colon B \to C$: if $\forall y \in B \; \exists x \in A \; f(x) = y$ and $\forall z \in C \; \exists y \in B \; g(y) = z$, then $\forall z \in C \; \exists x \in A \; g(f(x)) = z$.
2. "Suppose that $p \leq n$" starts it. "which is impossible for a prime" ends it, and "Hence $p > n$" states what it proved.
3. $m = 6! + 1 = 721 = 7 \cdot 103$. The least prime divisor is $p = 7 > 6$; the proof works with $p = 103$ as well.
:::

::: answer chk:lp-write
1. "Let $n$ be odd. Then $n = 2k + 1$ for some integer $k$. Hence $n^2 = 4k^2 + 4k + 1 = 2(2k^2 + 2k) + 1$, and $2k^2 + 2k$ is an integer, so $n^2$ is odd."
2. "Suppose" (with "for a contradiction") opens it, and "this contradicts" closes it.
3. The third sentence: "Since $f$ is surjective, there is $x \in A$ with $f(x) = y$."
:::

::: answer chk:lp-faults
1. It proves the converse: "if $n$ is even, then $n^2$ is even". The claim needs the contrapositive: if $n$ is odd, then $n^2$ is odd.
2. The prime 2 is even. The proof forgets that the divisor 2 of $2k$ can be the number itself.
3. The first is true: take $\delta = \varepsilon / 2$. The second is false: for each $\delta > 0$, the choice $\varepsilon = \delta$ fails.
:::

::: answer chk:lp-lean
1. The goal is `x ∈ A ∩ B`, with `hA : x ∈ A` and `hB : x ∈ B` in the context.
2. After `rw [hk]` nothing changes, since `b` does not appear in the goal `c = a * (k * l)`, and `rw` fails when it finds nothing to rewrite. First `hl` must bring `b` into the goal.
3. `use 3`.
:::

::: answer chk:lp-find
1. `mul_comm` and `le_of_lt`.
2. Its statement is `Nat.succ_le_of_lt : n < m → n.succ ≤ m`: if $n < m$, then $n + 1 \leq m$.
3. Change the goal: prove a more general statement, or split the goal into parts with `constructor` or `have`. Try `apply?`, which lists lemmas that leave new goals. Search the documentation, Loogle or LeanSearch with the form of the statement. If Mathlib has no such lemma, prove it yourself as a separate `theorem`.
:::

::: answer chk:lp-checks
1. No. For $n = 0$, `0 - 1` is `0` in `ℕ`, and `0 < 0` is false. A correct statement is `∀ n : ℕ, 0 < n → n - 1 < n`, which `omega` proves.
2. For example `theorem all_primes_odd : ∃ p : ℕ, p.Prime ∧ p % 2 = 1 := ⟨3, by norm_num⟩`. It says that some prime is odd, not that each one is.
3. The number 1. The number 0 is not accepted: 2 divides 0, and 2 is neither 1 nor 0.
:::

## Solutions

::: solution exr:lp-find-goal
1. Let $a, b \in \mathbb{Z}$ with $a \mid b$. Then $a^2 \mid b^2$. A direct proof. First sentence: "Let $a \mid b$, say $b = ak$ with $k \in \mathbb{Z}$." Last sentence: "So $b^2 = a^2 k^2$, and $a^2 \mid b^2$."
2. Let $f(x) = 3x - 7$. Then $f$ is injective and surjective. Two direct proofs, or one proof with the inverse $g(y) = (y + 7)/3$. First sentence: "We show that $g(y) = (y + 7)/3$ is an inverse of $f$." Last: "So $f$ has an inverse, and $f$ is a bijection."
3. Let $n \geq 1$. Then $1 + 3 + \dots + (2n - 1) = n^2$. Induction on $n$. First: "We use induction on $n$, starting at $n = 1$." Last: "By induction, the formula holds for each $n \geq 1$."
4. There is no even $m$ with $m \geq n$ for all even $n$. A proof by contradiction. First: "Suppose that $m$ is the largest even number." Last: "This contradicts the choice of $m$, since $m + 2$ is even and larger."
:::

::: solution exr:lp-find-fault
1. The proof proves the converse, "if $n$ is odd, then $n^2$ is odd". The claim is true: its contrapositive, "if $n$ is even, then $n^2$ is even", has a direct proof.
2. "Remove $A$" is not a rule for unions; it cancels as if $\cup$ were $+$. The claim is false: $A = \{1\}$, $B = \{1\}$, $C = \varnothing$ give $A \cup B = A \cup C = \{1\}$, but $B \neq C$.
3. Dividing by $x - 2$ assumes $x \neq 2$, and dividing by $x - 3$ assumes $x \neq 3$. The claim is true. A correct proof: a product is 0 exactly when a factor is 0, so $x = 2$ or $x = 3$.
4. The quantifiers are in the wrong order. The proof shows $\forall x > 0 \; \exists y > 0 \; y < x$, which is true. It does not give a smallest positive real number, and none exists: the same proof shows that each positive number has a smaller one.
:::

::: solution exr:lp-words
"Let $m$ and $n$ be odd integers. Then $m = 2k + 1$ and $n = 2l + 1$ for some integers $k$ and $l$. Hence $m + n = 2k + 2l + 2 = 2(k + l + 1)$. Since $k + l + 1$ is an integer, $m + n$ is even." The second fault is the letter $k$ for both numbers, which proves the claim only when $m = n$ (@pit:pf-same-letter).
:::

::: solution exr:lp-lean-odd-square
On paper, $(2k + 1)^2 = 4k^2 + 4k + 1 = 2(2k^2 + 2k) + 1$, so the witness is $2k^2 + 2k$:

```lean
example (n : ℤ) (h : Odd n) : Odd (n ^ 2) := by
  rcases h with ⟨k, hk⟩
  use 2 * k ^ 2 + 2 * k
  rw [hk]
  ring
```
:::

::: solution exr:lp-lean-subset-trans
On paper: let $x \in A$. Then $x \in B$, since $A \subseteq B$, and so $x \in C$, since $B \subseteq C$.

```lean
example {α : Type} (A B C : Set α) (h1 : A ⊆ B) (h2 : B ⊆ C) : A ⊆ C := by
  intro x hx
  exact h2 (h1 hx)
```

Here `h1 hx` is a proof of `x ∈ B`, and `h2 (h1 hx)` a proof of `x ∈ C`.
:::

::: solution exr:lp-rewrite-proof
*Claim.* $\sqrt3$ is irrational.

*Proof.* Suppose, for a contradiction, that $\sqrt3 = \frac{a}{b}$ with integers $a$ and $b > 0$, and that the fraction is in lowest terms. Then $a^2 = 3b^2$, so $3 \mid a^2$. Since 3 is prime, it follows that $3 \mid a$. Let $a = 3c$. Then $9c^2 = 3b^2$, so $b^2 = 3c^2$, and in the same way $3 \mid b$. So 3 divides both $a$ and $b$, which contradicts the choice of lowest terms. Hence $\sqrt3$ is irrational.

The step "$3 \mid a^2$ gives $3 \mid a$" uses that a prime that divides a product divides a factor (@thm:euclid-lemma). Without it, one can check the three remainders of $a$ modulo 3, as in @thm:division-algorithm: the square of a number that is not a multiple of 3 has the remainder 1. The existence of lowest terms uses the gcd of Chapter 8.
:::

::: solution exr:lp-converse-proof
1. The student proved: if $x^2 + 1 \geq 2x$, then $(x - 1)^2 \geq 0$.
2. *Proof.* Let $x \in \mathbb{R}$. Then $(x - 1)^2 \geq 0$, since a square is not negative. Expanding gives $x^2 - 2x + 1 \geq 0$, and adding $2x$ gives $x^2 + 1 \geq 2x$.
3. Claim: for each real $x$, $x = -x$. Chain: "$x = -x$, so $x^2 = (-x)^2$, so $x^2 = x^2$, true." Each step is correct, but the claim is false for $x = 1$. The first step cannot be reversed: $a^2 = b^2$ does not give $a = b$. A step that multiplies both sides by 0 fails in the same way.
:::

::: solution exr:lp-lean-dvd-trans
On paper: if $b = ak$, then $bc = a(kc)$, so the witness is $kc$.

```lean
example (a b c : ℤ) (h : a ∣ b) : a ∣ b * c := by
  rcases h with ⟨k, hk⟩
  use k * c
  rw [hk]
  ring
```
:::

::: solution exr:lp-lean-decide-omega
1. `decide` proves it: there are ten cases, each a computation.
2. `omega` proves it: it is linear arithmetic with remainders, and $n \bmod 6 = 5$ gives $n = 6q + 5 = 3(2q + 1) + 2$.
3. Neither: `decide` cannot check infinitely many cases, and `omega` does not handle $n^2$, which is not linear. On paper: $n$ has the remainder 0, 1 or 2 modulo 3, and then $n^2$ has the remainder 0, 1 or 1.
4. `decide` proves it, since both sides are computed. (`norm_num` also does.)
:::

::: solution exr:lp-lean-fix-statement
1. `s1` is false for $n = 0$ and $n = 1$, where `n - 2` is 0. Add the hypothesis `(h : 2 ≤ n)`; then `omega` proves it.
2. `s2` says only the first half. Add the second: `0 ≤ x ^ 2 ∧ (x ^ 2 = 0 ↔ x = 0)`.
3. `s3` says that one even number exists. Infinitely many: `∀ n : ℕ, ∃ m, n < m ∧ Even m`.
4. `s4` is false for $b = 0$, where `a / 0 * 0 = 0`. Add the hypothesis `(hb : b ≠ 0)`.

The fixed statements, with proofs:

```lean
theorem s1 (n : ℕ) (h : 2 ≤ n) : n - 2 + 2 = n := by omega
theorem s2 (x : ℝ) : 0 ≤ x ^ 2 ∧ (x ^ 2 = 0 ↔ x = 0) := ⟨sq_nonneg x, by simp⟩
theorem s3 : ∀ n : ℕ, ∃ m, n < m ∧ Even m :=
  fun n => ⟨2 * n + 2, by omega, ⟨n + 1, by ring⟩⟩
theorem s4 (a b : ℚ) (hb : b ≠ 0) : a / b * b = a := by field_simp
```
:::

## Hints

::: hint exr:lp-formalize-three
1. On paper, $(k + 1)^3 + 2(k + 1) = (k^3 + 2k) + 3(k^2 + k + 1)$. In Lean, after `rcases ih with ⟨c, hc⟩`, use `use c + k ^ 2 + k + 1` and rewrite with this identity, proved by `ring`:

```lean
theorem three_dvd (n : ℕ) : 3 ∣ n ^ 3 + 2 * n := by
  induction n with
  | zero => norm_num
  | succ k ih =>
    rcases ih with ⟨c, hc⟩
    use c + k ^ 2 + k + 1
    rw [show (k + 1) ^ 3 + 2 * (k + 1) = (k ^ 3 + 2 * k) + 3 * (k ^ 2 + k + 1) by ring, hc]
    ring
```

2. Split into the three remainders with `omega`, and simplify with `Nat.pow_mod`:

```lean
theorem sq_mod_three (n : ℕ) : n ^ 2 % 3 ≠ 2 := by
  rcases (by omega : n % 3 = 0 ∨ n % 3 = 1 ∨ n % 3 = 2) with h | h | h <;>
    simp [Nat.pow_mod, h]
```

The sign `<;>` runs the next tactic on each of the three goals.

3. The proof of @ex:lp-dvd-trans with two witnesses and `use u * k + v * l`:

```lean
theorem dvd_lin (d a b u v : ℤ) (ha : d ∣ a) (hb : d ∣ b) : d ∣ u * a + v * b := by
  rcases ha with ⟨k, hk⟩
  rcases hb with ⟨l, hl⟩
  use u * k + v * l
  rw [hk, hl]
  ring
```
:::

::: hint exr:lp-intent
1. It says that no rational $q$ has $q = 2q$, which is false ($q = 0$), and it is not about $\sqrt2$. Better: `Irrational (Real.sqrt 2)`, or `¬ ∃ q : ℚ, q * q = 2`.
2. It is true, since $A = A$ for each set $A$, and it says nothing about $f$. Better: `∃ A : Set ℕ, ∀ n, f n ≠ A`, or `¬ Function.Surjective f`.
3. It is true with $i = j$. Better: `∃ i j, i ≠ j ∧ f i = f j`.
4. It is false for $b = 0$, where `a * 0 / 0 = 0`. Better: add `(hb : 0 < b)`.
:::

::: hint exr:lp-find-lemmas
The names, with the statements that `#check` prints:

```text
@Nat.dvd_antisymm : ∀ {m n : ℕ}, m ∣ n → n ∣ m → m = n
Int.gcd_dvd_left : ∀ (a b : ℤ), ↑(a.gcd b) ∣ a
@mul_pos : ∀ {α : Type u_1} [inst : MulZeroClass α] {a b : α} [inst_1 : Preorder α]
  [PosMulStrictMono α], 0 < a → 0 < b → 0 < a * b
@Nat.exists_prime_and_dvd : ∀ {n : ℕ}, n ≠ 1 → ∃ p, Nat.Prime p ∧ p ∣ n
@Function.Injective.comp : ∀ {α : Sort u_1} {β : Sort u_2} {γ : Sort u_3} {g : β → γ}
  {f : α → β}, Function.Injective g → Function.Injective f → Function.Injective (g ∘ f)
```

In part 2, Mathlib's gcd of two integers is a natural number, and the arrow `↑` turns it into an integer. In part 3, the lemma holds in each ordered ring, so it has many arguments in square brackets, which Lean finds by itself. In part 4, the hypothesis is $n \neq 1$, which is weaker than $n \geq 2$: the number 0 also has a prime divisor.
:::

::: hint exr:lp-infinitely-many-primes
Part 1 is the proof of @ex:lp-euclid, step by step. The tactic `by_contra h` gives `h : ¬ n < p`, and `not_lt.mp h` turns it into `p ≤ n`:

```lean
theorem exists_prime_gt' (n : ℕ) : ∃ p, n < p ∧ p.Prime := by
  have hm : n.factorial + 1 ≠ 1 := by
    have := Nat.factorial_pos n
    omega
  have hp := Nat.minFac_prime hm
  refine ⟨(n.factorial + 1).minFac, ?_, hp⟩
  by_contra h
  have h1 : (n.factorial + 1).minFac ∣ n.factorial :=
    Nat.dvd_factorial hp.pos (not_lt.mp h)
  have h2 : (n.factorial + 1).minFac ∣ n.factorial + 1 := Nat.minFac_dvd _
  have h3 : (n.factorial + 1).minFac ∣ 1 := (Nat.dvd_add_right h1).mp h2
  exact hp.one_lt.ne' (Nat.dvd_one.mp h3)
```

The line `refine ⟨(n.factorial + 1).minFac, ?_, hp⟩` gives the witness and the proof of primality, and leaves the inequality as a goal. For part 2, suppose that the set has an upper bound $N$, and apply part 1 to $N$:

```lean
theorem primes_infinite' : {p : ℕ | p.Prime}.Infinite := by
  apply Set.infinite_of_not_bddAbove
  rintro ⟨N, hN⟩
  rcases exists_prime_gt' N with ⟨p, hlt, hp⟩
  have := hN hp
  omega
```

`#print axioms primes_infinite'` shows only the three standard axioms.
:::

::: hint exr:lp-my-prime
`Nat.prime_def` says that `p.Prime` is `2 ≤ p ∧ ∀ m, m ∣ p → m = 1 ∨ m = p`. So `rw [Nat.prime_def]` turns the goal into the definition of `MyPrime'`, and `rfl` closes it. For the second part, `MyPrime 0` fails at $d = 2$:

```lean
theorem myPrime_iff (p : ℕ) (hp : p ≠ 1) : MyPrime p ↔ MyPrime' p := by
  constructor
  · intro h
    refine ⟨?_, h⟩
    by_contra h2
    have h0 : p = 0 := by omega
    have h3 := h 2 (by rw [h0]; exact dvd_zero 2)
    omega
  · intro h
    exact h.2
```
:::
