---
title: Self-concordant functions
---

In C4 a self-concordant function $\phi$ on an open convex set $Q \subseteq \mathbb{R}^n$ is a [[convex-function-rn|convex]] $C^3$ function with $\lvert \psi''' \rvert \le 2 \psi''^{3/2}$ along each line (@def:ipm-self-concordant). The bound mentions one direction at a time. Does it control the third derivative $D^3 \phi(x)[h_1, h_2, h_3]$ in three different directions? And does the ruler of @sec:scbr-opening keep each short step inside $Q$?

In this chapter $Q \subseteq \mathbb{R}^n$ is a nonempty open convex set, and $\phi \colon Q \to \mathbb{R}$ is self-concordant. We write $\phi'(x)$ for the gradient, $\phi''(x)$ for the [[hessian-matrix|Hessian]], and $D^3 \phi(x)[h_1, h_2, h_3]$ for the third derivative. For $x \in Q$ and $h \in \mathbb{R}^n$ the function $\psi(t) = \phi(x + th)$ has $\psi''(0) = \langle \phi''(x) h, h \rangle$ and $\psi'''(0) = D^3 \phi(x)[h, h, h]$.

## Three directions

::: lemma lem:scbr-banach (Banach's lemma) {lean="none: Mathlib has no Banach lemma for symmetric trilinear forms"}
Let $\langle \cdot , \cdot \rangle_B$ be an inner product on $\mathbb{R}^n$ with the norm $\lVert \cdot \rVert_B$, and let $T$ be a symmetric trilinear form on $\mathbb{R}^n$.

1. The maximum of $\lvert T[h_1, h_2, h_3] \rvert$ over $\lVert h_1 \rVert_B = \lVert h_2 \rVert_B = \lVert h_3 \rVert_B = 1$ is equal to the maximum of $\lvert T[h, h, h] \rvert$ over $\lVert h \rVert_B = 1$.
2. Let $G$ be a [[positive-semidefinite|positive semidefinite]] symmetric bilinear form, let $c \ge 0$, and let $\lvert T[h, h, h] \rvert \le c \, G[h, h]^{3/2}$ for all $h$. Then $\lvert T[h_1, h_2, h_3] \rvert \le c \prod_i G[h_i, h_i]^{1/2}$ for all $h_1, h_2, h_3$.
:::

::: proof
Part 1. Let $M_3$ and $M_1$ be the two maxima; they exist since unit spheres are compact. The choice $h_1 = h_2 = h_3$ gives $M_1 \le M_3$, and we show $M_1 \ge M_3$. We may assume $M_3 > 0$.

First, a symmetric bilinear form $S$ has $\max \lvert S[u, v] \rvert = \max \lvert S[u, u] \rvert$ over unit vectors. Indeed, in an orthonormal basis of eigenvectors $S[u, v] = \sum_i \mu_i u_i v_i$, and $\lvert \sum_i \mu_i u_i v_i \rvert \le \max_i \lvert \mu_i \rvert \, \lVert u \rVert_B \lVert v \rVert_B$ by Cauchy-Schwarz. The value $\max_i \lvert \mu_i \rvert$ is $\lvert S[u, u] \rvert$ at an eigenvector.

Let $T[h_1, h_2, h_3] = M_3$ at unit vectors. Apply the first step to $S = T[\cdot , \cdot , h_3]$. It gives a unit vector $a$ with $\lvert T[a, a, h_3] \rvert \ge M_3$, so $T[a, a, b] = M_3$ for $b = \pm h_3$. The linear form $v \mapsto T[a, a, v]$ has the value at most $M_3$ on the unit sphere and the value $M_3$ at $b$. By the case of equality in Cauchy-Schwarz,
$$ T[a, a, v] = M_3 \langle b, v \rangle_B \quad \text{for all } v . $$ {#eq:scbr-banach-1}
In the same way $v \mapsto T[a, b, v]$ takes its largest value $M_3$ at $v = a$, so $T[a, b, v] = M_3 \langle a, v \rangle_B$ for all $v$.

If $b = \pm a$, then $\lvert T[a, a, a] \rvert = M_3$, and we are done. Otherwise $b = \cos\theta \, a + \sin\theta \, e$ with a unit vector $e \perp a$ and $\theta \in (0, \pi)$. By @eq:scbr-banach-1, $T[a, a, a] = M_3 \cos\theta$ and $T[a, a, e] = M_3 \sin\theta$. The second identity at $v = e$ gives $0 = T[a, b, e] = M_3 \sin\theta \cos\theta + \sin\theta \, T[a, e, e]$, so $T[a, e, e] = -M_3 \cos\theta$. Let $T[e, e, e] = \kappa M_3$. For $u = \cos\psi \, a + \sin\psi \, e$ we expand and use $\cos 3\psi = \cos^3\psi - 3 \cos\psi \sin^2\psi$ and $\sin 3\psi = 3 \cos^2\psi \sin\psi - \sin^3\psi$:
$$ \frac{T[u, u, u]}{M_3} = \cos\theta \cos 3\psi + \sin\theta \sin 3\psi + k \sin^3\psi = \cos(3\psi - \theta) + k \sin^3\psi , $$
with $k = \sin\theta + \kappa$. Let $\psi_j = (\theta + 2\pi j)/3$ for $j = 0, 1, 2$. Then $\cos(3\psi_j - \theta) = 1$, and $\sum_j \sin\psi_j = 0$. So some $j$ has $k \sin\psi_j \ge 0$, hence $k \sin^3 \psi_j \ge 0$. For this $j$ the unit vector $u$ has $T[u, u, u] \ge M_3$. So $M_1 \ge M_3$.

Part 2. Let $N$ be the kernel of $G$. For $n \in N$ and any $h$, we have $G[h + tn, h + tn] = G[h, h]$, so the cubic polynomial
$$ T[h + tn, h + tn, h + tn] = T[h, h, h] + 3t \, T[h, h, n] + 3t^2 \, T[h, n, n] + t^3 \, T[n, n, n] $$
is bounded in $t$. Its coefficients of $t$, $t^2$ and $t^3$ are zero. So $T[h, h, n] = 0$ for all $h$. Since $4 T[h, h', n] = T[h + h', h + h', n] - T[h - h', h - h', n]$, also $T[h, h', n] = 0$. Let $P$ be the orthogonal projection onto $N^\perp$. Then $T[h_1, h_2, h_3] = T[P h_1, P h_2, P h_3]$ and $G[h, h] = G[P h, P h]$. On $N^\perp$ the form $G$ is an inner product, and part 1 gives the bound.
:::

For self-concordant $\phi$ take $G = \phi''(x)$, $T = D^3 \phi(x)$ and $c = 2$. Then
$$ \lvert D^3 \phi(x)[h_1, h_2, h_3] \rvert \le 2 \lVert h_1 \rVert_x \lVert h_2 \rVert_x \lVert h_3 \rVert_x . $$ {#eq:scbr-three}
This uses the local norm of the next definition.

::: definition def:scbr-local-norm (Local norm) {lean="none: Mathlib has no local norm of a convex function"}
Let $\phi$ be self-concordant on $Q$ and $x \in Q$. The **local norm** of $h \in \mathbb{R}^n$ at $x$ is $\lVert h \rVert_x = \langle \phi''(x) h, h \rangle^{1/2}$.
:::

It is a seminorm, and a norm when $\phi''(x)$ is positive definite. We then call $\phi$ *nondegenerate* at $x$.

::: definition def:scbr-dikin (Dikin ellipsoid) {lean="none: Mathlib has no Dikin ellipsoid"}
For $x \in Q$ and $r > 0$, the set $W(x, r) = \{ y \in \mathbb{R}^n : \lVert y - x \rVert_x < r \}$ is the **Dikin ellipsoid** of radius $r$ at $x$. We write $W(x) = W(x, 1)$.
:::

## The condition at the boundary

The function $-\log x$ on $(0, 1)$ is self-concordant. At $x = 0.9$ its Dikin interval is $(0, 1.8)$, which leaves $(0, 1)$. The function stays bounded near $1$, so nothing warns the ruler of the wall there. We exclude this.

We call $\phi$ *closed* if its [[epigraph|epigraph]] $\{ (x, s) : x \in Q, \ s \ge \phi(x) \}$ is closed in $\mathbb{R}^{n+1}$. This holds if and only if $\phi(x_k) \to \infty$ for each sequence in $Q$ that tends to a point of the boundary $\partial Q$. Indeed, let the epigraph be closed and $x_k \to \bar x \in \partial Q$. If $\phi(x_k) \le C$ for infinitely many $k$, then $(\bar x, C)$ is in the epigraph, so $\bar x \in Q$. This is false, since $Q$ is open. Conversely, let $(x_k, s_k)$ be in the epigraph and tend to $(\bar x, \bar s)$. Then $\phi(x_k) \le s_k$ is bounded, so $\bar x \notin \partial Q$ and $\bar x \in Q$. By continuity $\phi(\bar x) \le \bar s$. The extension of $\phi$ by $+\infty$ outside $Q$ is then a closed convex function in the sense of Chapter 2.

Let $\omega(r) = r - \log(1 + r)$ for $r \ge 0$, and $\omega_*(r) = -r - \log(1 - r)$ for $0 \le r < 1$. Both are $\ge 0$, and both are $r^2/2 + O(r^3)$ near $0$.

::: theorem thm:scbr-dikin (Dikin ellipsoids) {lean="none: Mathlib has no self-concordant functions"}
Let $\phi$ be closed and self-concordant on $Q$, let $x \in Q$, and for $y \in \mathbb{R}^n$ let $r = \lVert y - x \rVert_x$.

1. $W(x) \subseteq Q$.
2. If $r < 1$, then $(1 - r)^2 \phi''(x) \preceq \phi''(y) \preceq (1 - r)^{-2} \phi''(x)$.
3. If $y \in Q$, then $\phi(y) \ge \phi(x) + \langle \phi'(x), y - x \rangle + \omega(r)$ and $\langle \phi'(y) - \phi'(x), y - x \rangle \ge r^2/(1 + r)$.
4. If $r < 1$, then $\phi(y) \le \phi(x) + \langle \phi'(x), y - x \rangle + \omega_*(r)$.
:::

::: proof
Let $h = y - x$, let $I = \{ t : x + th \in Q \}$, an open interval around $0$, and let $\psi(t) = \lVert h \rVert_{x + th}^2$ for $t \in I$. Then $\psi'(t) = D^3 \phi(x + th)[h, h, h]$, so $\lvert \psi' \rvert \le 2 \psi^{3/2}$.

*Step 1: $\psi$ is zero everywhere or nowhere.* Let $\psi(t_1) > 0$ and $\psi(t_0) = 0$, with $t_0 < t_1$ the largest zero below $t_1$. On $(t_0, t_1]$ the function $u = \psi^{-1/2}$ has $u' = -\frac12 \psi' \psi^{-3/2}$, so $\lvert u' \rvert \le 1$. Then $u$ is bounded on $(t_0, t_1]$, but $u(t) \to \infty$ as $t \to t_0$. The case $t_0 > t_1$ is the same.

*Step 2: part 1.* If $\psi = 0$ on $I$, then $\phi(x + th) = \phi(x) + t \langle \phi'(x), h \rangle$ on $I$. This is bounded on bounded parts of $I$. A finite end of $I$ would be a boundary point of $Q$ where $\phi$ stays bounded, which closedness forbids. So $I = \mathbb{R}$. Otherwise $u = \psi^{-1/2}$ has $\lvert u' \rvert \le 1$ on $I$ and $u(0) = 1/r$. So for $t \in I$ with $t \ge 0$,
$$ \frac{r^2}{(1 + tr)^2} \le \psi(t) , \qquad \text{and} \qquad \psi(t) \le \frac{r^2}{(1 - tr)^2} \ \text{ if } tr < 1 . $$ {#eq:scbr-psi}
Let $r < 1$. On $I \cap [0, 1]$ the bound gives $\psi \le r^2/(1 - r)^2$, so $\phi(x + th) = \phi(x) + t \langle \phi'(x), h \rangle + \int_0^t (t - s) \psi(s) \, ds$ is bounded there. If $I$ ended at a point $T \le 1$, then $x + Th \in \partial Q$, and closedness would fail. So $1 \in I$ and $y \in Q$.

*Step 3: part 2.* Fix $v$, and let $g(t) = \lVert v \rVert_{x + th}^2$ for $t \in [0, 1]$. By @eq:scbr-three and @eq:scbr-psi,
$$ \lvert g'(t) \rvert = \lvert D^3 \phi(x + th)[h, v, v] \rvert \le 2 \sqrt{\psi(t)} \, g(t) \le \frac{2r}{1 - tr} \, g(t) . $$
Let $\Lambda(t) = -2 \log(1 - tr)$, so $\Lambda' = 2r/(1 - tr)$. Then $(g e^{-\Lambda})' \le 0$ and $(g e^{\Lambda})' \ge 0$. Hence $g(1) \le e^{\Lambda(1)} g(0) = (1 - r)^{-2} g(0)$ and $g(1) \ge (1 - r)^2 g(0)$.

*Step 4: parts 3 and 4.* Taylor's formula with integral remainder gives
$$ \phi(y) - \phi(x) - \langle \phi'(x), h \rangle = \int_0^1 (1 - t) \psi(t) \, dt , \qquad \langle \phi'(y) - \phi'(x), h \rangle = \int_0^1 \psi(t) \, dt . $$
If $r = 0$, then $\psi = 0$ and all claims hold. Let $r > 0$. For $y \in Q$ the lower bound of @eq:scbr-psi and the substitution $s = tr$ give
$$ \int_0^1 (1 - t) \frac{r^2}{(1 + tr)^2} \, dt = \int_0^r \frac{r - s}{(1 + s)^2} \, ds = \int_0^r \Big( \frac{1 + r}{(1 + s)^2} - \frac{1}{1 + s} \Big) ds = \omega(r) , $$
and $\int_0^1 r^2 (1 + tr)^{-2} \, dt = r - r/(1 + r) = r^2/(1 + r)$. For $r < 1$ the upper bound gives
$$ \int_0^r \frac{r - s}{(1 - s)^2} \, ds = \int_0^r \Big( \frac{1}{1 - s} - \frac{1 - r}{(1 - s)^2} \Big) ds = -\log(1 - r) - r = \omega_*(r) . $$
:::

The proof uses only the line through $x$ and $y$. The lower bounds in part 3 hold for all $y \in Q$, also far outside $W(x)$.

::: example ex:scbr-triangle (Dikin ellipses in a triangle)
Let $Q$ be the triangle $x_1 > 0$, $x_2 > 0$, $x_1 + x_2 < 1$, and $\phi(x) = -\log x_1 - \log x_2 - \log(1 - x_1 - x_2)$. It is self-concordant by @prop:ipm-self-concordant-calculus, and closed: at each boundary point one term tends to $\infty$, and the other terms are bounded below on the bounded set $Q$. With $s = 1 - x_1 - x_2$,
$$ \phi''(x) = \begin{bmatrix} x_1^{-2} + s^{-2} & s^{-2} \\ s^{-2} & x_2^{-2} + s^{-2} \end{bmatrix} . $$
At the centroid $x = (\frac13, \frac13)$ this is $\begin{bmatrix} 18 & 9 \\ 9 & 18 \end{bmatrix}$, with the eigenvalues $27$ and $9$ for $(1, 1)$ and $(1, -1)$. So $W(x)$ has the half axes $1/\sqrt{27} \approx 0.19$ along $(1, 1)/\sqrt2$ and $1/3$ along $(1, -1)/\sqrt2$. In the direction of a unit vector $a$ the ellipse reaches $\langle \phi''(x)^{-1} a, a \rangle^{1/2}$. Toward each leg this is $\sqrt{18/243} \approx 0.27$, and toward the third side it is $1/\sqrt{27}$. The distances to the sides are $\frac13$, $\frac13$ and $\frac{1}{3\sqrt2} \approx 0.24$, so the ellipse fits. At $x = (0.1, 0.1)$ we get $s = 0.8$ and the eigenvalues $100 + 2/0.64 = 103.125$ and $100$. The ellipse is almost a disk of radius $0.1$. It reaches $0.0992$ toward each leg, so it touches neither leg. @fig:scbr-dikin shows these and a third point.
:::

::: figure fig:scbr-dikin {fig=c17-scbr-dikin width=0.6}
Dikin ellipses $W(x)$ of the [[logarithmic-barrier|logarithmic barrier]] of a triangle at three points. Each lies inside the triangle, and each shrinks in the directions toward a near side.
:::

::: example ex:scbr-not-closed (A function that is not closed)
For $\phi(x) = -\log x$ on $Q = (0, 1)$ the function is self-concordant, but $\phi(x) \to 0$ as $x \to 1$. At $x = 0.9$ we have $W(x) = (0, 1.8) \not\subseteq Q$. So part 1 of @thm:scbr-dikin fails without closedness. Parts 2 to 4 still hold for $y \in Q$, since they concern $\phi$ on $(0, \infty)$.
:::

::: check chk:scbr-functions
1. Find the Dikin interval of $\phi(x) = -\log x - \log(1 - x)$ at $x = \frac12$.
2. For $\phi = -\log x$, compute $\omega(r)$ with $r = \lVert y - x \rVert_x$ for $x = 1$, $y = 3$, and compare $\phi(3)$ with the lower bound of part 3.
3. Why is a convex quadratic function $\frac12 \langle A x, x \rangle$ on $\mathbb{R}^n$ closed, and what is $W(x)$ for it?
:::
