---
title: Exercises
---

::: exercise exr:ind-closed-sums {level=1}
Prove each formula by induction, for each $n \geq 1$. Check it for $n = 1, 2, 3$ first.

1. $1^2 + 2^2 + \dots + n^2 = \dfrac{n(n + 1)(2n + 1)}{6}$.
2. $1^3 + 2^3 + \dots + n^3 = \left( \dfrac{n(n + 1)}{2} \right)^2$.
3. $1 \cdot 2 + 2 \cdot 3 + \dots + n(n + 1) = \dfrac{n(n + 1)(n + 2)}{3}$.
:::

::: exercise exr:ind-telescoping {level=1}
Compute $\sum_{i=1}^{n} \frac{1}{i(i + 1)}$ for $n = 1, 2, 3, 4$. Guess a formula, and prove it by induction.
:::

::: exercise exr:ind-divisibility {level=1}
Prove by induction that for each $n \in \mathbb{N}$:

1. 5 divides $6^n - 1$;
2. 9 divides $10^n - 1$;
3. 6 divides $n^3 - n$. (In the step, expand $(k + 1)^3 - (k + 1)$ and use that $k(k + 1)$ is even.)
:::

::: exercise exr:ind-compute-notation {level=1}
1. Compute $\sum_{i=1}^{5} (2i - 1)$, $\sum_{i=0}^{4} 2^i$ and $\prod_{i=1}^{5} 2$.
2. Compute $\prod_{i=2}^{n} \left( 1 - \frac{1}{i} \right)$ for $n = 2, 3, 4, 5$. Guess a formula, and prove it by induction from $n = 2$.
3. Compute $7!/5!$ and $10!/(8! \, 2!)$ without computing the factorials.
:::

::: exercise exr:ind-pascal-rows {level=1}
1. Write rows 8, 9 and 10 of Pascal's triangle with Pascal's rule, and check $\binom{10}{4}$ with the factorial formula.
2. Expand $(2x - 1)^5$ with @thm:binomial-theorem.
3. Find the number in front of $x^3$ in $(1 + x)^{12}$.
:::

::: exercise exr:ind-two-pow-square {level=2}
1. For which $n \in \{0, 1, \dots, 6\}$ is $2^n > n^2$?
2. Prove that $2^n > n^2$ for each $n \geq 5$. In the step you need $2k^2 > (k + 1)^2$, that is, $k^2 > 2k + 1$; prove this for $k \geq 5$ first.
:::

::: exercise exr:ind-bernoulli-more {level=2}
1. Prove that $(1 + x)^n \geq 1 + nx + \frac{n(n - 1)}{2} x^2$ for each real $x \geq 0$ and each $n \in \mathbb{N}$.
2. Use @prop:bernoulli-inequality to prove that $\left(1 - \frac{1}{2n}\right)^n \geq \frac{1}{2}$ for each $n \geq 1$.
3. Use part 1 to prove that $2^n > \frac{n^2}{4}$ for each $n$.
:::

::: exercise exr:ind-power-laws {level=2}
Use only the recursive definition $x^0 = 1$, $x^{k+1} = x^k \cdot x$, and the rules of arithmetic for real numbers.

1. Prove $x^{m+n} = x^m x^n$ for each $m, n \in \mathbb{N}$, by induction on $n$ with $m$ fixed.
2. Prove $(x^m)^n = x^{mn}$ by induction on $n$.
3. Prove $(xy)^n = x^n y^n$.
:::

::: exercise exr:ind-sqrt-three {level=2}
Adapt @ex:ind-sqrt-two to prove that $\sqrt{3}$ is not rational. Take the least $b \geq 1$ with $b\sqrt{3} = a \in \mathbb{N}$, and use $b' = a - b$. Show that $0 < b' < b$ and that $b'\sqrt{3} = 3b - a$. Where does the proof use $1 < \sqrt{3} < 2$?
:::

::: exercise exr:ind-hockey-stick {level=2}
Prove that $\sum_{i=k}^{n} \binom{i}{k} = \binom{n + 1}{k + 1}$ for $0 \leq k \leq n$, by induction on $n$ from $n = k$. Mark the entries of the sum for $k = 2$ and $n = 6$ in @fig:pascal-triangle, and explain the name "hockey stick".
:::

::: exercise exr:ind-find-flaw {level=2}
Find the error in this proof that all natural numbers are equal. "Let $P(n)$ say: for all $a, b \in \mathbb{N}$ with $\max(a, b) = n$, we have $a = b$. If $\max(a, b) = 0$, then $a = b = 0$. Assume $P(k)$, and let $\max(a, b) = k + 1$. Then $\max(a - 1, b - 1) = k$, so $a - 1 = b - 1$ by $P(k)$, and $a = b$."
:::

::: exercise exr:ind-lean-even-sum {level=2 lean=true}
Copy the proof `odd_sum` of @sec:induction-in-lean and change only its statement, to prove in Lean that $2 + 4 + \dots + 2n = n(n + 1)$:

```lean
theorem even_sum (n : ℕ) :
    ∑ i ∈ Finset.range n, (2 * i + 2) = n * (n + 1) := by
  sorry
```

What goal does `ring` close in the inductive step?
:::

::: exercise exr:ind-fib-calls-compute {level=2 compute=true}
Use the Go functions `FibRec` and `FibIter` of @sec:recursive-definitions.

