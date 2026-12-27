---
title: End points, and holomorphic functions
---

## The ends help

For the interval the picture is different. By part 1 of @cor:jkbn-jackson-interval, $E_n(f) = E_n^*(g)$ with $g(\theta) = f(\cos \theta)$. So the rate belongs to $g$ and not to $f$. Near $x = \pm 1$ the function $g$ can be smoother than $f$, because $1 - \cos \theta$ is about $\frac{\theta^2}{2}$.

::: example ex:jkbn-square-root (A root at the end)
Let $f(x) = \sqrt{1 - x}$. This function is Hölder continuous with the exponent $\frac12$ and with no larger one. So $\omega(f, \delta) = \sqrt\delta$, and part 2 of the corollary gives only $E_n(f) = O(n^{-1/2})$. But
$$ g(\theta) = \sqrt{1 - \cos \theta} = \sqrt2 \, \Big| \sin \frac\theta2 \Big| $$
is a Lipschitz function with the constant $\frac{\sqrt2}{2}$. So $E_n(f) \le \frac{\pi \sqrt2}{4(n+1)} < \frac{1.12}{n+1}$. The true numbers are $0.0490587$ for $n = 4$ and $0.0123743$ for $n = 16$. The product $n E_n(f)$ is near $0.2$.

If the root is inside the interval, there is no such gain. For $\sqrt{|x|}$ the function $g(\theta) = \sqrt{|\cos \theta|}$ is only Hölder continuous with the exponent $\frac12$. By @thm:jkbn-inverse the rate $n^{-1/2}$ cannot be improved to $n^{-\alpha}$ with $\alpha > \frac12$.
:::

A theorem of Timan makes this visible at each point. There is a number $C$ such that for each $f \in C[-1, 1]$ and each $n \ge 1$ some $p \in \mathcal{P}_n$ satisfies
$$ |f(x) - p(x)| \le C \, \omega \Big( f, \, \frac{\sqrt{1 - x^2}}{n} + \frac{1}{n^2} \Big) \qquad (-1 \le x \le 1) . $$
We state it without a proof; see [@devorelorentz1993, Chapter 8]. The distance is $\frac1n$ in the middle and $\frac{1}{n^2}$ at the ends. These are the two sizes of the inequalities of Bernstein and Markov.

## Holomorphic functions

If $f$ has more than derivatives, then the rate is more than a power. In this subsection the functions and the polynomials may have complex values, and $E_n(f)$ is the distance to the complex polynomials of degree at most $n$. For real $f$ this is the same number, since the real part of a polynomial is a better approximation on $[-1, 1]$.

