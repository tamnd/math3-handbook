---
title: Changing coordinates in phase space
---

Let $q = (q^1, \dots, q^n)$ and $p = (p_1, \dots, p_n)$ be natural coordinates of $T^*Q$. The canonical form is $\omega = \sum_i dq^i \wedge dp_i$ (@thm:dfm-symplectic-canonical). The field $X_H$ of a function $H$ is defined by $i_{X_H}\omega = dH$, and its integral curves are the solutions of Hamilton's equations @eq:dfm-hamilton-equations. So the equations depend on the coordinates only through $\omega$. A map that keeps $\omega$ must keep their form.

## Maps that keep the form

::: definition def:cano-canonical-transformation (Canonical transformation) {lean="none: math3-lean has this definition for symplectic manifolds that are open sets of vector spaces, not yet for all symplectic manifolds"}
Let $(N, \omega)$ and $(\bar{N}, \bar\omega)$ be symplectic manifolds (@def:dfm-symplectic-form) of the same dimension $2n$. A smooth map $\Phi \colon N \to \bar{N}$ is a **canonical transformation**, or a canonical map, if
$$ \Phi^*\bar\omega = \omega . $$ {#eq:cano-canonical}
:::

This is the meaning of the word in this chapter. Some books also allow $\Phi^*\bar\omega = c\,\omega$ with a constant $c \ne 0$, and some allow $\Phi$ to depend on $t$. Chapter 9 treats maps that depend on the time.

A canonical map is a [[local-diffeomorphism|local diffeomorphism]]. Indeed, if $d\Phi_z(v) = 0$, then $\omega_z(v, w) = \bar\omega(d\Phi_z v, d\Phi_z w) = 0$ for all $w$, and so $v = 0$. But it need not be injective, as @ex:cano-polar will show. Compositions of canonical maps are canonical, and so is the inverse of a canonical diffeomorphism, since $(\Psi \circ \Phi)^* = \Phi^*\Psi^*$.

::: definition def:cano-canonical-coordinates (Canonical coordinates) {lean="none: math3-lean has this definition for a phase space that is an open set of a vector space, not yet for every symplectic manifold"}
**Canonical coordinates** on an open set $U$ of a symplectic manifold of dimension $2n$ are a chart $(q^1, \dots, q^n, p_1, \dots, p_n)$ on $U$ with $\omega = \sum_i dq^i \wedge dp_i$ on $U$.
:::

In other words, the chart is a canonical map to $\mathbb{R}^{2n}$ with its standard form. The natural coordinates of $T^*Q$ are canonical coordinates, for each chart of $Q$. There are many others.

::: example ex:cano-shears (Kicks and drifts)
Let $U$ be a smooth function on an open set $W \subseteq \mathbb{R}^n$, let $T$ be a smooth function on $\mathbb{R}^n$, and let $a \in \mathbb{R}$. The kick $K_a$ on $W \times \mathbb{R}^n$ and the drift $L_a$ on $\mathbb{R}^n \times \mathbb{R}^n$ are
$$ K_a(q, p) = \bigl( q, \; p - a\nabla U(q) \bigr) , \qquad L_a(q, p) = \bigl( q + a\nabla T(p), \; p \bigr) . $$ {#eq:cano-shears}
Both are canonical. For the kick,
$$ \sum_i dq^i \wedge d\Bigl( p_i - a\frac{\partial U}{\partial q^i} \Bigr) = \omega - a\sum_{i, j} \frac{\partial^2U}{\partial q^i\,\partial q^j}\,dq^i \wedge dq^j = \omega , $$
since the second derivatives are symmetric in $i$ and $j$ and the wedge is antisymmetric. The drift is similar. A kick changes all momenta by an amount that depends only on the position, and it can be as far from linear as we like.
:::

## Linear maps

For linear maps the condition becomes a condition on a matrix. Write $z = (q, p)$ for a column of length $2n$, and let
$$ J = \begin{pmatrix} 0 & I \\ -I & 0 \end{pmatrix} , \qquad J^{\mathsf T} = J^{-1} = -J . $$ {#eq:cano-j}
Then $\omega(u, w) = u^{\mathsf T}Jw$ and $X_H = J\nabla H$, as in @def:lyap-hamiltonian.

::: proposition prop:cano-linear (Linear canonical maps)
For a real $2n \times 2n$ matrix $P$ the following are equivalent:

1. the map $z \mapsto Pz$ of $\mathbb{R}^{2n}$ is canonical;
2. $P^{\mathsf T}JP = J$;
3. $PJP^{\mathsf T} = J$.

In this case $P^{-1} = -JP^{\mathsf T}J$ and $\det P = 1$. For $n = 1$ the condition $\det P = 1$ is also sufficient.
:::

::: lean prop:cano-linear
:::

You prove this in @exr:cano-linear. For $n \ge 2$ the determinant does not decide: $\operatorname{diag}(2, \frac12, 1, 1)$ in the order $(q^1, q^2, p_1, p_2)$ has determinant $1$, but it changes $dq^1 \wedge dp_1$ to $2\,dq^1 \wedge dp_1$. In Lean's Mathlib the matrix `Matrix.J` is $-J$. The conditions 2 and 3 for $-J$ and for $J$ are the same.

@fig:cano-linear shows three linear canonical maps of the plane.

::: figure fig:cano-linear {fig=c8-cano-linear width=1.0}
The unit square (dashed) and its image under three linear canonical maps of the plane. (a) The shear $(q + \frac35p, p)$, a drift. (b) The rotation by $35$ degrees. (c) The squeeze $(\frac32q, \frac23p)$. Each image has the area $1$.
:::

## The fields go along

::: proposition prop:cano-fields (Canonical maps and Hamiltonian fields) {lean="none: math3-lean proves this for symplectic manifolds that are open sets of vector spaces, not yet for all symplectic manifolds"}
Let $\Phi \colon N \to \bar{N}$ be a smooth map of symplectic manifolds of the same dimension. Then $\Phi$ is canonical if and only if for every smooth $H$ on $\bar{N}$ the field $X_{H \circ \Phi}$ on $N$ is $\Phi$-related to $X_H$:
$$ d\Phi_z\bigl( X_{H \circ \Phi}(z) \bigr) = X_H(\Phi(z)) , \qquad z \in N . $$ {#eq:cano-fields}
:::

::: proof
For every $z \in N$ and $w \in T_zN$, the chain rule gives
$$ \omega\bigl( X_{H \circ \Phi}, w \bigr) = d(H \circ \Phi)(w) = dH(d\Phi\,w) = \bar\omega\bigl( X_H, d\Phi\,w \bigr) . $$ {#eq:cano-fields-proof}
Let $\Phi$ be canonical. The left side is $\bar\omega(d\Phi X_{H \circ \Phi}, d\Phi\,w)$. As $d\Phi_z$ is an isomorphism, $d\Phi\,w$ takes every value, and $\bar\omega$ is nondegenerate. So @eq:cano-fields holds.

Now let @eq:cano-fields hold for all $H$. Every covector at $\Phi(z)$ is some $dH$, so every tangent vector at $\Phi(z)$ is some $X_H(\Phi(z))$. Hence $d\Phi_z$ is surjective, and it is an isomorphism, since the dimensions agree. By @eq:cano-fields the vectors $X_{H \circ \Phi}(z)$ then fill $T_zN$. With @eq:cano-fields, @eq:cano-fields-proof reads $\omega(v, w) = \bar\omega(d\Phi\,v, d\Phi\,w)$ for $v = X_{H \circ \Phi}(z)$. These are all $v$, so $\Phi^*\bar\omega = \omega$.
:::

By @prop:vff-related-flows a canonical $\Phi$ carries each solution for $H \circ \Phi$ to a solution for $H$. In practice: write the old function $H$ in the new canonical coordinates, and Hamilton's equations hold in them.

::: pitfall pit:cano-one-hamiltonian (One Hamiltonian is not enough)
Let $H = \frac12(q^2 + p^2)$. The map $\Phi(z) = 2z$ commutes with the rotations, so it carries solutions for $H$ to solutions for $H$. But $\Phi^*\omega = 4\omega$, and $\Phi$ is not canonical. A canonical map must keep the form of the equations for every $H$.
:::

## Polar coordinates for the oscillator

::: example ex:cano-polar (The angle and the area)
On $\mathbb{R} \times (0, \infty)$ with the coordinates $(\varphi, I)$ and the form $d\varphi \wedge dI$ let
$$ \Phi(\varphi, I) = (q, p) = \bigl( \sqrt{2I}\sin\varphi, \; \sqrt{2I}\cos\varphi \bigr) . $$ {#eq:cano-polar}
Then
$$ dq \wedge dp = \Bigl( \sqrt{2I}\cos\varphi \cdot \frac{\cos\varphi}{\sqrt{2I}} + \frac{\sin\varphi}{\sqrt{2I}} \cdot \sqrt{2I}\sin\varphi \Bigr) d\varphi \wedge dI = d\varphi \wedge dI . $$
So $\Phi$ is canonical, with $\varphi$ in the place of the position and $I$ in the place of the momentum. The function $H = \frac12(q^2 + p^2)$ becomes $H \circ \Phi = I$, and the equations are $\varphi' = 1$, $I' = 0$. The motion is $q = \sqrt{2I}\sin(t + \varphi_0)$, $p = \sqrt{2I}\cos(t + \varphi_0)$.

Four remarks belong to this example.

- The angle $\varphi$ is measured from the $p$-axis in the direction of the motion, that is clockwise. With the counterclockwise angle $\theta$ from the $q$-axis we get $dq \wedge dp = dI \wedge d\theta$. Then $I$ takes the place of the position.
- The usual polar coordinates are not canonical: $dq \wedge dp = r\,dr \wedge d\theta$.
- The map $\Phi$ is not injective, since $\varphi$ and $\varphi + 2\pi$ give the same point. If $\varphi$ is an angle in $S^1$, then $\Phi$ is a diffeomorphism onto the plane without the origin. At the origin these coordinates do not exist.
- The form $p\,dq$ is not kept. A computation gives $p\,dq - I\,d\varphi = d\bigl( \frac12I\sin 2\varphi \bigr)$, and the derivative of this is $0$, as it must be.
:::

The circle of the energy $I$ encloses the area $2\pi I$. Chapter 10 defines such a pair for every integrable system.

::: check chk:cano-opening
1. For which $a, b, c, d$ is $(q, p) \mapsto (aq + bp, cq + dp)$ canonical?
2. Find a function $\bar{q}(q, p)$ on $p > 0$ such that $(\bar{q}, \bar{p})$ with $\bar{p} = \frac12p^2$ are canonical coordinates. What are the equations of a free particle with $H = \frac12p^2$ in them?
3. Let $\Phi^*\bar\omega = c\,\omega$ with a constant $c \ne 0$. Which multiple of $H \circ \Phi$ has a field that is $\Phi$-related to $X_H$?
:::
