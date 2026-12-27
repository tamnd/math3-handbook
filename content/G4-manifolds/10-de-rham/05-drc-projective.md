---
title: Projective spaces and the top degree
---

The area form $\sigma$ of $S^2$ spans $H^2(S^2)$. The projective plane $\mathbb{R}P^2$ is $S^2$ with each point glued to its antipode, and a form on $\mathbb{R}P^2$ is a form on $S^2$ that the antipodal map keeps. The antipodal map $a$ sends $\sigma$ to $-\sigma$. So $\sigma$ does not come from $\mathbb{R}P^2$, and we will see that $H^2(\mathbb{R}P^2) = 0$. The top degree detects orientability.

## Forms on a quotient by the antipodal map

Let $\pi \colon S^n \to \mathbb{R}P^n$ be the quotient map, a local diffeomorphism that is two to one, with $\pi \circ a = \pi$ for $a(p) = -p$. A $k$-form $\eta$ on $S^n$ is invariant if $a^*\eta = \eta$. Since $\pi \circ a = \pi$, each pullback $\pi^*\omega$ is invariant. Conversely each invariant form $\eta$ is $\pi^*\omega$ for one form $\omega$ on $\mathbb{R}P^n$. Near $[p]$, $\pi$ has a local inverse through $p$ and one through $-p$, and $\eta$ gives the same form through both since $a^*\eta = \eta$.

::: lemma lem:drc-invariant (Invariant classes) {lean="none: the statement uses de Rham cohomology, which Mathlib does not have"}
The map $\pi^* \colon H^k(\mathbb{R}P^n) \to H^k(S^n)$ is one to one, and its image is the space of the classes $c$ with $a^*c = c$.
:::

::: proof
Let $\pi^*\omega = d\eta$ for a form $\eta$ on $S^n$. Then $\pi^*\omega = a^*\pi^*\omega = d(a^*\eta)$ too, so $\pi^*\omega = d\bar{\eta}$ with $\bar{\eta} = \frac{1}{2}(\eta + a^*\eta)$. The form $\bar{\eta}$ is invariant, so $\bar{\eta} = \pi^*\lambda$. Then $\pi^*(\omega - d\lambda) = 0$, and $\omega = d\lambda$ since $\pi$ is a local diffeomorphism. So $\pi^*$ is one to one. Each class $\pi^*[\omega]$ is invariant. If $a^*[\eta] = [\eta]$, then $\bar{\eta} = \frac{1}{2}(\eta + a^*\eta)$ is closed and invariant, and $[\bar{\eta}] = [\eta]$. So $[\eta] = \pi^*[\omega]$ for the form $\omega$ with $\pi^*\omega = \bar{\eta}$.
:::

::: proposition prop:drc-projective (Projective spaces) {lean="none: the statement uses de Rham cohomology, which Mathlib does not have"}
Let $n \ge 1$. Then $H^0(\mathbb{R}P^n) \cong \mathbb{R}$, and $H^k(\mathbb{R}P^n) = 0$ for $0 < k < n$. The top group $H^n(\mathbb{R}P^n)$ is $\mathbb{R}$ for $n$ odd and $0$ for $n$ even.
:::

::: proof
By @lem:drc-invariant and @thm:drc-spheres, only the degrees $0$ and $n$ can be nonzero. In degree $0$ the constants are invariant. In degree $n$, let $\mu$ be the volume form of $S^n$. The antipodal map preserves the orientation of $S^n$ for $n$ odd and reverses it for $n$ even (@prop:stk-projective). So $\int_{S^n} a^*\mu = (-1)^{n+1} \int_{S^n} \mu$. Since the integral is an isomorphism on $H^n(S^n)$, $a^*[\mu] = (-1)^{n+1}[\mu]$. The class is invariant exactly when $n$ is odd.
:::

So $b_0 = 1$ and $b_1 = b_2 = 0$ for $\mathbb{R}P^2$, and $\chi(\mathbb{R}P^2) = 1$, half of $\chi(S^2) = 2$. The rotation group $SO(3)$ is homeomorphic to $\mathbb{R}P^3$ (@prop:smf-so3-ball), so by @thm:drc-de-rham its Betti numbers are $1, 0, 0, 1$. @exr:drc-klein treats the Klein bottle in the same way, as a quotient of the torus.

