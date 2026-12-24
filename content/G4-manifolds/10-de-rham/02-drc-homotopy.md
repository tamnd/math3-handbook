---
title: Homotopy invariance and the Poincaré lemma
---

In the punctured plane, a loop that goes once around the origin can be moved to the unit circle without crossing the origin. The integral of a closed $1$-form does not change in the move, since the loops bound a ribbon on which Stokes's theorem applies (@exr:df-annulus). @fig:drc-homotopy shows two such loops and the ribbon between them. This section proves the general statement: smoothly homotopic maps induce the same maps on de Rham cohomology.

::: figure fig:drc-homotopy {fig=g4-drc-homotopy width=1.0}
A homotopy in the punctured plane. (a) The unit circle and a second loop that goes once around the origin, joined by a smooth homotopy $H(\cdot, t)$, drawn at five times $t$. (b) The cylinder $S^1 \times [0, 1]$, on which $H$ is defined, with its two boundary circles. The pullback $H^*\omega$ of a closed $1$-form is closed on the cylinder, and Stokes's theorem gives the same integral over the two circles.
:::

## The homotopy operator

Let $M$ be a manifold, and let $i_t \colon M \to M \times \mathbb{R}$ be the map $i_t(p) = (p, t)$. Let $\partial_t$ be the vector field on $M \times \mathbb{R}$ along the factor $\mathbb{R}$. Its flow is $\theta_s(p, t) = (p, t + s)$, and $i_{t+s} = \theta_s \circ i_t$.

