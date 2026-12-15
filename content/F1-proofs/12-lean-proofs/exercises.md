---
title: Exercises
---

::: exercise exr:lp-find-goal {level=1}
For each claim, write the goal in the form "Let ... Then ...", name the method of proof that fits it, and write the first and the last sentence of a proof.

1. For all integers $a$ and $b$, if $a \mid b$, then $a^2 \mid b^2$.
2. The function $f : \mathbb{R} \to \mathbb{R}$, $f(x) = 3x - 7$, is a bijection.
3. For each $n \geq 1$, $1 + 3 + \dots + (2n - 1) = n^2$.
4. There is no largest even number.
:::

::: exercise exr:lp-find-fault {level=1}
Each proof has a fault. Find the line with the fault, name the fault with the words of @sec:common-faults, and say whether the claim is true.

1. Claim: if $n^2$ is odd, then $n$ is odd. "Proof: let $n$ be odd, $n = 2k + 1$. Then $n^2 = 4k^2 + 4k + 1$ is odd."
2. Claim: for all sets $A$, $B$, $C$, if $A \cup B = A \cup C$, then $B = C$. "Proof: remove $A$ from both sides."
3. Claim: $x^2 - 5x + 6 = 0$ has the solutions 2 and 3, and no other. "Proof: $x^2 - 5x + 6 = (x - 2)(x - 3)$. Divide by $x - 2$ to get $x = 3$, and divide by $x - 3$ to get $x = 2$."
4. Claim: for each real number $x > 0$ there is a real number $y > 0$ with $y < x$, so there is a smallest positive real number. "Proof: let $x > 0$ and $y = x / 2$."
:::

::: exercise exr:lp-words {level=1}
Rewrite the proof below with the words of @sec:writing-proofs: one claim in each sentence, a reason for each step, and no symbols in place of words. "$m$ odd $\Rightarrow$ $m = 2k+1$, $n$ odd $\Rightarrow$ $n = 2k+1$, $m + n = 4k + 2 = 2(2k+1)$ $\therefore$ even." Then find the second fault in it, which is not about words.
:::

::: exercise exr:lp-lean-odd-square {level=1 lean=true}
Complete the proof that the square of an odd integer is odd. Mathlib writes `Odd n` as "there is a `k` with `n = 2 * k + 1`".

```lean
example (n : ℤ) (h : Odd n) : Odd (n ^ 2) := by
  rcases h with ⟨k, hk⟩
  use sorry
  rw [hk]
  ring
```

Find the witness on paper first.
:::

::: exercise exr:lp-lean-subset-trans {level=1 lean=true}
Prove in Lean that $A \subseteq B$ and $B \subseteq C$ give $A \subseteq C$. Write the proof on paper first, then use `intro` and `exact`.

```lean
example {α : Type} (A B C : Set α) (h1 : A ⊆ B) (h2 : B ⊆ C) : A ⊆ C := by
  sorry
```

Hint: `h1` is a function that takes a proof of `x ∈ A` to a proof of `x ∈ B`.
:::

::: exercise exr:lp-rewrite-proof {level=2}
Here is a first draft of a proof. Rewrite it in good form, with the order of @sec:writing-proofs.

"Claim: $\sqrt{3}$ is irrational. We need $\sqrt3 \neq a/b$. So $3b^2 = a^2$ which means $3 \mid a^2$ so $3 \mid a$ (prime) so $a = 3c$, $3b^2 = 9c^2$, $b^2 = 3c^2$ same thing so $3 \mid b$, but lowest terms. Done."

Say which step uses a fact from Chapter 8 or Chapter 9, and which fact.
:::

::: exercise exr:lp-converse-proof {level=2}
A student proves "for all real $x$, $x^2 + 1 \geq 2x$" with the chain: "$x^2 + 1 \geq 2x$, so $x^2 - 2x + 1 \geq 0$, so $(x - 1)^2 \geq 0$, true."

1. What has the student proved?
2. Write a correct proof in the right order.
3. Find a claim of the same form, with a chain of the same kind that ends in a true statement, where the claim is false.
:::

::: exercise exr:lp-lean-dvd-trans {level=2 lean=true}
Change the proof of @ex:lp-dvd-trans so that it proves: if $a \mid b$, then $a \mid bc$, for all integers $a$, $b$ and $c$.

```lean
example (a b c : ℤ) (h : a ∣ b) : a ∣ b * c := by
  sorry
```

Which witness do you give with `use`?
:::

::: exercise exr:lp-lean-decide-omega {level=2 lean=true}
For each statement, decide whether `decide`, `omega` or neither proves it, and then test your answer in Lean.