## The top degree

The projective spaces show a pattern. $\mathbb{R}P^n$ is orientable exactly when $n$ is odd, and that is when $H^n(\mathbb{R}P^n) \ne 0$. The integral gives the reason in one direction.

::: theorem thm:drc-top-cohomology (Top degree cohomology) {lean="none: the statement uses de Rham cohomology, which Mathlib does not have"}
Let $M$ be a compact connected manifold of dimension $n \ge 1$ without boundary.

1. If $M$ is oriented, the integral gives an isomorphism $H^n(M) \to \mathbb{R}$, $[\omega] \mapsto \int_M \omega$.
2. If $M$ is not orientable, then $H^n(M) = 0$.
:::

::: proof
1. The integral of an exact $n$-form is $0$ (@prop:stk-exact-zero), so the map is well defined. It is linear. A positive volume form (@thm:stk-volume-form-orientable) has a positive integral, so the map is onto. That it is one to one, that is, that an $n$-form with the integral $0$ is exact, we do not prove. The proof covers $M$ by finitely many charts and moves the integral of the form into one chart, with the Poincaré lemma for forms with compact support in $\mathbb{R}^n$ [@lee2013, Chapter 17].
2. Let $\pi \colon \widetilde{M} \to M$ be the orientation double cover (@def:stk-orientation-cover), and $\tau$ the map that swaps the two points of each fibre. Then $\widetilde{M}$ is compact and oriented, and $\tau$ reverses its orientation. It is connected: a component $C$ maps onto $M$, since $\pi(C)$ is open and compact. If $C \ne \widetilde{M}$, then $C$ meets each fibre once and is a continuous choice of an orientation of $M$, which does not exist. Let $\omega$ be an $n$-form on $M$. Since $\pi \circ \tau = \pi$, $\int_{\widetilde{M}} \pi^*\omega = \int_{\widetilde{M}} \tau^*\pi^*\omega = -\int_{\widetilde{M}} \pi^*\omega$. So the integral is $0$, and $\pi^*\omega$ is exact by part 1. Averaging over $\tau$, as in @lem:drc-invariant, shows that $\omega$ is exact.
:::

In part 2 we used part 1 for $\widetilde{M}$, so part 2 rests on the step that we did not prove. For $\mathbb{R}P^n$ that step was not needed, since we know $H^n(S^n)$. For the torus, @prop:drc-torus proved part 1 directly.

## Forms on open sets of the plane and of space

The groups of an open set count its holes. In N2, @exr:df-annulus showed that a closed $1$-form has the same integral around two circles that bound a ring. In the language of this chapter the ring has $H^1 \cong \mathbb{R}$, by @eq:drc-punctured, and the integral around one circle is the isomorphism. For the plane with $m$ points removed, Mayer-Vietoris gives $H^1 \cong \mathbb{R}^m$, with one integral around each point (@exr:drc-points-removed). In N2, @exr:df-sphere-not-exact showed that the flux form $\omega = (x \, dy \wedge dz + y \, dz \wedge dx + z \, dx \wedge dy)/|x|^3$ on $\mathbb{R}^3 \setminus \{0\}$ is not exact. Now $H^2(\mathbb{R}^3 \setminus \{0\}) \cong H^2(S^2) \cong \mathbb{R}$, and the flux through the unit sphere is the isomorphism. A closed $2$-form on $\mathbb{R}^3 \setminus \{0\}$ with the flux $0$ through the unit sphere is exact.

::: check chk:drc-projective
1. Is the form $x \, dy \wedge dz + y \, dz \wedge dx + z \, dx \wedge dy$ on $S^2$ invariant under the antipodal map?
2. Find the Betti numbers and the Euler characteristic of $\mathbb{R}P^4$ and of $\mathbb{R}P^5$.
3. Find $H^3(S^1 \times \mathbb{R}P^2)$ with @thm:drc-top-cohomology.
:::
