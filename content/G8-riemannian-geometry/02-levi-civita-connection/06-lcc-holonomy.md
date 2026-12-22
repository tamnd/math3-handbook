---
title: Horizontal planes and holonomy
---

A connection is also a field of planes in the total space $E$. This picture explains the curvature (@fig:lcc-horizontal), and it leads to a description of all flat bundles.

## The horizontal planes

Let $e \in E$ lie over $p$. The vertical vectors at $e$ are the vectors tangent to the fibre $E_p$. They form a space $V_e$, and $V_e = E_p$ since the fibre is a vector space. Let $H_e$ be the set of all velocities at $e$ of parallel sections along curves through $p$ with the value $e$ there.

::: figure fig:lcc-horizontal {fig=g8-lcc-horizontal width=1.0}
A connection as a field of horizontal planes, for the line bundle $\mathbb{R}^2 \times \mathbb{R}$ with $\omega = \frac{1}{2}(x^1 dx^2 - x^2 dx^1)$ and $\Omega = dx^1 \wedge dx^2$. (a) The planes $H_e$ at some points $e$ over a circle that encloses the area $1$. (b) The parallel section over the circle. It starts at the height $1$ and ends at the height $e^{-1} = 0.37$, so it does not close.
:::

::: proposition prop:lcc-horizontal (Horizontal planes and curvature)
Let $\nabla$ be a connection on $\pi \colon E \to M$ with $n = \dim M$.

1. $H_e$ is a vector space of dimension $n$, and $T_eE = V_e \oplus H_e$. So each vector field $X$ on $M$ has exactly one horizontal lift $X^h$, the field on $E$ with values in $H$ and $d\pi(X^h) = X$.
2. A section along a curve is parallel exactly if its velocity is horizontal at each point.
3. The vertical part of $[X^h, Y^h]$ at $e$ is $-R(X, Y) e$. So $H$ is involutive exactly if $\nabla$ is flat.
:::

::: proof
Work over a frame, with the coordinates $y^i$ on the fibres and $\eta = dy + \omega y$ as in @eq:lcc-eta. By @eq:lcc-along-curve a section along a curve is parallel exactly if $\eta$ vanishes on its velocity. So $H_e \subseteq \ker \eta_e$. On $V_e$ the map $\eta$ is $\dot{y} \mapsto \dot{y}$, the identity of $E_p$. So $\eta_e$ is onto, its kernel has dimension $n$, and it is a complement of $V_e$. Conversely, let $w \in \ker \eta_e$. Take a curve with the velocity $d\pi(w)$ at $p$ and the parallel section along it through $e$, with the velocity $w'$. Then $w - w'$ is vertical and in $\ker \eta_e$, so $w = w' \in H_e$. Hence $H_e = \ker \eta_e$, and this gives 1 and 2. The vertical part of a vector is its value under $\eta$. By @eq:dfm-invariant-formula and @eq:lcc-d-eta, $\eta([X^h, Y^h]) = -d\eta(X^h, Y^h) = -\Omega(X, Y) \, y$, because $\eta$ vanishes on $X^h$ and $Y^h$. The lifts of the fields of a frame of $TM$ span $H$ near each point. So $H$ is involutive exactly if all these values are $0$. This is 3.
:::

## Holonomy

Let $\mathcal{C}_p$ be the set of piecewise smooth curves in $M$ that start and end at $p$.

::: definition def:lcc-holonomy (Holonomy group)
The **holonomy group** of $\nabla$ at $p$ is the group $\operatorname{Hol}_p(\nabla) = \{ P_c : c \in \mathcal{C}_p \}$ of linear maps $E_p \to E_p$.
:::

It is a group, since $P_{c_1} P_c$ belongs to $c$ followed by $c_1$, and $P_c^{-1}$ to the reversed curve. A curve $c$ from $p$ to $q$ gives $\operatorname{Hol}_q(\nabla) = P_c \operatorname{Hol}_p(\nabla) P_c^{-1}$. For a metric connection it consists of orthogonal or unitary maps. On the sphere @eq:lcc-latitude-angle takes all values between $0$ and $2\pi$, so the holonomy group at each point is the full rotation group $\mathrm{SO}(2)$.

The theorem of Ambrose and Singer [@ambrosesinger1953] computes the group from the curvature. For a simply connected $M$ it is a Lie group whose Lie algebra is spanned by the maps $P_c^{-1} R(u, v) P_c$, for all curves $c$ from $p$ (@exr:lcc-ambrose-singer).