::: definition def:drc-homotopy-operator (Homotopy operator) {lean="none: this library has no homotopy operator yet"}
The **homotopy operator** of $M$ is the linear map $K \colon \Omega^k(M \times \mathbb{R}) \to \Omega^{k-1}(M)$, for $k \ge 1$, given by
$$ K\omega = \int_0^1 i_t^* \big( i_{\partial_t} \omega \big) \, dt . $$ {#eq:drc-homotopy-operator}
For $k = 0$ we put $K\omega = 0$.
:::

The integral is taken pointwise: at $p \in M$ and for tangent vectors $v_1, \dots, v_{k-1}$, the value of $K\omega$ is $\int_0^1 \omega_{(p, t)}(\partial_t, v_1, \dots, v_{k-1}) \, dt$. The integrand is smooth in $(p, t)$, so $K\omega$ is a smooth form. In local coordinates $x$ on $M$, write $\omega = \sum_I a_I \, dx^I + \sum_J b_J \, dt \wedge dx^J$. Then $K\omega = \sum_J \big( \int_0^1 b_J(x, t) \, dt \big) dx^J$.

::: lemma lem:drc-homotopy-formula (The homotopy formula) {lean="none: the statement uses the exterior derivative on a manifold, which this library has not defined yet"}
For each $k$-form $\omega$ on $M \times \mathbb{R}$,
$$ i_1^*\omega - i_0^*\omega = d(K\omega) + K(d\omega) . $$ {#eq:drc-homotopy-formula}
:::

::: proof
By $i_{t+s} = \theta_s \circ i_t$ we have $i_{t+s}^*\omega = i_t^*(\theta_s^*\omega)$. Differentiate at $s = 0$. The derivative of $\theta_s^*\omega$ at $s = 0$ is the Lie derivative $\mathcal{L}_{\partial_t}\omega$ (@def:tlie-lie-derivative), so $\frac{d}{dt} i_t^*\omega = i_t^*(\mathcal{L}_{\partial_t}\omega)$. Cartan's formula @eq:dfm-cartan gives
$$ \frac{d}{dt} i_t^*\omega = i_t^* \, d(i_{\partial_t}\omega) + i_t^* \, i_{\partial_t}(d\omega) = d\big( i_t^* i_{\partial_t}\omega \big) + i_t^* i_{\partial_t}(d\omega) . $$
Integrate from $t = 0$ to $t = 1$. The integral of the left side is $i_1^*\omega - i_0^*\omega$, by the fundamental theorem of calculus at each point. On the right, $d$ commutes with the integral in $t$, since in coordinates $d$ differentiates the coefficients in $x$, and we may differentiate under the integral sign. This gives @eq:drc-homotopy-formula.
:::

## Homotopy invariance

Recall that a smooth homotopy from $F$ to $G$ is a smooth map $H \colon M \times \mathbb{R} \to N$ with $H \circ i_0 = F$ and $H \circ i_1 = G$ (@def:pou-smooth-homotopy).

::: theorem thm:drc-homotopy-invariance (Homotopy invariance) {lean="none: the statement uses de Rham cohomology, which Mathlib does not have"}
Let $F, G \colon M \to N$ be smoothly homotopic. Then $F^* = G^*$ as maps $H^k(N) \to H^k(M)$, for each $k$.
:::

::: proof
Let $H$ be a smooth homotopy from $F$ to $G$, and let $\omega$ be a closed $k$-form on $N$. Then $H^*\omega$ is closed on $M \times \mathbb{R}$. By @eq:drc-homotopy-formula,
$$ G^*\omega - F^*\omega = i_1^* H^*\omega - i_0^* H^*\omega = d\big( K H^*\omega \big) + K\big( H^* d\omega \big) = d\big( K H^*\omega \big) . $$
So $G^*\omega$ and $F^*\omega$ are cohomologous.
:::

The theorem is the **homotopy invariance** of de Rham cohomology. A smooth map $F \colon M \to N$ is a homotopy equivalence if there is a smooth map $G \colon N \to M$ with $G \circ F$ smoothly homotopic to $\mathrm{id}_M$ and $F \circ G$ smoothly homotopic to $\mathrm{id}_N$. Then $F^* \circ G^* = \mathrm{id}$ and $G^* \circ F^* = \mathrm{id}$, so $F^*$ is an isomorphism in each degree. Homotopy equivalent manifolds have isomorphic de Rham groups, even when their dimensions differ.

::: example ex:drc-punctured (The punctured space)
Let $\iota \colon S^{n-1} \to \mathbb{R}^n \setminus \{0\}$ be the inclusion and $r(x) = x/|x|$. Then $r \circ \iota = \mathrm{id}$, and $\iota \circ r$ is smoothly homotopic to the identity by $H(x, t) = (1 - h(t)) \, x/|x| + h(t) \, x$, with the step $h$ of @eq:pou-step. It is never $0$, since $h(t) \in [0, 1]$ makes it a positive multiple of $x$. So
$$ H^k(\mathbb{R}^n \setminus \{0\}) \cong H^k(S^{n-1}) \quad \text{for each } k . $$ {#eq:drc-punctured}
For $n = 2$, $H^1(\mathbb{R}^2 \setminus \{0\}) \cong H^1(S^1) \cong \mathbb{R}$, spanned by the class of the angle form. The annulus $1 < |x| < 2$ of @exr:df-annulus has the same groups, by the same homotopy.
:::

## The Poincaré lemma

A set $U \subseteq \mathbb{R}^n$ is star-shaped with respect to $0$ if $tx \in U$ for each $x \in U$ and each $t \in [0, 1]$. A ball about $0$, a convex set that contains $0$, and a cone with vertex $0$ are star-shaped. The annulus is not. @fig:drc-star shows the rays along which the homotopy operator integrates.

::: figure fig:drc-star {fig=g4-drc-star width=1.0}
The Poincaré lemma. (a) A star-shaped open set of $\mathbb{R}^2$ that is not convex, with the segments from the centre $0$ to several points. The primitive $f(x) = \int_0^1 \omega_{tx}(x) \, dt$ of a closed $1$-form integrates along these segments. (b) The annulus is not star-shaped: the segment from $0$ to a point does not lie in the set, and the angle form on it has no primitive.
:::

::: theorem thm:drc-poincare-lemma (Poincaré lemma) {lean="none: the statement uses de Rham cohomology, which Mathlib does not have"}
Let $U \subseteq \mathbb{R}^n$ be an open set that is star-shaped with respect to $0$. Then $H^0(U) \cong \mathbb{R}$ and $H^k(U) = 0$ for $k \ge 1$.
:::

::: proof
Let $h$ be the smooth step of @eq:pou-step, with $h(t) = 0$ for $t \le 0$, $h(t) = 1$ for $t \ge 1$ and values in $[0, 1]$. The map $H(x, t) = h(t) \, x$ sends $U \times \mathbb{R}$ into $U$, since $U$ is star-shaped. It is a smooth homotopy from the constant map $c(x) = 0$ to the identity. The map $c$ factors through the one-point manifold $\{0\}$, and a point has no forms of positive degree. So $c^*\omega = 0$ for each $k$-form $\omega$ with $k \ge 1$. By @thm:drc-homotopy-invariance, each closed $k$-form $\omega$ on $U$ with $k \ge 1$ satisfies $[\omega] = \mathrm{id}^*[\omega] = c^*[\omega] = 0$. In degree $0$, $U$ is connected, since it is a union of segments through $0$, and @prop:drc-h0 applies.
:::

The proof gives an explicit primitive, $\omega = d(KH^*\omega)$. For a closed $1$-form $\omega = \sum_i a_i \, dx^i$ we have $H^*\omega = \sum_i a_i(h(t)x) \big( h(t) \, dx^i + h'(t) \, x^i \, dt \big)$, and the substitution $s = h(t)$ gives
$$ KH^*\omega = \int_0^1 \sum_{i=1}^n a_i(h(t) x) \, x^i \, h'(t) \, dt = \int_0^1 \sum_{i=1}^n a_i(s x) \, x^i \, ds . $$ {#eq:drc-ray-primitive}
This is the line integral of $\omega$ along the segment from $0$ to $x$. The same substitution in each degree $k$ turns $KH^*\omega$ into the cone operator of N2. So @thm:drc-poincare-lemma proves @thm:poincare-lemma-forms of N2, which N2 stated without a proof. Each point of a manifold has a chart onto a ball, so each closed form of positive degree is exact near each point. The de Rham groups measure the failure to glue the local primitives.

::: check chk:drc-homotopy
1. Find $H^k(\mathbb{R}^n)$ for each $k$, and $H^k$ of an open ball.
2. Show that $\mathbb{R}^3 \setminus \{0\}$ and $S^2$ have the same de Rham groups. Which form on $\mathbb{R}^3 \setminus \{0\}$ restricts to the area form of $S^2$?
3. Compute $K$ of the $2$-form $\omega = t \, dt \wedge dx$ on $\mathbb{R} \times \mathbb{R}$, with $M = \mathbb{R}$ and the coordinate $x$.
:::
