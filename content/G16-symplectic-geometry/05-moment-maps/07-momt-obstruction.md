---
title: When no moment map exists
---

Two things can go wrong. The forms $\omega(\xi_M, \cdot)$ can fail to be exact, and then there is no moment map. Or a moment map exists, but no choice of the constants makes it equivariant. Translations show both.

## No moment map

::: example ex:momt-torus-translations (Translations of the torus)
Let the group $T^2$ act on $T^2 = \mathbb{R}^2/\mathbb{Z}^2$ with $\omega = dx \wedge dy$ by translations. The action is symplectic. For $\xi = (a, b)$ the field is $a\,\partial_x + b\,\partial_y$, and $\omega(\xi_M, \cdot) = a\,dy - b\,dx$. For $\xi \ne 0$ this form is not exact, since its integral over one of the two coordinate circles is not $0$. So there is no moment map, not even for a circle in $T^2$.
:::

There is also a reason without integrals. On a closed manifold each function has a maximum, and there its Hamiltonian field is $0$. So a circle action with a moment map on a closed manifold has a fixed point, and a translation of the torus by a circle has none. Is a fixed point also sufficient? We state two results without proof. A circle action on a closed connected Kähler manifold that keeps the complex structure and the symplectic form has a moment map if and only if it has a fixed point [@frankel1959]. McDuff showed that for symplectic manifolds without a complex structure this remains true in dimension $4$, and she gave a counterexample in dimension $6$ [@mcduff1988].

## No equivariant moment map

