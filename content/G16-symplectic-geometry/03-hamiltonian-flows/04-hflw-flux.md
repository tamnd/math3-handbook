---
title: The flux
---

In this section $(M, \omega)$ is a closed symplectic manifold. An isotopy through symplectomorphisms has a closed form $i_{X_t}\omega$ at each time. We add up the classes of these forms.

::: definition def:hflw-flux (Flux) {lean="none: Mathlib has no de Rham cohomology of manifolds"}
Let $\varphi_t$, $0 \le t \le 1$, be an isotopy of $M$ through symplectomorphisms with the field $X_t$. Its flux is the class
$$ \operatorname{Flux}(\varphi_t) = \Bigl[ \int_0^1 i_{X_t}\omega\,dt \Bigr] \in H^1(M) . $$ {#eq:hflw-flux}
The map $\varphi_t \mapsto \operatorname{Flux}(\varphi_t)$ is called the **flux homomorphism**.
:::

The form in the brackets is closed, because $d$ and the integral over $t$ commute. The name *homomorphism* needs a proof, which is @prop:hflw-flux-sum. A Hamiltonian flow has the flux $0$, since $\int_0^1 dH_t\,dt$ is the differential of $\int_0^1 H_t\,dt$. For a symplectic field $X$ that does not depend on $t$ the flux of its flow is $[i_X\omega]$. So by @prop:hflw-exact-sequence each class in $H^1(M)$ is a flux.

::: example ex:hflw-torus-flux (Flux of a translation)
On $T^2$ with $\omega = dx \wedge dy$ let $\varphi_t(x, y) = (x + ta, y)$ with $0 < a < 1$. The field is $a\,\partial_x$, and the flux is $a\,[dy]$. On the loop $s \mapsto (0, s)$ it has the value $a$. During the motion this loop sweeps the strip $0 \le x \le a$, and the area of the strip is $a$. The loop $s \mapsto (s, 0)$ slides along itself, sweeps no area, and has the value $0$.
:::

## Flux is swept area

::: proposition prop:hflw-flux-area (Flux as an area) {lean="none: Mathlib has no de Rham cohomology of manifolds"}
Let $\varphi_t$ be an isotopy of $M$ through symplectomorphisms.

1. Let $\gamma \colon \mathbb{R}/\mathbb{Z} \to M$ be a smooth loop and $S(t, s) = \varphi_t(\gamma(s))$. Then
$$ \int_\gamma \operatorname{Flux}(\varphi_t) = \int_{[0, 1] \times \mathbb{R}/\mathbb{Z}} S^*\omega , $$ {#eq:hflw-flux-area}
where the cylinder has the orientation $dt \wedge ds$.
2. Let $\varphi_{r, t}$ be smooth in $(r, t, x)$ for $r, t \in [0, 1]$, let each $\varphi_{r, t}$ be a symplectomorphism, and let $\varphi_{r, 0} = \mathrm{id}$ and $\varphi_{r, 1} = \varphi$ for all $r$. Then the isotopies $\varphi_{0, t}$ and $\varphi_{1, t}$ have the same flux.
:::

::: proof
*Part 1.* We have $\partial_tS = X_t(\varphi_t(\gamma(s)))$ and $\partial_sS = d\varphi_t(\gamma'(s))$. So
$$ (S^*\omega)(\partial_t, \partial_s) = \omega\bigl( X_t, d\varphi_t(\gamma'(s)) \bigr) = \bigl( \varphi_t^*(i_{X_t}\omega) \bigr)(\gamma'(s)) . $$
The integral over $s$ is the integral of the closed form $\varphi_t^*(i_{X_t}\omega)$ over $\gamma$. The map $\varphi_t$ is smoothly homotopic to the identity, so this form and $i_{X_t}\omega$ are in the same class (@thm:drc-homotopy-invariance), and their integrals over $\gamma$ agree. Now integrate over $t$.

*Part 2.* By @lem:hflw-primitive a closed $1$-form on $M$ whose integral over each closed curve is $0$ is exact. A closed form that integrates to $0$ over the smooth loops does so over the piecewise smooth ones, because a change of the parameter with the step $h$ makes them smooth. So it is enough to compare the integrals over smooth loops $\gamma$. Let $F(r, t, s) = \varphi_{r, t}(\gamma(s))$, and write $F^*\omega = a\,dr \wedge dt + b\,dr \wedge ds + c\,dt \wedge ds$. This form is closed, so $\partial_rc = \partial_tb - \partial_sa$. The integral of $\partial_sa$ over the period of $s$ is $0$. Hence
$$ \frac{d}{dr}\int_0^1\!\!\int_0^1 c\,dt\,ds = \int_0^1 \bigl( b(r, 1, s) - b(r, 0, s) \bigr)\,ds . $$
At $t = 0$ and at $t = 1$ the map $F$ does not depend on $r$, so $b = \omega(\partial_rF, \partial_sF) = 0$ there. So the integral of $c$ is the same for $r = 0$ and $r = 1$. By part 1 it is the flux on $\gamma$.
:::

The sign in @eq:hflw-flux-area is fixed by the order: first the direction of the motion, then the direction of the loop. @fig:hflw-swept shows this for a small motion.

::: figure fig:hflw-swept {fig=g16-hflw-swept width=0.85}
A loop $\gamma$ on a tube, its image $\varphi_1(\gamma)$, and the cylinder between them that the isotopy sweeps. The basis $(\partial_t, \partial_s)$ gives the orientation. The signed area of the whole cylinder is the value of the flux on $\gamma$. The front half of the cylinder is shaded.
:::

::: proposition prop:hflw-flux-sum (Flux is a homomorphism) {lean="none: Mathlib has no de Rham cohomology of manifolds"}
Let $\varphi_t$ and $\psi_t$ be isotopies of $M$ through symplectomorphisms. Then $\operatorname{Flux}(\varphi_t \circ \psi_t) = \operatorname{Flux}(\varphi_t) + \operatorname{Flux}(\psi_t)$.
:::

::: proof
Let $X_t$ and $Y_t$ be the fields. By the chain rule $\varphi_t \circ \psi_t$ has the field $X_t + (\varphi_t)_*Y_t$. As in the proof of @eq:hflw-transport, the pullback of $i_{(\varphi_t)_*Y_t}\omega$ by $\varphi_t$ is $i_{Y_t}\omega$. The map $\varphi_t$ is smoothly homotopic to the identity, so both forms have the same class.
:::

Isotopies through symplectomorphisms form a group with the product $\varphi_t \circ \psi_t$. By part 2 of @prop:hflw-flux-area we may also count two isotopies as equal when they are homotopic with fixed ends. So the flux is a homomorphism from the group of these homotopy classes onto $H^1(M)$. It depends on the path and not only on the last map. Let $\Gamma \subseteq H^1(M)$ be the group of the fluxes of all isotopies with $\varphi_1 = \mathrm{id}$, which are loops of maps. If two isotopies have the same last map, then their fluxes differ by an element of $\Gamma$.

## Translations of the torus

::: lemma lem:hflw-integral-area (Areas of tori are integers) {lean="none: Mathlib has no integration of differential forms on manifolds"}
Let $S \colon [0, 1] \times \mathbb{R}/\mathbb{Z} \to T^{2n}$ be smooth with $S(1, s) = S(0, s)$ for all $s$. Then the integral of $S^*\omega_0$ is an integer.
:::

::: proof
The strip $[0, 1] \times \mathbb{R}$ is simply connected. So by @cor:covr-simply-connected-lift there is a lift $\tilde S \colon [0, 1] \times \mathbb{R} \to \mathbb{R}^{2n}$, and it is smooth. The differences $\tilde S(t, s + 1) - \tilde S(t, s)$ and $\tilde S(1, s) - \tilde S(0, s)$ are continuous with values in $\mathbb{Z}^{2n}$. So they are constant vectors $a$ and $b$ in $\mathbb{Z}^{2n}$. Let $\alpha_z(v) = \frac12\omega_0(z, v)$. Then $d\alpha = \omega_0$, so the integral of $\tilde S^*\omega_0$ over the unit square is the integral of $\tilde S^*\alpha$ around its boundary. We take opposite sides together. The sides $s = 0$ and $s = 1$ give
$$ -\tfrac12\int_0^1 \omega_0(a, \partial_t\tilde S(t, 0))\,dt = -\tfrac12\omega_0(a, b) . $$
The sides $t = 1$ and $t = 0$ give $\frac12\omega_0(b, a)$ in the same way. The sum is $\omega_0(b, a)$, which is an integer because $a$ and $b$ are in $\mathbb{Z}^{2n}$.
:::

::: theorem thm:hflw-torus-translation (Translations of the torus) {lean="none: Mathlib has no flows of time-dependent fields on manifolds"}
Let $v \in \mathbb{R}^{2n}$. The translation $\tau_v(z) = z + v$ of $T^{2n}$ is a Hamiltonian diffeomorphism for $\omega_0$ if and only if $v \in \mathbb{Z}^{2n}$, that is, if it is the identity.
:::

::: proof
The identity is Hamiltonian. Suppose that $\tau_v = \varphi_H$. Let $\psi_t = \tau_{-tv} \circ \varphi_H^t$. This is an isotopy through symplectomorphisms with $\psi_0 = \psi_1 = \mathrm{id}$. The path $\tau_{-tv}$ has the constant field $-v$. By @prop:hflw-flux-sum
$$ \operatorname{Flux}(\psi_t) = -[i_v\omega_0] + 0 . $$
For $m \in \mathbb{Z}^{2n}$ let $\gamma(s) = sm$. This is a loop in $T^{2n}$. The value of the flux on $\gamma$ is $-\omega_0(v, m)$. By @eq:hflw-flux-area it is the integral of $S^*\omega_0$ for $S(t, s) = \psi_t(\gamma(s))$, and $S(1, s) = S(0, s)$. So by @lem:hflw-integral-area it is an integer. The unit vectors $m$ give $\pm$ the coordinates of $v$, so all of them are integers.
:::

This answers the question of @sec:hflw-opening. The translation by $(\frac13, 0)$ is not the flow of a function, whatever function of $(t, x)$ we try. The reason is the area $\frac13$ that crosses the loop $x = 0$. During a Hamiltonian flow the area that this loop sweeps is $0$ in total, and another path to the same map changes the value only by an integer.

The proof also finds $\Gamma$ for the torus. The classes $[i_v\omega_0]$ with $v \in \mathbb{Z}^{2n}$ belong to the loops $\tau_{tv}$, so they are in $\Gamma$. To see that there are no others, we show first that each class in $H^1(T^{2n})$ is $[i_v\omega_0]$ for exactly one $v \in \mathbb{R}^{2n}$. Subtract from a closed form the constant form that has the same integrals over the $2n$ coordinate loops. Each closed curve is homotopic to a product of coordinate loops, so the difference has the integral $0$ over it. By @lem:hflw-primitive the difference is exact. Now let $[i_v\omega_0]$ be in $\Gamma$. By @eq:hflw-flux-area and @lem:hflw-integral-area its values $\omega_0(v, m)$ on the loops $s \mapsto sm$ are integers, so $v \in \mathbb{Z}^{2n}$. Hence $\Gamma$ is a lattice in $H^1(T^{2n})$.

## What is known in general

A flux of $0$ is necessary for a Hamiltonian flow. For the last map $\varphi_1$ there is a converse, a theorem of Banyaga [@banyaga1978], which we state and do not prove. Let $M$ be closed and connected. Then $\varphi_1$ is Hamiltonian exactly if the flux of the isotopy lies in $\Gamma$. Let $\operatorname{Symp}_0(M)$ be the group of the last maps $\varphi_1$ of all isotopies through symplectomorphisms. In other words, the flux gives an isomorphism
$$ \operatorname{Symp}_0(M)/\operatorname{Ham}(M) \cong H^1(M)/\Gamma . $$ {#eq:hflw-flux-quotient}
On the torus $T^{2n}$ the quotient is again a torus of dimension $2n$, and the translations represent all its elements.

Banyaga also proved that $\operatorname{Ham}(M)$ is a [[simple-group|simple group]] for a closed connected $M$ (stated). So its only normal subgroups are $\{ \mathrm{id} \}$ and the whole group. Is $\Gamma$ always a discrete subgroup of $H^1(M)$? This was the flux conjecture. Ono proved it in 2006 for all closed symplectic manifolds [@ono2006] (stated). His proof uses the cohomology of Floer and Novikov, which is outside this volume. A consequence is a stronger form of the criterion in @sec:hflw-time. Let all maps $\varphi_t$ of an isotopy be in $\operatorname{Ham}(M)$. Then the flux of the piece from $0$ to $t$ is a continuous function of $t$ with values in the discrete set $\Gamma$. So it is $0$ for all $t$, each $i_{X_t}\omega$ is exact, and the isotopy is a Hamiltonian flow.

::: check chk:hflw-flux
1. Find the flux of the isotopy $(x, y) \mapsto (x + ta, y + tb)$ on $T^2$, and its values on the two loops of @ex:hflw-torus-flux.
2. Find the flux of $(x, y) \mapsto (x + t\sin 2\pi y, y)$ on $T^2$. Is the last map Hamiltonian?
3. Why is $\operatorname{Symp}_0(S^2) = \operatorname{Ham}(S^2)$? Use @lem:hflw-primitive.
:::
