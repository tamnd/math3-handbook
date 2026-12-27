---
title: Duality and the mean
---

## The distance as a maximum

The distance from $f$ to $V$ is a minimum over $V$. It is also a maximum over certain weights. Each approximation gives an upper bound for the distance, each list of weights gives a lower bound, and the best ones meet.

::: theorem thm:chba-duality (Duality) {lean="none: Mathlib has no theorem on best uniform approximation; the proof comes with the Lean file of the volume"}
Let $V \subseteq C(K)$ be a linear space of dimension $n \ge 1$, and let $f \in C(K)$ with $f \notin V$. Then
$$ \operatorname{dist}(f, V) = \max \sum_{i=1}^k c_i \, f(x_i) . $$
Here the maximum is over all choices of $k \le n + 1$ points $x_i \in K$ and real numbers $c_i$ with $\sum_i |c_i| = 1$ and $\sum_i c_i v(x_i) = 0$ for all $v \in V$.
:::

::: proof
For such points and numbers and $u \in V$ we have $\sum c_i f(x_i) = \sum c_i (f - u)(x_i) \le \lVert f - u \rVert$. So each of the sums is at most the distance. Now let $p$ be a best approximation (@prop:chba-existence) and $e = f - p$, and take the points and the numbers $\lambda_i$ of @prop:chba-certificate. With $c_i = \lambda_i \operatorname{sgn} e(x_i)$ we have $\sum |c_i| = 1$, and by @eq:chba-certificate
$$ \sum_i c_i f(x_i) = \sum_i c_i e(x_i) = \sum_i \lambda_i |e(x_i)| = \lVert e \rVert = \operatorname{dist}(f, V) . $$
:::

In functional analysis the distance from a point to a subspace of a normed space is the largest value of a functional of norm 1 that vanishes on the subspace (@prop:hahn-distance). The theorem says that here a finite sum of at most $n + 1$ point values is enough.

