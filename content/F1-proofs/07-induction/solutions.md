---
title: Solutions
---

## Check yourself

::: answer chk:ind-principle
1. $S$ is the set of the $n \in \mathbb{N}$ for which $P(n)$ is true. Property 4 of @def:natural-numbers, the induction axiom, shows $S = \mathbb{N}$.
2. Base case: $3^0 = 1 \geq 1$. Step: if $3^k \geq 2k + 1$, then $3^{k+1} = 3 \cdot 3^k \geq 6k + 3 \geq 2k + 3 = 2(k + 1) + 1$.
3. For each $n \geq 5$, by @cor:ind-start-at-m. It proves nothing about $P(0), \dots, P(4)$.
:::

::: answer chk:ind-proofs
1. With $r = 3$ and $n = 6$: $(3^7 - 1)/2 = 2186 / 2 = 1093$.
2. Base case: $2 = 1 \cdot 2$. Step: $k(k + 1) + 2(k + 1) = (k + 1)(k + 2)$. Without induction: $2 + 4 + \dots + 2n = 2(1 + 2 + \dots + n) = n(n + 1)$.
3. In the step it multiplies the inequality $(1 + x)^k \geq 1 + kx$ by $1 + x$, which needs $1 + x \geq 0$.
4. $16 = 2^4$, so $(4^4 - 1)/3 = 255/3 = 85$ trominoes.
:::

::: answer chk:ind-strong
1. The inductive step, where $Q(k)$ gives $P(0), \dots, P(k)$, and the second assumption turns them into $P(k + 1)$.
2. From 8 on: $8 = 3 + 5$, $9 = 3 + 3 + 3$, $10 = 5 + 5$, and $7$ is not possible. The step adds a 3-cent stamp to $k - 2$, so it reaches back 3 places, and the proof needs three base cases, 8, 9 and 10.
3. The step uses $2^{k-1} = 1$, the claim for $k - 1$. For $k = 0$ this is the claim for $-1$, which is outside the range of the induction hypothesis. So the step proves nothing for $k = 0$, and indeed $2^1 = 2 \neq 1$. For $k \geq 1$ the step is correct, but the chain breaks at the first link.
:::

::: answer chk:ind-well-ordering
1. 10, since $2^9 = 512$ and $2^{10} = 1024$.
2. No: for $x > 0$ the number $x/2$ is a smaller element. Yes: 0 is the least element of $\{x \in \mathbb{R} : x \geq 0\}$.
3. With $a = 7$ and $b = 5$: $b' = 2$ and $2b - a = 3$. The proof needs $b'\sqrt{2} = 2b - a$, which used $a^2 = 2b^2$. Here $49 \neq 50$, so $7/5$ is not $\sqrt{2}$, and $2\sqrt{2} \neq 3$.
:::

::: answer chk:ind-recursion
1. $1 + 8 + 27 + 64 = 100$ and $1 \cdot 3 \cdot 5 \cdot 7 = 105$.
2. 0, the empty sum: there is no $i$ with $5 \leq i \leq 4$.
3. $F_{11} = 89$ and $F_{12} = 144$. For $n = 6$: $1 + 1 + 4 + 9 + 25 + 64 = 104 = 8 \cdot 13 = F_6 F_7$.
4. $2F_{11} - 1 = 177$.
:::

::: answer chk:ind-binomial
1. $1, 8, 28, 56, 70, 56, 28, 8, 1$.
2. $\binom{10}{3} = 10!/(3! \, 7!) = (10 \cdot 9 \cdot 8)/6 = 120$, and $\binom{7}{9} = 0$, since $9 > 7$.
3. $x^4 + 8x^3 + 24x^2 + 32x + 16$.
4. $\binom{6}{3} = 20$ subsets with 3 elements, and $2^6 = 64$ subsets in all.
:::

::: answer chk:ind-lean
1. The goal `zero`, which is `P 0`, and the goal `succ k ih`, which is `P (k + 1)` with the hypothesis `ih : P k`.
2. `k * (k + 1) + 2 * (k + 1) = (k + 1) * (k + 1 + 1)`.
3. Division in `ℕ` rounds down, so the form with $/2$ is harder to work with. The form $2 \cdot \operatorname{sumTo}(n) = n(n + 1)$ uses only addition and multiplication, and `ring` handles it.
:::

