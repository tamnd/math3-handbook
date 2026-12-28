---
title: Invariants of a surface
---

A smooth curve has one number, the genus. A surface $X$ has the three numbers $q$, $p_g$ and $K^2$, with $\chi(\mathcal{O}_X) = 1 - q + p_g$. In this section $q$ is again the irregularity. What do these numbers say, and are they independent?

## Under a blow-up

::: proposition prop:rrsf-birational (Numbers of a blow-up) {lean="none: Mathlib has no blow-ups"}
Let $\pi : \widetilde{X} \to X$ be the blow-up of a surface in a closed point. Then $\widetilde{X}$ and $X$ have the same $q$, the same $p_g$ and the same $\chi(\mathcal{O})$. But $K_{\widetilde{X}}^2 = K_X^2 - 1$.
:::

::: proof
By @thm:rrsf-blow-up-cohomology $h^i(\mathcal{O}_{\widetilde{X}}) = h^i(\mathcal{O}_X)$ for all $i$. By @thm:rrsf-blow-up $K_{\widetilde{X}} \sim \pi^\ast K_X + E$ with $\pi^\ast K_X \cdot E = 0$ and $E^2 = -1$.
:::

So $q$ and $p_g$ do not see the blow-ups, and $K^2$ counts them.

## Ruled surfaces

Let $C$ be a smooth projective connected curve of genus $g$ over $k$, and let $\mathcal{E}$ be a locally free sheaf of rank $2$ on $C$. The [[projective-bundle|projective bundle]] $\pi : \mathbb{P}(\mathcal{E}) \to C$ of Section 3.7 is a **geometrically ruled surface**. Its fibres over the closed points are projective lines.

::: proposition prop:rrsf-ruled (Ruled surfaces) {lean="none: Mathlib has no projective bundles"}
Let $X = \mathbb{P}(\mathcal{E})$, let $\xi$ be a divisor with $\mathcal{O}_X(\xi) \cong \mathcal{O}(1)$, and let $F$ be a fibre.

1. $X$ is a surface with $q = g$ and $p_g = 0$.
2. The map $\mathbb{Z} \oplus \operatorname{Pic} C \to \operatorname{Pic} X$, $(n, \mathcal{N}) \mapsto \mathcal{O}(n) \otimes \pi^\ast\mathcal{N}$, is an isomorphism.
3. We have $F^2 = 0$, $\xi \cdot F = 1$ and $\xi^2 = \deg\mathcal{E}$. So $\operatorname{Num} X = \mathbb{Z}\xi \oplus \mathbb{Z}F$.
4. We have $K \equiv -2\xi + (2g - 2 + \deg\mathcal{E})F$ and $K^2 = 8(1 - g)$.
:::

::: proof

