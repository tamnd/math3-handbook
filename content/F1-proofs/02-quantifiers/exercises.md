---
title: Exercises
---

::: exercise exr:quant-truth-values {level=1}
Give the truth value of each statement. For a true statement with $\exists$, give a witness. For a false statement with $\forall$, give a counterexample.

1. $\forall n \in \mathbb{N}, \; n^2 \ge 0$.
2. $\exists n \in \mathbb{N}, \; n + 5 = 2$.
3. $\exists x \in \mathbb{Z}, \; x + 5 = 2$.
4. $\forall x \in \mathbb{R}, \; x^2 + 1 > 0$.
5. $\forall n \in \mathbb{N}, \; n^2 + n$ is even.
6. $\exists x \in \mathbb{Q}, \; x^2 = \tfrac94$.
7. $\forall x \in \mathbb{R}, \; |x| = x$.
:::

::: exercise exr:quant-truth-sets {level=1}
The domain is the whole numbers from 1 to 12. Give the truth set of each predicate.

1. $x$ divides 12.
2. $x^2 > 50$.
3. $x$ is even and $x$ divides 12.
4. $x$ is odd or $x > 9$.
5. $x^2 - 7x + 12 = 0$.
6. If $x$ is even, then $x > 6$.
:::

::: exercise exr:quant-symbols {level=1}
Write each sentence in symbols. Say what the domain of each letter is.

1. Every integer is even or odd.
2. Some real number is equal to its own square.
3. No natural number is negative.
4. Each positive real number has a square root.
5. There is a smallest natural number.
6. Not every prime number is odd.
:::

::: exercise exr:quant-negate-words {level=1}
Negate each sentence. Write the negation in plain words, with the "not" as far in as it goes.

1. Every student in the room has a phone.
2. Some train leaves before 7 o'clock.
3. For each integer $n$, $n^2 \ge n$.
4. There is a real number $x$ with $x^2 = -1$.
5. Every even number greater than 2 is a sum of two primes.
6. On each day it rains somewhere in the country.
:::

::: exercise exr:quant-lean-read {level=1 lean=true}
Here are four lines of Lean.

```lean
example : ∃ n : ℕ, n + n = 10 := ⟨5, rfl⟩
example : ∀ n : ℕ, 0 + n = n := fun n => Nat.zero_add n
example (h : ∀ x : ℤ, x * 0 = 0) : (7 : ℤ) * 0 = 0 := h 7
example : ∃ n : ℕ, n * n = 10 := ⟨3, rfl⟩
```

1. Write the statement of each line in the symbols of this book.
2. In each line with $\exists$, name the witness. In the third line, say to which object the proof `h` is applied.
3. Lean rejects one line. Which one, and why can no other witness repair it?
:::

::: exercise exr:quant-nested-truth {level=2}
Give the truth value of each statement, with a reason: a witness, a rule for the Prover, or a winning move for the Doubter.

1. $\forall x \in \mathbb{N}, \; \exists y \in \mathbb{N}, \; y > x$.
2. $\exists x \in \mathbb{N}, \; \forall y \in \mathbb{N}, \; y \ge x$.
3. $\exists x \in \mathbb{Z}, \; \forall y \in \mathbb{Z}, \; y \ge x$.
4. $\forall x, y \in \mathbb{Q}, \; x < y \Rightarrow \exists z \in \mathbb{Q}, \; x < z < y$.
5. $\forall x \in \mathbb{Z}, \; \exists y \in \mathbb{Z}, \; x = 2y \vee x = 2y + 1$.
6. $\forall x \in \mathbb{Q}, \; x \ne 0 \Rightarrow \exists y \in \mathbb{Q}, \; xy = 1$.
7. $\forall x \in \mathbb{Z}, \; x \ne 0 \Rightarrow \exists y \in \mathbb{Z}, \; xy = 1$.
8. $\exists x \in \mathbb{R}, \; \forall y \in \mathbb{R}, \; xy = y$.
:::