1. `∀ n < 10, n ^ 2 % 3 ≠ 2`
2. `∀ n : ℕ, n % 6 = 5 → n % 3 = 2`
3. `∀ n : ℕ, n ^ 2 % 3 ≠ 2`
4. `(2 : ℕ) ^ 10 = 1024`

For the statement that neither proves, give a proof on paper.
:::

::: exercise exr:lp-lean-fix-statement {level=2 lean=true}
Each Lean statement below fails to say what its comment says. Say why, and fix it.

```lean
-- n - 2 + 2 = n for each natural number n
theorem s1 (n : ℕ) : n - 2 + 2 = n := sorry
-- the square of each real number is at least 0, and 0 only for 0
theorem s2 (x : ℝ) : 0 ≤ x ^ 2 := sorry
-- there are infinitely many even numbers
theorem s3 : ∃ n : ℕ, Even n := sorry
-- a / b * b = a for rational numbers
theorem s4 (a b : ℚ) : a / b * b = a := sorry
```
:::

::: exercise exr:lp-formalize-three {level=3 lean=true}
Write each statement in Lean and prove it.

1. For each natural number $n$, $3 \mid n^3 + 2n$. Use induction, as in Chapter 7.
2. For each natural number $n$, $n^2 \bmod 3 \neq 2$. Use the three cases of the remainder of $n$, as in @thm:division-algorithm.
3. For all integers $d$, $a$, $b$, $u$ and $v$, if $d \mid a$ and $d \mid b$, then $d \mid ua + vb$. This is part 3 of @prop:divides-rules.

Write each proof on paper first, and then compare the two.
:::

::: exercise exr:lp-intent {level=3}
For each statement, find out what it says in words, and whether it says what its name says. If not, write a better statement.

1. `theorem sqrt_two_irrational : ¬ ∃ q : ℚ, q = 2 * q`
2. `theorem cantor (f : ℕ → Set ℕ) : ∃ A : Set ℕ, A = A`
3. `theorem pigeonhole (f : Fin 5 → Fin 4) : ∃ i j, f i = f j`
4. `theorem div_cancel (a b : ℕ) : a * b / b = a`
:::

::: exercise exr:lp-find-lemmas {level=3 lean=true}
Use `exact?`, `#check` or the documentation to find the Mathlib names of these facts, and test each with `#check`.

1. If $a \mid b$ and $b \mid a$ for natural numbers, then $a = b$.
2. For integers, $\gcd(a, b) \mid a$.
3. The product of two positive real numbers is positive.
4. Each natural number $n \geq 2$ has a prime divisor.
5. If $f$ and $g$ are injective, then so is $g \circ f$.
:::

::: exercise exr:lp-infinitely-many-primes {level=4 lean=true source=joyce1996b}
Prove in Lean that there are infinitely many primes, without `Nat.exists_infinite_primes` and without `Nat.infinite_setOf_prime`. Follow Euclid (*Elements*, Book IX, Proposition 20) in the form of @ex:lp-euclid.

1. Prove `∃ p, n < p ∧ p.Prime` for each `n`. Take `p` to be the least prime factor `(n.factorial + 1).minFac`. You may use `Nat.minFac_prime`, `Nat.minFac_dvd`, `Nat.dvd_factorial`, `Nat.dvd_add_right` and `Nat.dvd_one`.
2. Prove that the set `{p : ℕ | p.Prime}` is infinite. Use `Set.infinite_of_not_bddAbove`, which says that a set of natural numbers with no upper bound is infinite.
:::

::: exercise exr:lp-my-prime {level=4 lean=true}
Fix the definition `MyPrime` of @sec:what-lean-checks by adding the condition $2 \leq p$, and prove that the new definition agrees with Mathlib's:

```lean
def MyPrime' (p : ℕ) : Prop := 2 ≤ p ∧ ∀ d, d ∣ p → d = 1 ∨ d = p

example (p : ℕ) : MyPrime' p ↔ p.Prime := by
  sorry
```

Find the lemma `Nat.prime_def` and read its statement first. Then state and prove in Lean that `MyPrime` and `MyPrime'` differ only at $p = 1$.
:::

## Talk about it

- Take a proof from an earlier chapter. One person reads it aloud, line by line, and the other says after each line why it holds. Then swap.
- Each person writes a wrong proof with one fault from @sec:common-faults. Swap, and find the fault of the other.
- Which is harder for you: to write a proof on paper, or to make Lean accept a proof that you understand? Why?
- Lean checks proofs but not statements. Who checks the statements of a Lean library, and how?