## Exercises

::: solution exr:ind-closed-sums
1. Base: $1 = 1 \cdot 2 \cdot 3 / 6$. Step: $\frac{k(k+1)(2k+1)}{6} + (k + 1)^2 = \frac{(k + 1)(2k^2 + k + 6k + 6)}{6} = \frac{(k + 1)(k + 2)(2k + 3)}{6}$.
2. Base: $1 = 1^2$. Step: $\frac{k^2 (k + 1)^2}{4} + (k + 1)^3 = \frac{(k + 1)^2 (k^2 + 4k + 4)}{4} = \left( \frac{(k + 1)(k + 2)}{2} \right)^2$.
3. Base: $2 = 1 \cdot 2 \cdot 3 / 3$. Step: $\frac{k(k + 1)(k + 2)}{3} + (k + 1)(k + 2) = \frac{(k + 1)(k + 2)(k + 3)}{3}$.
:::

::: solution exr:ind-telescoping
The values are $\tfrac12, \tfrac23, \tfrac34, \tfrac45$, so the guess is $\frac{n}{n + 1}$. Base: $\frac{1}{1 \cdot 2} = \frac12$. Step: $\frac{k}{k + 1} + \frac{1}{(k + 1)(k + 2)} = \frac{k(k + 2) + 1}{(k + 1)(k + 2)} = \frac{(k + 1)^2}{(k + 1)(k + 2)} = \frac{k + 1}{k + 2}$.
:::

::: solution exr:ind-divisibility
1. Base: $6^0 - 1 = 0$. Step: if $6^k - 1 = 5m$, then $6^{k+1} - 1 = 6(6^k - 1) + 5 = 5(6m + 1)$.
2. Base: $10^0 - 1 = 0$. Step: if $10^k - 1 = 9m$, then $10^{k+1} - 1 = 10(10^k - 1) + 9 = 9(10m + 1)$.
3. Base: $0^3 - 0 = 0$. Step: $(k + 1)^3 - (k + 1) = (k^3 - k) + 3k^2 + 3k = (k^3 - k) + 3k(k + 1)$. The first term is a multiple of 6 by the hypothesis. Since $k(k + 1)$ is even, $3k(k + 1)$ is a multiple of 6.
:::

::: solution exr:ind-compute-notation
1. $1 + 3 + 5 + 7 + 9 = 25$, $1 + 2 + 4 + 8 + 16 = 31$, and $2^5 = 32$.
2. The values are $\tfrac12, \tfrac13, \tfrac14, \tfrac15$, so the guess is $\frac1n$. Base: $1 - \frac12 = \frac12$. Step: $\frac{1}{k} \left(1 - \frac{1}{k + 1}\right) = \frac{1}{k} \cdot \frac{k}{k + 1} = \frac{1}{k + 1}$.
3. $7!/5! = 7 \cdot 6 = 42$, and $10!/(8! \, 2!) = (10 \cdot 9)/2 = 45$.
:::

::: solution exr:ind-pascal-rows
1. Row 8: $1, 8, 28, 56, 70, 56, 28, 8, 1$. Row 9: $1, 9, 36, 84, 126, 126, 84, 36, 9, 1$. Row 10: $1, 10, 45, 120, 210, 252, 210, 120, 45, 10, 1$. And $\binom{10}{4} = (10 \cdot 9 \cdot 8 \cdot 7)/24 = 210$.
2. With $a = 2x$ and $b = -1$: $32x^5 - 80x^4 + 80x^3 - 40x^2 + 10x - 1$.
3. $\binom{12}{3} = 220$.
:::

::: solution exr:ind-two-pow-square
1. For $n = 0$ and $n = 1$ ($1 > 0$ and $2 > 1$), and not for $n = 2, 3, 4$ ($4 = 4$, $8 < 9$, $16 = 16$). For $n = 5$ and $n = 6$ it holds: $32 > 25$ and $64 > 36$.
2. First, for $k \geq 5$: $k^2 \geq 5k = 2k + 3k > 2k + 1$. Now induction from 5. Base: $32 > 25$. Step: if $2^k > k^2$ with $k \geq 5$, then $2^{k+1} = 2 \cdot 2^k > 2k^2 = k^2 + k^2 > k^2 + 2k + 1 = (k + 1)^2$.
:::

