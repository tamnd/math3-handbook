---
title: Weyl's law
---

How many eigenvalues of $U$ are at most $\lambda$? For a string of length $L$ there are about $\frac{L\sqrt\lambda}{\pi}$ (@eq:strm-weyl). In higher dimensions no formula for the $\lambda_k$ exists in general, but the count has a simple limit. It sees the volume of $U$ and nothing else. We begin with a cube, where the count is a count of lattice points.

::: lemma lem:psv-cube (Counting on a cube) {lean="none: Mathlib has no comparison of the number of lattice points in a ball with its volume"}
Let $a, \lambda > 0$ and $R = \frac{a\sqrt\lambda}{\pi}$. Let $N_0$ be the number of the $m \in \mathbb{Z}^n$ with all $m_i \ge 1$ and $|m| \le R$, and $N_1$ the number with all $m_i \ge 0$ and $|m| \le R$. Then $N_0$ is the function $N(\lambda)$ of an open cube of side $a$, and
$$ \frac{\omega_n}{2^n} \max(R - \sqrt n, 0)^n \le N_0 \le \frac{\omega_n}{2^n} R^n \le N_1 \le \frac{\omega_n}{2^n} (R + \sqrt n)^n . $$ {#eq:psv-cube}
:::

::: proof
The eigenvalues of the cube are $\frac{\pi^2}{a^2} |m|^2$ with $m_i \ge 1$ (@eq:psv-box and the remark after @prop:psv-classical). This is the first claim. Let $O$ be the set of the points $y \in \mathbb{R}^n$ with all $y_i \ge 0$. The part of the ball $|y| \le \rho$ in $O$ has the volume $2^{-n} \omega_n \rho^n$.

For $N_0$ attach to $m$ the unit cube with $m$ as its corner farthest from $0$. These cubes do not overlap, and they lie in $O$ and in the ball of radius $R$. They cover each $y \in O$ with $|y| \le R - \sqrt n$ and all $y_i > 0$, since rounding up moves $y$ by at most $\sqrt n$. For $N_1$ attach to $m$ the unit cube with $m$ as its corner nearest to $0$. These cubes cover the part of the ball of radius $R$ in $O$, by rounding down. They lie in $O$ and in the ball of radius $R + \sqrt n$.
:::

::: theorem thm:psv-weyl (Weyl's law) {lean="none: Mathlib has no Weyl law for the Dirichlet eigenvalues"}
Let $U \subset \mathbb{R}^n$ be bounded, open and not empty, and let $\partial U$ be a null set. Then
$$ \lim_{\lambda \to \infty} \frac{N(\lambda)}{\lambda^{n/2}} = \frac{\omega_n |U|}{(2\pi)^n} . $$ {#eq:psv-weyl}
:::

This is **Weyl's law**. The plan of the proof: cubes inside $U$ bound $N(\lambda)$ from below by @cor:psv-monotone. Cubes that cover $U$ bound it from above, if on each cube we count cosines and not sines. @fig:psv-bracketing shows both families.

::: figure fig:psv-bracketing {fig=n9-psv-bracketing width=0.95}
A plane region between two families of squares of side $a$. The dark squares lie inside the region. The light squares also meet it. (a) $a = \frac14$. (b) $a = \frac18$. As $a \to 0$ the total area of the light squares tends to $0$, because the boundary is a null set.
:::

::: proof
Fix $a > 0$ and divide $\mathbb{R}^n$ into closed cubes of side $a$ with corners in $a\mathbb{Z}^n$. Let $p$ be the number of these cubes that are contained in $U$, and $q$ the number of those that meet $U$.

*Step 1, the lower bound.* The interiors of the $p$ inner cubes are disjoint open subsets of $U$. By part 2 of @cor:psv-monotone and the lemma,
$$ N(\lambda) \ge p N_0 \ge p \, \frac{\omega_n}{2^n} \Big( \frac{a\sqrt\lambda}{\pi} - \sqrt n \Big)^n \quad \text{for large } \lambda , \qquad \liminf_{\lambda \to \infty} \frac{N(\lambda)}{\lambda^{n/2}} \ge \frac{\omega_n}{(2\pi)^n} \, p a^n . $$

*Step 2, a function on one outer cube.* Let $u \in V(U)$, extended by $0$, and let $Q$ be one of the open outer cubes, moved to $(0, a)^n$. For $m$ with all $m_i \ge 0$ let $C_m = \prod_i \cos \frac{m_i \pi x_i}{a}$ and $\lambda_m = \frac{\pi^2}{a^2} |m|^2$. For $m_i \ge 1$ let $C_{m,i}$ be the same product with a sine in place of the cosine in the variable $x_i$. Then
$$ \int_Q \partial_i u \; C_{m,i} \, dx = -\frac{m_i \pi}{a} \int_Q u \, C_m \, dx . $$ {#eq:psv-by-parts}
For a test function $u$ this is an integration by parts in $x_i$, without boundary terms because the sine is $0$ for $x_i = 0$ and $x_i = a$. For $u \in V(U)$ it follows by limits. By @prop:psv-rectangle the $C_m$ are complete on $Q$, and so are the $C_{m,i}$ for each fixed $i$. For $m_i \ge 1$ the norms satisfy $\lVert C_{m,i} \rVert = \lVert C_m \rVert$. Let $u_m = \int_Q u \, C_m \, dx \, / \, \lVert C_m \rVert$. By Parseval's identity for both systems,
$$ \int_Q u^2 \, dx = \sum_m u_m^2 , \qquad \int_Q |\nabla u|^2 \, dx = \sum_{i=1}^n \sum_m \Big( \frac{m_i \pi}{a} \Big)^2 u_m^2 = \sum_m \lambda_m u_m^2 . $$
So if $u_m = 0$ for all $m$ with $\lambda_m \le \lambda$, then $\int_Q |\nabla u|^2 \, dx > \lambda \int_Q u^2 \, dx$, or $u = 0$ almost everywhere on $Q$.

*Step 3, the upper bound.* We claim that $N(\lambda) \le q N_1$. Let $E$ be the span of the $\varphi_k$ with $\lambda_k \le \lambda$. Its dimension is $N(\lambda)$, and $D(u, u) \le \lambda \lVert u \rVert^2$ on $E$. Suppose that $N(\lambda) > q N_1$. On each of the $q$ outer cubes there are $N_1$ products $C_m$ with $\lambda_m \le \lambda$. To be orthogonal to all of them is a system of $q N_1$ linear equations for $u \in E$. So it has a solution $u \ne 0$ in $E$. The outer cubes cover $U$ up to a null set. We add the inequality of Step 2 over all outer cubes and get $D(u, u) > \lambda \lVert u \rVert^2$, a contradiction. With the lemma,
$$ N(\lambda) \le q \, \frac{\omega_n}{2^n} \Big( \frac{a\sqrt\lambda}{\pi} + \sqrt n \Big)^n , \qquad \limsup_{\lambda \to \infty} \frac{N(\lambda)}{\lambda^{n/2}} \le \frac{\omega_n}{(2\pi)^n} \, q a^n . $$

*Step 4, small cubes.* The limits in $\lambda$ are done for each fixed $a$. Now let $a \to 0$. Each point of $U$ lies in an inner cube as soon as $a$ is small, so $p a^n \to |U|$ by dominated convergence. The outer cubes contain $U$, and they lie in the set of the points at a distance of at most $a\sqrt n$ from $U$. As $a \to 0$ these sets decrease to $\overline U$. Hence $\limsup q a^n \le |\overline U| = |U|$, since $\partial U$ is a null set. The two bounds agree in the limit.
:::

The $k$-th eigenvalue satisfies $N(\lambda) < k \le N(\lambda_k)$ for all $\lambda < \lambda_k$. So @eq:psv-weyl gives $\frac{k}{\lambda_k^{n/2}} \to \frac{\omega_n |U|}{(2\pi)^n}$, that is
$$ \lambda_k \sim (2\pi)^2 \Big( \frac{k}{\omega_n |U|} \Big)^{2/n} \qquad (k \to \infty) . $$ {#eq:psv-weyl-k}
For $n = 1$ and $\omega_1 = 2$ this is $\lambda_k \sim \big( \frac{k\pi}{L} \big)^2$, the rule for the string.

::: example ex:psv-count (Counting for a square and a disc)
For $n = 2$ the law is $N(\lambda) \approx \frac{|U| \lambda}{4\pi}$. This is $\frac{\pi\lambda}{4}$ for the square of side $\pi$ and $\frac\lambda4$ for the unit disc.

| $\lambda$ | $N$, square | law | $N$, disc | law |
|---|---|---|---|---|
| $100$ | $69$ | $78.5$ | $21$ | $25$ |
| $1000$ | $756$ | $785.4$ | $232$ | $250$ |
| $10000$ | $7754$ | $7854.0$ | $2456$ | $2500$ |

The count for the square is a count of lattice points with $m, k \ge 1$ in a quarter disc. The count for the disc uses @alg:psv-bessel-zeros, and each zero of $J_m$ with $m \ge 1$ counts twice. @fig:psv-weyl shows that the count stays below the law.
:::

::: figure fig:psv-weyl {fig=n9-psv-weyl width=0.95}
The count $N(\lambda)$ (steps) and the first term of Weyl's law (line) for $0 \le \lambda \le 200$. The dashed curve is the first term minus $\frac{|\partial U| \sqrt\lambda}{4\pi}$. (a) The square of side $\pi$. (b) The unit disc.
:::

The gap in the figure has a reason. For the square the first term counts the points on the axes too, about half of them. This is $\frac12 \cdot 2\sqrt\lambda = \sqrt\lambda$ too many, and $785.4 - 31.6 = 753.8$ is close to $756$. Since $|\partial U| = 4\pi$, the correction is $\frac{|\partial U| \sqrt\lambda}{4\pi}$. For the disc it gives $250 - 15.8 = 234.2$ against $232$. We do not prove a second term for general sets.

So the eigenvalues of a drum determine its area. Do they determine its shape? This was Kac's famous question [@kac1966], and @exr:psv-isospectral gives the answer.

::: check chk:psv-weyl
1. The unit ball in $\mathbb{R}^3$ has $\omega_3 = \frac{4\pi}{3}$. How many eigenvalues at most $\lambda$ does the law predict?
2. Why do we use cosines on the outer cubes?
3. Where does the proof use that $\partial U$ is a null set?
4. Which limit comes first in the proof, $\lambda \to \infty$ or $a \to 0$, and why?
:::