1. For $n = 0, 1, \dots, 30$, print $F_n$ and the number of calls of `FibRec`, and check @prop:ind-fib-calls.
2. Measure the time of `FibRec(35)` and of `FibIter(35)`. Use @prop:fibonacci-bound and the ratio $F_{n+1} / F_n \approx 1.618$ to predict how the time of `FibRec(n)` grows with $n$.
3. Write a recursive Go function that lists the moves of the disc puzzle of @sec:recursive-definitions, and check that it makes $2^n - 1$ moves for $n \leq 20$.
:::

::: exercise exr:ind-tromino-count {level=3}
1. Follow the proof of @prop:ind-tromino to tile the 8 by 8 board with the square in row 3 and column 6 removed. Draw the tiling.
2. Let $t_n$ be the number of trominoes in the tiling of the $2^n$ by $2^n$ board. Write a recursion for $t_n$, and prove $t_n = (4^n - 1)/3$ by induction.
3. A 6 by 6 board with one square removed has 35 squares. Explain why the proof does not work for it, and why no tiling of it by trominoes exists.
:::

::: exercise exr:ind-stamps-three-five {level=3}
1. Which amounts from 1 to 15 cents can be paid with stamps of 3 and 5 cents?
2. Prove by strong induction that each amount $n \geq 8$ can be paid. How many base cases do you need, and why?
3. Give a second proof by ordinary induction: show how to change the stamps for $k$ cents into stamps for $k + 1$ cents. Use two cases: there is a 5-cent stamp, or there are at least three 3-cent stamps.
:::

::: exercise exr:ind-fibonacci-identities {level=3}
Prove for the Fibonacci numbers:

1. $F_1 + F_2 + \dots + F_n = F_{n+2} - 1$ for each $n \in \mathbb{N}$.
2. $F_{n+1} F_{n-1} - F_n^2 = (-1)^n$ for each $n \geq 1$ (Cassini's identity).
3. $F_{m+n} = F_m F_{n+1} + F_{m-1} F_n$ for each $m \geq 1$ and $n \in \mathbb{N}$, by induction on $n$.
4. $F_{2n} = F_n (F_{n+1} + F_{n-1})$ for each $n \geq 1$. Then deduce that $F_n$ divides $F_{2n}$.
:::

::: exercise exr:ind-binet {level=3}
Let $\varphi = \frac{1 + \sqrt{5}}{2}$ and $\psi = \frac{1 - \sqrt{5}}{2}$.

1. Show that $\varphi^2 = \varphi + 1$ and $\psi^2 = \psi + 1$.
2. Prove by strong induction that $F_n = \dfrac{\varphi^n - \psi^n}{\sqrt{5}}$ for each $n \in \mathbb{N}$.
3. Prove that $F_n \geq \varphi^{n-2}$ for each $n \geq 1$.
:::

::: exercise exr:ind-binary-unique {level=3}
@ex:ind-powers-of-two shows that each $n \geq 1$ is a sum of distinct powers of 2. Prove that the sum is unique: if $2^{a_1} + \dots + 2^{a_r} = 2^{b_1} + \dots + 2^{b_s}$ with $a_1 > \dots > a_r$ and $b_1 > \dots > b_s$, then $r = s$ and $a_i = b_i$ for each $i$. Use strong induction on the value of the sum, and first prove that $2^0 + 2^1 + \dots + 2^{m-1} < 2^m$.
:::

::: exercise exr:ind-lean-geometric {level=3 lean=true}
@sec:induction-in-lean proves sums with `Finset.sum_range_succ`. Prove in Lean the case $r = 3$ of @prop:finite-geometric-sum, without division:

```lean
theorem geom_three (n : ℕ) :
    2 * (∑ i ∈ Finset.range n, 3 ^ i) + 1 = 3 ^ n := by
  sorry
```

In the inductive step, rewrite with `Finset.sum_range_succ` and `pow_succ`, and then rewrite with the induction hypothesis from right to left, `← ih`. Explain what this last rewrite does to the goal before `ring` closes it.
:::

::: exercise exr:ind-am-gm {level=4 source=cauchy1821}
The inequality of the arithmetic and geometric means says: for positive real numbers $x_1, \dots, x_n$,
$$ \sqrt[n]{x_1 x_2 \cdots x_n} \leq \frac{x_1 + x_2 + \dots + x_n}{n} . $$
Cauchy proved it in 1821 with an induction that goes forward and backward.

1. Prove the case $n = 2$, from $(\sqrt{x_1} - \sqrt{x_2})^2 \geq 0$.
2. Forward: prove that the case $n$ gives the case $2n$. Apply the case $n$ to $x_1, \dots, x_n$ and to $x_{n+1}, \dots, x_{2n}$, and then the case 2 to the two means. Deduce the case $n = 2^m$ for each $m$.
3. Backward: prove that the case $n$ gives the case $n - 1$, for $n \geq 3$. Apply the case $n$ to $x_1, \dots, x_{n-1}$ and $x_n = A$, where $A$ is the mean of $x_1, \dots, x_{n-1}$.
4. Explain why parts 2 and 3 together prove the inequality for each $n \geq 1$.
:::

## Talk about it

- The dominoes of @fig:dominoes are a picture of induction. Where does the picture fail? Think of an infinite row, and of what "all fall" means.
- Ordinary induction, strong induction and well-ordering prove the same things. Which one do you find the most natural, and why might a proof read better in one form than in another?
- A computer can check a formula for the first million values of $n$. Why is that not a proof? Recall the polynomial $n^2 + n + 41$ of @sec:natural-numbers.
- The recursive function for $F_n$ is correct but slow. Is a correct program enough? What else should a proof about a program say?
