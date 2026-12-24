---
title: Blow-ups are cones
---

Let $E$ be a minimizer in $U$ and $x \in U \cap \partial E$. We magnify $E$ at $x$ and look at $E_{x,r} = \{ \frac{y - x}{r} : y \in E \}$ for $r \to 0$. The set $E_{x,r}$ is a minimizer in the open set $\{ \frac{y - x}{r} : y \in U \}$. These windows grow to $\mathbb{R}^n$. By @eq:fper-scaling
$$ P(E_{x,r}; B(0, s)) = r^{1-n} P(E; B(x, rs)) \qquad \text{for } \overline{B}(x, rs) \subset U . $$ {#eq:mnsr-scaling}

::: definition def:mnsr-cone (Minimizing cones) {lean="none: Mathlib has no sets of finite perimeter"}
A **minimizing cone** is a minimizer $C$ in $\mathbb{R}^n$ with $0 \in \partial C$ and $|C \Delta \lambda C| = 0$ for all $\lambda > 0$. It is *singular* if $0 \in \operatorname{sing}(C)$. A **blow-up cone** of $E$ at $x$ is a limit of $E_{x,r_j}$ in $L^1_{\mathrm{loc}}(\mathbb{R}^n)$ for a sequence $r_j \to 0$.
:::

By @eq:mnsr-boundary the boundary of a cone satisfies $\lambda \, \partial C = \partial C$ exactly, and so do $\operatorname{reg}(C)$ and $\operatorname{sing}(C)$. A half-space with $0$ on its boundary is a minimizing cone, and it is not singular. The name "blow-up cone" needs a proof.

::: theorem thm:mnsr-cones (Monotone quotient and blow-ups) {lean="none: Mathlib has no sets of finite perimeter"}
Let $E$ be a minimizer in $U$ and $x \in U \cap \partial E$.

1. The quotient $r^{1-n} P(E; B(x, r))$ does not decrease as long as $B(x, r) \subset U$. For $0 < \rho < \sigma$ and $B(x, R) \subset U$ with $\sigma < R$ its increase from $\rho$ to $\sigma$ is
$$ \int_{B(x, \sigma) \setminus B(x, \rho)} \frac{\big( (y - x) \cdot \nu_E(y) \big)^2}{|y - x|^{n + 1}} \, d|D1_E|(y) . $$ {#eq:mnsr-increase}
Its limit for $r \to 0$ is $\omega_{n-1} \Theta(E, x)$, where $\Theta(E, x) = \Theta^{n-1}(|D1_E|, x)$ is the density of @def:hcov-density, and $\Theta(E, x) \ge 1$. So $P(E; B(x, r)) \ge \omega_{n-1} r^{n-1}$.
2. Each sequence $r_j \to 0$ has a subsequence for which $E_{x,r_j}$ converges in $L^1_{\mathrm{loc}}(\mathbb{R}^n)$. Each limit $C$ is a minimizing cone, and $P(C; B(0, r)) = \Theta(E, x) \, \omega_{n-1} r^{n-1}$ for all $r > 0$.
3. Let $U = \mathbb{R}^n$. Then $r^{1-n} P(E; B(x, r))$ has a finite limit $\omega_{n-1} \Theta_\infty(E)$ for $r \to \infty$. Each sequence $r_j \to \infty$ has a subsequence for which $E_{x,r_j}$ converges in $L^1_{\mathrm{loc}}(\mathbb{R}^n)$. Each limit $C$ is a minimizing cone with $P(C; B(0, r)) = \Theta_\infty(E) \, \omega_{n-1} r^{n-1}$. The number $\Theta_\infty(E)$ and the limit along a given sequence $r_j$ do not depend on $x$, and $x$ may be any point of $\mathbb{R}^n$ here.
4. If $U = \mathbb{R}^n$ and the quotient has the same value for all $r > 0$, then $\{ y - x : y \in E \}$ is a minimizing cone. Conversely, for a minimizing cone the quotient at $0$ is constant.
:::

::: proof
*Part 1.* By @lem:mnsr-varifold $V_E$ is stationary with the weight $|D1_E|$. The plane at $y$ is $S = \nu_E(y)^\perp$, and $P_{S^\perp}(y - x)$ has the length $|(y - x) \cdot \nu_E(y)|$. So @thm:vrfd-monotonicity with $m = n - 1$ is the first claim. By @cor:vrfd-density the density is at least $1$ on the support, and this gives the last one.

*Part 4.* Let $x = 0$. If the quotient is constant, then @eq:mnsr-increase gives $y \cdot \nu_E(y) = 0$ for $|D1_E|$-almost every $y$. Let $\varphi \in C_c^\infty(\mathbb{R}^n)$ and $g(\lambda) = \int \varphi(y) \, 1_E(\lambda y) \, dy = \lambda^{-n} \int_E \varphi(\frac y\lambda) \, dy$. We may differentiate under the integral sign, and
$$ g'(\lambda) = -\lambda^{-n-1} \int_E \Big( n \varphi\big( \tfrac y\lambda \big) + \tfrac y\lambda \cdot \nabla\varphi\big( \tfrac y\lambda \big) \Big) dy = -\lambda^{-n-1} \int_E \operatorname{div} \Big( \varphi\big( \tfrac y\lambda \big) \, y \Big) dy . $$ {#eq:mnsr-radial}
By @eq:fper-normal the last integral is $\int \varphi(\frac y\lambda) \, y \cdot \nu_E \, d|D1_E| = 0$. So $g$ is constant for each $\varphi$, and $1_E(\lambda y) = 1_E(y)$ for almost every $y$. Hence $E$ is a cone. For the converse use @eq:mnsr-scaling with $E_{0,r} = E$.

*Part 2.* Each compact set lies in the window for all small $r$. So @thm:mnsr-compactness gives a convergent subsequence, the limit $C$ is a minimizer in $\mathbb{R}^n$, and $0 \in \partial C$ by part 4 of that theorem. For all $s > 0$ except countably many we have $P(C; \partial B(0, s)) = 0$, and then
$$ s^{1-n} P(C; B(0, s)) = \lim_{j \to \infty} (s r_j)^{1-n} P(E; B(x, s r_j)) = \omega_{n-1} \Theta(E, x) . $$ {#eq:mnsr-constant-quotient}
Both sides are continuous from the left in $s$, so this holds for all $s$. By part 4 $C$ is a cone.

*Part 3.* The quotient does not decrease, and it is at most $n \omega_n$ by @prop:mnsr-density. So for $x \in \partial E$ the limit exists, and the proof of part 2 works for $r_j \to \infty$ too. Let $x' \in \mathbb{R}^n$ be another point and $p_j = \frac{x' - x}{r_j}$. Then $E_{x',r_j} = E_{x,r_j} - p_j$ and $p_j \to 0$. A small translation changes the integral of $1_C$ over a compact set only a little, in the sense that $\int_K |1_C(y + p_j) - 1_C(y)| \, dy \to 0$. So both sequences have the same limit $C$. The balls $B(x', r)$ and $B(x, r \pm |x' - x|)$ are nested, so the quotients have the same limit too.
:::

For the limit $r \to \infty$ we call $C$ a *blow-down* of $E$. Do different sequences $r_j \to 0$ give the same cone? For a regular point the answer is yes, as the next corollary shows. The proof above does not say it, and we make no use of it. Simon proved it when one blow-up cone has the multiplicity $1$ and no singular point except its vertex [@simon1983b].

::: corollary cor:mnsr-regular-cone (Regular points and half-spaces) {lean="none: Mathlib has no sets of finite perimeter"}
Let $E$ be a minimizer in $U$ and $x \in U \cap \partial E$. The following are equivalent.

1. The point $x$ is regular.
2. One blow-up cone of $E$ at $x$ is a half-space.
3. $\Theta(E, x) = 1$, that is $r^{1-n} P(E; B(x, r)) \to \omega_{n-1}$ for $r \to 0$.

In this case $E_{x,r} \to \{ y \cdot \nu_E(x) < 0 \}$ for $r \to 0$. If $E$ is a minimizer in $\mathbb{R}^n$ and one blow-down is a half-space, or $\Theta_\infty(E) = 1$, then $E$ is a half-space.
:::

::: proof
*From 1 to 2, and the limit.* A regular point lies in $\partial^*E$, and part 1 of @thm:fper-degiorgi gives the limit. *From 2 to 3.* A half-space with $0$ on its boundary has the quotient $\omega_{n-1}$ at $0$, and part 2 of @thm:mnsr-cones applies.

*The last claim.* If a blow-down is a half-space, then $\Theta_\infty(E) = 1$. Let this be so. Then $\partial E \ne \emptyset$, and by @cor:mnsr-reduced-regular there is a regular point $x$ of $E$. At this point the quotient starts with the limit $\omega_{n-1}$ for $r \to 0$, it does not decrease, and it ends with the limit $\omega_{n-1}$. So it is constant, and $\{ y - x : y \in E \}$ is a cone by part 4 of @thm:mnsr-cones. A cone is equal to each of its blow-ups at $0$, and at the regular point $x$ the blow-up is a half-space.

*From 3 to 1.* Let $C$ be a blow-up cone of $E$ at $x$. Its quotient at $0$ is $\omega_{n-1}$ for all radii, so $\Theta_\infty(C) = 1$, and $C$ is a half-space $\{ y \cdot \nu < 0 \}$ by the last claim. Along the sequence $r_j$ of this blow-up @eq:mnsr-excess-measure and the weak-star convergence give $\mathbf{e}(E_{x,r_j}; 0, 1, \nu) \to 0$. So the hypothesis of @thm:mnsr-epsilon holds in $B(x, r_j)$ for some $j$.
:::

::: lemma lem:mnsr-singular-limits (Limits of singular points) {lean="none: Mathlib has no sets of finite perimeter"}
Let $E_j \to E$ in $L^1_{\mathrm{loc}}(U)$ as in @thm:mnsr-compactness. If $x_j \in \operatorname{sing}(E_j)$ and $x_j \to x \in U$, then $x \in \operatorname{sing}(E)$.
:::

::: proof
By part 4 of @thm:mnsr-compactness $x \in \partial E$. Suppose that $x$ is regular, and let $\nu = \nu_E(x)$. The normal is continuous near $x$. So there is an $r > 0$ with $B(x, 2r) \Subset U$ and $(2r)^{1-n} \int_{B(x, 2r)} |\nu_E - \nu|^2 \, d|D1_E| < 2^{-n} \varepsilon(n)$. By @eq:mnsr-excess-measure the integrals for $E_j$, with a function $\varphi \in C_c(B(x, 2r))$ that is $1$ on $B(x, \frac{3r}{2})$ and at most $1$ elsewhere, tend to the integral for $E$. For large $j$ we have $B(x_j, r) \subset B(x, \frac{3r}{2})$, and so
$$ \mathbf{e}(E_j; x_j, r, \nu) \le 2^{n-1} (2r)^{1-n} \int \varphi \, |\nu_{E_j} - \nu|^2 \, d|D1_{E_j}| \le \varepsilon(n) . $$
Then $x_j$ is a regular point of $E_j$ by @thm:mnsr-epsilon, a contradiction.
:::

In words: *singular points cannot disappear in the limit.* Regular points can become singular, for example when we look at a singular cone from farther and farther away. With $E_j = E_{x,r_j}$ and $x_j = 0$ the lemma says again that a blow-up cone at a singular point is a singular cone.

::: example ex:mnsr-density-cone (The density of a double cone)
Let $C = \{ x \in \mathbb{R}^3 : |x_3| > |x| \cos\beta \}$ be a double cone with the half-opening $\beta$. The two sides in $B(0, r)$ have the area $2\pi r^2 \sin\beta$ together. So the quotient at $0$ is constant, and the density there is $2\sin\beta$. For $\beta \le 30°$ it is at most $1$, and part 1 of @thm:mnsr-cones shows without any competitor that $C$ is no minimizer if $\beta < 30°$. For $\beta = 30°$ the density is $1$, and $0$ is no regular point. So $C$ is no minimizer by @cor:mnsr-regular-cone. For larger $\beta$ we need the discs of @ex:mnsr-double-cone. A constant quotient at $0$ does not imply that a cone is stationary.
:::

By @cor:mnsr-regular-cone and @lem:mnsr-singular-limits there is even a gap: the density at a singular point is at least $1 + \varepsilon$, where $\varepsilon > 0$ depends only on $n$ (@exr:mnsr-density-gap).

::: check chk:mnsr-cones
1. What does @eq:mnsr-increase say for a half-space $E$ and a point $x$ on its boundary?
2. Let $E$ be the region under the surface of Scherk in $Q \times \mathbb{R}$. What are its blow-up cones?
3. Let $E$ be a minimizer in $\mathbb{R}^n$ with $E \ne \emptyset$ and $E \ne \mathbb{R}^n$. Which values can $\Theta_\infty(E)$ not have?
:::
