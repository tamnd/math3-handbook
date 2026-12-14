---
title: Solutions
---

## Check yourself

::: answer chk:quant-predicates
1. On $\mathbb{N}$: 0, 1, 2, 3. On $\mathbb{Z}$: $-3, -2, -1, 0, 1, 2, 3$.
2. $P(x) \wedge Q(x)$: 6, 8, 10. The implication $P(x) \Rightarrow Q(x)$ is false only when $x$ is even and $x \le 4$, that is, for 2 and 4. So its truth set is 1, 3, 5, 6, 7, 8, 9, 10.
3. Yes. It gives a statement for each pair of real numbers, and each such statement is true. So the truth set is made of all the pairs.
:::

::: answer chk:quant-for-all-exists
1. (a) True: $n + 1 > n$ for each $n$. (b) False: $1^2 = 1$ and $2^2 = 4$, and the squares of the other integers are 0 or at least 4. (c) False: for $x = \tfrac12$ we get $x^3 = \tfrac18 < \tfrac12$. (d) True, with the witness $x = \tfrac23$.
2. $P(1) \vee P(2) \vee P(3) \vee P(4)$, where $P(x)$ is "$x^2 = x + 2$". The statements are $1 = 3$, $4 = 4$, $9 = 5$ and $16 = 6$. The second is true, so the "or" is true, with the witness 2.
3. $\forall n \in \mathbb{Z}, \; n \text{ odd} \Rightarrow n^2 \text{ odd}$.
4. The letter $y$ is bound, and $x$ is not. The sentence says $x + y > y$ for each real $y$, that is, $x > 0$. So it is true exactly for the real numbers $x > 0$.
:::

::: answer chk:quant-negation
1. (a) $\exists x \in \mathbb{R}, \; x^2 \le 0$. (b) $\forall n \in \mathbb{N}, \; n^2 \ne 2n$. (c) $\exists x > 0, \; \forall y > 0, \; y \ge x$.
2. (a) The negation is true, with the witness $x = 0$. (b) The statement is true, with the witness $n = 2$ (or $n = 0$). (c) The statement is true: for $x > 0$ the Prover answers $y = \tfrac{x}{2}$.
3. "Some student in the class has read no book by Tolstoy."
:::

::: answer chk:quant-nested
1. (a) True, with the witness $x = 0$. (b) False: for $y = 0$ there is no natural number $x < 0$. (c) True: the Prover answers $y = x^2$. (d) False: one $y$ cannot be equal to $0^2$ and to $1^2$.
2. We need $\tfrac1n < 0.003$, that is, $n > 333.3\ldots$ So $N = 334$ wins.
3. $\exists x \in \mathbb{R}, \; \forall y \in \mathbb{R}, \; y^2 \ne x$. The negation is true: $x = -1$ is a witness, because no square of a real number is negative.
:::

::: answer chk:quant-unique
1. Existence: $5 \cdot 3 - 2 = 13$. Uniqueness: if $5b - 2 = 13$ and $5c - 2 = 13$, then $5b = 5c$, so $b = c$.
2. The first is true: 0 is the only integer with $x^2 < 1$. The second is false: $-1$, 0 and 1 all have $x^2 < 2$.
3. Either no natural number $n$ has $P(n)$, or there are two different natural numbers that both have $P$.
:::

::: answer chk:quant-lean
1. $\forall x \in \mathbb{Z}, \; \exists y \in \mathbb{Z}, \; y > x$. It is true: the Prover answers $y = x + 1$.
2. The witness is 4.
3. `∀ n, ∃ m, n < m`.
:::

## Exercises

::: solution exr:quant-truth-values
1. True: a square is never negative.
2. False: $n + 5 \ge 5 > 2$ for each natural number $n$.
3. True, with the witness $x = -3$.
4. True: $x^2 \ge 0$, so $x^2 + 1 \ge 1 > 0$.
5. True: $n^2 + n = n(n + 1)$, and one of two consecutive numbers is even.
6. True, with the witness $x = \tfrac32$.
7. False, with the counterexample $x = -1$: $|-1| = 1 \ne -1$.
:::

::: solution exr:quant-truth-sets
1. 1, 2, 3, 4, 6, 12.
2. 8, 9, 10, 11, 12, since $7^2 = 49$ and $8^2 = 64$.
3. 2, 4, 6, 12.
4. 1, 3, 5, 7, 9, 10, 11, 12.
5. 3, 4, since $x^2 - 7x + 12 = (x - 3)(x - 4)$.
6. The implication is false only for the even numbers $x \le 6$, that is, 2, 4 and 6. So the truth set is 1, 3, 5, 7, 8, 9, 10, 11, 12.
:::

