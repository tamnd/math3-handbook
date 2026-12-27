---
title: From a flow to a function
---

This section replaces a Hamiltonian flow on $T^{2n}$ by one function on a space of finite dimension. First we describe a small symplectic map by a function $V$. Then we cut the flow into $N$ small maps and add their functions along a closed path with $N$ corners.

## Small maps

We write the points of $\mathbb{R}^{2n}$ as $z = (x, y)$. For a function $V(x, y)$ the vectors $\partial_xV$ and $\partial_yV$ consist of the derivatives in the first $n$ and in the last $n$ variables.

::: definition def:genf-small-map (Small map) {lean="none: Mathlib has no symplectic diffeomorphisms"}
A *small map* is a symplectomorphism $\Phi$ of $(\mathbb{R}^{2n}, \omega_0)$ with
$$ \Phi(z + k) = \Phi(z) + k \quad (k \in \mathbb{Z}^{2n}) , \qquad \lVert d\Phi(z) - 1 \rVert \le \tfrac13 \quad (z \in \mathbb{R}^{2n}) . $$ {#eq:genf-small}
We write $(x', y') = \Phi(x, y)$.
:::

The displacement $\Phi(z) - z$ is periodic, and $\Phi$ defines a symplectomorphism of $T^{2n}$. The second condition concerns only the derivative. So each translation is a small map, however far it moves the points.

::: proposition prop:genf-generating (The generating function of a small map) {lean="none: Mathlib has no symplectic diffeomorphisms"}
Let $\Phi$ be a small map.

1. The map $G(x, y) = (x', y)$ is a diffeomorphism of $\mathbb{R}^{2n}$, and $G(z + k) = G(z) + k$ for $k \in \mathbb{Z}^{2n}$.
2. There is a smooth function $V$ on $\mathbb{R}^{2n}$, unique up to an added constant, such that for all $(x, y)$
$$ x' - x = \partial_yV(x', y) , \qquad y' - y = -\partial_xV(x', y) . $$ {#eq:genf-step}
3. The derivatives of $V$ are periodic. Let $c \in \mathbb{R}^{2n}$ be the mean of $dV$ over the unit cube. Then $V(w + k) = V(w) + \langle c, k \rangle$ for $k \in \mathbb{Z}^{2n}$. So $V$ is periodic exactly if $c = 0$.
4. The fixed points of $\Phi$ are the critical points of $V$.
5. Conversely, let $V$ be a smooth function whose derivatives are periodic, and let its matrix of second derivatives have the norm $\le \frac14$ everywhere. Then @eq:genf-step defines a small map.
:::

::: proof
*Part 1.* Write $\Phi(x, y) = (x + a(x, y), y + b(x, y))$ with periodic $a$ and $b$. The derivative of $a$ consists of $n$ rows of $d\Phi - 1$, so $\lVert da \rVert \le \frac13$. For given $w, y \in \mathbb{R}^n$ the equation $x' = w$ is $x = w - a(x, y)$. The right side is a contraction in $x$ with the constant $\frac13$. By @thm:cmap-banach there is exactly one solution $x$. So $G$ is bijective. If $dG(\delta x, \delta y) = 0$, then $\delta y = 0$ and $|\delta x| = |da(\delta x, 0)| \le \frac13|\delta x|$, so $\delta x = 0$. By @thm:inverse-function the inverse of $G$ is smooth. The rule for $z + k$ follows from the rule for $\Phi$.

*Part 2.* With $x'$ and $y'$ as functions of $(x, y)$, consider the $1$-form
$$ \beta = \langle y - y', dx' \rangle + \langle x' - x, dy \rangle . $$ {#eq:genf-beta}
In $d\beta$ the terms $\sum dy_j \wedge dx_j'$ and $\sum dx_j' \wedge dy_j$ cancel. So $d\beta = \sum dx_j' \wedge dy_j' - \sum dx_j \wedge dy_j = \Phi^*\omega_0 - \omega_0 = 0$. By part 1 we can use $w = (x', y)$ as coordinates of $\mathbb{R}^{2n}$. By @thm:drc-poincare-lemma there is a function $V(x', y)$ with $\beta = dV$. Its derivatives are the coefficients in @eq:genf-beta, and this is @eq:genf-step. Two functions with the same differential differ by a constant.

*Part 3.* The displacements $x' - x$ and $y' - y$ are periodic functions of $(x, y)$, and by part 1 also of $w$. So for each $k$ the function $V(w + k) - V(w)$ has the derivative zero, and it is a constant $c(k)$. These constants satisfy $c(k + l) = c(k) + c(l)$, so $c(k) = \sum_i k_ic(e_i)$ for the unit vectors $e_i$. For each $w$ the number $c(e_i)$ is the integral of $\partial_iV(w + se_i)$ over $0 \le s \le 1$. We integrate over $w$ in the unit cube. A shift does not change the mean of the periodic function $\partial_iV$, so $c(e_i)$ is this mean.

*Part 4.* If $\Phi(z) = z$, then by @eq:genf-step the derivatives of $V$ vanish at $(x', y) = z$. If they vanish at $w = G(z)$, then $x' = x$ and $y' = y$, so $w = z$ is fixed.

*Part 5.* For given $(x, y)$ the first equation is $x' = x + \partial_yV(x', y)$. The right side is a contraction in $x'$ with the constant $\frac14$, so it has exactly one solution. By @thm:implicit-function it is smooth in $(x, y)$. The second equation gives $y'$. This defines a smooth map $\Phi$, and it commutes with integer shifts, since the solution is unique and the derivatives are periodic. Now $\beta = dV$, so $d\beta = 0$, and the computation in part 2 gives $\Phi^*\omega_0 = \omega_0$.

Let $u = d\Phi(\delta z) - \delta z = (\delta x' - \delta x, \delta y' - \delta y)$. By @eq:genf-step the vector $u$ has the same length as the product of the matrix of $V$ with $(\delta x', \delta y)$. So $|u| \le \frac14(|\delta z| + |u|)$, hence $|u| \le \frac13|\delta z|$. So $\lVert d\Phi - 1 \rVert \le \frac13$, and $d\Phi$ is invertible. The equation $\Phi(z) = w$ is $z = w - (\Phi(z) - z)$, and its right side is a contraction. So it has exactly one solution, and $\Phi$ is a diffeomorphism.
:::

In the language of C8, the function $S(x', y) = \langle x', y \rangle - V(x', y)$ has the differential $\langle y', dx' \rangle + \langle x, dy \rangle$. So $S$ is a generating function in the sense of @def:hjac-generating-function. There the old position and the new momentum are the variables, so $S$ generates the inverse map $(x', y') \mapsto (x, y)$. The result in C8 is local. Here one function describes the whole map.

::: example ex:genf-translation (A translation)
The translation $\Phi(x, y) = (x + \frac13, y)$ of $\mathbb{R}^2$ is a small map with $V = \frac13y$. Its derivatives are periodic, and $c = (0, \frac13)$. So $V$ is not periodic, and it has no critical point.
:::

::: example ex:genf-standard (The standard map with a small parameter)
Let $\tau, \kappa > 0$. A wheel turns freely for a time $\tau$ and then gets a kick:
$$ x' = x + \tau y , \qquad y' = y - \kappa\sin 2\pi x' , \qquad V(x', y) = \frac{\tau}{2}y^2 - \frac{\kappa}{2\pi}\cos 2\pi x' . $$ {#eq:genf-standard}
This is a form of the [[standard-map|standard map]]. The function $V$ is periodic in $x'$ but not in $y$. So this is a map of the cylinder $T^*S^1$, and such maps return in @sec:genf-link-dynamics. With $x' = x + a\sin 2\pi y$ in the first step we get the two shears of @ex:genf-two-shears, and $V$ is @eq:genf-two-shears-v. In both cases $V$ has no term that mixes $x'$ and $y$. So @eq:genf-step defines the map for all values of the parameters.
:::

## The function of a short flow

::: lemma lem:genf-moving (The derivative in time) {lean="none: Mathlib has no pullback of differential forms on manifolds"}
Let $\Phi_t$ be small maps for $t$ in an interval, smooth in $(t, z)$. Let $V_t$ be generating functions of $\Phi_t$, smooth in $(t, w)$, let $G_t(x, y) = (x', y)$, and let $X_t$ be the field with $\partial_t\Phi_t = X_t \circ \Phi_t$. Then
$$ \Phi_t^*\bigl( i_{X_t}\omega_0 \bigr) = d\bigl( (\partial_tV_t) \circ G_t \bigr) , $$ {#eq:genf-moving}
where $d$ is the derivative in $(x, y)$.
:::

::: proof
Take $x'$, $y'$ and $V = V_t(x', y)$ as functions of $(t, x, y)$. By @eq:genf-step the full differential is $dV = \beta + f\,dt$ with $\beta$ as in @eq:genf-beta and $f = (\partial_tV_t) \circ G_t$. We apply $d$ as in part 2 of the last proof and get
$$ 0 = \sum_j dx_j' \wedge dy_j' - \sum_j dx_j \wedge dy_j + df \wedge dt . $$
The first sum is the pullback of $\omega_0$ by $(t, z) \mapsto \Phi_t(z)$. It is $\Phi_t^*\omega_0 + dt \wedge \Phi_t^*(i_{X_t}\omega_0)$, and $\Phi_t^*\omega_0 = \omega_0$. So $dt \wedge \bigl( \Phi_t^*(i_{X_t}\omega_0) - df \bigr) = 0$. With $df$ taken at a fixed $t$, the form in the brackets has no term with $dt$. So it is zero.
:::

The lemma explains the vector $c$ of @prop:genf-generating. Let $\Phi_t$ for $0 \le t \le 1$ start at $\Phi_0 = \mathrm{id}$ with $V_0 = 0$. By @eq:genf-moving the integral of $i_{X_t}\omega_0$ over a coordinate loop is the derivative of the matching component of $c$, since $\Phi_t$ is homotopic to the identity. So $c$ for $t = 1$ lists the values of the flux (@def:hflw-flux) on the $2n$ coordinate loops. For the translation by $(\frac13, 0)$ this is the flux $\frac13[dy]$ of @ex:hflw-torus-flux.

Conversely, let $V$ be periodic with second derivatives as in part 5 of @prop:genf-generating. The functions $sV$, $0 \le s \le 1$, generate small maps that begin at the identity. By @eq:genf-moving they are the flow of the periodic function with the value $V(x', y)$ at $(x', y')$. So $V$ belongs to an element of $\operatorname{Ham}(T^{2n})$.

For a given Hamiltonian $H$ on $T^{2n}$ let $\tilde\varphi_t$ be the flow of $X_{H_t}$ on $\mathbb{R}^{2n}$. It is the lift of $\varphi_H^t$ with $\tilde\varphi_0 = \mathrm{id}$, and $\tilde\varphi_t(z + k) = \tilde\varphi_t(z) + k$.

::: lemma lem:genf-small-steps (Small steps) {lean="none: Mathlib has no flows of time-dependent fields on manifolds"}
Let $H$ be a Hamiltonian on $T^{2n}$ for $0 \le t \le 1$.

1. There is a number $N_0$ such that $\tilde\varphi_t \circ \tilde\varphi_s^{-1}$ is a small map if $0 \le s \le t \le 1$ and $t - s \le \frac1{N_0}$.
2. For a fixed $s$ and $t$ as in part 1, the maps $\Phi_t = \tilde\varphi_t \circ \tilde\varphi_s^{-1}$ have exactly one family of generating functions $V_t$, smooth in $(t, w)$, with $V_s = 0$ and
$$ \partial_tV_t(x', y) = H_t(x', y') \quad \text{for } (x', y') = \Phi_t(x, y) . $$ {#eq:genf-hamilton-jacobi}
These functions are periodic.
:::

::: proof
*Part 1.* The matrix $d(\tilde\varphi_t \circ \tilde\varphi_s^{-1})(z)$ is continuous in $(s, t, z)$ and periodic in $z$, and it is the unit matrix for $s = t$. So it is uniformly continuous on $[0, 1]^2 \times \mathbb{R}^{2n}$, and it differs from the unit matrix by at most $\frac13$ if $|t - s|$ is small enough.

*Part 2.* Let $W_t$ be the generating function of $\Phi_t$ with $W_t(0) = 0$. It is the integral of its differential along the segments from $0$, so it is smooth in $(t, w)$. The maps $\Phi_t$ have the field $X_{H_t}$. So by @eq:genf-moving $(\partial_tW_t) \circ G_t = H_t \circ \Phi_t + k(t)$ with a function $k$ of $t$. For $t = s$ the map is the identity, so $W_s$ is constant. The functions $V_t = W_t - W_s - \int_s^tk$ generate $\Phi_t$, and they satisfy @eq:genf-hamilton-jacobi with $V_s = 0$. These two conditions determine $V_t$, and integration gives
$$ V_t(w) = \int_s^tH_r\bigl( \Phi_r(G_r^{-1}(w)) \bigr)\,dr . $$ {#eq:genf-v-integral}
The maps $\Phi_r$ and $G_r$ commute with integer shifts, and $H_r$ is periodic. So $V_t$ is periodic.
:::

By @eq:genf-v-integral, $V_t$ is close to $(t - s)H_s$ if $t - s$ is small. The equation @eq:genf-hamilton-jacobi is a form of the equation of Hamilton and Jacobi.

## Which fixed points we count on the torus

::: proposition prop:genf-lift (The lift of a Hamiltonian map) {lean="none: Mathlib has no flows of time-dependent fields on manifolds"}
Let $\varphi = \varphi_H \in \operatorname{Ham}(T^{2n})$, and let $\tilde\varphi = \tilde\varphi_1$ be the end of the lifted flow.

1. The integral of $\tilde\varphi(z) - z$ over the unit cube is $0$.
2. If $\varphi = \varphi_K$ for another Hamiltonian $K$, then the lifted flow of $K$ ends in the same map $\tilde\varphi$.
3. A fixed point of $\varphi$ is contractible for $H$ exactly if $\tilde\varphi$ fixes the points of $\mathbb{R}^{2n}$ above it.
:::

::: proof
*Part 1.* The derivative of the integral of $\tilde\varphi_t(z) - z$ in $t$ is the integral of $X_{H_t}(\varphi_H^t(z))$ over $T^{2n}$. The map $\varphi_H^t$ keeps the volume, so this is the integral of $X_{H_t}$. The components of $X_{H_t}$ are derivatives of periodic functions, and their integrals are $0$.

*Part 2.* Both ends are lifts of $\varphi$. So their difference is continuous with values in $\mathbb{Z}^{2n}$, and it is a constant $k$. By part 1 both have the mean displacement $0$, so $k = 0$.

*Part 3.* Let $\tilde z$ be a point above $z$. The path $\tilde\varphi_t(\tilde z)$ lifts the loop $\varphi_H^t(z)$. The loop is contractible in $T^{2n}$ exactly if this lift is closed, because $\mathbb{R}^{2n}$ is the universal covering.
:::

So on the torus we can speak of contractible fixed points without naming $H$. They are the points of $T^{2n}$ below the fixed points of $\tilde\varphi$.

## The discrete action

Let $\Phi_0, \dots, \Phi_{N - 1}$ be symplectomorphisms of $\mathbb{R}^{2n}$, and let $V_0, \dots, V_{N - 1}$ be periodic functions such that @eq:genf-step for $V_j$ has exactly one solution $(x', y') = \Phi_j(x, y)$ for each $(x, y)$. For small maps with periodic functions this is so by @prop:genf-generating, and for shears by @ex:genf-standard.

::: definition def:genf-discrete-action (Discrete path and discrete action) {lean="none: planned for the Lean file of this chapter"}
A closed path with $N$ corners is a list $(z_0, \dots, z_{N - 1})$ of points $z_j = (x_j, y_j)$ of $\mathbb{R}^{2n}$. We put $z_N = z_0$. It is a **discrete Hamiltonian path** for the maps $\Phi_j$ if $z_{j + 1} = \Phi_j(z_j)$ for $j = 0, \dots, N - 1$. The *discrete action* of a closed path with $N$ corners is
$$ \mathcal{A}(z_0, \dots, z_{N - 1}) = \sum_{j = 0}^{N - 1}\Bigl( \langle y_j, x_{j + 1} - x_j \rangle - V_j(x_{j + 1}, y_j) \Bigr) . $$ {#eq:genf-action}
:::

@fig:genf-steps shows both kinds of paths. In a general path the point $\Phi_j(z_j)$ is not $z_{j + 1}$.

::: figure fig:genf-steps {fig=g16-genf-steps width=0.95}
Closed paths with six corners in the plane for six steps of the shears of the exercises, with $a = b = .2$. (a) A general path. The solid arrows go from $z_j$ to $\Phi_j(z_j)$, and the dashed lines are the jumps to $z_{j + 1}$. (b) A discrete Hamiltonian path. There are no jumps. The dotted stairs go from $(x_j, y_j)$ to $(x_{j + 1}, y_j)$ and then to $(x_{j + 1}, y_{j + 1})$, and their signed area is the first part of the action.
:::

If we add one vector $k \in \mathbb{Z}^{2n}$ to all corners, then $\mathcal{A}$ does not change. The functions $V_j$ are periodic, and the sum of $x_{j + 1} - x_j$ over the closed path is $0$. So $\mathcal{A}$ is a function on the quotient $X_N = (\mathbb{R}^{2n})^N/\mathbb{Z}^{2n}$.

::: proposition prop:genf-critical-fixed (Critical points and fixed points) {lean="none: planned for the Lean file of this chapter"}
Let $\Phi = \Phi_{N - 1} \circ \dots \circ \Phi_0$.

1. The derivatives of the discrete action are
$$ \frac{\partial\mathcal{A}}{\partial y_j} = x_{j + 1} - x_j - \partial_yV_j(x_{j + 1}, y_j) , \qquad \frac{\partial\mathcal{A}}{\partial x_{j + 1}} = y_j - y_{j + 1} - \partial_xV_j(x_{j + 1}, y_j) . $$ {#eq:genf-gradient}
The critical points of $\mathcal{A}$ are the discrete Hamiltonian paths.
2. The map $(z_0, \dots, z_{N - 1}) \mapsto z_0$ is a bijection from the critical points of $\mathcal{A}$ on $X_N$ onto the points of $T^{2n}$ below the fixed points of $\Phi$.
3. Let $H$ be a Hamiltonian on $T^{2n}$, let $N \ge N_0$, and let $\Phi_j$ and $V_j$ be the map and the function of @lem:genf-small-steps for $s = \frac jN$ and $t = \frac{j + 1}N$. Then $\Phi = \tilde\varphi$, and the critical points of $\mathcal{A}$ correspond to the contractible fixed points of $\varphi_H$. The value of $\mathcal{A}$ is the action of the orbit $(x(t), y(t))$, that is, the integral of $\langle y, dx \rangle - H_t\,dt$ over $0 \le t \le 1$.
4. For $j = 1, \dots, N - 1$ let $\eta_j = y_j - y_0$ and $\zeta_j = x_{j + 1} - x_j$. The coordinates $(z_0, \eta, \zeta)$ give a diffeomorphism $X_N \cong T^{2n} \times \mathbb{R}^{2n(N - 1)}$, and in them
$$ \mathcal{A} = Q + g , \qquad Q = \sum_{j = 1}^{N - 1}\langle \eta_j, \zeta_j \rangle . $$ {#eq:genf-quadratic-bounded}
Here $Q$ is a quadratic form without kernel, with $n(N - 1)$ positive and $n(N - 1)$ negative squares, and $g$ is a bounded function whose derivatives of each order are bounded.
:::

::: proof
*Part 1.* The point $y_j$ occurs only in the term with the number $j$. The point $x_{j + 1}$ occurs in this term and in $-\langle y_{j + 1}, x_{j + 1} \rangle$ of the next one. For $N = 1$ both are the same term, and the formula holds with $z_1 = z_0$. This gives @eq:genf-gradient. The derivatives vanish exactly if @eq:genf-step holds for $V_j$ with $(x, y) = z_j$ and $(x', y') = z_{j + 1}$. By assumption this says $z_{j + 1} = \Phi_j(z_j)$.

*Part 2.* A discrete Hamiltonian path is determined by $z_0$, and it closes exactly if $\Phi(z_0) = z_0$. A common shift of all corners shifts $z_0$ by the same vector.

*Part 3.* The product of the maps $\tilde\varphi_{(j + 1)/N} \circ \tilde\varphi_{j/N}^{-1}$ is $\tilde\varphi_1$. So the first claim is part 2 with part 3 of @prop:genf-lift. For the value, look at one step from $s$ to $t$ along the orbit. Keep $(x, y) = z(s)$ fixed, and let $(x', y') = z(t)$ move with the velocity $(\dot x', \dot y')$. By @eq:genf-step and @eq:genf-hamilton-jacobi
$$ \frac{d}{dt}\Bigl( \langle y, x' - x \rangle - V_t(x', y) \Bigr) = \langle y, \dot x' \rangle - \langle y - y', \dot x' \rangle - H_t(x', y') = \langle y', \dot x' \rangle - H_t(x', y') . $$
At $t = s$ the bracket on the left is $0$. So the term with the number $j$ in @eq:genf-action is the action of the orbit between $\frac jN$ and $\frac{j + 1}N$.

*Part 4.* From $x_N = x_0$ and $x_j = x_{j + 1} - \zeta_j$ we find $x_{N - 1}, \dots, x_1$ one after the other, and $y_j = y_0 + \eta_j$. So $(z_0, \eta, \zeta)$ are linear coordinates of $(\mathbb{R}^{2n})^N$. A common shift changes only $z_0$. The sum of all differences $x_{j + 1} - x_j$ is $0$, so we may subtract $y_0$ from each $y_j$ in the first part of @eq:genf-action. This gives $Q$. With $\eta\zeta = \frac14(\eta + \zeta)^2 - \frac14(\eta - \zeta)^2$ for each of the $n(N - 1)$ pairs of coordinates we see the squares. Finally $g = -\sum_jV_j(x_{j + 1}, y_j)$. The functions $V_j$ are smooth and periodic, so they and their derivatives are bounded, and the change of coordinates is linear.
:::

For $N = 1$ there are no variables $\eta$ and $\zeta$, and $\mathcal{A} = -V_0$ on $T^{2n}$. For large $N$ the space is large, but it is a torus times a vector space, and $\mathcal{A}$ is a quadratic form up to a bounded error.

::: example ex:genf-two-steps (Two steps)
Let $n = 1$, $N = 2$, $H = \varepsilon(\cos 2\pi x + \cos 2\pi y)$ and $V_0 = V_1 = \frac12H$. Each of the two maps is a product of two shears and close to the flow of $H$ for the time $\frac12$. With $\eta = y_1 - y_0$ and $\zeta = x_0 - x_1$ we have on $T^2 \times \mathbb{R}^2$
$$ \mathcal{A} = \eta\zeta - \frac{\varepsilon}{2}\bigl( \cos 2\pi x_0 + \cos 2\pi(x_0 - \zeta) + \cos 2\pi y_0 + \cos 2\pi(y_0 + \eta) \bigr) . $$
*Critical points.* Let $u = \sin 2\pi x_0$ and $v = \sin 2\pi y_0$. The derivatives in $x_0$ and $y_0$ give $\sin 2\pi(x_0 - \zeta) = -u$ and $\sin 2\pi(y_0 + \eta) = -v$. The derivatives in $\zeta$ and $\eta$ give $\eta = -\pi\varepsilon u$ and $\zeta = \pi\varepsilon v$. So $2|u| \le 2\pi|\zeta| = 2\pi^2\varepsilon|v|$, and in the same way $|v| \le \pi^2\varepsilon|u|$. If $\varepsilon < 1/\pi^2$, then $u = v = 0$. So $\mathcal{A}$ has exactly the four critical points with $x_0, y_0 \in \{ 0, \frac12 \}$ and $\eta = \zeta = 0$.

*Indices.* Let $\mu = \pi^2\varepsilon$ and let $s, r = \pm1$ be the values of $\cos 2\pi x_0$ and $\cos 2\pi y_0$. With $x$ and $y$ for the changes of $x_0$ and $y_0$, the part of second order is
$$ \eta\zeta + \mu s\bigl( x^2 + (x - \zeta)^2 \bigr) + \mu r\bigl( y^2 + (y + \eta)^2 \bigr) = \eta\zeta + \tfrac{\mu}{2}(s\zeta^2 + r\eta^2) + 2\mu s\bigl( x - \tfrac{\zeta}{2} \bigr)^2 + 2\mu r\bigl( y + \tfrac{\eta}{2} \bigr)^2 . $$
The form in $(\eta, \zeta)$ has the determinant $\frac14(\mu^2sr - 1) < 0$, so it has one negative square. The *index*, the number of negative squares, is $1$ at $(0, 0)$, $2$ at $(\frac12, 0)$ and $(0, \frac12)$, and $3$ at $(\frac12, \frac12)$. The values are $-2\varepsilon$, $0$, $0$ and $2\varepsilon$. Compared with the function $-H$ on $T^2$, all indices are larger by $1 = n(N - 1)$.
:::

::: check chk:genf-generating
1. Let $\Phi$ be a small map with the function $V$. Write the displacement of $\Phi^{-1}$ with the function $-V$. Which of its variables are old and which are new for $\Phi^{-1}$?
2. Where does the proof of @prop:genf-critical-fixed use that the path is closed?
3. Compute $\mathcal{A}$ for $N = 2$ and $V_0 = V_1 = 0$. Which points are critical, and which map has them as fixed points?
:::
