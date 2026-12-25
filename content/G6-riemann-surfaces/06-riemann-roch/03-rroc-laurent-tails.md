---
title: Laurent tails and the first form
---

Riemann's count starts from differentials. A second way starts from the poles themselves: write down the Laurent tails that a function should have, and measure the obstruction to finding the function.

## Families of germs

A germ at $p$ of a meromorphic function is a meromorphic function on some neighbourhood of $p$, and two of them are the same germ if they agree near $p$. In a chart $z$ centred at $p$ a germ is a convergent Laurent series with finitely many negative powers. It has an order at $p$, with $\operatorname{ord}_p 0 = \infty$.

Let $\mathcal{M}(X)$ be the field of the meromorphic functions on $X$. Let $\mathcal{R}$ be the set of the families $r = (r_p)_{p \in X}$, where $r_p$ is a germ at $p$ of a meromorphic function, and $r_p$ is holomorphic at $p$ for all but finitely many $p$. The germs $r_p$ at different points have nothing to do with each other. Families are added and multiplied point by point, so $\mathcal{R}$ is a ring and a complex vector space. A function $f \in \mathcal{M}(X)$ has only finitely many poles, so its germs form a family, which we also write $f$. In this way $\mathcal{M}(X) \subseteq \mathcal{R}$. For a divisor $D$ let
$$ \mathcal{R}(D) = \{ r \in \mathcal{R} : \operatorname{ord}_p r_p \geq - D(p) \text{ for each } p \in X \} . $$ {#eq:rroc-families-bounded}
Then $\mathcal{R}(D) \cap \mathcal{M}(X) = L(D)$. The larger space $\mathcal{R}(D)$ asks the same at each point, but it does not ask that the germs fit together.

::: definition def:rroc-laurent-tail (Laurent tail divisor)
Let $D$ be a divisor on $X$. A **Laurent tail divisor** for $D$ is an element of the quotient space $\mathcal{T}(D) = \mathcal{R}/\mathcal{R}(D)$.
:::

::: lean def:rroc-laurent-tail
:::

Choose a chart $z_p$ centred at each $p$. Removing the terms of order at least $-D(p)$ from the germ $r_p$ does not change the class of $r$. So each element of $\mathcal{T}(D)$ is given by exactly one family of finite sums
$$ \sum_{j < - D(p)} c_{p, j} \, z_p^{\, j} , $$ {#eq:rroc-tail}
of which all but finitely many are $0$ (@fig:rroc-tails). For $D = 0$ these are the principal parts of the $r_p$. For $D(p) > 0$ the first terms of a pole are not recorded, and for $D(p) < 0$ also some terms of the regular part are.

::: figure fig:rroc-tails {fig=g6-rroc-tails width=0.95}
A Laurent tail divisor for $D = 2 p_1 - p_2$. At $p_1$ the terms $z^j$ with $j < -2$ are recorded, at $p_2$ those with $j < 1$, and at every other point, as at $p_3$, those with $j < 0$. A filled dot is a term that is recorded, and a hollow dot is a term that is dropped.
:::

## The first cohomology

A meromorphic function $f$ has the tails of its germs. We ask which tails arise in this way. This is the problem of Mittag-Leffler on a compact surface. On $\mathbb{C}$ each choice of principal parts comes from a function (@thm:ent-mittag-leffler). On $X$ there is an obstruction.

::: definition def:rroc-h1 (First cohomology)
The **first cohomology of a divisor** $D$ on $X$ is the quotient space
$$ H^1(D) = \mathcal{R}/(\mathcal{R}(D) + \mathcal{M}(X)) , $$ {#eq:rroc-h1}
that is, $\mathcal{T}(D)$ modulo the tails of the meromorphic functions. Its dimension, which may at first be infinite, is written $h^1(D)$.
:::

::: lean def:rroc-h1
:::

The class of $r$ in $H^1(D)$ is $0$ exactly when there is $f \in \mathcal{M}(X)$ with $\operatorname{ord}_p(r_p - f) \geq - D(p)$ for each $p$.

::: example ex:rroc-h1-sphere (The sphere)
Let $X = \mathbb{P}^1$. Let $r \in \mathcal{R}$. Add its principal parts at the points of $\mathbb{C}$ and a polynomial for the principal part at $\infty$. The sum is a rational function $f$ such that all $r_p - f$ are holomorphic. So $H^1(0) = 0$. Now let $D = -2 [0]$. We need $r_0 - f$ to vanish to the order $2$ at $0$. The function $f$ is determined up to a constant, so we can reach $(r_0 - f)(0) = 0$. Then the coefficient of $z$ in $r_0 - f$ is a number that depends linearly on $r$. It is $0$ exactly for $r \in \mathcal{R}(D) + \mathcal{M}(X)$. So $h^1(-2 [0]) = 1$. The family with $r_0 = z$ and $r_p = 0$ for $p \neq 0$ gives a basis.
:::

## Two divisors

::: lemma lem:rroc-add-point (Comparing two divisors) {lean="none: the proof needs that l(D) is finite, which rests on the degree of a holomorphic map that Mathlib does not have"}
Let $D \leq E$ be divisors on $X$. The natural map $H^1(D) \to H^1(E)$ is onto, and its kernel has the dimension
$$ (\deg E - \deg D) - (l(E) - l(D)) . $$ {#eq:rroc-kernel}
So $h^1(D)$ is finite if and only if $h^1(E)$ is, and then
$$ l(E) - h^1(E) - \deg E = l(D) - h^1(D) - \deg D . $$ {#eq:rroc-invariant}
:::

::: proof
Since $\mathcal{R}(D) \subseteq \mathcal{R}(E)$, the map is defined and onto. Its kernel is
$$ \frac{\mathcal{R}(E) + \mathcal{M}(X)}{\mathcal{R}(D) + \mathcal{M}(X)} \cong \frac{\mathcal{R}(E)}{\mathcal{R}(E) \cap (\mathcal{R}(D) + \mathcal{M}(X))} . $$
Let $r = s + f$ be in the space in the last denominator, with $s \in \mathcal{R}(D)$ and $f \in \mathcal{M}(X)$. Then $f = r - s \in \mathcal{R}(E) \cap \mathcal{M}(X) = L(E)$. So this space is $\mathcal{R}(D) + L(E)$, and the kernel is the quotient of $\mathcal{R}(E)/\mathcal{R}(D)$ by the image of $L(E)$.

An element of $\mathcal{R}(E)/\mathcal{R}(D)$ is given by the coefficients of $z_p^{\, j}$ with $-E(p) \leq j < -D(p)$. So its dimension is $\sum_p (E(p) - D(p)) = \deg E - \deg D$. The image of $L(E)$ in it is $L(E)/L(D)$, since $L(E) \cap \mathcal{R}(D) = L(D)$. This proves @eq:rroc-kernel. The rest follows from $h^1(D) = h^1(E) + \dim(\text{kernel})$.
:::

For $E = D + p$ the difference of the degrees is $1$. So exactly one of two things happens when a point is added, whether $D$ is effective or not: either $l$ grows by $1$ and $h^1$ stays, or $l$ stays and $h^1$ falls by $1$. A new pole gives a new function, or it removes an obstruction (@fig:rroc-add-point).

::: figure fig:rroc-add-point {fig=g6-rroc-add-point width=0.85}
The step from $n \infty$ to $(n + 1) \infty$ on $y^2 = x^5 - 1$. The bars above the axis show $l(n \infty)$, and the bars below it show $h^1(n \infty)$. At each step exactly one of the two changes: the upper bar grows by one unit, or the lower bar loses one.
:::

The lemma does not say that any $h^1(D)$ is finite. For this we need one divisor for which it is known.

## The case D = 0

For $r \in \mathcal{R}$ and $\omega \in \Omega(X)$ the residue $\operatorname{Res}_p(r_p \omega)$ is $0$ at each $p$ where $r_p$ is holomorphic. So the sum of these residues over $X$ is finite.

::: proposition prop:rroc-h1-zero (The first cohomology of 0) {lean="none: the proof needs the residue theorem on a compact surface and differentials with given singularities, which Mathlib does not have"}
Let $X$ be a compact Riemann surface of genus $g$, and let $r \in \mathcal{R}$. The class of $r$ in $H^1(0)$ is $0$ if and only if
$$ \sum_{p \in X} \operatorname{Res}_p(r_p \, \omega) = 0 \qquad \text{for each } \omega \in \Omega(X) . $$ {#eq:rroc-mittag-leffler}
The space $H^1(0)$ is dual to $\Omega(X)$ by this pairing, and $h^1(0) = g$.
:::

::: proof
*Step 1. From a tail to a form.* Let $S$ be the finite set of the points where $r_p$ is not holomorphic. For $p \in S$ choose closed chart discs $|z_p| \leq \delta$, disjoint from each other, such that $r_p$ is meromorphic on a neighbourhood of its disc with no pole except $p$. Let $\chi_p$ be a smooth function on $X$ that is $1$ near $p$ and $0$ outside the disc of $p$. Then
$$ \rho = \sum_{p \in S} \chi_p \, r_p $$ {#eq:rroc-rho}
is a smooth function on $X \setminus S$. Near $p \in S$ it is the holomorphic function $r_p$ off $p$, so $\bar\partial \rho = 0$ there. Let $\eta$ be $\bar\partial \rho$ on $X \setminus S$ and $0$ on $S$. This is a smooth form of type $(0, 1)$ on $X$.

*Step 2. The class of $r$ is $0$ if and only if $\eta = \bar\partial F$ for a smooth function $F$ on $X$.* Suppose that $r_p - f$ is holomorphic for all $p$, with $f \in \mathcal{M}(X)$. Then $f$ is holomorphic off $S$. The function $F = \rho - f$ is smooth off $S$, and near $p \in S$ it is $r_p - f$, which is holomorphic at $p$. So $F$ is smooth on $X$, and $\bar\partial F = \eta$. Conversely let $\eta = \bar\partial F$, and let $f = \rho - F$ on $X \setminus S$. There $\bar\partial f = 0$, so $f$ is holomorphic. Near $p \in S$ we have $\bar\partial F = \eta = 0$, so $F$ is holomorphic there, and $f = r_p - F$. So $f \in \mathcal{M}(X)$, and $r_p - f$ is holomorphic for each $p$.

*Step 3. The integral.* Let $\omega \in \Omega(X)$, and let $X_\varepsilon$ be $X$ without the open discs $|z_p| < \varepsilon$, $p \in S$, with $\varepsilon$ so small that $\eta = 0$ on them. On $X_\varepsilon$ we have $d(\rho \, \omega) = \bar\partial \rho \wedge \omega$, since $d \omega = 0$ and $\partial \rho \wedge \omega = 0$. The boundary of $X_\varepsilon$ consists of the circles $|z_p| = \varepsilon$, and as the boundary of $X_\varepsilon$ each of them runs clockwise. By Stokes's theorem (@eq:sdf-stokes)
$$ \int_X \eta \wedge \omega = \int_{\partial X_\varepsilon} \rho \, \omega = - \sum_{p \in S} \int_{|z_p| = \varepsilon} r_p \, \omega = - 2 \pi i \sum_{p \in X} \operatorname{Res}_p(r_p \, \omega) , $$ {#eq:rroc-residue-integral}
where the circles in the third term run counterclockwise.

*Step 4. The first claim.* By @cor:hodg-dbar, $\eta = \bar\partial F$ for a smooth $F$ if and only if $\int_X \eta \wedge \omega = 0$ for all $\omega \in \Omega(X)$. With steps 2 and 3 this is @eq:rroc-mittag-leffler.

*Step 5. Duality.* By step 4 the map that sends the class of $r$ to the functional $\omega \mapsto \sum_p \operatorname{Res}_p(r_p \, \omega)$ is well defined and injective from $H^1(0)$ to the dual space of $\Omega(X)$. If it were not onto, there would be a nonzero $\omega \in \Omega(X)$ on which all functionals of the image are $0$. But let $p$ be any point, $z$ a chart centred at $p$, and $\omega = (a z^k + \cdots) \, dz$ with $a \neq 0$. The family with $r_p = z^{-k - 1}$ and $r_q = 0$ for $q \neq p$ gives the value $a \neq 0$. So the map is an isomorphism, and $h^1(0) = \dim \Omega(X) = g$.
:::

This settles the Mittag-Leffler problem for principal parts, and it keeps a promise of Section 3.6.

::: corollary cor:rroc-mittag-leffler (Principal parts on a compact surface) {lean="none: the proof uses that the first cohomology of the divisor 0 is zero, which needs the residue theorem on a compact surface that Mathlib does not have"}
Let principal parts be given at finitely many points $p_1, \dots, p_k$ of $X$, by germs $r_1, \dots, r_k$. There is a meromorphic function on $X$ with these principal parts, and with no other poles, if and only if $\sum_i \operatorname{Res}_{p_i}(r_i \, \omega) = 0$ for each $\omega \in \Omega(X)$. It is unique up to an additive constant.
:::

::: proof
The family with the germs $r_i$ at $p_i$, and $0$ elsewhere, has the class $0$ in $H^1(0)$ exactly when such a function exists. The difference of two solutions is holomorphic on $X$, so it is constant.
:::

So $g$ linear conditions on the principal parts are necessary and sufficient. On $\mathbb{C}/\Lambda$ there is one, for $\omega = dz$: the sum of the residues of the functions $r_i$ in the coordinate $z$ is $0$.

## The first form

::: theorem thm:rroc-first-form (Riemann-Roch, first form) {lean="none: the proof uses that the first cohomology of the divisor 0 is zero, which needs the residue theorem on a compact surface that Mathlib does not have"}
Let $D$ be a divisor on a compact Riemann surface $X$ of genus $g$. Then $h^1(D)$ is finite, and
$$ l(D) - h^1(D) = \deg D + 1 - g . $$ {#eq:rroc-first-form}
:::

::: proof
For $D = 0$ we have $l(0) - h^1(0) = 1 - g$ by @prop:rroc-h1-zero. Let $D$ be any divisor, and let $E$ be the divisor with $E(p) = \max(D(p), 0)$. Then $0 \leq E$ and $D \leq E$. By @lem:rroc-add-point for $0 \leq E$, $h^1(E)$ is finite and @eq:rroc-first-form holds for $E$. By the same lemma for $D \leq E$, $h^1(D)$ is finite and @eq:rroc-first-form holds for $D$.
:::

Since $h^1(D) \geq 0$, Riemann's inequality @eq:rroc-riemann-inequality now holds for every divisor $D$, effective or not. The excess of $l(D)$ over $\deg D + 1 - g$ is $h^1(D)$. It counts obstructions. The next section computes it by differentials.

::: check chk:rroc-laurent-tails
1. Show that $H^1(D) = 0$ for each divisor $D$ on $\mathbb{P}^1$ with $\deg D \geq -1$.
2. On $\mathbb{C}/\Lambda$ let $r$ have the germ $1/z$ at $0$ and $0$ elsewhere. Show that its class in $H^1(0)$ is not $0$, but that its class in $H^1([0])$ is $0$.
3. Let $D \leq E$ and $h^1(D) = 0$. Show that $h^1(E) = 0$ and $l(E) - l(D) = \deg E - \deg D$.
:::