::: solution exr:quant-symbols
1. $\forall n \in \mathbb{Z}, \; n \text{ even} \vee n \text{ odd}$.
2. $\exists x \in \mathbb{R}, \; x^2 = x$.
3. $\neg \exists n \in \mathbb{N}, \; n < 0$, or in the same meaning $\forall n \in \mathbb{N}, \; n \ge 0$.
4. $\forall x \in \mathbb{R}, \; x > 0 \Rightarrow \exists y \in \mathbb{R}, \; y^2 = x$.
5. $\exists m \in \mathbb{N}, \; \forall n \in \mathbb{N}, \; m \le n$.
6. $\neg \forall p \in \mathbb{N}, \; p \text{ prime} \Rightarrow p \text{ odd}$.
:::

::: solution exr:quant-negate-words
1. Some student in the room has no phone.
2. Each train leaves at 7 o'clock or later.
3. There is an integer $n$ with $n^2 < n$. (This negation is false: the statement is true.)
4. For each real number $x$, $x^2 \ne -1$.
5. Some even number greater than 2 is not a sum of two primes.
6. There is a day on which it rains nowhere in the country.
:::

::: solution exr:quant-lean-read
1. The four statements are $\exists n \in \mathbb{N}, \; n + n = 10$; $\forall n \in \mathbb{N}, \; 0 + n = n$; the statement $7 \cdot 0 = 0$ in $\mathbb{Z}$, under the hypothesis $\forall x \in \mathbb{Z}, \; x \cdot 0 = 0$; and $\exists n \in \mathbb{N}, \; n \cdot n = 10$.
2. The witness of the first line is 5. In the third line, `h` is applied to the integer 7. The witness of the last line is 3.
3. Lean rejects the last line, because $3 \cdot 3 = 9 \ne 10$. No other witness works: $3^2 = 9 < 10 < 16 = 4^2$, so no natural number has the square 10, and the statement is false.
:::

::: solution exr:quant-nested-truth
1. True. The Prover answers $y = x + 1$.
2. True, with the witness $x = 0$: each natural number is at least 0.
3. False. For each $x$ the Doubter answers $y = x - 1$, and $x - 1 \ge x$ is false.
4. True. For $x < y$ the Prover answers $z = \frac{x + y}{2}$, which is rational and lies between $x$ and $y$.
5. True. If $x$ is even, $x = 2y$ for an integer $y$. If $x$ is odd, $x - 1$ is even, so $x = 2y + 1$ for an integer $y$.
6. True. For $x \ne 0$ the Prover answers $y = \frac1x$, which is rational.
7. False. The Doubter chooses $x = 2$. Then $xy = 2y$ is even for each integer $y$, so $xy \ne 1$.
8. True, with the witness $x = 1$: $1 \cdot y = y$ for each $y$.
:::

::: solution exr:quant-negate-nested
1. $\exists x \in \mathbb{R}, \; \forall y \in \mathbb{R}, \; x + y \ne 1$. The statement is true: the Prover answers $y = 1 - x$.
2. $\forall M \in \mathbb{R}, \; \exists n \in \mathbb{N}, \; n > M$. The negation is true: for each $M$ there is a natural number larger than $M$. So the natural numbers have no upper bound.
3. $\exists \varepsilon > 0, \; \forall \delta > 0, \; \delta \ge \varepsilon$. The statement is true: the Prover answers $\delta = \frac{\varepsilon}{2}$.
4. $\exists x \in \mathbb{Z}, \; x \text{ even} \wedge \forall y \in \mathbb{Z}, \; x \ne 4y$. The negation is true, with the witness $x = 2$: it is even, and $4y = 2$ has no integer solution.
:::

::: solution exr:quant-condition
1. $\forall x, \; x > 0 \Rightarrow x^2 > x$. False, with the counterexample $x = 1$: $1 > 0$, but $1^2 = 1$ is not greater than 1.
2. $\exists x, \; x < 0 \wedge x^2 = 4$. True, with the witness $x = -2$.
3. Take $x = 0$. The hypothesis $0 > 100$ is false, so the implication is true, and 0 is a witness. The statement uses the wrong connective for "some $x > 100$ has $x^2 < 0$", which is $\exists x, \; x > 100 \wedge x^2 < 0$ and is false.
4. For $x = 0$ the part $x > 0$ is false, so the "and" is false, and 0 is a counterexample. The statement says that each integer is positive. The intended statement is $\forall x, \; x > 0 \Rightarrow x^2 > 0$, which is true.
:::

::: solution exr:quant-finite-domain
1. $\bigl(P(1,1) \vee P(1,2) \vee P(1,3)\bigr) \wedge \bigl(P(2,1) \vee P(2,2) \vee P(2,3)\bigr) \wedge \bigl(P(3,1) \vee P(3,2) \vee P(3,3)\bigr)$. The third part is false, since no $y$ in the domain is greater than 3. So the statement is false.
2. $\bigl(P(1,1) \wedge P(2,1) \wedge P(3,1)\bigr) \vee \bigl(P(1,2) \wedge P(2,2) \wedge P(3,2)\bigr) \vee \bigl(P(1,3) \wedge P(2,3) \wedge P(3,3)\bigr)$. Each part has a false statement, $P(1,1)$, $P(2,2)$ and $P(3,3)$, so the statement is false.
3. For "$x \le y$" both statements are true. In question 2 the last part is true, since $1 \le 3$, $2 \le 3$ and $3 \le 3$. By @prop:exists-forall-implies-forall-exists, the statement of question 1 is then true too, and here $y = 3$ serves each $x$.
:::