1. Locally on $C$ the morphism $\pi$ is $\mathbb{P}^1_V \to V$. So it is smooth of relative dimension $1$, and $X$ is smooth over $k$ of dimension $2$ (@prop:smo-permanence). Let $\mathcal{H}$ be ample on $C$, and let sections $s_0, \dots, s_m$ generate $\mathcal{E} \otimes \mathcal{H}^n$. By part 1 of @thm:cpsp-projective-bundle they are sections of $\mathcal{O}(1) \otimes \pi^\ast\mathcal{H}^n$, and they give a morphism $X \to \mathbb{P}^m_k \times C$. Over a small affine set $\operatorname{Spec} A \subset C$ it comes from a surjection $A[z_0, \dots, z_m] \to A[x_0, x_1]$ of graded rings. So it is a closed immersion, and $X$ is projective. By part 5 of the same theorem $h^i(\mathcal{O}_X) = h^i(\mathcal{O}_C)$, which is $1, g, 0$ for $i = 0, 1, 2$. In particular $X$ is connected.
2. Let $\mathcal{O}(n) \otimes \pi^\ast\mathcal{N}$ be trivial. Its degree on a fibre is $n = 0$, and $\mathcal{N} \cong \pi_\ast\pi^\ast\mathcal{N} \cong \mathcal{O}_C$. So the map is injective. Let $\mathcal{L}$ be invertible on $X$. The generic fibre of $\pi$ is the line $\mathbb{P}^1$ over the function field $K(C)$. By @cor:lbd-pic-pn there is an $n$ such that $\mathcal{L}(-n)$ is trivial on this fibre. A basis there is a rational section $s$ of $\mathcal{L}(-n)$, without zeros and poles on the generic fibre. So each curve in the divisor of $s$ has a closed point of $C$ as its image, and it is a fibre $\pi^\ast P$. Hence $\mathcal{L}(-n) \cong \pi^\ast\mathcal{O}_C(\sum_i m_iP_i)$.
3. The first two numbers follow from @eq:rrsf-fibres and $\deg\mathcal{O}(1)|_F = 1$. For the third we need $\omega_X$. By @prop:smo-locally-free, @lem:smo-det and part 3 of @thm:cpsp-projective-bundle
   $$ \omega_X \cong \pi^\ast\omega_C \otimes \omega_{X/C} \cong \pi^\ast(\omega_C \otimes \det\mathcal{E}) \otimes \mathcal{O}(-2) . $$ {#eq:rrsf-ruled-canonical}
   By @def:rrsf-intersection $\xi^2 = \chi(\mathcal{O}_X) - 2\chi(\mathcal{O}(-1)) + \chi(\mathcal{O}(-2))$. All direct images of $\mathcal{O}(-1)$ are $0$, so $\mathcal{O}(-1)$ has no cohomology (@cor:shfc-leray). By duality $\chi(\mathcal{O}(-2)) = \chi(\pi^\ast(\omega_C \otimes \det\mathcal{E}))$, and this is $\chi(\omega_C \otimes \det\mathcal{E}) = 2g - 2 + \deg\mathcal{E} + 1 - g$. Together $\xi^2 = (1 - g) + (g - 1 + \deg\mathcal{E}) = \deg\mathcal{E}$. By part 2 the classes of $\xi$ and $F$ generate $\operatorname{Num} X$. They are independent, since $(x\xi + yF) \cdot F = x$ and $yF \cdot \xi = y$.
4. The first claim is @eq:rrsf-ruled-canonical. With $e = \deg\mathcal{E}$ we get $K^2 = 4e - 4(2g - 2 + e) = 8(1 - g)$.
:::

::: example ex:rrsf-hirzebruch (A curve of square -n)
Let $C = \mathbb{P}^1_k$, $n \geq 0$ and $X = \mathbb{P}(\mathcal{O} \oplus \mathcal{O}(-n))$. Then $\xi^2 = -n$. An invertible quotient $\mathcal{E} \to \mathcal{N}$ is a morphism $\sigma : C \to X$ over $C$ with $\sigma^\ast\mathcal{O}(1) \cong \mathcal{N}$ (@def:fop-projective-bundle). Its image $S$ has $S \cdot F = 1$ and $S \cdot \xi = \deg\mathcal{N}$. So $S \equiv \xi + bF$ with $-n + b = \deg\mathcal{N}$, and $S^2 = -n + 2b$.

The projection to $\mathcal{O}(-n)$ gives a curve $S_0 \equiv \xi$ with $S_0^2 = -n$. The projection to $\mathcal{O}$ gives $S_1 \equiv \xi + nF$ with $S_1^2 = n$. They are disjoint, and $S_0 \cdot S_1 = -n + n = 0$ agrees. For $n = 0$ the surface is the quadric.

Let $n > 0$, and let $D \neq S_0$ be a curve on $X$ with $D \equiv a\xi + bF$. Then $a = D \cdot F \geq 0$ and $b - an = D \cdot S_0 \geq 0$. So $D^2 = a(2b - an) \geq 0$. Hence $S_0$ is the only curve with a negative square, and $n$ is determined by $X$. Two surfaces of this kind with different $n$ are not isomorphic, and all of them have $q = p_g = 0$ and $K^2 = 8$.
:::

## Noether's formula

Let $\chi(\Omega^i_X)$ be the Euler characteristic of the sheaf of $i$-forms, and
$$ e(X) = \sum_{i, j} (-1)^{i + j}h^j(X, \Omega_X^i) = 2\chi(\mathcal{O}_X) - \chi(\Omega_X) . $$ {#eq:rrsf-hodge-sum}
The second equation holds since $\chi(\Omega^2_X) = \chi(\omega_X) = \chi(\mathcal{O}_X)$. The next statement is **Noether's formula**.

::: theorem thm:rrsf-noether (Noether's formula) {lean="none: stated here, not proved"}
For each surface $X$ we have $12\chi(\mathcal{O}_X) = K^2 + e(X)$.
:::

We state this theorem and do not prove it, and no proof in this chapter uses it. It is in Section 4.1 of [@liedtke2013], for every characteristic, with the second Chern number $c_2(X)$ in the place of $e(X)$. In Section 13.5 the formula and the equation $c_2(X) = e(X)$ come from another theorem that is stated there. The formula of the same name for plane curves (@thm:blw-noether) is a different result. We can check the formula on all surfaces that we know.

::: example ex:rrsf-noether (Three checks)

1. *Surfaces in space.* Let $X \subset P = \mathbb{P}^3_k$ be smooth of degree $d$. We have the exact sequences
   $$ 0 \to \mathcal{O}_X(-d) \to \Omega_P|_X \to \Omega_X \to 0 , \qquad 0 \to \Omega_P|_X \to \mathcal{O}_X(-1)^4 \to \mathcal{O}_X \to 0 $$
   (@cor:sdua-smooth, @eq:cpsp-euler-sequence). By @eq:rrsf-space $\chi(\mathcal{O}_X(-1)) = \chi(\mathcal{O}_X) + \frac{1}{2}d(d - 3)$ and $\chi(\mathcal{O}_X(-d)) = \chi(\mathcal{O}_X) + d^2(d - 2)$. So
   $$ \chi(\Omega_X) = 2\chi(\mathcal{O}_X) + 2d(d - 3) - d^2(d - 2) , \qquad e(X) = d(d^2 - 4d + 6) . $$ {#eq:rrsf-space-euler}
   For $d = 1, \dots, 7$ this is $3, 4, 9, 24, 55, 108, 189$. And $K^2 + e(X) = d(d - 4)^2 + d(d^2 - 4d + 6) = 2d^3 - 12d^2 + 22d$, which is $12 + 12\binom{d - 1}{3}$.
2. *Ruled surfaces.* The sequence $0 \to \pi^\ast\omega_C \to \Omega_X \to \omega_{X/C} \to 0$ gives $\chi(\Omega_X) = 2(g - 1)$. Indeed $\chi(\pi^\ast\omega_C) = \chi(\omega_C) = g - 1$, and by duality $\chi(\omega_{X/C}) = \chi(\pi^\ast\omega_C)$. So $e(X) = 4(1 - g)$, and $8(1 - g) + 4(1 - g) = 12(1 - g)$.
3. *Blow-ups.* The map $\pi^\ast\Omega_X \to \Omega_{\widetilde{X}}$ is an isomorphism outside $E$, so it is injective. In the chart $v = su$ its cokernel is generated by $ds$, and $u\,ds = dv - s\,du$ is $0$ in it. So the cokernel is $\Omega_E \cong \mathcal{O}_E(-2)$ with $\chi = -1$. Hence $e(\widetilde{X}) = e(X) + 1$, and if the formula holds for $X$, then it holds for $\widetilde{X}$.
:::

So the formula is proved here for the plane, for surfaces in $\mathbb{P}^3_k$, for ruled surfaces and for all their blow-ups. It says that $K^2$ and $e(X)$ are not independent of $q$ and $p_g$. A classification of surfaces by these numbers is not a subject of this volume.

::: check chk:rrsf-invariants

1. Can $\mathbb{P}^2_k$ be isomorphic to a surface $\mathbb{P}(\mathcal{E})$?
2. A smooth cubic surface is the plane with six points blown up. Find $e(X)$ in two ways.
3. Let $X$ be a surface with $K \sim 0$ and $q = 0$. What does Noether's formula say about $e(X)$ and about $h^1(X, \Omega_X)$ if $h^0(X, \Omega_X) = 0$?
:::
