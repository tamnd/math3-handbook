---
title: The de Rham groups
---

On the punctured plane, the angle form $d\theta = (x \, dy - y \, dx)/(x^2 + y^2)$ is closed. It is not exact, since its integral around the unit circle is $2\pi$ and not $0$ (@eq:stk-angle-integral). On $\mathbb{R}^2$ each closed $1$-form is exact (@thm:poincare-lemma-forms). So the gap between closed and exact forms sees the hole at the origin. This section measures the gap by a vector space.

## Closed forms modulo exact forms

Let $M$ be a manifold of dimension $n$. The exterior derivative $d \colon \Omega^k(M) \to \Omega^{k+1}(M)$ is linear. Its kernel is the space $Z^k(M)$ of the closed $k$-forms (@def:dfm-closed), and its image in degree $k$ is the space $B^k(M)$ of the exact $k$-forms (@def:dfm-exact). Since $d \circ d = 0$ (@thm:dfm-dd-zero), each exact form is closed, and $B^k(M) \subseteq Z^k(M)$. We put $\Omega^{-1}(M) = 0$, so $B^0(M) = 0$.

::: definition def:drc-de-rham-group (De Rham group) {lean="none: Mathlib has no de Rham cohomology"}
The **de Rham cohomology** group of degree $k$ of $M$ is the quotient vector space
$$ H^k(M) = \frac{Z^k(M)}{B^k(M)} = \frac{\ker \big( d \colon \Omega^k(M) \to \Omega^{k+1}(M) \big)}{\operatorname{im} \big( d \colon \Omega^{k-1}(M) \to \Omega^k(M) \big)} . $$ {#eq:drc-de-rham-group}
The coset $[\omega] = \omega + B^k(M)$ of a closed form $\omega$ is its **cohomology class**. Two closed forms are cohomologous when they have the same class, that is, when their difference is exact.
:::

Some books write $H^k_{\mathrm{dR}}(M)$. The quotient is the one of @def:quo-quotient-space in A2. A closed form is exact if and only if its class is $0$. For $k > n$ there are no forms of degree $k$ other than $0$, since $\Lambda^k(T_p^*M) = 0$. So $H^k(M) = 0$ for $k > n$, and also for $k < 0$.

::: example ex:drc-line (The real line)
On $M = \mathbb{R}$ each $1$-form is $g(t) \, dt$, and $d$ of it is a $2$-form on a $1$-manifold, which is $0$. So each $1$-form is closed. Each one is also exact: $g \, dt = df$ for $f(t) = \int_0^t g(s) \, ds$. So $H^1(\mathbb{R}) = 0$. A closed $0$-form is a function $f$ with $f' = 0$, a constant. So $H^0(\mathbb{R}) \cong \mathbb{R}$.
:::

The same argument on the disjoint union of two lines gives two constants, one on each line. In degree $0$ the de Rham group counts the pieces of $M$.

::: proposition prop:drc-h0 (Degree zero) {lean="none: the statement uses de Rham cohomology, which Mathlib does not have"}
$H^0(M)$ is the space of the locally constant functions on $M$. If $M$ has $m$ components, with $m$ finite, then $H^0(M) \cong \mathbb{R}^m$.
:::

::: proof
Since $B^0(M) = 0$, $H^0(M) = Z^0(M)$ is the space of the smooth functions with $df = 0$. In a chart, $df = 0$ says that each partial derivative of $f$ is $0$. On a ball in the chart, $f$ is then constant by the mean value theorem. So $f$ is locally constant. Conversely each locally constant function is smooth with $df = 0$. A locally constant function is constant on each connected set. The components of $M$ are open, since $M$ is locally connected. So the map that sends $f$ to its values on the $m$ components is an isomorphism onto $\mathbb{R}^m$.
:::

@exr:drc-lean proves the main step in Lean, for an open connected set of $\mathbb{R}$.

## Products of classes

The wedge product of forms passes to classes. Let $\omega$ be a closed $k$-form and $\eta$ a closed $l$-form. Then $d(\omega \wedge \eta) = d\omega \wedge \eta + (-1)^k \omega \wedge d\eta = 0$. If $\eta = d\sigma$ is exact, then $\omega \wedge \eta = (-1)^k d(\omega \wedge \sigma)$ is exact, and the same holds with the roles of $\omega$ and $\eta$ reversed. So
$$ [\omega] \wedge [\eta] = [\omega \wedge \eta] $$ {#eq:drc-wedge}
is well defined. The direct sum $H^*(M) = \bigoplus_{k=0}^n H^k(M)$ is a ring with this product, and $[\eta] \wedge [\omega] = (-1)^{kl} [\omega] \wedge [\eta]$. On the torus $T^2$ with the angles $\theta$ and $\varphi$, $[d\theta] \wedge [d\varphi] = [d\theta \wedge d\varphi]$, and @sec:drc-spheres-tori shows that this class is not $0$.

## Induced maps

Let $F \colon M \to N$ be a smooth map. The pullback commutes with $d$ (@thm:dfm-pullback-d). So $F^*$ maps closed forms to closed forms and exact forms to exact forms: $F^*(d\eta) = d(F^*\eta)$.

::: definition def:drc-induced-map (Induced map) {lean="none: the definition uses de Rham cohomology, which Mathlib does not have"}
The **induced map** of a smooth map $F \colon M \to N$ in degree $k$ is the linear map
$$ F^* \colon H^k(N) \to H^k(M), \qquad F^*[\omega] = [F^*\omega] . $$ {#eq:drc-induced-map}
:::

Since $(G \circ F)^* = F^* \circ G^*$ on forms, the same holds on classes, and $\mathrm{id}^* = \mathrm{id}$. If $F$ is a diffeomorphism, $F^*$ has the inverse $(F^{-1})^*$. So diffeomorphic manifolds have isomorphic de Rham groups in each degree. The induced map also respects the product @eq:drc-wedge, since $F^*(\omega \wedge \eta) = F^*\omega \wedge F^*\eta$.

## The circle

Chapter 8 found all the closed forms of the circle. Each $1$-form $\eta$ on $S^1$ is $c \, d\theta + df$, with $c = \frac{1}{2\pi} \int_{S^1} \eta$ (@prop:dfm-angle-form). In the language of this section this is the first de Rham group of positive degree that we compute.

::: proposition prop:drc-circle (The circle) {lean="none: the statement uses de Rham cohomology, which Mathlib does not have"}
The integral gives an isomorphism
$$ H^1(S^1) \to \mathbb{R}, \qquad [\eta] \mapsto \int_{S^1} \eta , $$ {#eq:drc-circle}
and $H^1(S^1)$ is spanned by $[d\theta]$. Also $H^0(S^1) \cong \mathbb{R}$, and $H^k(S^1) = 0$ for $k \ge 2$.
:::

::: proof
Each $1$-form on $S^1$ is closed. The integral of an exact form $df$ over $S^1$ is $0$ (@prop:stk-exact-zero), so the map @eq:drc-circle is well defined. It is linear, and it is onto since $\int_{S^1} d\theta = 2\pi$. If $\int_{S^1} \eta = 0$, then $c = 0$ in @eq:dfm-circle-forms and $\eta = df$ is exact. So the map is one to one. The other degrees follow from @prop:drc-h0 and from $\dim S^1 = 1$.
:::

The proof has two parts, and the general theory repeats them. Stokes's theorem shows that a closed form with a nonzero integral is not exact. A construction shows that a closed form with the integral $0$ is exact. Here the construction was a primitive along the circle; in general it is the homotopy operator of @sec:drc-homotopy and the Mayer-Vietoris sequence of @sec:drc-mayer-vietoris.

::: check chk:drc-definition
1. Find $H^0$ and $H^1$ of the disjoint union of $\mathbb{R}$ and $S^1$.
2. Let $\omega = d\theta$ and $\eta = d\theta + d(\cos\theta)$ on $S^1$. Are $\omega$ and $\eta$ cohomologous? What is $[\omega] \wedge [\eta]$?
3. Let $F \colon S^1 \to S^1$ be $F(\theta) = 3\theta$ in the angle. Find $F^*[d\theta]$ as a multiple of $[d\theta]$.
:::
