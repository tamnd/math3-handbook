---
title: Symplectic forms
---

A pendulum of length $1$ under gravity $1$ has the angle $q$ from the bottom and the momentum $p = q'$. Its energy is $H = \frac12 p^2 - \cos q$, and its motion is $q' = p$, $p' = -\sin q$. The angle lives on $S^1$, so the states form the cylinder $S^1 \times \mathbb{R}$. @fig:dfm-pendulum draws the motion. Each orbit stays on a level curve of $H$, and the flow keeps the area of each region of states. Both facts come from one $2$-form on the cylinder.

::: figure fig:dfm-pendulum {fig=g4-dfm-pendulum width=1.0}
The pendulum $H(q, p) = \frac12 p^2 - \cos q$. (a) The phase plane, cut open along $q = \pi$. The Hamiltonian field $X_H = p \, \partial_q - \sin q \, \partial_p$ is tangent to the level curves of $H$. The closed orbits at $H = -0.5$, $0$ and $0.5$ are swings, of the form $q = 2 \arcsin(k \sin s)$, $p = 2k \cos s$ with $H = 2k^2 - 1$. The separatrix $p = \pm 2 \cos(q/2)$ at $H = 1$ divides them from the orbits at $H = 1.6$ and $2.6$, which go round, above and below. The arrows follow the curves in the sense of the flow. (b) The same curves on the cylinder $S^1 \times \mathbb{R}$, with $q$ the angle around the axis and $p$ the height. The orbits that go round, the separatrix and the swing at $H = 0.5$ pass behind the cylinder, and their parts on the back are dotted.
:::

## The tautological form

The cylinder is the cotangent bundle $T^*S^1$ of @def:tgt-cotangent-bundle: a state is a point $q$ of the circle and a covector $p \, dq$ at $q$. Each cotangent bundle carries a $1$-form that needs no choice.

::: definition def:dfm-tautological-form (Tautological one-form) {lean="none: this library has no tautological one-form yet"}
Let $\pi \colon T^*M \to M$ be the cotangent bundle. The **tautological one-form** $\lambda$ on $T^*M$ is
$$ \lambda_\xi(v) = \xi\big( d\pi_\xi(v) \big) , \qquad \xi \in T^*M , \quad v \in T_\xi(T^*M) . $$
:::

