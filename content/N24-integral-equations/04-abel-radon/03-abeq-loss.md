---
title: How much is lost
---

An error in the data $f$ becomes larger when we solve an equation of the first kind. For $\int_0^t u(s) \, ds = f(t)$ the solution is $f'$, and an error $\varepsilon \sin nt$ in $f$ becomes $\varepsilon n \cos nt$ in $u$. Abel's equation contains an integral of order $1 - \alpha$ and not of order 1. So we expect the factor $n^{1 - \alpha}$. This section makes the statement exact in two ways: with the smoothness of $J^\beta u$ and with singular values.

::: proposition prop:abeq-smoothing (What an integral of order β gains) {lean="none: Mathlib has no integral of fractional order"}
Let $0 < \beta < 1$, let $T = 1$, and let $v = J^\beta u$.

1. For $u \in L^2(0, 1)$ and $0 < h < 1$,
$$ \Big( \int_0^{1 - h} |v(t + h) - v(t)|^2 \, dt \Big)^{1/2} \le \frac{2 h^\beta}{\Gamma(\beta + 1)} \, \lVert u \rVert_2 . $$ {#eq:abeq-square-modulus}
2. Let $\gamma > 0$ with $\gamma + \beta < 1$, let $|u(t) - u(s)| \le M |t - s|^\gamma$ on $[0, 1]$, and let $u(0) = 0$. Then $|v(t + h) - v(t)| \le c M h^{\gamma + \beta}$ for $0 \le t < t + h \le 1$. The number $c$ depends only on $\beta$ and $\gamma$.
:::

::: proof
*Part 1.* Extend $u$ by 0 to $\mathbb{R}$, and let $k(x) = \frac{x^{\beta - 1}}{\Gamma(\beta)}$ for $x > 0$ and $k(x) = 0$ for $x \le 0$. For $0 < t < 1 - h$ we have $v(t + h) - v(t) = (d * u)(t)$ with $d(x) = k(x + h) - k(x)$. The function $k$ is not integrable on $\mathbb{R}$, but $d$ is, since $x^{\beta - 1}$ decreases:
$$ \lVert d \rVert_1 = \frac{1}{\Gamma(\beta)} \bigg( \int_{-h}^0 (x + h)^{\beta - 1} \, dx + \int_0^\infty \big( x^{\beta - 1} - (x + h)^{\beta - 1} \big) \, dx \bigg) = \frac{1}{\Gamma(\beta)} \Big( \frac{h^\beta}{\beta} + \frac{h^\beta}{\beta} \Big) . $$
For the second integral take the limit of $\frac1\beta (A^\beta - (A + h)^\beta + h^\beta)$ as $A \to \infty$. By Young's inequality (@prop:lsp-young-convolution) $\lVert d * u \rVert_2 \le \lVert d \rVert_1 \lVert u \rVert_2$, and $\Gamma(\beta) \beta = \Gamma(\beta + 1)$.

*Part 2.* With $r = t - s$ we have $\Gamma(\beta) v(t) = \int_0^t r^{\beta - 1} u(t - r) \, dr$ and $\Gamma(\beta) v(t + h) = \int_{-h}^t (r + h)^{\beta - 1} u(t - r) \, dr$. Write $u(t - r) = u(t) + w(r)$, so that $|w(r)| \le M |r|^\gamma$. Then $\Gamma(\beta) (v(t + h) - v(t))$ is the sum of three terms:
$$ u(t) \, \frac{(t + h)^\beta - t^\beta}{\beta} + \int_{-h}^0 (r + h)^{\beta - 1} w(r) \, dr - \int_0^t \big( r^{\beta - 1} - (r + h)^{\beta - 1} \big) w(r) \, dr . $$
The second term has size at most $M h^\gamma \cdot \frac{h^\beta}{\beta}$. In the third put $r = h\rho$. Its size is at most $C M h^{\gamma + \beta}$ with $C = \int_0^\infty (\rho^{\beta - 1} - (\rho + 1)^{\beta - 1}) \, \rho^\gamma \, d\rho$. For large $\rho$ the integrand is at most $(1 - \beta) \rho^{\beta + \gamma - 2}$, and $\beta + \gamma < 1$, so $C$ is finite.

For the first term, $|u(t)| \le M t^\gamma$ since $u(0) = 0$. If $t \le h$, then $(t + h)^\beta - t^\beta \le h^\beta$, and the term is at most $\frac{M}{\beta} h^{\gamma + \beta}$. If $t > h$, then $(t + h)^\beta - t^\beta \le \beta h t^{\beta - 1}$, and the term is at most $M h t^{\gamma + \beta - 1} \le M h^{\gamma + \beta}$, because the exponent $\gamma + \beta - 1$ is negative. So $c = \frac{1}{\Gamma(\beta)} \big( \frac2\beta + C \big)$ is large enough.
:::

So $J^\beta$ adds $\beta$ to the exponent of a Hölder condition. The condition $u(0) = 0$ cannot be left out: $J^\beta 1$ is a multiple of $t^\beta$, and near 0 it has the exponent $\beta$ only.

## The singular values

The singular values of a compact operator say how much of a function survives in each direction (@def:cst-singular-values). For $J^1 = V$ on $L^2(0, 1)$ they are $s_n(V) = \frac{1}{(n - \frac12) \pi}$ by @prop:cst-volterra-norm. The next theorem says that $J^\beta$ behaves like the power $\beta$ of this sequence.

::: theorem thm:abeq-singular-values (Singular values of the integral of order β) {lean="none: Mathlib has no singular values of compact operators"}
Let $0 < \beta \le 1$. The operator $J^\beta$ on $L^2(0, 1)$ is compact, and there are numbers $c_1, c_2 > 0$ with
$$ c_1 n^{-\beta} \le s_n(J^\beta) \le c_2 n^{-\beta} \qquad \text{for all } n \ge 1 . $$ {#eq:abeq-singular-bounds}
One can take $c_2 = \frac{2^{1 + \beta}}{\Gamma(1 + \beta)}$. For $\beta < 1$ one can take $c_1 = \frac{2^{\beta - 3} \, \Gamma(2 - \beta)}{\pi}$, and $c_1 = \frac1\pi$ for $\beta = 1$.
:::

The proof needs two facts from @lem:hske-approximation-numbers. Part 1 says that $s_{N + 1}(A)$ is the smallest value of $\lVert A - F \rVert$ over all operators $F$ with rank at most $N$. Part 3, with $m = n - 1$ and $n - 1$ in the place of $n$, gives $s_{2n - 1}(AB) \le s_n(A) \, s_n(B)$.

::: proof
For $\beta = 1$ both bounds follow from $s_n(V) = \frac{2}{(2n - 1)\pi}$, since $n \le 2n - 1 \le 2n$. Let $0 < \beta < 1$.

*The upper bound.* The kernel of $J^\beta$ has the integral $\frac{1}{\Gamma(\beta + 1)}$ over $(0, 1)$, so Young's inequality gives $s_1(J^\beta) = \lVert J^\beta \rVert \le \frac{1}{\Gamma(\beta + 1)}$. Divide $(0, 1)$ into $N$ intervals $I_j$ of length $\frac1N$, and let $P_N v$ be the step function with the mean of $v$ on each interval. The operator $P_N$ has the rank $N$. For a function $v$ on $I_j$ with the mean $m$ we have
$$ \int_{I_j} |v - m|^2 = \frac N2 \int_{I_j} \! \int_{I_j} |v(t) - v(x)|^2 \, dx \, dt , $$
as one sees by expanding the square. Let $v = J^\beta u$ and add over $j$. Two points of one interval have a distance less than $\frac1N$, so by @eq:abeq-square-modulus
$$ \lVert v - P_N v \rVert_2^2 \le N \int_0^{1/N} \! \int_0^{1 - h} |v(t + h) - v(t)|^2 \, dt \, dh \le \frac{4N \lVert u \rVert_2^2}{\Gamma(\beta + 1)^2} \int_0^{1/N} h^{2\beta} \, dh = \frac{4 \lVert u \rVert_2^2}{\Gamma(\beta + 1)^2} \cdot \frac{N^{-2\beta}}{2\beta + 1} . $$
So $\lVert J^\beta - P_N J^\beta \rVert \le \frac{2}{\Gamma(\beta + 1)} N^{-\beta}$. Hence $J^\beta$ is a limit of operators with finite rank, and it is compact (@prop:fred-ideal). By part 1 of @lem:hske-approximation-numbers, $s_{N + 1}(J^\beta) \le \frac{2}{\Gamma(\beta + 1)} N^{-\beta}$. For $n \ge 2$ take $N = n - 1 \ge \frac n2$ and get $s_n(J^\beta) \le c_2 n^{-\beta}$. For $n = 1$ we have it already.

*The lower bound.* We proved the upper bound for every exponent in $(0, 1)$, so also for $1 - \beta$. By @eq:abeq-semigroup $V = J^\beta J^{1 - \beta}$, and part 3 of @lem:hske-approximation-numbers gives
$$ \frac{1}{2\pi n} \le \frac{2}{(4n - 3)\pi} = s_{2n - 1}(V) \le s_n(J^\beta) \, s_n(J^{1 - \beta}) \le s_n(J^\beta) \cdot \frac{2^{2 - \beta}}{\Gamma(2 - \beta)} \, n^{\beta - 1} . $$
Divide by the last two factors.
:::

The proof of the lower bound is short, because the upper bound for $J^{1 - \beta}$ and the known singular values of $V$ give it.

The constants of the theorem are not sharp. The exact limit is known: $n^\beta s_n(J^\beta) \to \pi^{-\beta}$ as $n \to \infty$. We state this without proof; see [@dostanic1993] for $\beta \le \frac12$ and [@vugorenflo1995] for all orders. The program `SingularValues` in `examples/N24/abel` computes the numbers from a matrix of $J^\beta$ in Legendre polynomials. @fig:abeq-singular shows them.

| $n$ | 1 | 2 | 4 | 8 | 16 | 32 |
| --- | --- | --- | --- | --- | --- | --- |
| $s_n(V)$ | 0.6366 | 0.2122 | 0.0909 | 0.0424 | 0.0205 | 0.0101 |
| $s_n(J^{1/2})$ | 0.8270 | 0.4591 | 0.3014 | 0.2060 | 0.1433 | 0.1005 |
| $\sqrt n \, s_n(J^{1/2})$ | 0.8270 | 0.6493 | 0.6028 | 0.5826 | 0.5732 | 0.5686 |

The limit of the last row is $\pi^{-1/2} = 0.5642$. The theorem gives only that these numbers lie between $0.0498$ and $3.192$.

::: figure fig:abeq-singular {fig=n24-abeq-singular width=0.72}
The singular values of $J^{1/2}$ and of $V = J^1$ for $n = 1, \dots, 32$, with logarithmic scales on both axes. The dashed lines are $(\pi n)^{-1/2}$ and $(\pi n)^{-1}$.
:::

For $\alpha = \frac12$ this has a simple meaning. Suppose that the data have an error of size $\varepsilon$ in the direction that belongs to $s_n$. In the solution it has the size $\varepsilon / s_n$. For $n = 32$ a derivative multiplies the error by 99, and Abel's inversion by 10. In powers of $n$, the inversion is half as bad as a derivative.

::: check chk:abeq-loss
1. Use the limit above to estimate for how many $n$ we have $s_n(J^{1/2}) \ge 0.01$. Compare with $V$.
2. For which $\beta \in (0, 1]$ is $J^\beta$ a Hilbert-Schmidt operator on $L^2(0, 1)$? Read the answer from @thm:abeq-singular-values, and then from the kernel.
3. For $\beta = 1$ the first formula in the proof of @prop:abeq-smoothing has another value of $\lVert d \rVert_1$. Which one?
:::
