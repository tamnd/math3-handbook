---
title: When to stop
---

## The series diverges

For a fixed number $m$ of terms the error of Stirling's formula tends to 0 as $z \to \infty$. What happens for a fixed $z$ as the number of terms grows?

::: proposition prop:eums-divergence (Divergence and the least term) {lean="none: Mathlib has no asymptotic result for the Bernoulli numbers"}
1. As $j \to \infty$, $|B_{2j}| \Big/ \dfrac{2 (2j)!}{(2\pi)^{2j}} \to 1$. The Stirling series $\sum_{j \ge 1} \frac{B_{2j}}{2j (2j - 1) z^{2j-1}}$ diverges for each $z \ne 0$, and its terms are not bounded.
2. For $x > 0$ let $A(x) = \min_{j \ge 1} \frac{|B_{2j}|}{2j(2j - 1) x^{2j-1}}$ be the least absolute value of a term. Then
$$ A(x) \Big/ \frac{e^{-2\pi x}}{\pi \sqrt x} \to 1 \qquad (x \to \infty) . $$ {#eq:eums-least-term}
:::

::: proof
*Part 1.* By @eq:eums-bernoulli-size the quotient is $\zeta(2j)$, and $\zeta(2j) \to 1$. So the absolute value of the term number $j$ is, with $r = |z|$ and $u = 2j - 1$,
$$ \frac{2 (2j)! \, \zeta(2j)}{(2\pi)^{2j} \, 2j (2j - 1) \, r^{2j-1}} = \frac{\zeta(2j)}{\pi} \, b_u , \qquad b_u = \frac{(u - 1)!}{y^u} , \quad y = 2\pi r . $$ {#eq:eums-term-size}
The quotient $b_{u+1} / b_u = u/y$ tends to infinity, so $b_u \to \infty$.

*Part 2.* The plan is to find the minimum of $b_u$ over all integers $u \ge 1$, and then to pass to the odd $u$ and to the factor $\zeta(2j)$. Let $r = x$.

*The minimum of $b_u$.* From $b_{u+1} = \frac uy b_u$ we see that $b_u$ decreases as long as $u < y$ and does not decrease after that. So the minimum is at $v = \lceil y \rceil$. Let $v = y + s$ with $0 \le s < 1$. By @thm:eums-stirling with $m = 1$, $(v - 1)! = \Gamma(v) = \sqrt{2\pi / v} \, v^v e^{-v} (1 + O(\frac1v))$, so
$$ b_v = \sqrt{\frac{2\pi}{v}} \Big( 1 + \frac sy \Big)^{y+s} e^{-y-s} \Big( 1 + O \Big( \frac1y \Big) \Big) . $$
Here $(1 + \frac sy)^{y+s} = e^{s + O(1/y)}$, uniformly for $0 \le s < 1$. Hence $b_v = \sqrt{2\pi / y} \, e^{-y} (1 + O(\frac1y))$, and with $y = 2\pi x$ this is $\frac{1}{\sqrt x} e^{-2\pi x} (1 + O(\frac1x))$.

*Odd $u$ and the factor.* One of the numbers $v$ and $v + 1$ is odd. We call it $u_0 = 2j_0 - 1$. By the quotient formula $b_{u_0} \le \frac{v}{y} b_v \le (1 + \frac1y) b_v$. Since $\zeta(2j) \ge 1$ for all $j$,
$$ \frac{b_v}{\pi} \le A(x) \le \frac{\zeta(2j_0)}{\pi} \, b_{u_0} \le \frac{\zeta(2j_0)}{\pi} \Big( 1 + \frac1y \Big) b_v . $$
For $x \to \infty$ also $j_0 \to \infty$ and $\zeta(2j_0) \to 1$. Both sides, divided by $\frac{e^{-2\pi x}}{\pi \sqrt x}$, tend to 1.
:::

The proof also shows where the least term is: $2j - 1$ is about $2\pi x$, so $j$ is about $\pi x$. Up to this place the terms decrease, and after it they grow without bound. @fig:eums-terms shows the terms for three values of $x$.

::: figure fig:eums-terms {fig=n23-eums-terms width=0.85}
The absolute values of the terms $\frac{B_{2j}}{2j(2j-1) x^{2j-1}}$ of the Stirling series for $x = 1$, $x = 3$ and $x = 10$, on a logarithmic scale. The least terms are at $j = 4$, $j = 10$ and $j = 32$. Their sizes are $6.0 \cdot 10^{-4}$, $1.2 \cdot 10^{-9}$ and $5.2 \cdot 10^{-29}$.
:::

## The best stop

For $x > 0$ the error after $n$ terms is between 0 and the term number $n + 1$ (@thm:eums-stirling). So a safe rule is: add the terms as long as they decrease, and stop before the least one. The error is then at most the least term, which is about $e^{-2\pi x}/(\pi \sqrt x)$. More terms make the bound worse, and soon they make the result worse too.

::: example ex:eums-best-stop (Stirling's series at 1, 3 and 10)
We compute $\ln \Gamma(x)$ with $n$ terms of the series for each $n$, with 50 digits, and look for the $n$ with the smallest error. The error is again the exact value minus the approximation.

| $x$ | Best $n$ | Error | Least term | Its size | $e^{-2\pi x}/(\pi \sqrt x)$ |
| --- | --- | --- | --- | --- | --- |
| 1 | 3 | $-2.88 \cdot 10^{-4}$ | $j = 4$ | $5.952 \cdot 10^{-4}$ | $5.944 \cdot 10^{-4}$ |
| 3 | 10 | $5.89 \cdot 10^{-10}$ | $j = 10$ | $1.198 \cdot 10^{-9}$ | $1.197 \cdot 10^{-9}$ |
| 10 | 32 | $2.58 \cdot 10^{-29}$ | $j = 32$ | $5.193 \cdot 10^{-29}$ | $5.192 \cdot 10^{-29}$ |

At $x = 1$ the exact value is $\ln \Gamma(1) = 0$. The errors with $1, 2, 3, 4, 5$ and 6 terms are $-2.3 \cdot 10^{-3}$, $5.1 \cdot 10^{-4}$, $-2.9 \cdot 10^{-4}$, $3.1 \cdot 10^{-4}$, $-5.3 \cdot 10^{-4}$ and $1.4 \cdot 10^{-3}$. No choice of $n$ gives four correct decimals of $\ln \Gamma(1)$. At $x = 10$ the error with 31 terms is $-2.61 \cdot 10^{-29}$. So a stop directly before the least term is almost as good.
:::

The best error is about half of the least term in each row. The reason is that near the least term consecutive terms have almost the same size and opposite signs. The exact value is then almost in the middle between two consecutive partial sums.

If the least term is not small enough, no further term helps, but a larger argument does. From $\Gamma(z + 1) = z \Gamma(z)$, first for $z > 0$ and then on the slit plane by @thm:cif-identity,
$$ \operatorname{Log} \Gamma(z) = \operatorname{Log} \Gamma(z + n) - \sum_{k=0}^{n-1} \operatorname{Log}(z + k) . $$ {#eq:eums-shift}
For $z = 1$ and $n = 9$ we use the series at $10$, and $\ln \Gamma(1)$ comes out with an error of $3 \cdot 10^{-29}$. A shift costs $n$ logarithms, and it multiplies the least term by about $e^{-2\pi n}$, which is almost three decimals for each unit. All good programs for $\Gamma$ that use the Stirling series work in this way.

The other series of this chapter behave in the same way. For the corrections $B_{2j}/N^{2j+1}$ of @ex:eums-basel the size is about $2 (2j)! / ((2\pi)^{2j} N^{2j+1})$, and the least one is near $j = \pi N$. The table of @ex:eums-basel stops long before that.

::: check chk:eums-divergence
1. About how many decimals of $\ln \Gamma(5)$ can the Stirling series give without a shift?
2. Compute the quotient of the terms with $j = 3$ and $j = 4$ at $x = 1$ from @eq:eums-stirling-series. What does it say about the place of the least term?
3. Does the divergence of the series contradict @thm:eums-stirling?
:::
