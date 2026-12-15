---
title: Exercises
---

::: exercise exr:pf-parity-facts {level=1}
Let $m$ and $n$ be integers. Prove each statement from @def:even and @def:odd.

1. If $m$ is even, then $mn$ is even.
2. If $m$ is even and $n$ is odd, then $m + n$ is odd.
3. If $n$ is odd, then $n + 1$ is even.
4. If $m$ and $n$ are odd, then $m - n$ is even.
5. If $n$ is even, then $-n$ is even.
:::

::: exercise exr:pf-odd-square {level=1}
Prove directly, without @prop:pf-odd-product, that the square of an odd integer is odd. Then prove that $n^2 + 3n$ is even for each odd integer $n$.
:::

::: exercise exr:sum-of-two-evens {level=1 lean=true}
Show that the sum of two even integers is even. First write the proof on paper. Then complete the Lean proof below. Use the first listing of @sec:proofs-in-lean as a model.

```lean
example : ∀ m n : ℤ, Even m → Even n → Even (m + n) := by
  intro m n hm hn
  sorry
```

Recall that Mathlib writes `Even m` as "there is an `r` with `m = r + r`".
:::

::: exercise exr:pf-write-contrapositive {level=1}
Write the contrapositive of each statement. Then say which of the two forms is easier to prove, and prove it.

1. If $n^2$ is odd, then $n$ is odd.
2. If $3n + 1$ is even, then $n$ is odd.
3. Let $x$ be a real number. If $x^2 + x < 0$, then $x < 0$.
:::

::: exercise exr:pf-find-counterexamples {level=1}
Give a counterexample to each statement.

1. For each natural number $n$, the number $2^n + 1$ is prime.
2. For all integers $a$ and $b$, if $a$ divides $b^2$, then $a$ divides $b$.
3. For each real number $x > 0$, $\frac1x \le x$.
4. Each even number greater than 2 is a sum of two different primes.
:::

::: exercise exr:pf-lean-change-line {level=1 lean=true}
Here is the first listing of @sec:proofs-in-lean.

```lean
example : ∀ m n : ℤ, Odd m → Odd n → Even (m + n) := by
  intro m n hm hn
  rcases hm with ⟨k, hk⟩
  rcases hn with ⟨l, hl⟩
  exact ⟨k + l + 1, by omega⟩
```

Change the statement and one other line so that the proof shows:

1. the difference $m - n$ of two odd integers is even;
2. the number $m + n + 4$ is even when $m$ and $n$ are odd.
:::

::: exercise exr:pf-sqrt-three {level=2}
Prove that there is no rational number $x$ with $x^2 = 3$. First prove that if $n^2$ is a multiple of 3, then $n$ is a multiple of 3. Use the contrapositive and the cases $n = 3k + 1$ and $n = 3k + 2$.
:::

::: exercise exr:pf-sqrt-six {level=2}
Prove that there is no rational number $x$ with $x^2 = 6$.
:::

::: exercise exr:pf-two-and-three {level=2}
Prove that there are no positive integers $a$ and $b$ with $2^a = 3^b$.
:::

::: exercise exr:pf-squares-mod-three {level=2}
Prove that the square of each integer has the form $3j$ or $3j + 1$ for an integer $j$. Deduce that no integer of the form $3j + 2$ is a square.
:::

::: exercise exr:pf-fourth-powers {level=2}
Prove that the fourth power $n^4$ of an integer $n$ ends in the digit 0, 1, 5 or 6. Use a proof by exhaustion, as in @ex:pf-last-digit.
:::

::: exercise exr:pf-find-the-error {level=2}
Each "proof" has an error. Find it, and say whether the claim is true.

1. Claim: the product of two odd integers is a square. Proof: let $m = 2k + 1$ and $n = 2k + 1$. Then $mn = (2k + 1)^2$, which is a square.
2. Claim: if $n^2$ is a multiple of 4, then $n$ is a multiple of 4. Proof: if $n = 4k$, then $n^2 = 16k^2 = 4(4k^2)$.
3. Claim: for each integer $n$, $n^2 \ge n$. Proof: for $n = 0, 1, 2, 3$ we get $0 \ge 0$, $1 \ge 1$, $4 \ge 2$ and $9 \ge 3$.
:::

::: exercise exr:pf-lean-parity {level=2 lean=true}
Complete each Lean proof. Use `rcases` to take a hypothesis apart, `exact` with a witness, and `omega` or `ring` for the equation.

```lean
example (n : ℤ) (h : Odd n) : Odd (n + 2) := by
  sorry

example (n : ℤ) (h : Even n) : Even (n * n) := by
  sorry

example (n : ℤ) : Odd (2 * n + 7) := by
  sorry
```
:::

::: exercise exr:pf-sqrt2-plus-sqrt3 {level=3}
Prove that $\sqrt2 + \sqrt3$ is irrational. You may use @thm:no-rational-square-two and @exr:pf-sqrt-six.
:::

::: exercise exr:pf-four-consecutive {level=3}
Prove that the product of four consecutive integers plus one is a square: $n(n + 1)(n + 2)(n + 3) + 1$ is a square for each integer $n$. Find the square for $n = 1, 2, 3$ first.
:::

::: exercise exr:pf-sum-of-two-squares {level=3}
Prove that no integer of the form $4j + 3$ is a sum of two squares of integers.
:::

::: exercise exr:pf-primes-six {level=3}
Prove that each prime number greater than 3 has the form $6k + 1$ or $6k + 5$ for an integer $k$. Is the converse true?
:::

::: exercise exr:pf-irrational-power {level=4 source=jarden1953}
Prove that there are irrational numbers $a$ and $b$ such that $a^b$ is rational. Consider the number $\sqrt2^{\sqrt2}$. It is rational or it is irrational. In each case, find $a$ and $b$.

Then explain why the proof does not tell you which of the two cases holds. A proof of this kind shows that an object exists without giving it.
:::

## Talk about it

- Explain to a friend why a million checks do not prove that the sum of two odd numbers is even, but the dots of the opening do.
- Find a statement from a school book that you could prove both directly and by contrapositive. Which proof do you prefer, and why?
- Some mathematicians accept a proof of existence only when it gives the object. Discuss @exr:pf-irrational-power from this point of view.
- Proof by exhaustion with a computer can have millions of cases. Would you trust such a proof? What would you want to check?
- Discuss with a partner: what is the difference between a statement that has no known proof and a statement that is false?