::: solution exr:ind-bernoulli-more
1. Base: both sides are 1. Step: since $1 + x > 0$,
$(1 + x)^{k+1} \geq \left(1 + kx + \tfrac{k(k-1)}{2} x^2\right)(1 + x) \geq 1 + (k + 1)x + \left(\tfrac{k(k-1)}{2} + k\right) x^2 = 1 + (k + 1)x + \tfrac{(k+1)k}{2} x^2$, where we drop the term $\tfrac{k(k-1)}{2} x^3 \geq 0$.
2. Put $x = -\frac{1}{2n} \geq -1$ in @prop:bernoulli-inequality: $\left(1 - \frac{1}{2n}\right)^n \geq 1 - \frac{n}{2n} = \frac12$.
3. Put $x = 1$ in part 1: $2^n \geq 1 + n + \frac{n(n - 1)}{2} = 1 + \frac{n}{2} + \frac{n^2}{2} > \frac{n^2}{4}$.
:::

::: solution exr:ind-power-laws
1. Fix $m$. Base: $x^{m+0} = x^m = x^m \cdot 1 = x^m x^0$. Step: $x^{m+k+1} = x^{m+k} x = x^m x^k x = x^m x^{k+1}$, by the definition, the hypothesis and associativity.
2. Base: $(x^m)^0 = 1 = x^0$. Step: $(x^m)^{k+1} = (x^m)^k x^m = x^{mk} x^m = x^{mk + m} = x^{m(k+1)}$, by part 1.
3. Base: $1 = 1 \cdot 1$. Step: $(xy)^{k+1} = (xy)^k (xy) = x^k y^k x y = x^{k+1} y^{k+1}$, by commutativity.
:::

::: solution exr:ind-sqrt-three
Assume $\sqrt{3}$ is rational, so the set $D$ of $b \geq 1$ with $b\sqrt{3} \in \mathbb{N}$ is not empty. Let $b$ be its least element and $a = b\sqrt{3}$, so $a^2 = 3b^2$. Since $1 < \sqrt{3} < 2$, we get $b < a < 2b$, so $b' = a - b$ has $0 < b' < b$. Then $b'\sqrt{3} = a\sqrt{3} - b\sqrt{3} = \frac{a^2}{b} - a = 3b - a$, which is a natural number, positive since $a < 2b$. So $b' \in D$ and $b' < b$, a contradiction. The bound $1 < \sqrt{3}$ gives $b' > 0$, and $\sqrt{3} < 2$ gives $b' < b$.
:::

::: solution exr:ind-hockey-stick
Base $n = k$: $\binom{k}{k} = 1 = \binom{k+1}{k+1}$, by @lem:ind-choose-edge. Step: $\sum_{i=k}^{n+1} \binom{i}{k} = \binom{n+1}{k+1} + \binom{n+1}{k} = \binom{n+2}{k+1}$, by Pascal's rule. For $k = 2$ and $n = 6$: $1 + 3 + 6 + 10 + 15 = 35 = \binom{7}{3}$. The entries run down a diagonal of the triangle, and the sum sits one step off the end of the diagonal, so the marks form the shape of a hockey stick.
:::

::: solution exr:ind-find-flaw
The step uses $a - 1$ and $b - 1$, which are natural numbers only if $a \geq 1$ and $b \geq 1$. For $k = 0$ and $(a, b) = (1, 0)$, we have $\max(a, b) = 1$, but $b - 1$ is not in $\mathbb{N}$, so $P(0)$ cannot be applied. The step $P(0) \Rightarrow P(1)$ fails, and $P(1)$ is false.
:::

::: solution exr:ind-lean-even-sum
The proof of `odd_sum` works without change:

```lean
theorem even_sum (n : ℕ) :
    ∑ i ∈ Finset.range n, (2 * i + 2) = n * (n + 1) := by
  induction n with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, ih]
    ring
```