## Flat bundles and the fundamental group

::: lemma lem:lcc-homotopy (Flat transport and homotopy)
Let $\nabla$ be flat. If $c$ and $c_1$ are homotopic with fixed ends, then $P_c = P_{c_1}$.
:::

::: proof
Over a connected open set $U$ with a parallel frame, a section is parallel exactly if its components are constant. So $E|_U$ is the disjoint union of the images of the parallel sections over $U$. Give $E$ the finer topology in which the images of all local parallel sections are open. Then $\pi \colon E \to M$ is a covering map, and the lifts of a curve are the parallel sections along it. By @cor:covr-path-homotopy the lifts of homotopic curves from the same point have the same end.
:::

Let $M$ be connected, let $q \colon \tilde{M} \to M$ be its universal cover (@thm:covr-universal), and choose $\tilde{p}$ over $p$. By @thm:covr-deck-group each $\gamma = [c] \in \pi_1(M, p)$ gives a deck transformation, which we write $x \mapsto \gamma x$. It takes $\tilde{p}$ to the end of the lift of $c$ from $\tilde{p}$. Let $\rho \colon \pi_1(M, p) \to \mathrm{GL}(r)$ be a homomorphism. The group acts on $\tilde{M} \times \mathbb{R}^r$ by
$$ \gamma \cdot (x, v) = (\gamma x, \rho(\gamma) v) , \qquad E_\rho = (\tilde{M} \times \mathbb{R}^r) / \pi_1(M, p) . $$ {#eq:lcc-flat-bundle}

Transport needs a piecewise smooth curve. Each path is homotopic with fixed ends to such a curve: divide it into finitely many pieces that lie in balls of charts, and replace each piece by a segment in its chart. So we take piecewise smooth curves in all homotopy classes below.

::: theorem thm:lcc-flat-bundles (Flat bundles)
Let $M$ be connected and $p \in M$.

1. $E_\rho$ is a vector bundle over $M$, and the trivial connection of $\tilde{M} \times \mathbb{R}^r$ gives a flat connection on it.
2. Let $\nabla$ be a flat connection on $E$. Then $\rho([c]) = P_c^{-1}$ defines a homomorphism $\pi_1(M, p) \to \mathrm{GL}(E_p)$. A basis of $E_p$ turns it into a homomorphism to $\mathrm{GL}(r)$, and there is an isomorphism $E_\rho \to E$ that takes the connection of $E_\rho$ to $\nabla$.
3. $E_\rho$ and $E_\sigma$ are isomorphic as bundles with connections exactly if $\sigma = h \rho h^{-1}$ for some $h \in \mathrm{GL}(r)$.
:::

The inverse in part 2 is there because $c \mapsto P_c$ reverses products. The same theorem holds with $\mathbb{C}^r$.

::: proof
Part 1. Let $U \subseteq M$ be connected and evenly covered, with a sheet $\tilde{U}$. Each orbit over $U$ has exactly one point in $\tilde{U} \times \mathbb{R}^r$. This gives a bijection $E_\rho|_U \to U \times \mathbb{R}^r$. Another sheet $\gamma \tilde{U}$ changes it by the constant matrix $\rho(\gamma)$. So the bijections are the local trivializations of a vector bundle, and all transition matrices are locally constant. By @eq:lcc-change-of-frame with $da = 0$, the trivial connections agree. Their curvature is $0$.

Part 2. By @lem:lcc-homotopy, $\rho$ is well defined, and it is a homomorphism. For $x \in \tilde{M}$ take a path from $\tilde{p}$ to $x$, and let $c_x$ be its image in $M$. All such paths are homotopic, so $\Phi(x, v) = P_{c_x} v$ is a well-defined map $\tilde{M} \times E_p \to E$. For fixed $v$ it is, near each point, a parallel section composed with $q$. So $\Phi$ is smooth, and it takes the trivial connection to $\nabla$. A path from $\tilde{p}$ to $\gamma x$, for $\gamma = [c]$, is the lift of $c$ followed by $\gamma$ applied to the path to $x$. So $\Phi(\gamma x, \rho(\gamma) v) = P_{c_x} P_c \, \rho(\gamma) v = P_{c_x} v = \Phi(x, v)$, and $\Phi$ is constant on orbits. The fibres of $q$ are orbits and each $P_{c_x}$ is an isomorphism. So $\Phi$ gives a bijection $E_\rho \to E$ that is linear on fibres and takes parallel frames to parallel frames.

Part 3. In $E_\rho$ the parallel section along $c$ from the class of $(\tilde{p}, v)$ ends at the class of $(\gamma \tilde{p}, v)$, which is the class of $(\tilde{p}, \rho(\gamma)^{-1} v)$. So the transport is $\rho(\gamma)^{-1}$. An isomorphism that keeps the connections commutes with transport. Its value $h$ at $p$ satisfies $h \rho(\gamma)^{-1} = \sigma(\gamma)^{-1} h$. Conversely $(x, v) \mapsto (x, hv)$ passes to the quotients.
:::

::: example ex:lcc-circle (Flat bundles over the circle)
Here $\pi_1 = \mathbb{Z}$, and $\rho$ is given by one matrix $\rho(1)$. For real line bundles with a metric connection, $\rho(1) = \pm 1$, as in @fig:lcc-flat-bundle. The complex line bundle of @pit:lcc-local-only with $\nabla = d + ia \, d\theta$ has the parallel sections $y_0 e^{-ia\theta}$. So its holonomy is $e^{-2\pi ia}$, and $\rho(1) = e^{2\pi ia}$. Two of these connections are isomorphic exactly if the numbers $a$ differ by an integer.
:::

::: figure fig:lcc-flat-bundle {fig=g8-lcc-flat-bundle width=1.0}
The two flat line bundles with a metric over the circle. (a) The cylinder, with $\rho(1) = 1$. The parallel section closes. (b) The Möbius band, with $\rho(1) = -1$. The parallel section starts at the height $0.6$ and comes back at the height $-0.6$.
:::

On a simply connected manifold each flat bundle is trivial, by part 2. So the tangent bundle of $S^2$ has no flat connection, since each field on $S^2$ has a zero (@thm:ggb-poincare-hopf).

## The identity of Bianchi

::: proposition prop:lcc-bianchi (The identity of Bianchi)
Let $\nabla$ be a connection on a real or complex vector bundle $E$.

1. In each frame $d\Omega = \Omega \wedge \omega - \omega \wedge \Omega$.
2. The $2$-form $\operatorname{tr} \Omega$ does not depend on the frame, and it is closed.
3. If $\nabla' = \nabla + A$, then $\operatorname{tr} \Omega' - \operatorname{tr} \Omega = d(\operatorname{tr} A)$.
:::

::: proof
For 1, take $d$ of @eq:lcc-structure. Then $d\Omega = d\omega \wedge \omega - \omega \wedge d\omega$. Put $d\omega = \Omega - \omega \wedge \omega$, and the terms with three factors $\omega$ cancel.

For 2, $\operatorname{tr}(a^{-1} \Omega a) = \operatorname{tr} \Omega$. A $2$-form commutes with a $1$-form, so $\operatorname{tr}(\Omega \wedge \omega) = \Omega^i_j \wedge \omega^j_i = \omega^j_i \wedge \Omega^i_j = \operatorname{tr}(\omega \wedge \Omega)$, and $d \operatorname{tr} \Omega = 0$ by 1. For 3, two $1$-forms anticommute, so $\operatorname{tr}(\omega \wedge \omega) = -\operatorname{tr}(\omega \wedge \omega) = 0$. So $\operatorname{tr} \Omega = d \operatorname{tr} \omega$ in each frame. The matrix of $\nabla'$ is $\omega + A$. The form $\operatorname{tr} A$ is defined on all of $M$, since $A$ has values in $\operatorname{End} E$.
:::

By part 3 the class of $\operatorname{tr} \Omega$ in de Rham cohomology belongs to the bundle, and not to the connection. For a real bundle this class is $0$: a metric connection has a skew-symmetric matrix $\Omega$ in orthonormal frames, so $\operatorname{tr} \Omega = 0$. For a complex bundle it need not be $0$. On the tautological bundle the integral of $\Omega$ is $2\pi i$ for each connection, by @eq:lcc-tautological-integral, part 3 and @thm:stk-stokes. So this bundle has no flat connection.

::: check chk:lcc-holonomy
1. What is the holonomy group of the trivial connection? What is it for the Möbius band in @fig:lcc-flat-bundle?
2. For which real $a$ is the holonomy group of $d + ia \, d\theta$ on the circle finite?
3. The fundamental group of $\mathbb{R}P^2$ has two elements. How many real flat bundles of rank $r$ over $\mathbb{R}P^2$ are there, up to isomorphisms that keep the connections?
:::
