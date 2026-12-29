---
title: Cones and conic programs
---

A linear program in standard form asks for the minimum of $\langle c, x \rangle$ over the $x \ge 0$ with $A x = b$. The condition $x \ge 0$ says that $x$ lies in the closed convex cone $\mathbb{R}^n_+$. Its dual asks for the maximum of $\langle b, y \rangle$ with $c - A^{\mathsf T} y \ge 0$, so again a condition in $\mathbb{R}^n_+$. This section puts other cones in these two places.

In this chapter $E$ and $F$ are finite-dimensional real spaces with inner products. For a [[convex-cone|convex cone]] $K \subseteq E$, the [[dual-cone|dual cone]] is $K^* = \{ y \in E : \langle x, y \rangle \ge 0 \text{ for all } x \in K \}$, as in C4. The polar cone of Chapter 1 is $K^\circ = -K^*$ (@def:csep-polar). If $K$ is closed, then $K^{**} = K$ (@prop:cvxs-bidual-cone).

::: definition def:cprg-proper-cone (Proper cone) {lean="none: Mathlib's ProperCone is a closed convex cone and does not ask for pointed cones with interior points"}
A cone $K \subseteq E$ is *proper* when it is closed, convex and pointed ($K \cap (-K) = \{0\}$), and has a nonempty interior.
:::

The orthant $\mathbb{R}^n_+$ and $\mathbb{S}^n_+$ are proper. So is the **Lorentz cone** $\mathbb{L}^{n+1} = \{ (x, t) \in \mathbb{R}^n \times \mathbb{R} : \lVert x \rVert \le t \}$, with the interior point $(0, 1)$. All three are self-dual with the inner products of C4, the trace product $\langle X, Y \rangle = \operatorname{tr}(X Y)$ on $\mathbb{S}^n$ (@prop:cvxs-self-dual). A half-plane in $\mathbb{R}^2$ is a closed convex cone with interior points, but it is not pointed.

## The pair of programs