::: exercise exr:quant-negate-nested {level=2}
Negate each statement in symbols, with the "not" pushed in to the end. Then decide which one is true, the statement or its negation.

1. $\forall x \in \mathbb{R}, \; \exists y \in \mathbb{R}, \; x + y = 1$.
2. $\exists M \in \mathbb{R}, \; \forall n \in \mathbb{N}, \; n \le M$.
3. $\forall \varepsilon > 0, \; \exists \delta > 0, \; \delta < \varepsilon$, over $\mathbb{R}$.
4. $\forall x \in \mathbb{Z}, \; x \text{ even} \Rightarrow \exists y \in \mathbb{Z}, \; x = 4y$.
:::

::: exercise exr:quant-condition {level=2}
The domain is $\mathbb{Z}$.

1. Write $\forall x > 0, \; x^2 > x$ without the short form, and decide whether it is true.
2. Write $\exists x < 0, \; x^2 = 4$ without the short form, and decide whether it is true.
3. Explain why $\exists x, \; x > 100 \Rightarrow x^2 < 0$ is true, although no integer $x > 100$ has $x^2 < 0$.
4. Explain why $\forall x, \; x > 0 \wedge x^2 > 0$ is false, although each integer $x > 0$ has $x^2 > 0$.
:::

::: exercise exr:quant-finite-domain {level=2}
The domain is the numbers 1, 2, 3, and $P(x, y)$ is "$x < y$".

1. Write $\forall x \, \exists y \, P(x, y)$ with "and" and "or" and the nine statements $P(a, b)$, with no quantifier. Is it true?
2. Do the same for $\exists y \, \forall x \, P(x, y)$.
3. Answer questions 1 and 2 again for the predicate "$x \le y$".
:::

::: exercise exr:quant-unique-proofs {level=2}
Prove or disprove each statement. For a proof, write the existence and the uniqueness apart.

1. $\exists! \, x \in \mathbb{R}, \; 3x - 7 = 2$.
2. $\exists! \, x \in \mathbb{R}, \; x^2 - 2x + 1 = 0$.
3. $\exists! \, x \in \mathbb{Z}, \; x^2 = x$.
4. $\exists! \, n \in \mathbb{N}, \; n + n = n$.
:::

::: exercise exr:quant-limit-game {level=2}
Play the limit game of @sec:nested-quantifiers as the Prover.

1. For $a_n = \frac{1}{n + 1}$ and $\varepsilon = 0.01$, find an index $N$ such that $|a_n| < \varepsilon$ for each $n \ge N$.
2. For $a_n = \frac{3}{n}$ and $\varepsilon = 0.01$, find such an $N$.
3. For $a_n = \frac3n$, give a rule that finds $N$ from an arbitrary $\varepsilon > 0$, and prove that it wins.
4. Now play as the Doubter. Show that $b_n = 1 + \frac1n$ does not tend to 0: give an $\varepsilon > 0$ for which each index $N$ loses.
:::

::: exercise exr:quant-lean-push-neg {level=2 lean=true}
Replace each `sorry` by a proof, and try your answer in the web editor. After `push_neg`, write the new goal down before you go on.

```lean
example : ¬ ∀ n : ℕ, n * n ≠ 16 := by
  push_neg
  sorry

example : ¬ ∃ n : ℕ, n + 1 = 0 := by
  push_neg
  sorry
```

Use a pair for a goal with `∃`, and the lines `intro n` and `omega` for a goal with `∀`.
:::

::: exercise exr:quant-distribute {level=3}
Let $P(x)$ and $Q(x)$ be predicates on a domain $D$.

