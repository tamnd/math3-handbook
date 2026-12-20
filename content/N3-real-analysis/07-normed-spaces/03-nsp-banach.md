---
title: Banach spaces
---

The completeness results of Chapter 3 were about metric spaces. Most of their spaces carry a norm, and for these spaces completeness has a name of its own.

::: definition def:nsp-banach-space (Banach space)
A **Banach space** is a normed space that is complete for the metric $d(x, y) = \lVert x - y \rVert$.
:::

::: lean def:nsp-banach-space
:::

Each closed subspace of a Banach space is a Banach space, by @thm:cmpl-closed-subspace. Two equivalent norms on one space give the same Cauchy sequences, so the space is a Banach space for both or for neither. The next theorem collects the Banach spaces of the earlier chapters and adds a new one, the space of bounded continuous functions on a metric space.

::: theorem thm:nsp-ck-banach (Spaces of functions and sequences are complete)
These normed spaces are Banach spaces:

1. the space $B(X)$ of the bounded functions on a set $X$, with the sup norm;
2. the space $C_b(X)$ of the bounded continuous functions on a metric space $X$, with the sup norm;
3. the space $C(K)$ of the continuous functions on a compact metric space $K$, with the max norm;
4. the spaces $\ell^\infty$, $\ell^2$ and $\ell^1$.
:::

::: proof
Part 1 is @thm:cmpl-bounded-functions. For part 2, the sums and multiples of bounded continuous functions are bounded and continuous, so $C_b(X)$ is a subspace of $B(X)$. Let $f_n \in C_b(X)$ converge to $f$ in $B(X)$. This means that $f_n \to f$ uniformly on $X$, so $f$ is continuous by @thm:nsp-uniform-limit. Thus $C_b(X)$ is closed in $B(X)$, and it is complete by @thm:cmpl-closed-subspace. Part 3 is part 2 with $X = K$, since each continuous function on $K$ is bounded. The space $\ell^\infty$ is $B(X)$ for $X = \{ 1, 2, 3, \dots \}$, and $\ell^2$ is complete by @prop:cmpl-l2-complete.

For $\ell^1$ let $(x^{(n)})$ be a Cauchy sequence, and let $\varepsilon > 0$. Take $N$ with $\lVert x^{(n)} - x^{(m)} \rVert_1 < \varepsilon$ for $m, n \ge N$. For each $k$ the terms satisfy $|x^{(n)}_k - x^{(m)}_k| \le \lVert x^{(n)} - x^{(m)} \rVert_1$, so they form a Cauchy sequence of reals with some limit $x_k$. Fix $n \ge N$ and an integer $K$. For $m \ge N$,
$$ \sum_{k = 1}^{K} \big| x^{(n)}_k - x^{(m)}_k \big| < \varepsilon . $$
Let $m \to \infty$ in this finite sum, and then $K \to \infty$. This gives $\sum_k |x^{(n)}_k - x_k| \le \varepsilon$. So $x^{(n)} - x$ lies in $\ell^1$, and so does $x = x^{(n)} - (x^{(n)} - x)$. Also $\lVert x^{(n)} - x \rVert_1 \le \varepsilon$ for all $n \ge N$, and $x^{(n)} \to x$ in $\ell^1$.
:::

::: lean thm:nsp-ck-banach
:::

The same proof shows that $\ell^p$ is a Banach space for $1 \le p < \infty$, with the norm of @exr:ms-lp-spaces. @exr:nsp-c0-closed shows that $c_0$ is a closed subspace of $\ell^\infty$, so it is a Banach space too.

Some normed spaces are not complete. The space $C[0, 1]$ with $\lVert \cdot \rVert_1$ is not complete, by @prop:cmpl-l1-incomplete. The space $c_{00}$ is not closed in $\ell^\infty$, by @chk:nsp-normed, so it is not complete. The polynomials on $[0, 1]$ with the sup norm form a subspace of $C[0, 1]$, and the Taylor polynomials $\sum_{k \le n} x^k/k!$ converge uniformly to $e^x$ there. The function $e^x$ is not a polynomial, since none of its derivatives is $0$. So the subspace of polynomials is not closed, and it is not complete. The Weierstrass approximation theorem of N1 (@thm:weierstrass-approximation) says more: the closure of this subspace is all of $C[0, 1]$.

## Series in a normed space

In a normed space we can add finitely many vectors, and we can take limits. So a series has a meaning. Let $(x_k)$ be a sequence in a normed space $V$, with the partial sums $s_n = x_1 + \dots + x_n$. The series $\sum x_k$ [converges]{.idx} when $(s_n)$ converges in $V$, and its sum is the limit. It [converges absolutely]{.idx} when the real series $\sum \lVert x_k \rVert$ converges. In $\mathbb{R}$ an absolutely convergent series converges. This property of a normed space is the same as its completeness.

