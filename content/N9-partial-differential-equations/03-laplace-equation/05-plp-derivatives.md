---
title: Derivatives
---

## The gradient bound

A harmonic function is a mean of its values. If we move the ball a little, the mean changes only a little. This bounds the derivatives by the size of the function.

::: proposition prop:plp-gradient (Bounds for the derivatives) {lean="none: needs the mean value property for harmonic functions on balls of R^n, which Mathlib has only in the plane"}
Let $u$ be harmonic on $U$ and let $\bar B(x, r) \subseteq U$.

1. $\displaystyle |\nabla u(x)| \le \frac{2 \omega_{n-1}}{\omega_n r} \max_{\partial B(x, r)} |u| \le \frac{n}{r} \max_{\partial B(x, r)} |u|$.
2. For each multi-index $\alpha$ with $|\alpha| = k \ge 1$,
$$ |D^\alpha u(x)| \le \Big( \frac{nk}{r} \Big)^k \max_{\bar B(x, r)} |u| . $$ {#eq:plp-derivative-bound}
:::

::: proof
*Part 1.* Let $e$ be a unit vector and let $h > 0$ be so small that $\bar B(x, r + h) \subseteq U$. Let $M_h$ be the maximum of $|u|$ over $\bar B(x, r + h)$. Put $B = B(x, r)$ and $B' = B(x + he, r)$. By the mean value property over both balls,
$$ u(x + he) - u(x) = \frac{1}{\omega_n r^n} \Big( \int_{B' \setminus B} u \, dy - \int_{B \setminus B'} u \, dy \Big) , $$
because the part $B \cap B'$ cancels. A line parallel to $e$ meets $B$ in an interval, and it meets $B'$ in the same interval moved by $h$. So it meets $B' \setminus B$ in a set of length at most $h$. The lines that meet $B$ form a ball of dimension $n - 1$ and radius $r$. Hence the volume of $B' \setminus B$ is at most $h \omega_{n-1} r^{n-1}$, and the same holds for $B \setminus B'$. Therefore
$$ \frac{|u(x + he) - u(x)|}{h} \le \frac{2 \omega_{n-1} r^{n-1}}{\omega_n r^n} \, M_h = \frac{2 \omega_{n-1}}{\omega_n r} \, M_h . $$
Let $h \to 0$. By uniform continuity $M_h$ tends to the maximum of $|u|$ over $\bar B(x, r)$. By part 2 of @thm:plp-strong-maximum for $u$ and $-u$, this is the maximum over $\partial B(x, r)$. So the first bound holds for $|e \cdot \nabla u(x)|$. If $\nabla u(x) \ne 0$, take $e = \nabla u(x)/|\nabla u(x)|$.

For the second bound we need $2\omega_{n-1} \le n\omega_n$. The unit ball contains the double cone of the points $(y, t)$ with $y \in \mathbb{R}^{n-1}$ and $|y| < 1 - |t|$. Its volume is $\omega_{n-1} \int_{-1}^1 (1 - |t|)^{n-1} \, dt = \frac{2 \omega_{n-1}}{n}$.

*Part 2.* We use induction on $k$. For $k = 1$ it follows from part 1. Let $k \ge 2$ and write $D^\alpha u = \partial_i (D^\beta u)$ with $|\beta| = k - 1$. The function $D^\beta u$ is harmonic by @cor:plp-smooth. Let $M = \max_{\bar B(x, r)} |u|$. Part 1 on the ball of radius $\frac{r}{k}$ gives
$$ |D^\alpha u(x)| \le \frac{nk}{r} \max_{\bar B(x, r/k)} |D^\beta u| . $$
For $y \in \bar B(x, \frac{r}{k})$ the closed ball around $y$ with radius $\frac{(k-1) r}{k}$ lies in $\bar B(x, r)$. By the induction hypothesis on this ball,
$$ |D^\beta u(y)| \le \Big( \frac{n(k - 1) k}{(k - 1) r} \Big)^{k-1} M = \Big( \frac{nk}{r} \Big)^{k-1} M . $$
The product of the two bounds is @eq:plp-derivative-bound.
:::

The first constant is $\frac{4}{\pi} \cdot \frac1r$ in the plane and $\frac32 \cdot \frac1r$ in $\mathbb{R}^3$. @exr:plp-gradient proves the bound $\frac{n}{r}$ by the divergence theorem.

::: example ex:plp-gradient-numbers (A temperature gradient)
In a body without sources all temperatures lie between $0$ and $100$ degrees. How large can the gradient be at a point with the distance $2$ cm from the surface? Apply part 1 to $u - 50$, which has the size at most $50$. For $n = 3$ and each $r < 2$ the gradient is at most $\frac{3}{2r} \cdot 50$. So it is at most $37.5$ degrees per cm.
:::

## Analyticity

::: proposition prop:plp-analytic (Harmonic functions are analytic) {lean="none: this library has only the case of the plane, not that of `ℝⁿ`"}
Let $u$ be harmonic on $U$ and let $\bar B(x_0, r) \subseteq U$. Then for $|h| < \frac{r}{2 e n^{3/2}}$ the Taylor series of $u$ at $x_0$ converges absolutely, and
$$ u(x_0 + h) = \sum_\alpha \frac{D^\alpha u(x_0)}{\alpha!} \, h^\alpha . $$ {#eq:plp-taylor}
:::

::: proof
Let $M = \max_{\bar B(x_0, r)} |u|$ and $s = \frac{r}{2}$. Then $|h| < s$. For each point $y$ on the segment from $x_0$ to $x_0 + h$ the ball $\bar B(y, s)$ lies in $\bar B(x_0, r)$. By @eq:plp-derivative-bound and the multinomial theorem,
$$ \sum_{|\alpha| = k} \frac{|D^\alpha u(y)|}{\alpha!} \, |h^\alpha| \le M \Big( \frac{nk}{s} \Big)^k \sum_{|\alpha| = k} \frac{|h^\alpha|}{\alpha!} = M \Big( \frac{nk}{s} \Big)^k \frac{(|h_1| + \dots + |h_n|)^k}{k!} . $$
Here $|h_1| + \dots + |h_n| \le \sqrt n \, |h|$, and $\frac{k^k}{k!} \le e^k$, since $\frac{k^k}{k!}$ is one term of the series of $e^k$. So the left side is at most $M q^k$ with
$$ q = \frac{e n^{3/2} |h|}{s} = \frac{2 e n^{3/2} |h|}{r} < 1 . $$
With $y = x_0$ this shows that the series converges absolutely. By Taylor's formula (part 1 of @thm:taylor-higher-order-rn) the difference between $u(x_0 + h)$ and the terms with $|\alpha| < k$ is a sum of the same form, with some $y$ on the segment. It is at most $M q^k$, which tends to $0$.
:::

So a harmonic function on a connected set $U$ that is $0$ on a small ball is $0$ on all of $U$. To see this, let $E$ be the set of points of $U$ at which all $D^\alpha u$ are $0$. It is closed in $U$. By @eq:plp-taylor it is open. It is not empty, so $E = U$.

## Liouville's theorem

::: corollary cor:plp-liouville (Liouville's theorem) {lean="none: this library has only the case of the plane, not that of `ℝⁿ`"}
Let $u$ be harmonic on all of $\mathbb{R}^n$.

1. If $u$ is bounded, then $u$ is constant.
2. If there are $C$ and an integer $k \ge 0$ with $|u(x)| \le C(1 + |x|)^k$ for all $x$, then $u$ is a polynomial of degree at most $k$.
:::

::: proof
Let $|u| \le M$. By @prop:plp-gradient, $|\nabla u(x)| \le \frac{nM}{r}$ for each $r > 0$. Let $r \to \infty$. Then $\nabla u = 0$, and $u$ is constant by @prop:zero-derivative-constant-rn. Part 2 uses the derivatives of order $k + 1$ in the same way, and @exr:plp-polynomial asks for it.
:::

The polynomial $x_1^2 - x_2^2$ shows that part 2 is sharp for $k = 2$. A bound on one side is enough for part 1 (@exr:plp-positive).

## Limits

::: proposition prop:plp-limits (Limits of harmonic functions) {lean="none: Mathlib has no theorem that a locally uniform limit of harmonic functions on R^n is harmonic"}
Let $u_1, u_2, \dots$ be harmonic on $U$, and let $u_k \to u$ uniformly on each compact subset of $U$. Then $u$ is harmonic on $U$, and $D^\alpha u_k \to D^\alpha u$ uniformly on each compact subset of $U$, for each $\alpha$.
:::

::: proof
The limit $u$ is continuous. For $\bar B(x, r) \subseteq U$ the functions converge uniformly on the sphere, so $M_{u_k}(x, r) \to M_u(x, r)$. Since $M_{u_k}(x, r) = u_k(x) \to u(x)$, we get $u(x) = M_u(x, r)$. By @thm:plp-converse, $u$ is harmonic.

Let $K \subset U$ be compact. Choose $r > 0$ such that the set $K_r$ of all points with distance at most $r$ from $K$ lies in $U$. It is compact. For $x \in K$ and $|\alpha| = m \ge 1$, the bound @eq:plp-derivative-bound for the harmonic function $u_k - u$ gives
$$ |D^\alpha u_k(x) - D^\alpha u(x)| \le \Big( \frac{nm}{r} \Big)^m \max_{K_r} |u_k - u| \longrightarrow 0 . $$
:::

For general functions this is false: $\frac1k \sin(kx) \to 0$ uniformly on $\mathbb{R}$, and the derivatives $\cos(kx)$ do not converge.

::: check chk:plp-derivatives
1. Let $u$ be harmonic on $B(0, 1) \subset \mathbb{R}^2$ with $|u| \le 1$. Bound $|\nabla u(0)|$, and compare with $u = x_1$.
2. Is a harmonic function on $\mathbb{R}^n$ with $|u(x)| \le 5 + \sqrt{|x|}$ constant?
3. Let $u$ be harmonic on $\mathbb{R}^2$ and $0$ for $x_1^2 + x_2^2 < 1$. What is $u(7, 7)$?
:::