::: solution exr:quant-unique-proofs
1. True. Existence: $3 \cdot 3 - 7 = 2$. Uniqueness: if $3b - 7 = 2$ and $3c - 7 = 2$, then $3b = 3c$, so $b = c$.
2. True. Existence: $1 - 2 + 1 = 0$. Uniqueness: $x^2 - 2x + 1 = (x - 1)^2$, and a square is 0 only when the number is 0. So each solution has $x - 1 = 0$, that is, $x = 1$.
3. False: 0 and 1 are two different solutions.
4. True. Existence: $0 + 0 = 0$. Uniqueness: $n + n = n$ gives $n = 0$ when you subtract $n$ from both sides. So each solution is 0.
:::

::: solution exr:quant-limit-game
1. We need $\frac{1}{n + 1} < 0.01$, that is, $n + 1 > 100$. So $N = 100$ wins.
2. We need $\frac3n < 0.01$, that is, $n > 300$. So $N = 301$ wins.
3. Rule: choose a natural number $N > \frac{3}{\varepsilon}$. Then for each $n \ge N$ we get $n > \frac3\varepsilon$, so $\frac3n < \varepsilon$, and $|a_n - 0| < \varepsilon$.
4. The Doubter chooses $\varepsilon = 1$. For each index $N$, the Doubter answers $n = N$ (or $n = 1$ when $N = 0$). Then $|b_n| = 1 + \frac1n > 1$, so $|b_n| < 1$ fails. So the statement "$b_n$ tends to 0" is false.
:::

::: solution exr:quant-lean-push-neg
After `push_neg` the first goal is `∃ n, n * n = 16`. A proof is the pair `⟨4, rfl⟩`. The second goal is `∀ n, n + 1 ≠ 0`, and the lines `intro n` and `omega` prove it.

```lean
example : ¬ ∀ n : ℕ, n * n ≠ 16 := by
  push_neg
  exact ⟨4, rfl⟩

example : ¬ ∃ n : ℕ, n + 1 = 0 := by
  push_neg
  intro n
  omega
```
:::

::: hint exr:quant-distribute
For parts 1 and 2, show that each side is false exactly when the other is false. For part 3, take the integers, $P(x)$ "$x$ is even" and $Q(x)$ "$x$ is odd". For part 4, use the same predicates. In each pair the statement about $\forall P \vee \forall Q$, or about $\exists (P \wedge Q)$, implies the other one.
:::

::: hint exr:quant-unique-forms
From the first form to the second: the witness $x$ gives existence, and two objects $b$ and $c$ with the property are both equal to $x$. From the second to the first: take the witness $x$ of the first part, and apply the second part to $b = y$ and $c = x$.
:::

::: hint exr:quant-bounded
1. For each $x$ the Prover may choose $M = |f(x)|$, which depends on $x$. In "$f$ is bounded", one $M$ must serve all $x$. Compare the manager and the cleaner.
2. $\forall M, \; \exists x, \; |f(x)| > M$: no number bounds all the values.
3. For a given $M$, try $x = |M| + 1$.
4. $1 + x^2 \ge 1$.
:::

::: hint exr:quant-unique-numbers
1. Existence: $e = 1$. Uniqueness: if $e$ and $e'$ both work, put $x = 1$ in the property of $e$, and compare $e \cdot 1$ with the property of $e'$. Or put $x = e'$ in one and $x = e$ in the other.
2. Existence: $b = -a$. Uniqueness: if $a + b = 0$ and $a + b' = 0$, subtract.
3. Existence: $x = \frac{c - b}{a}$. Uniqueness: as in @ex:quant-unique-linear.
4. $\forall a \in \mathbb{R}, \; \exists! \, b \in \mathbb{R}, \; a + b = 0$. With the order changed, one $b$ would have to serve each $a$.
:::

::: hint exr:quant-prenex
1. If $S$ is true, both sides say $\forall x \, P(x)$. If $S$ is false, the left side is false. The right side is false too, because $D$ has an object $a$, and $P(a) \wedge S$ is false. The domain that is not empty matters for $\forall$ with $\wedge$ and for $\exists$ with $\vee$.
2. Use $A \Rightarrow S \equiv \neg A \vee S$ and the swap rule. On the empty domain, the left side is $S$ and the right side is false.
3. $\exists x \, \exists y \, (P(x) \Rightarrow Q(y))$, with a domain that is not empty.
4. Build the formula step by step. At each step, rename the bound letters so that no two quantifiers share a letter, and move the quantifiers out with the rules of parts 1 and 2 and the swap rule.
:::