::: example ex:chba-chebyshev-weights (Weights for the points of Chebyshev)
Let $N = n + 1$ and $\eta_j = \cos \frac{j\pi}{N}$ for $0 \le j \le N$. We claim that the weights $(-1)^j$, with half of this for $j = 0$ and $j = N$, vanish on $\mathcal{P}_n$. It is enough to look at $T_k$ with $0 \le k \le n$. Twice the sum for $T_k$ is
$$ \sum_{j=-N+1}^{N} (-1)^j \cos \frac{jk\pi}{N} = \operatorname{Re} \sum_{j=-N+1}^N r^j , \qquad r = e^{i \pi (k + N)/N} . $$
Since $r^{2N} = 1$ and $r \ne 1$, the sum over $2N$ successive powers is 0. The absolute values of the weights have the sum $N$. So for each $f \in C[-1, 1]$
$$ E_n(f) \ge \frac{1}{n + 1} \Big| \tfrac12 f(\eta_0) - f(\eta_1) + f(\eta_2) - \dots + \tfrac12 (-1)^{n+1} f(\eta_{n+1}) \Big| . $$ {#eq:chba-chebyshev-bound}
For $e^x$ and $n = 2$ the points are $1$, $\frac12$, $-\frac12$, $-1$, and the bound is $\frac13 \big( \sinh 1 - 2 \sinh \frac12 \big) = 0.0443369$. The distance is $0.0450174$.
:::

## Best approximation in the mean

If the error may be large on a small set, one measures it with the integral of its absolute value. For $f \in L^1[-1, 1]$ let $\lVert f \rVert_1 = \int_{-1}^1 |f(x)| \, dx$. A best approximation in this norm is called a best approximation *in the mean*. The criterion has the same form as Kolmogorov's, with an integral in place of the extreme points.

::: theorem thm:chba-mean (Best approximation in the mean) {lean="none: Mathlib has no criterion for best approximation in the space L1; the proof comes with the Lean file of the volume"}
Let $V$ be a linear subspace of $L^1[-1, 1]$, let $f \in L^1[-1, 1]$ and $p \in V$. Then $\lVert f - p \rVert_1 \le \lVert f - u \rVert_1$ for all $u \in V$ if and only if
$$ \Big| \int_{-1}^1 q \, \operatorname{sgn}(f - p) \, dx \Big| \le \int_{\{f = p\}} |q| \, dx \qquad \text{for all } q \in V . $$ {#eq:chba-mean}
:::

::: proof
Let $e = f - p$, let $Z = \{ e = 0 \}$, and for $q \in V$ let
$$ D(q) = - \int_{-1}^1 q \operatorname{sgn} e \, dx + \int_Z |q| \, dx . $$
Since $D(-q)$ has the other sign in the first term, @eq:chba-mean says that $D(q) \ge 0$ for all $q \in V$.

Suppose this, and let $u \in V$ and $q = u - p$. Outside $Z$ we have $|e - q| \ge (e - q) \operatorname{sgn} e = |e| - q \operatorname{sgn} e$, and on $Z$ we have $|e - q| = |q|$. So $\lVert f - u \rVert_1 = \lVert e - q \rVert_1 \ge \lVert e \rVert_1 + D(q) \ge \lVert e \rVert_1$.

Conversely let $p$ be best and $q \in V$. For $0 < t \le 1$ the quotient $\frac{|e - tq| - |e|}{t}$ has an absolute value of at most $|q|$. As $t \to 0$ it tends to $-q \operatorname{sgn} e$ outside $Z$ and to $|q|$ on $Z$. By dominated convergence (@thm:mct-dominated)
$$ 0 \le \frac{\lVert e - tq \rVert_1 - \lVert e \rVert_1}{t} \to D(q) \qquad (t \to 0+) . $$
:::

If $f = p$ only on a set of measure 0, the condition is $\int q \operatorname{sgn}(f - p) \, dx = 0$ for all $q \in V$. It depends only on the places where $f - p$ changes its sign, and not on the size of $f - p$. For polynomials there is one choice of these places that works for many functions $f$ at once: the zeros of $U_{n+1}$. These are $x_k = \cos \frac{k\pi}{n + 2}$ for $1 \le k \le n + 1$, since $U_{n+1}(\cos \theta) = \frac{\sin (n+2)\theta}{\sin \theta}$.

::: corollary cor:chba-canonical (Interpolation at the zeros of $U_{n+1}$) {lean="none: Mathlib has the zeros of the Chebyshev polynomials of the second kind, but no criterion for best approximation in the space L1"}
Let $n \ge 0$.

1. For each polynomial $q$ of degree at most $n$, $\int_{-1}^1 q \, \operatorname{sgn} U_{n+1} \, dx = 0$.
2. Let $f \in C[-1, 1]$ and $p \in \mathcal{P}_n$. If $f - p$ is 0 exactly at the zeros of $U_{n+1}$ in $(-1, 1)$ and changes its sign at each of them, then $p$ is a best approximation of $f$ in the mean, and
$$ \lVert f - p \rVert_1 = \Big| \int_{-1}^1 f \, \operatorname{sgn} U_{n+1} \, dx \Big| . $$ {#eq:chba-mean-error}
3. If $f \in C[-1, 1]$ has $n + 1$ derivatives in $(-1, 1)$ and $f^{(n+1)}$ has no zero there, then the polynomial $p \in \mathcal{P}_n$ with $p(x_k) = f(x_k)$ for $1 \le k \le n + 1$ satisfies the condition in 2.
:::

::: proof
*Part 1.* Let $N = n + 2$ and $x = \cos \theta$. The integral is $\int_0^\pi q(\cos \theta) \sin \theta \, S(\theta) \, d\theta$ with $S(\theta) = \operatorname{sgn} \sin N\theta$. Since $2 \cos m\theta \sin \theta = \sin (m+1)\theta - \sin (m-1)\theta$, the function $q(\cos \theta) \sin \theta$ is a linear combination of $\sin j\theta$ with $1 \le j \le n + 1 = N - 1$. The functions $\sin j\theta \, S(\theta)$ are even, so it is enough to show that $I_j = \int_{-\pi}^\pi e^{ij\theta} S(\theta) \, d\theta$ is 0 for $0 < j < N$. We shift $\theta$ by $\frac\pi N$. Since $S(\theta + \frac\pi N) = - S(\theta)$ and all functions have the period $2\pi$, we get $I_j = - e^{ij\pi/N} I_j$. The factor is not 1, because $0 < \frac{j\pi}{N} < \pi$. So $I_j = 0$.

*Part 2.* There is a sign $\sigma$ with $\operatorname{sgn}(f - p) = \sigma \operatorname{sgn} U_{n+1}$ outside a finite set. By part 1 the left side of @eq:chba-mean is 0 for all $q \in \mathcal{P}_n$. So $p$ is best. Moreover $\lVert f - p \rVert_1 = \sigma \int (f - p) \operatorname{sgn} U_{n+1} \, dx$, and by part 1 the term with $p$ is 0.

*Part 3.* The function $e = f - p$ has the $n + 1$ zeros $x_k$. If it had one more zero in $(-1, 1)$, then by Rolle's theorem $e'$ would have at least $n + 1$ zeros, $e''$ at least $n$, and so on, and $e^{(n+1)} = f^{(n+1)}$ at least one. If $e$ did not change its sign at some $x_k$, then $e'(x_k) = 0$, and $e'$ would have this zero and $n$ others between the $x_k$. This gives the same contradiction.
:::

@fig:chba-mean shows the case $n = 3$.

::: figure fig:chba-mean {fig=n23-chba-mean width=1}
Best approximation in the mean for $n = 3$. (a) The polynomial $U_4$ (solid) and its sign (dashed). The integral of the sign times a cubic polynomial is 0. (b) The function $x^4$ (solid) and its best cubic polynomial $\frac{12 x^2 - 1}{16}$ (dashed). They meet at the four zeros $\pm 0.3090$ and $\pm 0.8090$ of $U_4$, and there the difference changes its sign.
:::

::: example ex:chba-mean-line (The best line for $e^x$ in the mean)
For $n = 1$ the zeros of $U_2 = 4x^2 - 1$ are $\pm \frac12$, and $f'' = e^x$ has no zero. So the best line in the mean goes through the graph at $\pm \frac12$. It is
$$ p(x) = \cosh \tfrac12 + 2x \sinh \tfrac12 = 1.127626 + 1.042191 \, x . $$
By @eq:chba-mean-error its mean error is $\int_{1/2}^1 e^x \, dx + \int_{-1}^{-1/2} e^x \, dx - \int_{-1/2}^{1/2} e^x \, dx = 2 \sinh 1 - 4 \sinh \frac12 = 0.266021$. The line of @sec:chba-opening has the mean error $0.338024$. For the maximum norm it is the other way round. There the line of the mean has the error $0.548465$ at $x = 1$, and the best error is $0.278802$.
:::

::: pitfall pit:chba-mean-points (The points do not depend on $f$, but the theorem has a condition)
Interpolation at the zeros of $U_{n+1}$ is a linear map, and it is much simpler than the exchange method. But @cor:chba-canonical shows that it gives the best approximation in the mean only for functions whose error changes its sign at these points and nowhere else. For other functions it can fail. For $f = |x|$ and $n = 1$ the interpolation at $\pm \frac12$ gives the constant $\frac12$, and the error changes its sign exactly there. So it is best. For $n = 2$ the zeros of $U_3$ are $0$ and $\pm \frac{1}{\sqrt 2}$. The interpolating polynomial is $\sqrt2 \, x^2$, and the error does not change its sign at 0. So @cor:chba-canonical says nothing about it.
:::

::: check chk:chba-duality
1. Write $E_0(f)$ as the maximum of @thm:chba-duality. Which points and numbers $c_i$ occur?
2. Find the best constant in the mean for a strictly increasing $f \in C[-1, 1]$ from @thm:chba-mean.
3. Which polynomial of degree at most 2 is the best approximation of $x^3$ in the mean on $[-1, 1]$?
:::