In the step, `ring` closes the goal `k * (k + 1) + (2 * k + 2) = (k + 1) * (k + 1 + 1)`.
:::

::: solution exr:ind-fib-calls-compute
1. The counts are $1, 1, 3, 5, 9, 15, 25, \dots$, and the count for $n = 30$ is 2692537, which is $2F_{31} - 1$. The test file `examples/F1/recursion/recursion_test.go` checks this for $n \leq 30$.
2. The time of `FibRec(n)` is about proportional to its number of calls, $2F_{n+1} - 1$. So it grows by a factor of about 1.6 for each step of $n$, and about 11 for each step of 5. `FibIter(35)` takes 35 additions, too fast to measure.
3. One solution: a function `move(n, from, to, via)` that does nothing for $n = 0$, and otherwise calls `move(n-1, from, via, to)`, prints the move of disc $n$, and calls `move(n-1, via, to, from)`. Its count of moves $m_n$ obeys $m_0 = 0$, $m_{n+1} = 2m_n + 1$, so $m_n = 2^n - 1$, as at the start of @sec:recursive-definitions.
:::

::: hint exr:ind-tromino-count
1. First place the centre tromino in the three quarters that do not hold the hole, then do the same inside each quarter.
2. The proof uses four tilings of the quarters and one centre tromino: $t_1 = 1$ and $t_{n+1} = 4t_n + 1$.
3. The number of squares is 35, and $3$ does not divide 35.
:::

::: hint exr:ind-stamps-three-five
2. To pay $k + 1$, pay $k - 2$ and add a 3-cent stamp. So you need three base cases.
3. Replace a 5-cent stamp by two 3-cent stamps, or three 3-cent stamps by two 5-cent stamps.
:::

::: hint exr:ind-fibonacci-identities
1. Induction on $n$, with $F_{k+2} - 1 + F_{k+1} = F_{k+3} - 1$.
2. In the step, write $F_{k+2} F_k - F_{k+1}^2 = (F_{k+1} + F_k) F_k - F_{k+1} (F_k + F_{k-1})$, and use the hypothesis for $k$.
3. Two base cases, $n = 0$ and $n = 1$, then add the identities for $n$ and $n + 1$.
4. Put $m = n$ in part 3.
:::

::: hint exr:ind-binet
2. Check $n = 0$ and $n = 1$. In the step, $\varphi^{k+2} = \varphi^{k+1} + \varphi^k$ by part 1, and the same for $\psi$.
3. Two base cases; then $\varphi^{k-1} + \varphi^{k-2} = \varphi^{k-2}(\varphi + 1) = \varphi^k$.
:::

::: hint exr:ind-binary-unique
The largest power in a sum of distinct powers of 2 is determined by the sum: by the inequality $2^0 + \dots + 2^{m-1} < 2^m$, a sum with largest power $2^m$ is at least $2^m$ and less than $2^{m+1}$. So $a_1 = b_1$. Remove this power from both sides and use the induction hypothesis on the smaller sum.
:::

::: hint exr:ind-lean-geometric
After the first two rewrites the goal is `2 * (∑ i ∈ Finset.range k, 3 ^ i + 3 ^ k) + 1 = 3 ^ k * 3`. The rewrite `← ih` replaces each `3 ^ k` by `2 * (∑ i ∈ Finset.range k, 3 ^ i) + 1`. Then both sides are polynomials in the one sum, and `ring` checks that they are equal.
:::

::: hint exr:ind-am-gm
2. Let $A$ and $B$ be the means of the two halves. The case $n$ gives $\sqrt[n]{x_1 \cdots x_n} \leq A$ and $\sqrt[n]{x_{n+1} \cdots x_{2n}} \leq B$. The case 2 gives $\sqrt{AB} \leq \frac{A + B}{2}$.
3. With $x_n = A$, the mean of all $n$ numbers is $A$, so the case $n$ gives $x_1 \cdots x_{n-1} A \leq A^n$. Divide by $A$.
4. For each $n$, choose $m$ with $2^m \geq n$, and go backward from $2^m$ to $n$.
:::