The definition reads a vector $v$ at the point $\xi$ of $T^*M$, projects it to $M$, and feeds the result to $\xi$ itself. A chart $(q^1, \dots, q^n)$ of $M$ gives the chart $(q^1, \dots, q^n, p_1, \dots, p_n)$ of $T^*M$, with $\xi = \sum_i p_i \, dq^i$. The projection $\pi$ forgets $p$, so $d\pi(\partial_{q^i}) = \partial_{q^i}$ and $d\pi(\partial_{p_i}) = 0$. Then $\lambda(\partial_{q^i}) = p_i$ and $\lambda(\partial_{p_i}) = 0$, that is,
$$ \lambda = \sum_{i=1}^n p_i \, dq^i . $$ {#eq:dfm-tautological}
On the cylinder, $\lambda = p \, dq$. The formula looks like a choice of coordinates, but the definition shows that it is the same in all canonical charts.

## Symplectic forms

::: definition def:dfm-symplectic-form (Symplectic form) {lean="none: the definition uses the exterior derivative on a manifold, which this library has not defined yet"}
A **symplectic form** on a manifold $M$ is a closed $2$-form $\omega$ that is nondegenerate at each point: if $\omega_p(v, w) = 0$ for all $w \in T_pM$, then $v = 0$. The pair $(M, \omega)$ is a symplectic manifold.
:::

At each point, $\omega_p$ is a nondegenerate alternating form, so by @thm:form-symplectic-basis of A2 the dimension of $M$ is even. A $2$-form on a surface is nondegenerate exactly where it is not $0$, and each $2$-form on a surface is closed. So the area form $\omega$ of $S^2$ and the form $d\theta \wedge d\varphi$ of $T^2$ are symplectic. The main examples are the cotangent bundles.

::: theorem thm:dfm-symplectic-canonical (The canonical symplectic form) {lean="none: the statement uses the exterior derivative on a manifold, which this library has not defined yet"}
On the cotangent bundle $T^*M$ of an $n$-manifold, $\omega = -d\lambda$ is a symplectic form. In each canonical chart
$$ \omega = \sum_{i=1}^n dq^i \wedge dp_i , \qquad \omega^n = (-1)^{n(n-1)/2} \, n! \; dq^1 \wedge \dots \wedge dq^n \wedge dp_1 \wedge \dots \wedge dp_n . $$ {#eq:dfm-canonical}
:::

::: proof
The form $\omega$ is exact, so it is closed. By @eq:dfm-tautological, $d\lambda = \sum_i dp_i \wedge dq^i$, which gives the first formula. For a vector $v = \sum_i (a^i \partial_{q^i} + b_i \partial_{p_i})$, @eq:dfm-interior-covectors gives $i_v \omega = \sum_i (a^i \, dp_i - b_i \, dq^i)$. This is $0$ only for $v = 0$, so $\omega$ is nondegenerate. For $\omega^n$, the $2$-forms $\tau_i = dq^i \wedge dp_i$ commute, and $\tau_i \wedge \tau_i = 0$. In $(\tau_1 + \dots + \tau_n)^n$ only the products of distinct factors survive, and each of the $n!$ orders gives $\tau_1 \wedge \dots \wedge \tau_n$. Moving each $dp_i$ to the right past $dq^{i+1}, \dots, dq^n$ costs $n - i$ swaps, and the sum of $n - i$ is $n(n-1)/2$.
:::

The form $\omega^n$ is the Liouville volume form of $T^*M$, and it is not $0$ at any point. For $n = 2$ the theorem gives $\omega^2 = -2 \, dq^1 \wedge dq^2 \wedge dp_1 \wedge dp_2$. A2 proved that each nondegenerate alternating form has a basis in which it looks like the first formula of @eq:dfm-canonical. Darboux's theorem says that the same holds in a chart near each point of a symplectic manifold. It is proved in G16, Symplectic Geometry.

## Hamiltonian vector fields

At each point $p$, the map $v \mapsto i_v \omega$ from $T_pM$ to $T_p^*M$ is linear and injective, and the two spaces have the same dimension. So it is an isomorphism, and each covector is $i_v \omega$ for one vector $v$.

::: definition def:dfm-hamiltonian-field (Hamiltonian vector field)
Let $(M, \omega)$ be a symplectic manifold and $H$ a smooth function on $M$. The **Hamiltonian vector field** of $H$ is the vector field $X_H$ with
$$ i_{X_H} \omega = dH . $$ {#eq:dfm-hamiltonian}
:::

::: lean def:dfm-hamiltonian-field
:::

The field $X_H$ is smooth, since the inverse of the isomorphism has smooth components in a chart. In canonical coordinates with $\omega = \sum_i dq^i \wedge dp_i$, the proof above shows that $i_{X} \omega = dH$ means
$$ X_H = \sum_{i=1}^n \Big( \frac{\partial H}{\partial p_i} \, \partial_{q^i} - \frac{\partial H}{\partial q^i} \, \partial_{p_i} \Big) , \qquad q^{i\prime} = \frac{\partial H}{\partial p_i} , \quad p_i' = -\frac{\partial H}{\partial q^i} . $$ {#eq:dfm-hamilton-equations}
These are Hamilton's equations. For the pendulum, $X_H = p \, \partial_q - \sin q \, \partial_p$, the motion of the opening. On $S^2$ with the area form, take the height $H = z$. Then $i_X \omega = dz$ for the rotation field $X = -y \, \partial_x + x \, \partial_y$, by @eq:dfm-rotation-interior. So the Hamiltonian field of the height is the rotation about the vertical axis, and its orbits are the circles of latitude.

::: theorem thm:dfm-hamiltonian-flow (Hamiltonian flows) {lean="none: the statement uses the Lie derivative, which this library has not defined yet"}
Let $(M, \omega)$ be a symplectic manifold of dimension $2n$, let $H$ be smooth, and let $\theta$ be the flow of $X_H$.

1. $X_H H = 0$, so $H$ is constant along each integral curve.
2. $\mathcal{L}_{X_H} \omega = 0$, so $\theta_t^* \omega = \omega$ on the domain of $\theta_t$.
3. $\mathcal{L}_{X_H} \omega^n = 0$, so the flow keeps the volume form $\omega^n$.
:::

::: proof
For 1, $X_H H = dH(X_H) = \omega(X_H, X_H) = 0$, since $\omega$ is alternating. By @thm:dfm-cartan and $d\omega = 0$,
$$ \mathcal{L}_{X_H} \omega = d(i_{X_H} \omega) + i_{X_H} d\omega = d(dH) = 0 , $$
and @thm:tlie-invariance gives the claim on the flow. For 3, the product rule of @sec:dfm-cartan gives $\mathcal{L}_{X_H} \omega^n = n \, \mathcal{L}_{X_H} \omega \wedge \omega^{n-1} = 0$.
:::

Part 3 is Liouville's theorem: the flow of a Hamiltonian system keeps the volume of each region of states. For the pendulum, $n = 1$ and $\omega^1$ is the area form $dq \wedge dp$ of the cylinder. In the coordinates of $\mathbb{R}^{2n}$, $X_H$ has the divergence $\sum_i (\partial_{q^i} \partial_{p_i} H - \partial_{p_i} \partial_{q^i} H) = 0$, and @prop:dfm-divergence-free gives part 3 again. The package checks parts 1 and 2 for $20$ random polynomial functions $H$ on $\mathbb{R}^4$, after it confirms $i_{X_H} \omega = dH$ from @eq:dfm-hamilton-equations.

The theorem has a converse. Let $X$ be a field with $\mathcal{L}_X \omega = 0$. By Cartan's formula, $i_X \omega$ is closed. If it is exact, $i_X \omega = dH$, then $X = X_H$. On $S^2$ every closed $1$-form is exact, which Chapter 10 proves, so each field whose flow keeps the area form of the sphere is Hamiltonian. On the torus with $\omega = d\theta \wedge d\varphi$, the field $\partial_\varphi$ keeps $\omega$. But $i_{\partial_\varphi} \omega = -d\theta$ is not exact, by @sec:dfm-closed-exact, so the field is not Hamiltonian.

## Hamiltonian systems {#sec:dfm-symplectic-link-n4 link=N4}

N4 wrote a [[hamiltonian-system|Hamiltonian system]] on an open set of $\mathbb{R}^{2m}$ as $\mathbf{x}' = J \nabla H$ (@def:lyap-hamiltonian), with $\mathbf{x} = (\mathbf{u}, \mathbf{v})$ and $\mathbf{u}' = \partial H / \partial \mathbf{v}$, $\mathbf{v}' = -\partial H / \partial \mathbf{u}$. With $\mathbf{u} = q$ and $\mathbf{v} = p$, it is @eq:dfm-hamilton-equations. The matrix $J$ is the matrix of $\omega$ in the basis $\partial_q$, $\partial_p$, up to sign, and the fact of N4 that $H$ is constant along solutions is part 1 of @thm:dfm-hamiltonian-flow. The form version works on any symplectic manifold, such as $S^2$ or $T^*S^1$, where no global coordinates exist. C8, Classical Mechanics, builds mechanics on this picture.

::: check chk:dfm-symplectic
1. Compute $X_H$ for $H = \frac12 (q^2 + p^2)$ on $\mathbb{R}^2$ with $\omega = dq \wedge dp$, and describe its flow.
2. Show that $\omega = dx \wedge dy + dz \wedge dw$ on $\mathbb{R}^4$ is symplectic, and compute $\omega \wedge \omega$.
3. On $S^2$ with the area form, which field is $X_H$ for $H = x$?
:::