Let $\mu$ be a moment map of an action of $G$ on a connected manifold $M$. We measure the error with
$$ c(\xi, \zeta) = \{\mu_\xi, \mu_\zeta\} - \mu_{[\xi, \zeta]} , \qquad \xi, \zeta \in \mathfrak{g} . $$ {#eq:momt-cocycle}

::: lemma lem:momt-cocycle (The error is a constant) {lean="none: Mathlib has no moment maps"}
The function $c(\xi, \zeta)$ is constant on $M$. The form $c$ on $\mathfrak{g}$ is bilinear and skew, and
$$ c([\xi, \zeta], \chi) + c([\zeta, \chi], \xi) + c([\chi, \xi], \zeta) = 0 . $$ {#eq:momt-cocycle-rule}
If $G$ is connected, the action has an equivariant moment map if and only if there is an $\eta \in \mathfrak{g}^*$ with $c(\xi, \zeta) = \eta([\xi, \zeta])$ for all $\xi, \zeta$.
:::

::: proof
The Hamiltonian field of $\{\mu_\xi, \mu_\zeta\}$ is $-[\xi_M, \zeta_M]$ (@prop:hflw-bracket-rules). By @lem:momt-fields this is $[\xi, \zeta]_M$, the field of $\mu_{[\xi, \zeta]}$. So the difference has the differential $0$. A constant does not change a Poisson bracket. So $c([\xi, \zeta], \chi) = \{\{\mu_\xi, \mu_\zeta\}, \mu_\chi\} - \mu_{[[\xi, \zeta], \chi]}$, and the sum over the three cyclic permutations is $0$ by the two Jacobi identities. The moment map $\mu + \eta$ has the error $c(\xi, \zeta) - \eta([\xi, \zeta])$. By @prop:momt-poisson-map it is equivariant exactly if this error is $0$ for all $\xi, \zeta$.
:::

A skew form $c$ on $\mathfrak{g}$ with @eq:momt-cocycle-rule is called a *cocycle* of the Lie algebra.

::: proposition prop:momt-heisenberg (Translations of $\mathbb{R}^{2n}$) {lean="none: Mathlib has no moment maps"}
The group $\mathbb{R}^{2n}$, $n \ge 1$, acts on $(\mathbb{R}^{2n}, \omega_0)$ by the translations $z \mapsto z + a$. The action has the moment map $\mu_a(z) = \omega_0(a, z)$ with the error $c = \omega_0$. No moment map of this action is equivariant.
:::

::: proof
The field of $a$ is the constant field $a$, and $d\mu_a = \omega_0(a, \cdot)$. So $\{\mu_a, \mu_b\} = \omega_0(a, b)$, and the bracket of the Lie algebra $\mathbb{R}^{2n}$ is $0$. So $c = \omega_0 \ne 0$, but $\eta([a, b]) = 0$ for each $\eta$. By @lem:momt-cocycle there is no equivariant moment map.
:::

For $n = 1$ and the coordinates $q, p$ the error is the relation $\{q, p\} = 1$. The translations commute, but their Hamiltonians do not.

## A larger group

The lifts $T_a$ of @ex:hflw-translations keep the error. On $\mathbb{R}^{2n} \times \mathbb{R}$ consider the product
$$ (a, s)(b, t) = \bigl( a + b,\; s + t + \tfrac12\omega_0(a, b) \bigr) . $$ {#eq:momt-heisenberg-product}
It is associative, the neutral element is $(0, 0)$, and the inverse of $(a, s)$ is $(-a, -s)$. This Lie group of dimension $2n + 1$ is called the *Heisenberg group*, and we write $\mathcal{H}$ for it. The lift $T_a$ is the left multiplication with $(a, 0)$. The commutator of $(a, s)$ and $(b, t)$ is $(0, \omega_0(a, b))$. So the bracket of the Lie algebra $\mathbb{R}^{2n} \times \mathbb{R}$ is
$$ [(a, s), (b, t)] = \bigl( 0, \omega_0(a, b) \bigr) . $$ {#eq:momt-heisenberg-bracket}

@fig:momt-translations shows the commutator for $n = 1$. The corners of the path in the group are the partial products of $(a, 0)(b, 0)(-a, 0)(-b, 0)$. In the plane the path along $a$, $b$, $-a$ and $-b$ is closed. In the group it ends at another height, and the difference is the area of the square.

::: figure fig:momt-translations {fig=g16-momt-translations width=0.95}
(a) Four translations by $a$, $b$, $-a$ and $-b$ bring a point of the plane back to its start. (b) The same steps in the Heisenberg group, as multiplications with $(a, 0)$, $(b, 0)$, $(-a, 0)$ and $(-b, 0)$ from the right. The last point lies above the first one, and the height is the area of the square.
:::

::: example ex:momt-heisenberg-action (An equivariant moment map)
Let $\mathcal{H}$ act on $\mathbb{R}^{2n}$ by $(a, s) \cdot z = z + a$. The elements $(0, s)$ act as the identity. The map
$$ \mu_{(a, s)}(z) = \omega_0(a, z) + s $$ {#eq:momt-heisenberg-map}
is a moment map, because the constant $s$ has the field $0$. Now $\{\mu_{(a, s)}, \mu_{(b, t)}\} = \omega_0(a, b) = \mu_{[(a, s), (b, t)]}$. So it is equivariant by @prop:momt-poisson-map, since $\mathcal{H}$ is connected. The part $(0, s)$ does not move a point, but its component of the moment map is the constant $s$ and not $0$. The map $\mu$ is injective, and $\mathcal{H}$ acts transitively. So $(\mathbb{R}^{2n}, \omega_0)$ is a coadjoint orbit of $\mathcal{H}$, by @thm:momt-homogeneous.
:::

The same step works for each cocycle. On $\mathfrak{g} \times \mathbb{R}$ the bracket $[(\xi, s), (\zeta, t)] = ([\xi, \zeta], c(\xi, \zeta))$ satisfies the Jacobi identity by @eq:momt-cocycle-rule, and $\mu_\xi + s$ respects the brackets. In quantum mechanics the operators of position and momentum satisfy the same relation as $\mathcal{H}$, with a constant in the center.

::: check chk:momt-obstruction
1. Let $\mathbb{R}$ act on $T^2$ by $t \cdot (x, y) = (x + t, y)$. Is there a moment map if we replace the torus by the cylinder $\mathbb{R}/\mathbb{Z} \times \mathbb{R}$?
2. The subgroup of the translations by the vectors of a Lagrangian subspace acts on $\mathbb{R}^{2n}$. Is there an equivariant moment map?
:::
