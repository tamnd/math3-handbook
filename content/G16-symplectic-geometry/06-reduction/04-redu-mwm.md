---
title: The theorem of Marsden, Weinstein and Meyer
---

Now a group provides the two steps of @sec:redu-opening. The first step fixes the values of a moment map, and the second divides by the group.

## The theorem

Let a compact Lie group $G$ act on a symplectic manifold $(M, \omega)$ with an equivariant [[moment-map|moment map]] $\mu \colon M \to \mathfrak{g}^*$. We write $Z = \mu^{-1}(0)$ for the zero level, $\iota \colon Z \to M$ for the inclusion and $\pi \colon Z \to Z/G$ for the projection. Neither $M$ nor $Z$ has to be compact.

::: theorem thm:redu-mwm (Marsden, Weinstein, Meyer) {lean="none: Mathlib has no moment maps and no quotient manifolds"}
Let $G$ act freely on $Z = \mu^{-1}(0)$, and let $Z$ be nonempty. Then $Z$ is an embedded submanifold of $M$, the quotient $Z/G$ is a manifold of the dimension $\dim M - 2\dim G$, and there is exactly one $2$-form $\omega_{\mathrm{red}}$ on it with
$$ \pi^*\omega_{\mathrm{red}} = \iota^*\omega . $$ {#eq:redu-reduced-form}
This form is symplectic.
:::

The symplectic manifold $(Z/G, \omega_{\mathrm{red}})$ is the **reduced space**. We write it $M//G$, and the passage from $M$ to $M//G$ is the **symplectic reduction** by $G$. @fig:redu-hopf shows the first example.

::: proof
*The level.* If $\mu(x) = 0$, then $\mu(gx) = g \cdot 0 = 0$, since $\mu$ is equivariant. So $G$ maps $Z$ to itself. Each point $x \in Z$ has a trivial stabilizer, so $\mu$ is a submersion at $x$ (@prop:momt-differential). So $0$ is a regular value, and $Z$ is an embedded submanifold with $\dim Z = \dim M - \dim G$ and
$$ W := T_xZ = \ker d\mu_x = \bigl( T_x(Gx) \bigr)^\omega . $$ {#eq:redu-level-tangent}

*The quotient.* The compact group $G$ acts smoothly and freely on $Z$. By @thm:redu-quotient $Z/G$ is a manifold of the dimension $\dim M - 2\dim G$, and $\pi$ is a submersion with the kernel $T_x(Gx)$ at $x$.

*The form.* The form $\iota^*\omega$ is invariant under $G$. The orbit $Gx$ lies in $Z$, so
$$ W^\omega = T_x(Gx) \subseteq T_xZ = W . $$ {#eq:redu-orbit-in-level}
So $W$ is coisotropic, and $\omega(\xi_M, v) = 0$ for $v \in W$. Hence $\iota^*\omega$ is basic. @lem:redu-basic-forms gives exactly one form $\omega_{\mathrm{red}}$ with @eq:redu-reduced-form, and it is closed because $\iota^*\omega$ is closed.

*Nondegenerate.* The map $d\pi_x$ identifies the tangent space of $Z/G$ at $\pi(x)$ with $W/W^\omega$. There $\omega_{\mathrm{red}}$ is the form induced by $\omega$, and it is symplectic by @prop:slin-reduction.
:::

::: figure fig:redu-hopf {fig=g16-redu-hopf width=0.95}
The reduction of $\mathbb{C}^2$ by the circle. (a) The level $\mu = c$ in $\mathbb{C}^2$ is a sphere $S^3$, drawn as the space $\mathbb{R}^3$ with one point at infinity. The curves are orbits of the circle. Those of one color lie on one torus. (b) The quotient is a sphere of the area $c$. Each orbit is one point, and each torus is one circle of latitude.
:::

*What the proof needs.* The compactness of $G$ entered only through @thm:redu-quotient and @lem:redu-basic-forms. The theorem holds for any Lie group $G$ if it acts freely on $Z$, if $Z/G$ is a manifold, and if $\pi$ is a submersion with the orbits as fibers. This covers the translations of two bodies. Their quotient map is $(Q, r, p) \mapsto (r, p)$, and it is a submersion.

## Other central values

Let $c \in \mathfrak{g}^*$ be fixed by the coadjoint action, so $g \cdot c = c$ for all $g \in G$. We call such a value *central*. Then $\mu - c$ is also an equivariant moment map. If $G$ acts freely on the nonempty level $\mu^{-1}(c)$, the theorem gives the reduced space at the level $c$,
$$ M//_c G = \mu^{-1}(c)/G . $$ {#eq:redu-central-level}
If $G$ is a torus, or any commutative group, then each $c$ is central. For $G = SO(3)$ only $c = 0$ is central, and @sec:redu-stages treats the other values.

::: example ex:redu-cpn (Projective space as a reduced space)
Let $t \in \mathbb{R}/\mathbb{Z}$ act on $\mathbb{C}^{n+1}$ by $t \cdot z = e^{-2\pi it}z$, with the moment map $\mu = \pi\lvert z\rvert^2$. For $c > 0$ the level is a sphere, and the action on it is free. At the level $c = \pi$ the sphere is the unit sphere, and @eq:redu-reduced-form is the equation that defines $\omega_{\mathrm{FS}}$. So $\mathbb{C}^{n+1}//_\pi S^1 = (\mathbb{C}P^n, \omega_{\mathrm{FS}})$. For any $c > 0$ the reduced space is $\mathbb{C}P^n$ with the form $\frac{c}{\pi}\omega_{\mathrm{FS}}$, and a line has the area $c$ (@exr:redu-scaled-fs). At $c = 0$ the level is one point and the action is not free. For $c < 0$ the level is empty.
:::

## Reduced motion

A symmetric Hamiltonian goes down to the quotient, and so does its flow.

::: proposition prop:redu-dynamics (Reduced dynamics) {lean="none: Mathlib has no moment maps and no quotient manifolds"}
In @thm:redu-mwm let $H$ be a smooth function on $M$ with $H(gx) = H(x)$ for all $g$ and $x$.

1. There is exactly one smooth function $h$ on $M//G$ with $h \circ \pi = H|_Z$.
2. The field $X_H$ is tangent to $Z$, and $d\pi(X_H) = X_h$ at the points of $Z$.
3. For $x \in Z$ the orbit $\varphi_H^t(x)$ stays in $Z$, and $\pi(\varphi_H^t(x)) = \varphi_h^t(\pi(x))$. One side is defined exactly for the times for which the other is.
:::

::: proof
*Part 1* is @cor:sie-characteristic.

*Part 2.* The function $H$ is constant on the orbits of $G$, so $\omega(X_H, \xi_M) = dH(\xi_M) = 0$ for each $\xi$. By @eq:redu-level-tangent $X_H(x)$ lies in $T_xZ$. For $v \in T_xZ$
$$ \omega_{\mathrm{red}}(d\pi X_H, d\pi v) = \omega(X_H, v) = dH(v) = dh(d\pi v) . $$
As $d\pi_x$ is onto, $d\pi X_H$ satisfies the equation that defines $X_h$.

*Part 3.* The map $\mu$ is constant along the orbits of $X_H$ (@thm:momt-noether), so they stay in $Z$. By part 2 the image of an orbit of $X_H$ is an orbit of $X_h$. So $\varphi_h^t(\pi(x))$ is defined whenever $\varphi_H^t(x)$ is. Suppose that $\varphi_H^t(x)$ is defined for $0 \le t < b$ and not for $t = b$, while $\varphi_h^t(\pi(x))$ is defined for $0 \le t \le b$. The set $K = \{ \varphi_h^t(\pi(x)) : 0 \le t \le b \}$ is compact. By @eq:redu-local-product $\pi^{-1}(K)$ is a finite union of images of sets $G \times K_i$ with $K_i$ compact, so it is compact. The orbit of $x$ stays in it up to the time $b$. This contradicts the escape lemma (@prop:vff-escape). Negative times are the same for $-H$.
:::

The same computation as in part 2 gives $\{h_1, h_2\} \circ \pi = \{H_1, H_2\}$ on $Z$ for two invariant functions.

The reduced motion says less than the motion above. If $\pi(x)$ is a point of rest for $h$, then the orbit of $x$ stays in one orbit $Gx$ of the group. In the example of the two bodies a minimum of $V$ is a point of rest of $r$ and $p$, while the two bodies move with constant speed side by side. If the orbit of $\pi(x)$ is periodic with the period $T$, then $\varphi_H^T(x) = gx$ for one $g \in G$, and $g$ need not be $e$.

::: check chk:redu-mwm
1. The circle acts on $\mathbb{C}^3$ by $t \cdot z = e^{-2\pi it}z$. What are the dimensions of $Z$ and of the reduced space at the level $c > 0$?
2. Why can the group $G$ in @thm:redu-mwm not have a dimension larger than $\frac12\dim M$?
3. Let $H$ be a function of $\mu = \pi\lvert z\rvert^2$ on $\mathbb{C}^{n+1}$. What is the reduced motion on $\mathbb{C}P^n$?
:::
