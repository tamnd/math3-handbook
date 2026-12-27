---
title: Approximation
---

Let $f$ be holomorphic only near a compact set $K$. Can we approximate it on $K$ by functions that are holomorphic on all of $\Omega$? In one variable we know what can go wrong.

::: example ex:lvpb-circle (A pole in a hole)
Let $K$ be the unit circle and $f(z) = \frac1z$. For each polynomial $P$ the integral of $P$ over $K$ is 0, so
$$ 2\pi = \Bigl\lvert \int_{\lvert z \rvert = 1} \Bigl( \frac1z - P(z) \Bigr) \, dz \Bigr\rvert \le 2\pi \, \max_K \Bigl\lvert \frac1z - P \Bigr\rvert . $$ {#eq:lvpb-circle}
So the distance from $\frac1z$ to the polynomials on $K$ is at least 1. It is exactly 1, since $P = 0$ gives this value.
:::

In the same way the circle $\lvert z \rvert = \frac32$ gives the bound $\frac23$ for the annulus $1 < \lvert z \rvert < 2$. At the end of @sec:hart-dolbeault this annulus showed that approximation can fail.

The hull of the circle is the closed disc, and $f$ is not holomorphic near the hull. This is the only obstacle, also for $n > 1$.

::: theorem thm:lvpb-runge (Approximation) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be pseudoconvex, and let $K \subset \Omega$ be compact with $\hat K_\Omega = K$. Let $f$ be holomorphic on an open set $U \supseteq K$, and let $\varepsilon > 0$. Then there is $F \in \mathcal{O}(\Omega)$ with $\lvert F - f \rvert \le \varepsilon$ on $K$.
:::

The proof is the one of @lem:lvpb-separate without the pole. We must place the error where the weight is large. So we choose the exhaustion function first and the cut-off function after it.

::: proof
For $K = \emptyset$ there is nothing to show. We may replace $U$ by $U \cap \Omega$. By @cor:lvpb-hulls $\hat K_\Omega^{\mathrm{psh}} = K \subseteq U$. So @thm:plsh-exhaustion gives a smooth plurisubharmonic $p$ on $\Omega$ with $p < 0$ on $K$ and $p > 0$ on $\Omega \setminus U$, for which $L = \{ p \le 0 \}$ is compact. We have $L \subset U$.

*The error.* Let $\chi \in C^\infty_c(U)$ with $\chi = 1$ on a neighborhood of $L$, and extend $\chi f$ by 0 to $\Omega$. Then $g = \bar\partial(\chi f) = f \, \bar\partial\chi$ is a smooth form on $\Omega$ with $\bar\partial g = 0$. Its support $S$ is compact and does not meet $L$. So $p > 0$ on $S$, and there is $c > 0$ with $p \ge 2c$ on $S$.

*The correction.* For $t > 0$ let $\varphi_t = t \max(p - c, 0)$. As before $\varphi_t \in \operatorname{PSH}(\Omega)$. On $S$ we have $\varphi_t \ge tc$. So with $A = \int_S \lvert g \rvert^2 \, d\lambda$ part 3 of @thm:dbar-smooth gives $u \in C^\infty(\Omega)$ with $\bar\partial u = g$ and
$$ \int_\Omega \frac{\lvert u \rvert^2 e^{-\varphi_t}}{(1 + \lvert z \rvert^2)^2} \, d\lambda \le \frac A2 \, e^{-tc} . $$ {#eq:lvpb-runge-bound}
Then $F = \chi f - u$ is holomorphic on $\Omega$.

*Near $K$.* Let $V$ be the set of the interior points of $\{ \chi = 1 \}$ with $p < c$. It is an open neighborhood of $K$, and there $F - f = -u$ is holomorphic. On $V$ the weight is 0. As in step 4 for @lem:lvpb-separate, @eq:hsev-l2-bound gives $\lvert u \rvert^2 \le C e^{-tc}$ on $K$ with a constant $C$ that does not depend on $t$. Let $t$ be large.
:::

The danger is a part of $S$ where $p$ is small. A function $\chi$ that is 1 only near $K$ can have such a part. This is why $\chi$ is 1 near the larger set $\{ p \le 0 \}$.

## Polynomials

For $\Omega = \mathbb{C}^n$ the hull $\hat K_\Omega$ is the polynomial hull of @def:dhol-polynomial. An entire function is the uniform limit on $K$ of the partial sums of its Taylor series. So the theorem says: *if $K$ is a polynomially convex set in $\mathbb{C}^n$, then each function that is holomorphic near $K$ is a uniform limit of polynomials on $K$.* This is the **Oka-Weil theorem**.

For example, let $K_2 = \{ (\zeta, \bar\zeta) : \lvert \zeta \rvert = 1 \}$ be the second circle of @ex:dhol-circles. It is polynomially convex. The function $\frac1z$ is holomorphic near $K_2$, and on $K_2$ it is equal to the polynomial $w$. On the first circle, $w = 0$, @ex:lvpb-circle shows that no approximation is possible.

In the plane we can see polynomial convexity in the complement of $K$.

::: corollary cor:lvpb-runge-plane (Polynomially convex sets in the plane) {lean="none: rests on thm:lvpb-runge"}
A compact set $K \subset \mathbb{C}$ is polynomially convex if and only if $\mathbb{C} \setminus K$ is connected. In this case each function that is holomorphic on an open set $U \supseteq K$ is a uniform limit of polynomials on $K$.
:::

::: proof
The second statement is the Oka-Weil theorem. For $K = \emptyset$ both conditions are true. So let $K \ne \emptyset$. In @sec:dhol-polynomial we saw that a polynomially convex set has a connected complement. Now let $\mathbb{C} \setminus K$ be connected. We move a pole from far away to each given point, as on the left in @fig:lvpb-runge.

*The set $A$.* Let $A$ be the set of all $a \in \mathbb{C} \setminus K$ for which $\frac{1}{z - a}$ is a uniform limit of polynomials on $K$. Then the powers of $\frac{1}{z - a}$ are such limits too. Let $d_K(a)$ be the distance from $a$ to $K$.

*Far away.* For $\lvert a \rvert > \max_K \lvert z \rvert$ the series $\frac{1}{z - a} = - \sum_{k \ge 0} z^k a^{-k-1}$ converges uniformly on $K$. So $a \in A$.

*Steps.* Let $a \in A$ and $\lvert b - a \rvert < d_K(a)$. Then
$$ \frac{1}{z - b} = \sum_{k=0}^\infty \frac{(b - a)^k}{(z - a)^{k+1}} $$ {#eq:lvpb-pole}
converges uniformly on $K$. So $b \in A$, and $A$ is open.

*Limits.* Let $b \in \mathbb{C} \setminus K$ be a limit of points $a_j \in A$. For large $j$ we have $\lvert b - a_j \rvert < \frac12 d_K(b)$, hence $d_K(a_j) > \frac12 d_K(b) > \lvert b - a_j \rvert$. By @eq:lvpb-pole $b \in A$. So $A$ is closed in $\mathbb{C} \setminus K$.

Since $\mathbb{C} \setminus K$ is connected and $A \ne \emptyset$, we have $A = \mathbb{C} \setminus K$.

*The hull.* Let $a \in \mathbb{C} \setminus K$ and $M = \max_K \lvert z - a \rvert > 0$. There is a polynomial $P$ with $\bigl\lvert \frac{1}{z - a} - P(z) \bigr\rvert \le \frac{1}{2M}$ on $K$. The polynomial $q(z) = 1 - (z - a) P(z)$ has $q(a) = 1$, and on $K$
$$ \lvert q(z) \rvert = \lvert z - a \rvert \, \Bigl\lvert \frac{1}{z - a} - P(z) \Bigr\rvert \le \frac12 . $$
So $a \notin \hat K$. Hence $\hat K = K$.
:::

::: figure fig:lvpb-runge {fig=n15-lvpb-runge width=0.95 panels=2}
Left: an arc of the unit circle. The complement is connected, and a pole can come from far away to the point 0 in steps. In each step the new center lies in the disc around the old one that does not meet the arc. Right: the full circle. No chain of discs leads from outside to 0.
:::

::: example ex:lvpb-arc (From the arc to the circle)
Let $K_\alpha = \{ e^{i\theta} : \lvert \theta \rvert \le \alpha \}$ with $0 < \alpha < \pi$, as in the left part of @fig:lvpb-runge. Its complement is connected, so $\frac1z$ is a uniform limit of polynomials on $K_\alpha$. How fast? Let $E_m(\alpha)$ be the least value of $\max_{K_\alpha} \lvert \frac1z - P \rvert$ for polynomials $P$ of degree at most $m$. The program computes it in steps with weighted least squares.

| $m$ | 0 | 5 | 10 | 20 |
|---|---|---|---|---|
| $E_m(\pi/2)$ | 1.000 | 0.213 | 0.0377 | 0.00118 |
| $E_m(3\pi/4)$ | 1.000 | 0.854 | 0.579 | 0.262 |

For $\alpha = \pi/2$ the error is multiplied by about $0.707$ in each step, and for $\alpha = 3\pi/4$ by about $0.924$. These numbers are $\sin(\alpha/2)$. For $\alpha \to \pi$ the factor goes to 1, and on the full circle there is no progress at all. @exr:lvpb-arc asks for the computation.
:::

## Pairs of domains

::: definition def:lvpb-runge-pair (Runge pair) {lean="none: not in Mathlib"}
Let $\Omega_1 \subseteq \Omega_2$ be open subsets of $\mathbb{C}^n$. They form a **Runge pair of domains** if for each $f \in \mathcal{O}(\Omega_1)$, each compact $K \subset \Omega_1$ and each $\varepsilon > 0$ there is $F \in \mathcal{O}(\Omega_2)$ with $\lvert F - f \rvert \le \varepsilon$ on $K$.
:::

::: proposition prop:lvpb-runge-pair (Test with hulls) {lean="none: not in Mathlib"}
Let $\Omega_1 \subseteq \Omega_2$ be pseudoconvex subsets of $\mathbb{C}^n$. These statements are equivalent.

1. $(\Omega_1, \Omega_2)$ is a Runge pair.
2. For each compact $K \subset \Omega_1$ the set $\hat K_{\Omega_2} \cap \Omega_1$ is compact.
3. For each compact $K \subset \Omega_1$ we have $\hat K_{\Omega_2} = \hat K_{\Omega_1}$.
:::

::: proof
Let $K \ne \emptyset$. Functions on $\Omega_2$ restrict to $\Omega_1$, so $\hat K_{\Omega_1} \subseteq \hat K_{\Omega_2} \cap \Omega_1$. By @thm:lvpb-levi all hulls in $\Omega_1$ and in $\Omega_2$ are compact.

*(1) implies (2).* Let $a \in \Omega_1 \setminus \hat K_{\Omega_1}$. There is $f \in \mathcal{O}(\Omega_1)$ with $\lvert f(a) \rvert > \max_K \lvert f \rvert$. We approximate $f$ on the compact set $K \cup \{ a \}$ by a function $F \in \mathcal{O}(\Omega_2)$ so well that the inequality holds for $F$ too. So $a \notin \hat K_{\Omega_2}$. Hence $\hat K_{\Omega_2} \cap \Omega_1 = \hat K_{\Omega_1}$, which is compact.

*(2) implies (3).* The set $L = \hat K_{\Omega_2}$ is its own hull in $\Omega_2$. It is the union of the compact set $L_1 = L \cap \Omega_1$ and the compact set $L_2 = L \setminus \Omega_1$. They are disjoint, so there is a function that is 0 near $L_1$ and 1 near $L_2$, and it is holomorphic near $L$. By @thm:lvpb-runge there is $F \in \mathcal{O}(\Omega_2)$ with $\lvert F \rvert \le \frac13$ on $L_1$ and $\lvert F - 1 \rvert \le \frac13$ on $L_2$. Since $K \subseteq L_1$, a point of $L_2$ would not be in the hull of $K$. So $L_2 = \emptyset$ and $L \subset \Omega_1$.

Now let $a \in L$ and $f \in \mathcal{O}(\Omega_1)$. The function $f$ is holomorphic near $L$, so by @thm:lvpb-runge it is a uniform limit on $L$ of functions $F \in \mathcal{O}(\Omega_2)$. From $\lvert F(a) \rvert \le \max_K \lvert F \rvert$ we get $\lvert f(a) \rvert \le \max_K \lvert f \rvert$ in the limit. So $a \in \hat K_{\Omega_1}$.

*(3) implies (1).* Let $f \in \mathcal{O}(\Omega_1)$ and let $K \subset \Omega_1$ be compact. The set $L = \hat K_{\Omega_2} = \hat K_{\Omega_1}$ is a compact subset of $\Omega_1$, and it is its own hull in $\Omega_2$. The function $f$ is holomorphic near $L$. Use @thm:lvpb-runge.
:::

In the plane the disc $\Delta$ and $\mathbb{C}$ form a Runge pair, and $\Delta \setminus \{ 0 \}$ and $\mathbb{C}$ do not. More generally let $\Omega$ be pseudoconvex and $v$ continuous and plurisubharmonic on $\Omega$. Then $\{ v < c \}$ and $\Omega$ form a Runge pair: for a compact $K$ in the smaller set the hull $\hat K_\Omega$ lies in $\{ v \le \max_K v \}$ by @cor:lvpb-hulls, and so it is a compact subset of $\{ v < c \}$.

::: check chk:lvpb-runge
1. Let $K = \{ z \in \mathbb{C} : \lvert z \rvert = 1 \}$ and $\Omega = \mathbb{C} \setminus \{ 0 \}$. Is $\hat K_\Omega = K$? What does @thm:lvpb-runge say for $f(z) = \frac{1}{z - 2}$?
2. Where in the proof of @thm:lvpb-runge do we use that $f$ is holomorphic on all of $U$?
3. Let $\Omega_1 = \Delta \times \Delta$ and $\Omega_2 = \mathbb{C}^2$. Is this a Runge pair? Find the approximating functions directly.
:::