1. Prove that $\forall x \, (P(x) \wedge Q(x))$ and $\forall x \, P(x) \wedge \forall x \, Q(x)$ have the same truth value.
2. Prove that $\exists x \, (P(x) \vee Q(x))$ and $\exists x \, P(x) \vee \exists x \, Q(x)$ have the same truth value.
3. Show that $\forall x \, (P(x) \vee Q(x))$ and $\forall x \, P(x) \vee \forall x \, Q(x)$ can have different truth values. Which of the two implies the other?
4. Do the same for $\exists x \, (P(x) \wedge Q(x))$ and $\exists x \, P(x) \wedge \exists x \, Q(x)$.
:::

::: exercise exr:quant-unique-forms {level=3}
Let $P(x)$ be a predicate. Prove that the statement of @def:unique-existence,
$$ \exists x \, \bigl( P(x) \wedge \forall y \, (P(y) \Rightarrow y = x) \bigr) , $$
has the same truth value as the second form of @sec:unique-existence,
$$ \exists x \, P(x) \; \wedge \; \forall b \, \forall c \, \bigl( P(b) \wedge P(c) \Rightarrow b = c \bigr) . $$
:::

::: exercise exr:quant-bounded {level=3}
A function $f$ from $\mathbb{R}$ to $\mathbb{R}$ is bounded when $\exists M \in \mathbb{R}, \; \forall x \in \mathbb{R}, \; |f(x)| \le M$.

1. Show that $\forall x \in \mathbb{R}, \; \exists M \in \mathbb{R}, \; |f(x)| \le M$ is true for each function $f$. Why does this not make each function bounded?
2. Write the negation of "$f$ is bounded" in symbols and in words.
3. Prove that $f(x) = x^2$ is not bounded.
4. Prove that $f(x) = \frac{1}{1 + x^2}$ is bounded.
:::

::: exercise exr:quant-unique-numbers {level=3}
Prove each statement of unique existence about the real numbers.

1. There is exactly one real number $e$ with $e \cdot x = x$ for each real number $x$.
2. For each real number $a$ there is exactly one real number $b$ with $a + b = 0$.
3. For each $a \ne 0$ and all $b$ and $c$, there is exactly one real number $x$ with $ax + b = c$.
4. Write the statement of item 2 in symbols. Is it still true when $\forall a$ and $\exists! \, b$ change places?
:::

::: exercise exr:quant-prenex {level=4 source=enderton2001}
A formula is in prenex form when all its quantifiers stand at the front, as in $\forall x \, \exists y \, (P(x) \Rightarrow Q(y))$. Let $P(x)$ be a predicate on a domain $D$ that has at least one object, and let $S$ be a statement in which the letter $x$ does not occur.

1. Prove that $\forall x \, P(x) \wedge S$ and $\forall x \, (P(x) \wedge S)$ have the same truth value, and that the same holds with $\exists$ and with $\vee$.
2. Prove that $(\forall x \, P(x)) \Rightarrow S$ and $\exists x \, (P(x) \Rightarrow S)$ have the same truth value. Where do you need that $D$ is not empty?
3. Find a prenex form of $\forall x \, P(x) \Rightarrow \exists y \, Q(y)$.
4. Explain why each formula built from predicates with $\neg$, $\wedge$, $\vee$, $\Rightarrow$ and quantifiers has an equivalent formula in prenex form.

The prenex form is a standard step in mathematical logic [@enderton2001, Chapter 2].
:::

## Talk about it

- Explain to a friend the difference between the manager and the cleaner of the opening. Find another pair of everyday sentences that differ only in the order of "each" and "some".
- Collect three definitions from your school books, such as "a number is even" or "a triangle is isosceles". Which quantifiers do they hide?
- Play the limit game with a partner for $a_n = \frac1n$ and for $b_n = (-1)^n$. Who wins each game, and how does the winner decide?
- "All that glitters is not gold." Discuss what the proverb means and what its words say, and write both in symbols.
- Discuss with a partner why "for all $x$" over the empty domain is true. Does this match the vacuous truth of an implication with a false hypothesis from Chapter 1?
