---
title: Best approximation
---

Weierstrass's theorem says that polynomials come arbitrarily close to each $f \in C[a, b]$. It does not say how close a polynomial of a given degree can come. In this section $P_n$ is the space of the real polynomials of degree at most $n$, a linear subspace of $C[a, b]$ of dimension $n + 1$, and $\lVert \cdot \rVert$ is the max norm on $[a, b]$.

## Existence

::: definition def:sw-best-approximation (Best uniform approximation)
Let $f \in C[a, b]$ and $n \ge 0$. The number
$$ E_n(f) = \inf_{p \in P_n} \lVert f - p \rVert $$
is the error of the best approximation of degree $n$. A polynomial $p^* \in P_n$ with $\lVert f - p^* \rVert = E_n(f)$ is a **best uniform approximation** of degree $n$ to $f$.
:::

::: lean def:sw-best-approximation
:::

The numbers $E_n(f)$ decrease as $n$ grows, since $P_n \subseteq P_{n+1}$, and they tend to $0$ by Weierstrass's theorem.

::: proposition prop:sw-best-exists (A best approximation exists)
For each $f \in C[a, b]$ and $n \ge 0$ there is a best uniform approximation of degree $n$ to $f$.
:::

::: proof
Let $B = \{ p \in P_n : \lVert p \rVert \le 2 \lVert f \rVert \}$. The space $P_n$ has finite dimension, so the closed and bounded set $B$ is compact by @cor:nsp-finite-dim. The map $p \mapsto \lVert f - p \rVert$ is continuous, so it takes a minimum on $B$ at some $p^*$ (@thm:mcont-extreme-value). For $p \notin B$,
$$ \lVert f - p \rVert \ge \lVert p \rVert - \lVert f \rVert > \lVert f \rVert = \lVert f - 0 \rVert \ge \lVert f - p^* \rVert , $$
since $0 \in B$. So $p^*$ is a minimum on all of $P_n$.
:::

For $n = 0$ the answer is explicit. Let $M$ and $m$ be the maximum and the minimum of $f$. The best constant is $c = (M + m)/2$, with the error $E_0(f) = (M - m)/2$. The error $f - c$ takes the value $E_0(f)$ at a point where $f = M$ and the value $-E_0(f)$ at a point where $f = m$. Chebyshev's theorem says that such an alternation of signs characterizes the best approximation for each $n$.

## Equioscillation

::: proposition prop:sw-vallee-poussin (A lower bound of de la Vallée Poussin)
Let $f \in C[a, b]$ and $p \in P_n$. Suppose that at $n + 2$ points $a \le x_0 < x_1 < \dots < x_{n+1} \le b$ the values $f(x_i) - p(x_i)$ are nonzero and alternate in sign. Then
$$ E_n(f) \ge \min_{0 \le i \le n+1} |f(x_i) - p(x_i)| . $$
:::

::: proof
Let $\mu$ be the minimum on the right, and suppose that some $q \in P_n$ has $\lVert f - q \rVert < \mu$. Then $r = q - p = (f - p) - (f - q)$ lies in $P_n$. At each $x_i$ the term $(f - p)(x_i)$ has the absolute value at least $\mu$, and $|(f - q)(x_i)| < \mu$. So $r(x_i)$ has the sign of $(f - p)(x_i)$, and these signs alternate. By the intermediate value theorem (@thm:intermediate-value), $r$ has a zero in each of the $n + 1$ intervals $(x_{i-1}, x_i)$. A polynomial of degree at most $n$ with $n + 1$ zeros is $0$, but $r(x_0) \ne 0$. So $\lVert f - q \rVert \ge \mu$ for all $q \in P_n$.
:::

