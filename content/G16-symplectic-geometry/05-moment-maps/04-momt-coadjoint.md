---
title: Coadjoint orbits
---

A Lie group $G$ acts on $\mathfrak{g}^*$ by $(g \cdot \eta)(\xi) = \eta(\operatorname{Ad}_{g^{-1}}\xi)$. The orbits of this action are symplectic manifolds, and their form uses nothing but the bracket of $\mathfrak{g}$. In this section $G$ is any Lie group with a countable base, and it does not have to be compact or connected.

## Orbits as manifolds

::: lemma lem:momt-orbit (Orbits are immersed submanifolds) {lean="none: the proof needs the closed subgroup theorem, which Mathlib does not have"}
Let $G$ act smoothly on a manifold $N$, and let $y \in N$ have the orbit $\mathcal{O}$ and the stabilizer $G_y$. Then $\mathcal{O}$ has exactly one smooth structure for which $\pi \colon G \to \mathcal{O}$, $\pi(g) = g \cdot y$, is a submersion. With it $\mathcal{O}$ is an immersed submanifold of $N$ with
$$ T_y\mathcal{O} = \{ \xi_N(y) : \xi \in \mathfrak{g} \} \cong \mathfrak{g}/\mathfrak{g}_y , \qquad \mathfrak{g}_y = \{ \xi : \xi_N(y) = 0 \} . $$ {#eq:momt-orbit-tangent}
If $G$ is compact, $\mathcal{O}$ is an embedded submanifold.
:::

::: proof
The stabilizer is a closed subgroup. By the version of @thm:lgp-closed-subgroup for any Lie group it is an embedded Lie subgroup, and its Lie algebra is $\mathfrak{g}_y$: if $\xi_N(y) = 0$, then $y$ is a constant orbit of the flow of $\xi_N$. Let $S \subseteq G$ be a small submanifold through $e$ with $T_eS \oplus \mathfrak{g}_y = \mathfrak{g}$. The map $S \times G_y \to G$, $(s, h) \mapsto sh$, has a bijective derivative at $(e, e)$. For small $S$ it has one at each $(s, e)$, and then, by the right translations, at each $(s, h)$. It is also injective for small $S$: if $sh = s'h'$, then $s^{-1}s'$ is an element of $G_y$ near $e$, and there the map is injective. So it is a diffeomorphism onto an open set $SG_y$.

For $g \in G$ the map $s \mapsto gs \cdot y$ from $S$ to $\mathcal{O}$ is injective. We take these maps as the inverses of charts. A change of charts is $s \mapsto g'^{-1}gs$, followed by the projection of $SG_y$ to $S$, so it is smooth. In these charts $\pi$ is the projection $gSG_y \to S$, a submersion. The inclusion into $N$ is $s \mapsto gs \cdot y$. The kernel at $s$ of the derivative of $h \mapsto h \cdot y$, $G \to N$, consists of the left translates of $\mathfrak{g}_y$, and it meets $T_sS$ only in $0$. So the inclusion is an immersion, and it is injective, so $\mathcal{O}$ is a Hausdorff space. It has a countable base, since $\pi$ is open and onto. A second structure is equal to this one by @cor:sie-characteristic. If $G$ is compact, then $\mathcal{O} = \pi(G)$ is compact, and @thm:sie-proper-embedding applies.
:::

In general an orbit does not have to be closed or embedded. A line with an irrational slope that acts on a torus by translations has dense orbits (@prop:sie-dense-line).

## The form

An orbit of the action on $\mathfrak{g}^*$ is a **coadjoint orbit**. For $\xi \in \mathfrak{g}$ write $\xi \cdot \eta$ for the value at $\eta$ of the field of $\xi$ on $\mathfrak{g}^*$. By part 2 of @lem:momt-fields
$$ (\xi \cdot \eta)(\zeta) = \frac{d}{dt}\Big|_{t = 0} \eta\bigl( \operatorname{Ad}_{\exp(-t\xi)}\zeta \bigr) = -\langle\eta, [\xi, \zeta]\rangle . $$ {#eq:momt-coadjoint-field}

::: theorem thm:momt-kks (The form on a coadjoint orbit) {lean="none: Mathlib has no coadjoint orbits"}
Let $\mathcal{O}$ be a coadjoint orbit of $G$. Then
$$ \omega_\eta(\xi \cdot \eta, \zeta \cdot \eta) = \langle\eta, [\xi, \zeta]\rangle , \qquad \eta \in \mathcal{O} , \ \xi, \zeta \in \mathfrak{g} , $$ {#eq:momt-kks}
defines a symplectic form on $\mathcal{O}$ that $G$ keeps. The inclusion $\mathcal{O} \to \mathfrak{g}^*$ is an equivariant moment map of the action of $G$ on $(\mathcal{O}, \omega)$.
:::

::: proof
*Well defined and nondegenerate.* By @eq:momt-coadjoint-field $\langle\eta, [\xi, \zeta]\rangle = -(\xi \cdot \eta)(\zeta)$. So the number is $0$ for all $\zeta$ exactly if $\xi \cdot \eta = 0$. It is skew in $\xi$ and $\zeta$. So it depends only on the vectors $\xi \cdot \eta$ and $\zeta \cdot \eta$, and the only vector with $\omega_\eta(\xi \cdot \eta, \cdot) = 0$ is $0$.

*Smooth.* Near each point some of the fields $\xi_{\mathcal{O}}$ form a frame of $T\mathcal{O}$. On two of them the form has the value $\eta \mapsto \langle\eta, [\xi, \zeta]\rangle$, and this is a smooth function.

*Invariant.* By @lem:momt-fields $g$ takes $\xi \cdot \eta$ to $\xi' \cdot g\eta$ with $\xi' = \operatorname{Ad}_g\xi$. The derivative $\operatorname{Ad}_g$ of a homomorphism keeps brackets (@thm:lgp-homomorphism). So $\langle g \cdot \eta, [\operatorname{Ad}_g\xi, \operatorname{Ad}_g\zeta]\rangle = \langle\eta, [\xi, \zeta]\rangle$.

*Moment map.* Let $\mu_\xi(\eta) = \langle\eta, \xi\rangle$. By @eq:momt-coadjoint-field $d\mu_\xi(\zeta \cdot \eta) = -\langle\eta, [\zeta, \xi]\rangle = \omega_\eta(\xi \cdot \eta, \zeta \cdot \eta)$. So $i_{\xi_{\mathcal{O}}}\omega = d\mu_\xi$. The inclusion is equivariant by definition.

*Closed.* The flow of $\xi_{\mathcal{O}}$ keeps $\omega$. So $0 = d\,i_{\xi_{\mathcal{O}}}\omega + i_{\xi_{\mathcal{O}}}d\omega = i_{\xi_{\mathcal{O}}}d\omega$, since $i_{\xi_{\mathcal{O}}}\omega = d\mu_\xi$. The fields $\xi_{\mathcal{O}}$ span each tangent space, so $d\omega = 0$.
:::

The form is the **Kirillov-Kostant-Souriau form**. The Jacobi identity is hidden in the word *invariant*, which uses that $\operatorname{Ad}_g$ keeps brackets. A symplectic manifold has an even dimension, so each coadjoint orbit has one. The rank of the matrix $\langle\eta, [\xi_i, \xi_j]\rangle$ in a basis of $\mathfrak{g}$ is the dimension of the orbit through $\eta$.

::: example ex:momt-so3 (Spheres)
For $SO(3)$ identify $\mathfrak{g}$ and $\mathfrak{g}^*$ with $\mathbb{R}^3$, with the cross product as the bracket and the dot product as the pairing. A rotation $R$ acts on $\mathfrak{g}^*$ by $\eta \mapsto R\eta$. The orbits are the origin and the spheres $\lvert\eta\rvert = r$. The form is
$$ \omega_\eta(a \times \eta, b \times \eta) = \eta \cdot (a \times b) . $$ {#eq:momt-so3}
For $\eta = ru$ the area form of the sphere has the value $u \cdot \bigl( (a \times \eta) \times (b \times \eta) \bigr) = r^2\,u \cdot (a \times b)$. So $\omega$ is the area form divided by $r$, and the total area is $4\pi r$. For $r = 1$ this is the sphere of @eq:momt-sphere-bracket.
:::

@fig:momt-so3-orbits shows three of these spheres. On each of them the flow of a linear function $\eta \mapsto a \cdot \eta$ is the rotation around $a$.

::: figure fig:momt-so3-orbits {fig=g16-momt-so3-orbits width=0.55}
Coadjoint orbits of $SO(3)$: three spheres around the origin of $\mathfrak{so}(3)^* = \mathbb{R}^3$, cut open. The arcs with arrows are parts of the orbits of the rotations around $a$. These rotations keep each sphere, and their field is Hamiltonian on each of them.
:::

::: example ex:momt-ax-b (A group of dimension 2)
Let $G$ be the group of the maps $x \mapsto rx + s$ of the line, $r > 0$. A basis of $\mathfrak{g}$ is $\xi_1$ (scaling) and $\xi_2$ (translation), with $[\xi_1, \xi_2] = \xi_2$ (@eq:lgp-affine). On $\mathfrak{g}^*$ we use the coordinates $a = \langle\eta, \xi_1\rangle$ and $b = \langle\eta, \xi_2\rangle$. A calculation gives
$$ (r, s) \cdot (a, b) = \Bigl( a + \frac{s}{r}b,\; \frac{b}{r} \Bigr) . $$ {#eq:momt-ax-b}
The orbits are the half-planes $b > 0$ and $b < 0$, of dimension $2$, and each point $(a, 0)$, of dimension $0$. No orbit has the dimension $1$. On a half-plane $\omega(\xi_1 \cdot \eta, \xi_2 \cdot \eta) = b$, and with $\{a, b\} = b$ the form is $\frac1b\,da \wedge db$. The two half-planes are not closed sets (@fig:momt-ax-b).
:::

::: figure fig:momt-ax-b {fig=g16-momt-ax-b width=0.6}
The coadjoint orbits of the group of the maps $x \mapsto rx + s$. The upper and the lower half-plane are two orbits. Each point of the line $b = 0$ is an orbit. The arrows are the field of the scaling. The shaded rectangles have the same area for the form $\frac1b\,da \wedge db$.
:::

## Moment maps respect the brackets

::: proposition prop:momt-poisson-map (Moment maps are Poisson maps) {lean="none: Mathlib has no moment maps"}
Let $\mu$ be an equivariant moment map of an action of $G$ on $(M, \omega)$. Then for $\xi, \zeta \in \mathfrak{g}$ and for smooth functions $f_1, f_2$ on $\mathfrak{g}^*$
$$ \{\mu_\xi, \mu_\zeta\} = \mu_{[\xi, \zeta]} , \qquad \{f_1 \circ \mu, f_2 \circ \mu\} = \{f_1, f_2\} \circ \mu , $$ {#eq:momt-poisson-map}
with the Lie-Poisson bracket on $\mathfrak{g}^*$. Conversely, if $G$ is connected, a moment map with $\{\mu_\xi, \mu_\zeta\} = \mu_{[\xi, \zeta]}$ for all $\xi, \zeta$ is equivariant.
:::

::: proof
The derivative of $\mu(\exp(t\zeta) \cdot x) = \exp(t\zeta) \cdot \mu(x)$ is $d\mu_x(\zeta_M) = \zeta \cdot \mu(x)$. Pair it with $\xi$ and use @eq:momt-coadjoint-field:
$$ \{\mu_\xi, \mu_\zeta\} = \omega(\xi_M, \zeta_M) = d\mu_\xi(\zeta_M) = -\langle\mu, [\zeta, \xi]\rangle = \mu_{[\xi, \zeta]} . $$
At $x$ let $\xi_i = d_{\mu(x)}f_i \in \mathfrak{g}$. By the chain rule $d(f_i \circ \mu)_x = d(\mu_{\xi_i})_x$. So the bracket of $f_1 \circ \mu$ and $f_2 \circ \mu$ at $x$ is $\langle\mu(x), [\xi_1, \xi_2]\rangle$, and this is @eq:hflw-lie-poisson.

For the converse read the display from the right: the hypothesis gives $d\mu(\zeta_M) = \zeta \cdot \mu$ at each point. So $t \mapsto \exp(-t\zeta) \cdot \mu(\exp(t\zeta) \cdot x)$ has the derivative $0$, and $\mu$ is equivariant for each $\exp\zeta$. These elements generate $G$ (@lem:lgp-generated).
:::

The signs in $[\xi_M, \zeta_M] = -[\xi, \zeta]_M$ and in $[X_f, X_g] = -X_{\{f, g\}}$ cancel here. We can now keep a promise of @sec:hflw-poisson. There the symplectic leaf of a point was the set of the points that we reach by finitely many Hamiltonian flows.

::: theorem thm:momt-leaves (The leaves are the orbits) {lean="none: Mathlib has no Poisson manifolds"}
Let $G$ be connected. The symplectic leaves of $\mathfrak{g}^*$ with the Lie-Poisson bracket are the coadjoint orbits. On each orbit the bracket of the restrictions of $f_1$ and $f_2$ for the form @eq:momt-kks is the restriction of $\{f_1, f_2\}$.
:::

::: proof
The second statement is @prop:momt-poisson-map for the inclusion of the orbit. By @eq:momt-coadjoint-field the Hamiltonian field of $f$ at $\eta$ is $\xi \cdot \eta$ with $\xi = d_\eta f$, because
$$ \{f_1, f\}(\eta) = \langle\eta, [d_\eta f_1, \xi]\rangle = (\xi \cdot \eta)(d_\eta f_1) . $$
Let $\eta(t)$, $t \in [0, 1]$, be a flow line of $f$, and let $\xi(t) = d_{\eta(t)}f$. Let $g(t)$ be the curve in $G$ with $g(0) = e$ whose velocity is the right translate of $\xi(t)$. It exists on the whole interval. Near each $t_0$ there is a solution with the value $e$ at $t_0$, on an interval whose length has a positive lower bound, since $[0, 1]$ is compact. Also, the right translates of a solution are solutions. The curves $\eta(t)$ and $g(t) \cdot \eta(0)$ solve the same equation $\dot\eta = \xi(t) \cdot \eta$ with the same start. So they agree, and a leaf lies in one orbit. Conversely, the linear function $\xi$ has the flow $\eta \mapsto \exp(t\xi) \cdot \eta$, and the elements $\exp\xi$ generate $G$. So an orbit lies in one leaf.
:::

If $G$ is not connected, the leaves are the orbits of its identity component. For a commutative group the bracket is $0$, and each point is a leaf and an orbit.

::: check chk:momt-coadjoint
1. Why is the coadjoint orbit of $\eta$ a single point exactly if $\eta$ is $0$ on $[\mathfrak{g}, \mathfrak{g}]$, for a connected group $G$?
2. A Lie algebra has dimension $3$. Which dimensions can the orbits have?
:::
