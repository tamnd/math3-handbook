---
title: The error of interpolation
---

Interpolate $e^{x}$ at the five points $0, \frac{1}{4}, \frac{1}{2}, \frac{3}{4}, 1$. The largest error on $[0, 1]$ is $5.3 \cdot 10^{-5}$. Where does this number come from, and would 20 points do better? The error formula answers both questions. It has the same shape as Taylor's remainder (@thm:taylor-lagrange), with the node polynomial in place of $(x - a)^{n + 1}$.

## The error formula

::: theorem thm:itp-error (Error of polynomial interpolation) {lean="none: the proof needs Rolle's theorem n + 1 times for the function of the error, and it is long"}
Let $f \in C^{n + 1}[a, b]$, let $x_0, \dots, x_n$ be distinct points of $[a, b]$ and let $p_n \in \mathcal{P}_n$ interpolate $f$ at them. For each $x \in [a, b]$ there is a $\xi$ in the least interval that holds $x$ and the nodes, with
$$ f(x) - p_n(x) = \frac{f^{(n + 1)}(\xi)}{(n + 1)!} \, \ell(x) . $$ {#eq:itp-error}
:::

::: proof
At a node both sides are $0$. Otherwise add $x$ as a node $x_{n + 1}$. By Newton's form (@prop:itp-newton) the interpolant at $x_0, \dots, x_n, x$ is $p_n(t) + f[x_0, \dots, x_n, x] \, \ell(t)$, and at $t = x$ it equals $f(x)$. So $f(x) - p_n(x) = f[x_0, \dots, x_n, x] \, \ell(x)$, and @thm:itp-divided-mean replaces the divided difference by $f^{(n + 1)}(\xi)/(n + 1)!$.
:::

Taking the largest values over $[a, b]$ gives the bound
$$ \lVert f - p_n \rVert_\infty \le \frac{\lVert f^{(n + 1)} \rVert_\infty}{(n + 1)!} \, \lVert \ell \rVert_\infty . $$ {#eq:itp-error-bound}
The first factor depends on $f$ only; the second depends on the nodes only. A non-example: for $f(x) = \lvert x \rvert$ on $[-1, 1]$ the theorem says nothing, since $f'$ does not exist at $0$. @sec:itp-runge shows that the error still tends to $0$ on good nodes, but only like $1/n$.

## Equispaced nodes

::: proposition prop:itp-ell-equispaced (The node polynomial of equispaced nodes) {lean="none: the proof is long: a count of the factors of the node polynomial on each subinterval"}
For the nodes $x_j = a + jh$, $j = 0, \dots, n$, with $h = (b - a)/n$, and $x \in [a, b]$,
$$ \lvert \ell(x) \rvert \le \frac{n! \, h^{n + 1}}{4} . $$
:::

::: proof
Let $x \in [x_i, x_{i + 1}]$. Then $\lvert (x - x_i)(x - x_{i + 1}) \rvert \le h^2/4$. For $k < i$ we have $\lvert x - x_k \rvert \le (i + 1 - k) h$, and for $k > i + 1$ we have $\lvert x - x_k \rvert \le (k - i) h$. So $\lvert \ell(x) \rvert \le \frac{h^2}{4} h^{n - 1} (i + 1)! \, (n - i)!$. Finally $(i + 1)! \, (n - i)! = (n + 1)!/\binom{n + 1}{i + 1} \le n!$, since the binomial coefficient is at least $n + 1$.
:::

For $e^{x}$ on $[0, 1]$ with $n = 4$, @eq:itp-error-bound and the proposition give $e/(4 \cdot 5 \cdot 4^{5}) = 1.3 \cdot 10^{-4}$, against the true $5.3 \cdot 10^{-5}$. With $n = 19$ the bound is below $10^{-27}$: every derivative of $e^{x}$ is at most $e$, and $(n + 1)!$ wins. For Runge's function the derivatives grow like $n! \, 5^{n}$, and the bound tends to infinity.

## Where the error lives

The bound of @prop:itp-ell-equispaced comes from the end gaps. In the middle, $\lvert \ell \rvert$ is much smaller, as @fig:itp-node-polynomial shows for 12 nodes.

::: figure fig:itp-node-polynomial {fig=c1-itp-node-polynomial width=0.9}
The size $\lvert \ell(x) \rvert$ of the node polynomial on $[-1, 1]$, on a scale of powers of ten, for 12 equally spaced nodes (black) and 12 Chebyshev points (accent). The equispaced arches rise from $3 \cdot 10^{-5}$ in the middle to $6 \cdot 10^{-3}$ in the end gaps. The highest Chebyshev arch, in the middle, reaches $2^{-10} \approx 10^{-3}$, and the arches get lower toward the ends.
:::

Potential theory makes this exact [@trefethen2019, Chapter 12]. For $n + 1$ equispaced nodes in $[-1, 1]$ and $x$ between nodes, $\lvert \ell(x) \rvert$ behaves like $e^{n \phi(x)}$ with
$$ \phi(x) = \frac{1}{2} \int_{-1}^{1} \log \lvert x - t \rvert \, dt = \frac{(1 + x) \log(1 + x) + (1 - x) \log(1 - x)}{2} - 1 . $$
So $\phi(0) = -1$ and $\phi(\pm 1) = \log 2 - 1$: the end gaps beat the middle by a factor near $2^{n}$. The same formula with complex $x$ gives the region where $f$ must be analytic. Interpolation on equispaced nodes converges at $x$ when $f$ is analytic inside the level curve of $\phi$ through $x$. Runge's function has poles at $\pm i/5$, with $\phi(i/5) = \phi(0.7267)$. So its interpolants converge for $\lvert x \rvert < 0.7267$ and diverge beyond. For Chebyshev points the corresponding potential is constant on $[-1, 1]$. So no arch beats another by a factor that grows exponentially with $n$, and $\lvert \ell(x) \rvert \le 2^{1 - n}$ everywhere.

::: pitfall pit:itp-error-unknown
The bound @eq:itp-error-bound needs $\lVert f^{(n + 1)} \rVert_\infty$, which is rarely known. Do not read a small $\lVert \ell \rVert_\infty$ as a small error: the derivatives of order $n + 1$ can grow faster than $(n + 1)!$, as for Runge's function.
:::

::: check chk:itp-error
1. Bound the error of linear interpolation of $f$ between $x_0$ and $x_1 = x_0 + h$ by $\lVert f'' \rVert_\infty$.
2. Use @eq:itp-error to bound the error of the quadratic interpolant of $\sin$ at $0, \frac{\pi}{4}, \frac{\pi}{2}$, with @prop:itp-ell-equispaced.
3. Why is the error formula exact, with $f^{(n + 1)}$ constant, for $f \in \mathcal{P}_{n + 1}$?
:::