For $\rho > 1$ let $D_\rho$ be the open set inside the ellipse with the foci $\pm 1$ and the half axes $\frac12 (\rho + \frac1\rho)$ and $\frac12 (\rho - \frac1\rho)$. This curve is often called the Bernstein ellipse. The map
$$ z = \tfrac12 \Big( w + \frac1w \Big) $$ {#eq:jkbn-joukowski}
takes each circle $|w| = R$ with $R > 1$ to the ellipse of $R$, and the circle $|w| = 1$ to $[-1, 1]$. So the ring $\frac1\rho < |w| < \rho$ goes to $D_\rho$, where $w$ and $\frac1w$ give the same point.

::: theorem thm:jkbn-analytic (Bernstein's bound for holomorphic functions) {lean="none: Mathlib has no rate of polynomial approximation; the proof comes with the Lean file of the volume"}
Let $\rho > 1$, and let $f$ be holomorphic in $D_\rho$ with $|f| \le M$ there. Then for all $n \ge 0$
$$ E_n(f) \le \frac{2M}{\rho - 1} \, \rho^{-n} . $$
:::

::: proof
The function $F(w) = f \big( \frac12 (w + \frac1w) \big)$ is holomorphic in the ring $\frac1\rho < |w| < \rho$, with $|F| \le M$. Let $F(w) = \sum_{k \in \mathbb{Z}} c_k w^k$ be its Laurent series (@thm:laur-laurent). Since $F(\frac1w) = F(w)$, we have $c_{-k} = c_k$. The formula $c_k = \frac{1}{2\pi i} \int_{|w| = R} F(w) w^{-k-1} \, dw$ gives $|c_k| \le M R^{-k}$ for each $R < \rho$, so $|c_k| \le M \rho^{-k}$ for $k \ge 0$. With $w = e^{i\theta}$ and $x = \cos \theta$ we get
$$ f(x) = c_0 + 2 \sum_{k=1}^\infty c_k \cos k\theta = c_0 + 2 \sum_{k=1}^\infty c_k T_k(x) . $$
The sum up to $k = n$ is a polynomial of degree at most $n$. The error is at most $2 \sum_{k > n} M \rho^{-k} = \frac{2M}{\rho - 1} \rho^{-n}$.
:::

The series in the proof is the Chebyshev series of $f$. For the converse we need to know how fast a polynomial grows in the plane. @thm:chba-growth has the exact answer for real $x$. For complex points the following is enough.

::: lemma lem:jkbn-walsh (Growth on an ellipse) {lean="none: Mathlib has no such lemma; it comes with the Lean file of the volume"}
Let $p$ be a complex polynomial of degree at most $n$ with $|p| \le 1$ on $[-1, 1]$. If $z = \frac12 (w + \frac1w)$ with $|w| \ge 1$, then $|p(z)| \le |w|^n$.
:::

::: proof
The function $G(u) = u^n \, p \big( \frac12 (u + \frac1u) \big)$ is a polynomial in $u$. For $|u| = 1$ the point $\frac12 (u + \frac1u)$ is in $[-1, 1]$, so $|G(u)| \le 1$. By the maximum principle (@cor:cif-maximum-boundary) $|G(u)| \le 1$ for $|u| \le 1$. We put $u = \frac1w$ and get $|w|^{-n} |p(z)| \le 1$.
:::

::: theorem thm:jkbn-analytic-converse (Bernstein's converse) {lean="none: Mathlib has no inverse theorem of approximation; the proof comes with the Lean file of the volume"}
Let $f$ be continuous on $[-1, 1]$ and $\rho > 1$ with $\limsup_{n \to \infty} E_n(f)^{1/n} \le \frac1\rho$. Then $f$ is the restriction of a holomorphic function on $D_\rho$.
:::

::: proof
Let $1 < R < R' < \rho$. There is a $C$ with $E_n(f) \le C R'^{-n}$ for all $n \ge 0$. Let $p_n$ be a best approximation of degree at most $n$. On $[-1, 1]$ we have $|p_{n+1} - p_n| \le 2 C R'^{-n}$. So $|p_{n+1} - p_n| \le 2 C R'^{-n} R^{n+1}$ on $D_R$ by @lem:jkbn-walsh. Since $R < R'$, the series $p_0 + \sum_{n \ge 0} (p_{n+1} - p_n)$ converges uniformly on $D_R$. Its sum is holomorphic there (@thm:cif-weierstrass), and it is equal to $f$ on $[-1, 1]$. The functions for two different $R$ agree on $[-1, 1]$, so they agree on the smaller set by the identity theorem (@thm:cif-identity). Together they define a holomorphic function on $D_\rho$.
:::

The two theorems fit together. If $\rho > 1$ is the largest number such that $f$ is holomorphic in $D_\rho$, then $\limsup E_n(f)^{1/n} = \frac1\rho$. For the upper bound we use @thm:jkbn-analytic for each $R < \rho$. To find the rate, one looks for the singularity on the smallest ellipse.

::: example ex:jkbn-pole-rate (A function with two poles)
The function $\frac{1}{1 + 25 x^2}$ has the poles $\pm \frac i5$. An ellipse passes through them if $\frac12 (\rho - \frac1\rho) = \frac15$. So $\rho = \frac{1 + \sqrt{26}}{5} = 1.2198039$, and $E_n^{1/n}$ has the upper limit $\frac1\rho = 0.8198039$. The exact formula in @ex:chba-pole has the same number. On the real line this function has derivatives of all orders, and nothing on the line shows why 1.22 and not 2 is its number. @fig:jkbn-ellipse shows the reason.
:::

::: figure fig:jkbn-ellipse {fig=n23-jkbn-ellipse width=0.8}
The ellipses with the foci $\pm 1$ (dots) for $\rho = 1.1$ (dotted), $1.2198$ (solid) and $1.5$ (dashed). The solid one passes through the poles $\pm \frac i5$ of $\frac{1}{1 + 25 x^2}$ (crosses).
:::

@fig:jkbn-rates puts the results of the chapter together. On two logarithmic scales a power of $n$ is a line, and $\rho^{-n}$ bends down.

::: figure fig:jkbn-rates {fig=n23-jkbn-rates width=0.9}
The best errors $E_n(f)$ for even $n$ from 2 to 32 on logarithmic scales. The two lines with the rate $n^{-1}$ belong to $|x|$ (upper) and $\sqrt{1 - x}$ (lower), and the steep line with the rate $n^{-3}$ belongs to $|x|^3$. The dashed curve belongs to $\frac{1}{1 + 25x^2}$. It begins above all lines and crosses the first two near $n = 17$ and $n = 20$.
:::

For moderate $n$ a power can be better than a geometric rate with $\rho$ near 1. The dashed curve falls below the line of $|x|^3$ only near $n = 60$.

::: check chk:jkbn-analytic
1. For which $\rho$ is $\frac{1}{x - 2}$ holomorphic in $D_\rho$?
2. Suppose that $E_n(f) \le 3^{-n}$ for all $n$. What does this say about $f(x)$ at $x = 1.5$?
3. Why does @ex:jkbn-square-root not contradict @thm:jkbn-inverse?
:::