::: definition def:cprg-conic-program (Conic program) {lean="none: Mathlib has no conic programs"}
Let $K \subseteq E$ be a closed convex cone, $A \colon E \to F$ linear, $b \in F$ and $c \in E$. Let $A^* \colon F \to E$ be the adjoint, $\langle A x, y \rangle = \langle x, A^* y \rangle$. The **conic program** and its dual are
$$ p = \inf \{ \langle c, x \rangle : A x = b , \ x \in K \} , \qquad d = \sup \{ \langle b, y \rangle : c - A^* y \in K^* \} . $$ {#eq:cprg-pair}
:::

::: proposition prop:cprg-weak-duality (Weak duality) {lean="none: Mathlib has no conic programs"}
If $x$ is feasible for the first program of @eq:cprg-pair and $y$ for the second, then $\langle c, x \rangle - \langle b, y \rangle = \langle c - A^* y, x \rangle \ge 0$. So $d \le p$. If $\langle c, x \rangle = \langle b, y \rangle$, then $x$ and $y$ are optimal.
:::

::: proof
$\langle b, y \rangle = \langle A x, y \rangle = \langle x, A^* y \rangle$, so the difference is $\langle c - A^* y, x \rangle$. It is $\ge 0$ because $x \in K$ and $c - A^* y \in K^*$. Equal values give $\langle c, x' \rangle \ge \langle b, y \rangle = \langle c, x \rangle$ for every feasible $x'$, and in the same way for $y$.
:::

The adjoint and the dual cone depend on the inner products, and the signs matter. On $E = \mathbb{S}^n$ with the trace product and $A X = (\langle A_1, X \rangle, \dots, \langle A_m, X \rangle)$ in $\mathbb{R}^m$, the adjoint is $A^* y = \sum_i y_i A_i$. Then @eq:cprg-pair is the semidefinite pair of C4 (@def:ipm-sdp). For the inner product $\langle x, D y \rangle$ with $D \succ 0$, the cost vector, the adjoint and the dual cone all change by $D^{-1}$, and the dual constraint $D^{-1}(c - A^* y) \in D^{-1} K^*$ gives the same set of $y$.

A free variable is a factor $\mathbb{R}$ of $K$ with the dual cone $\{0\}$, so it gives an equation in the dual. The towns problem of @sec:cprg-opening is of the second form, with the variables $(x, t_1, t_2, t_3)$ and three factors $\mathbb{L}^3$.

For symmetric $n \times n$ matrices $A_0, \dots, A_m$, the condition $A_0 + \sum_{i=1}^m x_i A_i \succeq 0$ on $x \in \mathbb{R}^m$ is a **linear matrix inequality**. The dual of a semidefinite program has one such inequality.

## The exponential cone

Let $K_0$ be the set of the $(x, y, z) \in \mathbb{R}^3$ with $y > 0$ and $y e^{x/y} \le z$. The **exponential cone** is its closure $K_{\exp} = \overline{K_0}$ (@fig:cprg-cones).

The closure adds exactly the points $(x, 0, z)$ with $x \le 0$ and $z \ge 0$. They are limits of $(x, 1/k, z + 1/k) \in K_0$, since $\frac1k e^{k x} \le \frac1k$. Conversely, let points $(x_k, y_k, z_k)$ of $K_0$ tend to $(x, y, z)$. Then $y \ge 0$ and $z \ge 0$. If $y > 0$, then $y e^{x/y} \le z$ by continuity. Let $y = 0$, and suppose that $x > 0$. For large $k$ we have $x_k > x/2$, and $e^u \ge u^2/2$ for $u \ge 0$ gives $z_k \ge y_k e^{x_k/y_k} \ge x^2/(8 y_k) \to \infty$. This is false, so $x \le 0$.

The function $(x, y) \mapsto y e^{x/y}$ on $y > 0$ is the perspective of $e^x$, so it is convex (@prop:cvxf-perspective). Hence $K_0$ is convex, and so is its closure. If $\pm (x, y, z) \in K_{\exp}$, then $y = z = 0$ and $\pm x \le 0$, so $K_{\exp}$ is pointed. The point $(0, 1, 2)$ is interior, because $y e^{x/y} < z$ there and the function is continuous. So $K_{\exp}$ is proper.

::: proposition prop:cprg-dual-exponential (The dual of the exponential cone) {lean="none: Mathlib has no exponential cone"}
For the standard inner product of $\mathbb{R}^3$,
$$ K_{\exp}^* = \{ (u, v, w) : u < 0 , \ -u e^{v/u} \le e \, w \} \cup \{ (0, v, w) : v \ge 0 , \ w \ge 0 \} . $$ {#eq:cprg-exp-dual}
Equivalently, $(u, v, w) \in K_{\exp}^*$ if and only if $(-v, -u, e w) \in K_{\exp}$.
:::

::: proof
A linear function is $\ge 0$ on $K_{\exp}$ exactly when it is $\ge 0$ on $K_0$, by continuity. Each point of $K_0$ is $y (x', 1, z')$ with $y > 0$ and $z' \ge e^{x'}$. So $(u, v, w) \in K_{\exp}^*$ if and only if $u x + v + w z \ge 0$ for all $x \in \mathbb{R}$ and $z \ge e^x$.

Let $z \to \infty$: this forces $w \ge 0$. With $w \ge 0$ the worst $z$ is $e^x$, so the condition is $h(x) = u x + v + w e^x \ge 0$ for all $x$. If $u > 0$, then $h(x) \to -\infty$ as $x \to -\infty$. If $u = 0$, then $h \ge 0$ exactly when $v \ge 0$, by $x \to -\infty$. Let $u < 0$. If $w = 0$, then $h(x) \to -\infty$ as $x \to \infty$, so $w > 0$. The convex function $h$ has its minimum where $e^x = -u/w$, and the minimum is $u \log(-u/w) + v - u$. Divide by $-u > 0$. The minimum is $\ge 0$ if and only if $\log(-u/w) \le 1 - v/u$, that is $-u e^{v/u} \le e w$. This proves @eq:cprg-exp-dual.

For the second statement, put $(x, y, z) = (-v, -u, e w)$. If $u < 0$, then $y > 0$ and $y e^{x/y} = -u e^{v/u}$, so the two conditions agree. If $u = 0$, then $y = 0$, and the closure condition $x \le 0$, $z \ge 0$ is $v \ge 0$, $w \ge 0$.
:::

So $K_{\exp}^*$ is a linear image of $K_{\exp}$, but not $K_{\exp}$ itself. The point $(1, 1, e)$ lies in $K_{\exp}$, since $1 \cdot e^{1} = e$. It is not in $K_{\exp}^*$, since its first entry is positive. Here are three pairs $p \in K_{\exp}$, $q \in K_{\exp}^*$ with $\langle p, q \rangle = 0$:

| $p \in K_{\exp}$ | $q \in K_{\exp}^*$ | $\langle p, q \rangle$ |
| --- | --- | --- |
| $(1, 1, e)$ | $(-e, 0, 1)$ | $-e + 0 + e = 0$ |
| $(0, 1, 1)$ | $(-1, -1, 1)$ | $0 - 1 + 1 = 0$ |
| $(-1, 0, 0)$ | $(0, 0, 1)$ | $0$ |

In the first two rows both points lie on the curved part of the boundary, with equality in the defining inequality. The third pair uses the rays that the closure adds.

The functions `InExp` and `InExpDual` of the program test membership with a tolerance, and treat the added rays as a separate case. The tests draw random points of each cone and check $\langle p, q \rangle \ge 0$ for all pairs, and $\langle p, q \rangle = 0$ for the three pairs above.

## The power cone

Fix $0 < \alpha < 1$. The **power cone** is
$$ K_\alpha = \{ (x, y, z) \in \mathbb{R}^3 : x \ge 0 , \ y \ge 0 , \ \lvert z \rvert \le x^\alpha y^{1 - \alpha} \} . $$
For $x, y \ge 0$ the weighted inequality of the means gives
$$ x^\alpha y^{1 - \alpha} = \inf \{ \alpha a x + (1 - \alpha) b y : a, b > 0 , \ a^\alpha b^{1 - \alpha} = 1 \} . $$ {#eq:cprg-amgm}
Indeed $\alpha a x + (1 - \alpha) b y \ge (a x)^\alpha (b y)^{1 - \alpha} = x^\alpha y^{1 - \alpha}$. For $x, y > 0$ equality holds at $a = s/x$ and $b = s/y$ with $s = x^\alpha y^{1 - \alpha}$. If $x = 0$, take $b \to 0$ and $a = b^{-(1 - \alpha)/\alpha}$, and the same for $y = 0$. An infimum of linear functions is concave, so $\{ z \le x^\alpha y^{1 - \alpha} \}$ and $\{ -z \le x^\alpha y^{1 - \alpha} \}$ are convex, and so is $K_\alpha$. It is closed, it is pointed because $\pm p \in K_\alpha$ forces $x = y = 0$, and $(1, 1, 0)$ is an interior point. So $K_\alpha$ is proper.

::: proposition prop:cprg-dual-power (The dual of the power cone) {lean="none: Mathlib has no power cone"}
For the standard inner product of $\mathbb{R}^3$,
$$ K_\alpha^* = \Big\{ (u, v, w) : u \ge 0 , \ v \ge 0 , \ \lvert w \rvert \le \Big( \frac{u}{\alpha} \Big)^{\alpha} \Big( \frac{v}{1 - \alpha} \Big)^{1 - \alpha} \Big\} . $$ {#eq:cprg-pow-dual}
With $D = \operatorname{diag}(\alpha, 1 - \alpha, 1)$ and the inner product $\langle p, q \rangle_D = \alpha x u + (1 - \alpha) y v + z w$, the cone $K_\alpha$ is self-dual.
:::

::: proof
Let $(u, v, w)$ lie in the right side of @eq:cprg-pow-dual and $(x, y, z) \in K_\alpha$. The weighted inequality of the means gives
$$ u x + v y = \alpha \frac{u x}{\alpha} + (1 - \alpha) \frac{v y}{1 - \alpha} \ge \Big( \frac{u}{\alpha} \Big)^{\alpha} \Big( \frac{v}{1 - \alpha} \Big)^{1 - \alpha} x^\alpha y^{1 - \alpha} \ge \lvert w \rvert \lvert z \rvert , $$
so $u x + v y + w z \ge 0$.

Conversely, let $(u, v, w) \in K_\alpha^*$. The points $(1, 0, 0)$ and $(0, 1, 0)$ of $K_\alpha$ give $u \ge 0$ and $v \ge 0$. Choose $\sigma = \pm 1$ with $\sigma w = \lvert w \rvert$. If $u, v > 0$, test the point $x = \alpha/u$, $y = (1 - \alpha)/v$, $z = -\sigma x^\alpha y^{1 - \alpha}$. This gives $1 - \lvert w \rvert (\alpha/u)^\alpha ((1 - \alpha)/v)^{1 - \alpha} \ge 0$, the inequality of @eq:cprg-pow-dual. If $u = 0$, test $(x, 1, -\sigma x^\alpha)$: then $v - \lvert w \rvert x^\alpha \ge 0$ for all $x > 0$, so $w = 0$. The case $v = 0$ is the same with $(1, y, -\sigma y^{1 - \alpha})$.

For the last statement, the dual cone for $\langle \cdot, \cdot \rangle_D$ is the set of $q$ with $D q \in K_\alpha^*$. With $q = (u, v, w)$, @eq:cprg-pow-dual for $D q = (\alpha u, (1 - \alpha) v, w)$ reads $u, v \ge 0$ and $\lvert w \rvert \le u^\alpha v^{1 - \alpha}$, so $q \in K_\alpha$.
:::

For the standard inner product neither cone is self-dual. For $K_{\exp}$ the point $(1, 1, e)$ shows this. For $K_\alpha$, the point $(\alpha, 1 - \alpha, 1)$ lies in $K_\alpha^*$. It is not in $K_\alpha$, since the inequality of the means gives $\alpha^\alpha (1 - \alpha)^{1 - \alpha} \le \alpha^2 + (1 - \alpha)^2 = 1 - 2 \alpha (1 - \alpha) < 1$. The set $\{ z^2 \le 2 x y , \ x, y \ge 0 \}$, on the other hand, is self-dual. It is the image of $\mathbb{L}^3$ under the orthogonal map $(x, y, z) \mapsto (z, (x - y)/\sqrt2, (x + y)/\sqrt2)$, because $z^2 + \frac12 (x - y)^2 \le \frac12 (x + y)^2$ is $z^2 \le 2 x y$.

::: check chk:cprg-cones
(a) Is $(-1, 2, 1)$ in $K_{\exp}$? Is $(-1, 2, 1)$ in $K_{\exp}^*$? (b) Find $q \in K_{1/2}^*$ with $\langle p, q \rangle = 0$ for $p = (1, 4, 2) \in K_{1/2}$. (c) Show that a closed half-plane of $\mathbb{R}^2$ through $0$ has a dual cone with empty interior.
:::