::: theorem thm:sw-equioscillation (Chebyshev's equioscillation theorem)
Let $f \in C[a, b]$ and $p \in P_n$, and put $E = \lVert f - p \rVert$. Then $p$ is a best uniform approximation of degree $n$ to $f$ if and only if there are $n + 2$ points $a \le x_0 < x_1 < \dots < x_{n+1} \le b$ and a sign $\sigma \in \{1, -1\}$ with
$$ f(x_i) - p(x_i) = \sigma (-1)^i E \qquad (i = 0, 1, \dots, n + 1) . $$
:::

The condition says that the error takes its largest absolute value $n + 2$ times, with alternating signs. This is **equioscillation**. @fig:sw-remez-error shows it for $e^x$ and $n = 3$.

::: proof
If $E = 0$, then $f = p$, and both sides hold for any points. Let $E > 0$, and put $e = f - p$.

Suppose first that the points exist. By @prop:sw-vallee-poussin, $E_n(f) \ge E = \lVert f - p \rVert$, so $p$ is a best approximation.

Conversely, let $p$ be a best approximation, and suppose that no $n + 2$ points as in the theorem exist. We build $q \in P_n$ and $\lambda > 0$ with $\lVert e - \lambda q \rVert < E$. Then $p + \lambda q$ is a better approximation, which is impossible.

By @thm:mcont-heine-cantor there is a $\delta > 0$ with $|e(s) - e(t)| < E/2$ for $|s - t| < \delta$. Cut $[a, b]$ into closed intervals of length less than $\delta$. Mark an interval when it contains a point $t$ with $|e(t)| = E$. On a marked interval $|e| > E/2$, so $e$ has one sign there. Two marked intervals with opposite signs cannot share an end point, since $e$ would be above $E/2$ and below $-E/2$ there.

Go from left to right, and group the marked intervals into maximal runs of one sign, ignoring the unmarked intervals. Call the groups $G_1, \dots, G_k$. Their signs alternate, and $k \ge 1$ since $|e|$ takes the value $E$. If $k \ge n + 2$, one point with $|e| = E$ in each of the first $n + 2$ groups gives points as in the theorem. So $k \le n + 1$.

Between the last interval of $G_j$ and the first interval of $G_{j+1}$ there is at least one unmarked interval. Choose a point $z_j$ inside it, for $j = 1, \dots, k - 1$, and let
$$ q(t) = \sigma \prod_{j=1}^{k-1} (z_j - t) , $$
with $\sigma = \pm 1$ chosen so that $q$ has the sign of $e$ on $G_1$. Then $q \in P_n$, since $k - 1 \le n$. The sign of $q$ changes exactly at the points $z_j$, so $q$ has the sign of $e$ on each marked interval, and $q \ne 0$ there.

The unmarked intervals form a compact set on which $|e| < E$, so $|e| \le E'$ there for some $E' < E$. Choose $\lambda > 0$ with $\lambda \lVert q \rVert < E - E'$ and $\lambda \lVert q \rVert < E/2$. On an unmarked interval, $|e - \lambda q| \le E' + \lambda \lVert q \rVert < E$. On a marked interval where $e > 0$, we have $q > 0$, so
$$ 0 < \frac E2 - \lambda \lVert q \rVert < e - \lambda q < e \le E , $$
and the same holds with the signs reversed where $e < 0$. So $|e - \lambda q| < E$ at each point. The maximum of $|e - \lambda q|$ is taken at some point (@thm:mcont-extreme-value), so $\lVert e - \lambda q \rVert < E$.
:::

For $f(x) = e^x$ on $[-1, 1]$ and $n = 1$, the error of a line $c + sx$ is convex. So it can equioscillate only at $-1$, at an inner point $x_1$ and at $1$. At $x_1$ the error has a minimum, so $e^{x_1} = s$. The equations $e(-1) = E$, $e(x_1) = -E$ and $e(1) = E$ give
$$ s = \sinh 1 = 1.17520 , \qquad x_1 = \ln s = 0.16144 , \qquad E = \tfrac12 \big( e^{-1} + s x_1 \big) = 0.27880 , $$
and $c = e^{-1} + s - E = 1.26428$. @exr:sw-unique shows that the best approximation is unique.

## Chebyshev polynomials

::: definition def:sw-chebyshev-polynomial (Chebyshev polynomial)
For $n \ge 0$ the **Chebyshev polynomial** $T_n$ is the function on $[-1, 1]$ with
$$ T_n(\cos \theta) = \cos n\theta \qquad (0 \le \theta \le \pi) . $$
:::

::: lean def:sw-chebyshev-polynomial
:::

The formula $\cos (n + 1)\theta + \cos (n - 1)\theta = 2 \cos\theta \cos n\theta$ gives the recurrence
$$ T_0(x) = 1 , \qquad T_1(x) = x , \qquad T_{n+1}(x) = 2x T_n(x) - T_{n-1}(x) . $$ {#eq:sw-chebyshev-recurrence}
So $T_n$ is a polynomial of degree $n$, and its leading coefficient is $2^{n-1}$ for $n \ge 1$. For example, $T_2(x) = 2x^2 - 1$ and $T_3(x) = 4x^3 - 3x$. On $[-1, 1]$ we have $|T_n| \le 1$, and
$$ T_n\Big( \cos \frac{k\pi}{n} \Big) = (-1)^k \qquad (k = 0, 1, \dots, n) . $$
So $T_n$ takes its largest absolute value $1$ at $n + 1$ points with alternating signs (@fig:sw-chebyshev). Its zeros are the $n$ points $\cos\big( (2k - 1)\pi / (2n) \big)$ for $k = 1, \dots, n$.

::: figure fig:sw-chebyshev {fig=n3-sw-chebyshev width=0.85}
The Chebyshev polynomial $T_5(x) = 16x^5 - 20x^3 + 5x$ on $[-1, 1]$. It takes the values $\pm 1$ at the six points $\cos(k\pi/5)$ with alternating signs (dots), and it has five zeros. The points crowd together near $\pm 1$.
:::

::: proposition prop:sw-chebyshev-minimal (Chebyshev polynomials have the least norm)
Let $n \ge 1$. Each polynomial $p(x) = x^n + \dots$ of degree $n$ with the leading coefficient $1$ satisfies $\max_{[-1, 1]} |p| \ge 2^{1-n}$. Equality holds for $p = 2^{1-n} T_n$.
:::

::: proof
Write $p = x^n - r$ with $r \in P_{n-1}$. Then $\max |p| = \lVert x^n - r \rVert \ge E_{n-1}(x^n)$. The polynomial $r_0 = x^n - 2^{1-n} T_n$ lies in $P_{n-1}$, since the leading terms cancel. The error $x^n - r_0 = 2^{1-n} T_n$ takes the values $\pm 2^{1-n}$ with alternating signs at the $n + 1 = (n - 1) + 2$ points $\cos(k\pi/n)$. By @thm:sw-equioscillation, $r_0$ is a best approximation of degree $n - 1$, and $E_{n-1}(x^n) = 2^{1-n}$.
:::

So $2^{1-n} T_n$ is the monic polynomial of degree $n$ that stays closest to $0$ on $[-1, 1]$. In the error formula of polynomial interpolation at the points $x_0, \dots, x_n$, the product $(x - x_0) \cdots (x - x_n)$ appears. It is monic of degree $n + 1$, and its norm is smallest when the $x_i$ are the zeros of $T_{n+1}$. For this reason the interpolation at these points comes close to the best approximation, as the table below shows.

## The Remez algorithm

For $n \ge 2$ the best approximation of $e^x$ has no closed form. Evgeny Remez gave in 1934 an algorithm that finds the points of @thm:sw-equioscillation by successive exchanges. A set of $n + 2$ points $x_0 < \dots < x_{n+1}$ is called a reference.

::: algorithm alg:sw-remez (The Remez exchange algorithm)
Input: $f \in C[-1, 1]$, the degree $n$, a grid of $m + 1$ points and a tolerance $\tau > 0$. Output: $p \in P_n$ and two bounds $|E| \le E_n(f) \le \lVert f - p \rVert$, where the norm is computed on the grid.

1. Use the grid $-1 + 2j/m$ for $j = 0, \dots, m$.
2. Start with the reference $x_i = -\cos\big( i\pi/(n + 1) \big)$, the points where $T_{n+1} = \pm 1$.
3. Solve the $n + 2$ linear equations $p(x_i) + (-1)^i E = f(x_i)$ for the $n + 1$ coefficients of $p$ and the number $E$.
4. Compute $e = f - p$ on the grid. Cut the grid into runs where $e$ keeps one sign, and take a point of largest $|e|$ in each run. While there are more than $n + 2$ points, drop the end point with the smaller $|e|$.
5. Since $e$ alternates at the reference, $|E| \le E_n(f)$ by @prop:sw-vallee-poussin. Stop when $\lVert f - p \rVert \le (1 + \tau)|E|$.
6. Otherwise, the points of step 4 form the new reference. Go to step 3.
:::

```go file=examples/N3/approx/approx.go region=remez
for it := 1; it <= 50; it++ {
    c, level := levelled(f, ref) // step 3: the levelled equations
    worst := 0.0
    for i, x := range xs {
        e[i] = f(x) - ChebVal(c, x)
        worst = math.Max(worst, math.Abs(e[i]))
    }
    res = Result{c, math.Abs(level), worst, ref, it}
    if worst <= (1+tol)*math.Abs(level) { // step 5: |E| <= E(n)(f) <= worst
        break
    }
    next := extremes(e, xs, n) // step 4: one extreme in each run of one sign
    if len(next) < n+2 {
        break // the grid is too coarse to see n+2 runs
    }
    ref = next // step 6: the exchange
}
```

The program stores $p$ by its coefficients in the basis $T_0, \dots, T_n$, which keeps the linear systems well conditioned. For $f(x) = e^x$, a grid of $200001$ points and $\tau = 10^{-9}$, the test prints the numbers of this table. The column "interpolant" gives the error of the polynomial that interpolates $e^x$ at the zeros of $T_{n+1}$.

| $n$ | best error | rounds | interpolant | ratio |
| --- | --- | --- | --- | --- |
| 1 | $2.7880 \cdot 10^{-1}$ | 2 | $3.7225 \cdot 10^{-1}$ | 1.335 |
| 2 | $4.5017 \cdot 10^{-2}$ | 3 | $5.6468 \cdot 10^{-2}$ | 1.254 |
| 3 | $5.5284 \cdot 10^{-3}$ | 3 | $6.6569 \cdot 10^{-3}$ | 1.204 |
| 4 | $5.4667 \cdot 10^{-4}$ | 3 | $6.3970 \cdot 10^{-4}$ | 1.170 |
| 5 | $4.5206 \cdot 10^{-5}$ | 3 | $5.1796 \cdot 10^{-5}$ | 1.146 |
| 6 | $3.2109 \cdot 10^{-6}$ | 3 | $3.6201 \cdot 10^{-6}$ | 1.127 |

Three rounds of step 3 are enough here, because the start reference is close to the final one. For $n = 1$ the best error agrees with $E = 0.27880$ above. For $n = 3$ the final reference is $-1$, $-0.6822$, $0.0495$, $0.7317$ and $1$, and @fig:sw-remez-error shows the error.

::: figure fig:sw-remez-error {fig=n3-sw-remez-error width=0.85}
The error $e^x - p_3^*(x)$ of the best approximation of degree $3$ to $e^x$ on $[-1, 1]$, with $p_3^*(x) = 0.99458 + 0.99567x + 0.54297x^2 + 0.17953x^3$. It takes the values $\pm 0.0055284$ (dashed lines) at the five points $-1$, $-0.6822$, $0.0495$, $0.7317$ and $1$, with alternating signs.
:::

The interpolant at the zeros of $T_{n+1}$ is within a factor $1.34$ of the best approximation in this table, and it needs no iteration. In practice this is often good enough.

::: check chk:sw-chebyshev
1. Find the best approximation of degree $0$ to $x^2$ on $[-1, 2]$, and the points of equioscillation.
2. Use @eq:sw-chebyshev-recurrence to compute $T_4$, and check that $T_4(\cos(\pi/4)) = -1$.
3. What is the smallest value of $\max_{[-1, 1]} |x^3 + a x^2 + b x + c|$?
:::