::: theorem thm:nsp-absolute-series (Absolutely convergent series)
A normed space $V$ is a Banach space exactly when each absolutely convergent series in $V$ converges in $V$. The sum of an absolutely convergent series in a Banach space satisfies
$$ \Big\lVert \sum_{k = 1}^\infty x_k \Big\rVert \le \sum_{k = 1}^\infty \lVert x_k \rVert . $$
:::

::: proof
Let $V$ be complete, and let $\sum \lVert x_k \rVert$ converge. For $m > n$ the triangle inequality gives
$$ \lVert s_m - s_n \rVert = \Big\lVert \sum_{k = n+1}^{m} x_k \Big\rVert \le \sum_{k = n+1}^{m} \lVert x_k \rVert \le \sum_{k = n+1}^{\infty} \lVert x_k \rVert . $$
The right side is a tail of a convergent series of reals, so it tends to $0$ as $n \to \infty$. Thus $(s_n)$ is a Cauchy sequence, and it converges since $V$ is complete. The inequality $\lVert s_n \rVert \le \sum_{k \le n} \lVert x_k \rVert$ holds for each $n$, and the norm is continuous, so the bound for the sum follows as $n \to \infty$. The converse is @exr:nsp-absolute-series.
:::

::: lean thm:nsp-absolute-series
:::

The M-test of N1 (@thm:weierstrass-m-test) is this theorem in the Banach space $B(X)$. The space $X$ can now be any set, and the functions can be maps into $\mathbb{R}^m$ or into another Banach space.

::: proposition prop:nsp-m-test (Weierstrass M-test)
Let $X$ be a set, let $u_k \in B(X)$, and let $M_k$ be numbers with $\lVert u_k \rVert_\infty \le M_k$ and $\sum M_k$ convergent. Then $\sum u_k$ converges uniformly on $X$ to a bounded function $f$, and
$$ \Big\lVert f - \sum_{k = 1}^{n} u_k \Big\rVert_\infty \le \sum_{k = n+1}^{\infty} M_k \quad \text{for each } n . $$
If $X$ is a metric space and each $u_k$ is continuous, then $f$ is continuous.
:::

::: proof
The series $\sum u_k$ converges absolutely in $B(X)$, since $\sum \lVert u_k \rVert_\infty \le \sum M_k$. The space $B(X)$ is complete, so the series converges in $B(X)$ by @thm:nsp-absolute-series, and convergence in $B(X)$ is uniform convergence. The difference $f - s_n$ is the sum of the series $\sum_{k > n} u_k$, and the bound of @thm:nsp-absolute-series gives the tail bound. If each $u_k$ is continuous, the partial sums lie in the closed subspace $C_b(X)$, and so does their limit $f$.
:::

::: lean prop:nsp-m-test
:::

::: example ex:nsp-cosine-series (A series of cosines)
Let $u_k(x) = \cos(kx)/k^2$ on $[0, 2\pi]$. Then $\lVert u_k \rVert_\infty = 1/k^2 = M_k$, and $\sum 1/k^2$ converges. So the series converges uniformly, and its sum $f$ is continuous. The partial sum $s_n$ lies in the band of half width $t_n = \sum_{k > n} 1/k^2$ about $f$. The theory of Fourier series of N8 gives the sum in closed form:
$$ f(x) = \sum_{k = 1}^{\infty} \frac{\cos kx}{k^2} = \frac{\pi^2}{6} - \frac{\pi x}{2} + \frac{x^2}{4} \qquad (0 \le x \le 2\pi) . $$
At $x = 0$ all the terms equal $M_k$, so the distance from $s_n$ to $f$ equals $t_n$, and the bound of the M-test is the exact distance. @fig:nsp-m-test shows the band for $n = 2$, with $t_2 = \pi^2/6 - \tfrac54 \approx 0.395$.
:::

::: figure fig:nsp-m-test {fig=n3-nsp-m-test width=0.85}
The parabola $f$, the sum of $\sum \cos(kx)/k^2$ on $[0, 2\pi]$, inside the band of half width $t_2 \approx 0.395$. The partial sum $s_2$ stays in the band and touches its lower edge at $0$ and $2\pi$. The dashed partial sum $s_8$, with $t_8 \approx 0.118$, lies closer to $f$.
:::

The M-test asks for absolute convergence of the norms. Some series of functions converge uniformly without it, such as $\sum (-1)^k x^k/k$ on $[0, 1]$, whose terms have the norms $1/k$. There the alternating series test (@thm:alternating-series-test) gives the tail bound $x^{n+1}/(n+1) \le 1/(n+1)$ at each point.

::: check chk:nsp-banach
1. Is $\{ f \in C[0, 1] : f(0) = 0 \}$, with the sup norm, a Banach space? Is $\{ f \in C[0, 1] : f(0) > 0 \}$ a subspace?
2. Use the M-test to show that $\sum_{k \ge 1} x^k/k^2$ converges uniformly on $[-1, 1]$. Bound the distance from $f$ to the partial sum $s_{10}$.
3. Let $x_k \in \ell^1$ be the sequence with the term $2^{-k}$ in place $k$ and $0$ elsewhere. Does $\sum x_k$ converge in $\ell^1$? What is its sum?
:::
