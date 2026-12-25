---
title: Intersections as integrals
---

G4 computes the degree of a map by an integral. The same is possible for each intersection number. We replace a submanifold by a closed form that lives near it.

## A form on the tube

Let $S$ be a compact submanifold of $M$, both without boundary, of codimension $k$ and with an oriented normal bundle $\nu$. As in Chapter 2, $M$ lies in some $\mathbb{R}^K$, and $\nu_z$ is the orthogonal complement of $T_zS$ in $T_zM$. For a curve $S$ in a surface we take the form $\rho(v) \, dv$ along each normal direction $v$, where $\rho \geq 0$ is a bump function with integral $1$. @fig:oint-thom-form shows it. For $k = 1$ this form is closed, since $v$ is a function on the whole tube. If $k \geq 2$, the normal spaces can turn, and there are no global coordinates $v^1, \dots, v^k$. Then the construction needs one more idea.

::: figure fig:oint-thom-form {fig=g9-oint-thom-form width=0.95}
(a) The tube of a closed curve $S$ in a surface, with some fibres. The form is large near $S$ and $0$ near the edge of the tube. (b) The form along one fibre $D_z$ of radius $c$ is $\rho(v) \, dv$, and the area under $\rho$ is $1$.
:::

::: lemma lem:oint-thom-form (Thom form) {lean="none: Mathlib has no differential forms on manifolds and no tubular neighbourhoods"}
Let $S$ and $\nu$ be as above, with $k \geq 1$, and let $c > 0$. There is a closed $k$-form $\tau$ on the total space of $\nu$ that is $0$ at all $v \in \nu$ with $|v| \geq c$, and
$$ \int_{\nu_z} \tau = 1 \qquad \text{for each } z \in S . $$ {#eq:oint-thom-fibre}
:::

::: proof
*The construction.* Let $\nu_z'$ be the orthogonal complement of $\nu_z$ in $\mathbb{R}^K$, let $l = K - k$, and orient it by $\nu_z \oplus \nu'_z = \mathbb{R}^K$. Let $\Omega = \rho \, dy^1 \wedge \dots \wedge dy^K$ be a form on $\mathbb{R}^K$ with integral $1$ and $\rho(y) = 0$ for $|y| \geq c$. Let $P$ be the manifold of all $(z, v, w)$ with $z \in S$, $v \in \nu_z$ and $w \in \nu'_z$, and let $\alpha$ be the pullback of $\Omega$ under $(z, v, w) \mapsto v + w$. It is closed. At $(z, v) \in \nu$ and for $X_1, \dots, X_k \in T_{(z, v)}\nu$ let
$$ \tau(X_1, \dots, X_k) = \int_{w \in \nu'_z} \alpha(\tilde{X}_1, \dots, \tilde{X}_k, \cdot) , $$ {#eq:oint-fibre-integral}
where $\tilde{X}_i$ is a tangent vector of $P$ at $(z, v, w)$ that projects to $X_i$. Another choice of $\tilde{X}_i$ changes it by a vector tangent to $\nu'_z$. This has no effect: then $\alpha$ is applied to $l$ vectors that span $\nu_z'$ and to one more vector of $\nu'_z$.

*It is closed.* Over a small open set of $S$ choose a frame of $\nu'$. So $P$ is locally $Q \times \mathbb{R}^l$ with $Q \subseteq \nu$ open and with coordinates $w^1, \dots, w^l$ of the fibre. We have $\alpha = \beta_w \wedge dw^1 \wedge \dots \wedge dw^l + \gamma$, where $\beta_w$ is a $k$-form on $Q$ that depends on $w$, and each term of $\gamma$ has fewer than $l$ factors $dw^i$. Then $\tau = \int \beta_w \, dw$. In $d\alpha = 0$ look at the terms with all $l$ factors $dw^i$. They are $d_Q \beta_w \wedge dw^1 \wedge \dots \wedge dw^l$ and terms from $d\gamma$, whose coefficients are derivatives $\partial/\partial w^i$ of functions with compact support in $w$. The integrals of these derivatives over $\mathbb{R}^l$ are $0$. So $d\tau = \int d_Q \beta_w \, dw = 0$.

*The other properties.* We have $|v + w|^2 = |v|^2 + |w|^2$, so $\alpha = 0$ if $|v| \geq c$. By the theorem of Fubini and the order $\nu_z \oplus \nu'_z$, the integral of $\tau$ over $\nu_z$ is the integral of $\Omega$ over $\mathbb{R}^K$, which is $1$.
:::

Such a form is a **Thom form** of $\nu$. By @lem:trnv-compact-tube there is, for small $c$, a diffeomorphism $e$ from the vectors of length less than $c$ onto a tube around $S$ in $M$. Choose $\tau$ with $\tau = 0$ for $|v| \geq c'$, where $c' < c$. Then
$$ \eta_S = (e^{-1})^* \tau \text{ on the tube}, \qquad \eta_S = 0 \text{ outside} $$ {#eq:oint-dual-form}
is a smooth closed $k$-form on $M$. It is a **dual form of a submanifold**, here of $S$. If $k = 0$, then $S$ is open and closed, and $\eta_S$ is the function that is $\pm 1$ on $S$ and $0$ elsewhere, with the signs of the orientation of $\nu$.

::: proposition prop:oint-dual-form (The dual form of a submanifold) {lean="none: Mathlib has no integration of differential forms on manifolds"}
Let $M$ be an oriented manifold and $S \subseteq M$ a compact oriented submanifold of dimension $s$, both without boundary. Let $\nu$ have the orientation $\nu \oplus TS = TM$. Then for each closed $s$-form $\omega$ on $M$
$$ \int_S \omega = \int_M \eta_S \wedge \omega . $$ {#eq:oint-dual-rule}
If $M$ is compact and connected, this rule determines the class of $\eta_S$ in $H^k(M)$.
:::

::: proof
Let $k \geq 1$. The case $k = 0$ is clear. Orient the total space of $\nu$ with the fibre first. Since $de$ is the identity on $\nu_z \oplus T_zS$ at the zero section, $e$ preserves the orientation there, and by continuity on each fibre disc. So the right side is $\int_\nu \tau \wedge e^*\omega$. Let $\pi \colon \nu \to S$ be the projection. The maps $v \mapsto rv$ for $r \in [0, 1]$ are a homotopy from $\pi$, followed by the zero section, to the identity. So by the proof of @thm:drc-homotopy-invariance $e^*\omega - \pi^*(\omega|_S) = d\beta$ for a form $\beta$ on the vectors of length less than $c$. Now $\tau \wedge d\beta = (-1)^k d(\tau \wedge \beta)$, and $\tau \wedge \beta$ has compact support. So by @thm:stk-stokes the integral of $\tau \wedge d\beta$ is $0$. In a local product with the fibre first, only the part of $\tau$ with all $k$ fibre directions counts in $\tau \wedge \pi^*(\omega|_S)$. By Fubini and @eq:oint-thom-fibre
$$ \int_\nu \tau \wedge \pi^*(\omega|_S) = \int_S \Bigl( \int_{\nu_z} \tau \Bigr) \omega = \int_S \omega . $$
The last claim follows since the pairing @eq:drc-poincare-pairing is nondegenerate.
:::

*Other books.* Bott and Tu [@bott1982, Sections 5 and 6] use $\int_S \omega = \int_M \omega \wedge \eta'$ and put the fibre last. Since $\omega$ and $\eta_S$ have the degrees $s$ and $k$, this gives $\eta' = (-1)^{ks} \eta_S$.

::: example ex:oint-torus-forms (The torus)
On $T^2$ let $S_{(a, b)}$ be a closed curve of the class $(a, b)$ with $\gcd(a, b) = 1$. Then $\int_S dx = a$ and $\int_S dy = b$. The form $b \, dx - a \, dy$ satisfies the rule @eq:oint-dual-rule:
$$ \int_{T^2} (b \, dx - a \, dy) \wedge dx = a , \qquad \int_{T^2} (b \, dx - a \, dy) \wedge dy = b . $$
So it is in the class of $\eta_S$, although it does not live near $S$. For two classes
$$ \int_{T^2} (b \, dx - a \, dy) \wedge (d \, dx - c \, dy) = ad - bc . $$
This is the intersection number @eq:oint-torus. The next theorem says that this is no accident.
:::

## The intersection number as an integral

::: theorem thm:oint-intersection-form (Intersection numbers as integrals) {lean="none: Mathlib has no integration of differential forms on manifolds"}
Let $M$ be an oriented manifold and $T \subseteq M$ a compact oriented submanifold of codimension $k \geq 1$, both without boundary.

1. If $X$ is a compact oriented manifold of dimension $k$ without boundary and $f \colon X \to M$ is smooth, then $I(f, T) = \int_X f^* \eta_T$.
2. If $S \subseteq M$ is a compact oriented submanifold of dimension $k$ without boundary, then
$$ S \cdot T = \int_S \eta_T = \int_M \eta_S \wedge \eta_T . $$ {#eq:oint-intersection-form}
:::

::: proof
Part 2 follows from part 1 for the inclusion of $S$ and from @prop:oint-dual-form for $\omega = \eta_T$. In part 1 both sides depend only on the homotopy class of $f$: the right side by @thm:drc-homotopy-invariance and Stokes. So let $f \pitchfork T$ and $f^{-1}(T) = \{x_1, \dots, x_m\}$.

*We may take a thin tube.* For $r \in (0, 1]$ let $\tau_r$ be the pullback of $\tau$ under $v \mapsto v/r$. It is a Thom form that is $0$ for $|v| \geq rc'$. The maps $v \mapsto tv$ for $1 \leq t \leq 1/r$ are a homotopy, and the pullbacks of $\tau$ under them are $0$ for $|v| \geq c'$. So $\tau_r - \tau = d\beta$, where $\beta$ is $0$ for $|v| \geq c'$ too. Hence the class of $\eta_T$, and the integral of $f^*\eta_T$, do not depend on $r$.

*Near one point.* Let $z = f(x_i)$. Over a neighbourhood $O$ of $z$ in $T$ that is diffeomorphic to a ball, choose a positive orthonormal frame of $\nu$. So near $x_i$ the map $e^{-1} \circ f$ is a pair $(b, a)$ with $b(x) \in O$ and $a(x) \in \mathbb{R}^k$. Since $f \pitchfork T$, the derivative of $a$ at $x_i$ is invertible, and by the definition of the preimage orientation the sign of its determinant is $\operatorname{sign}(x_i)$. So $a$ is a diffeomorphism from a small neighbourhood $B_i$ of $x_i$ onto a ball around $\mathbf{0}$. The sets $B_i$ are disjoint. For small $r$ the ball of radius $rc'$ lies in $a(B_i)$ for each $i$, and $f$ maps the compact set $X \setminus \bigcup_i B_i$ outside the tube of radius $rc'$. So $\int_X f^*\eta_T$ is the sum of the integrals over the $B_i$.

*The value.* Contract $O$ to $z$ and leave $a$ unchanged. This is a homotopy from $(b, a)$ to $(z, a)$ on $B_i$. The pullback of $\tau_r$ is $0$ for $|a(x)| \geq rc'$ during the whole homotopy, so by Stokes the integral does not change. At the end it is the integral of $a^*(\tau_r|_{\nu_z})$. By @eq:oint-thom-fibre and since $a$ is a diffeomorphism, it is $\operatorname{sign}(x_i)$.
:::

So the wedge product of forms is the algebra behind intersections, and it corresponds to the cup product in cohomology (@thm:drc-de-rham). If $M$ is compact, then $S \cdot T$ depends only on the classes of $\eta_S$ and $\eta_T$.

## The Euler number of a bundle

Let $\pi \colon E \to S$ be an oriented vector bundle of rank $k$ over a compact oriented manifold $S$ of the same dimension $k$, without boundary. The zero section is a copy of $S$ in the manifold $E$ of dimension $2k$.

::: definition def:oint-euler-number (Euler number) {lean="none: Mathlib has no intersection numbers of submanifolds"}
Orient the total space $E$ with the fibre first and then the base. The **Euler number of a vector bundle**, here of $E$, is the self-intersection of the zero section,
$$ e(E) = S \cdot S \quad \text{in } E . $$ {#eq:oint-euler-number}
:::

A section $\sigma$ is homotopic to the zero section by $t\sigma$. So $e(E) = I(\sigma, S)$. Let $\sigma$ have nondegenerate zeros only, and let $A$ be the derivative of $\sigma$ at a zero $p$ in positive frames, as a map $T_pS \to E_p$. The sign of $p$ is that of
$$ \det \begin{pmatrix} A & 0 \\ I & I \end{pmatrix} = \det A , \qquad \text{so} \qquad e(E) = \sum_{\sigma(p) = 0} \operatorname{sign} \det A_p . $$ {#eq:oint-euler-zeros}
A bundle with $e(E) \neq 0$ has no section without zeros. If the base comes first in the orientation of $E$, the number changes by the factor $(-1)^{k^2}$. This makes no difference, since for odd $k$ the number is $0$ by part 4 of @prop:oint-symmetry. A new orientation of the fibres or of $S$ changes the sign of $e(E)$. For the tangent bundle $E = TS$ both change together, so $e(TS)$ does not depend on the orientation. By @eq:oint-euler-zeros it is the sum of the indices of a field on $S$. If $S$ is a submanifold of an oriented manifold of dimension $2k$, the tube gives $S \cdot S = e(\nu_S)$.

::: example ex:oint-clutching (Bundles over the sphere)
Let $E_{R_m}$ be the bundle over $S^2$ of @def:vbd-clutching with the clutching function $R_m(\theta)$, the rotation by $m\theta$. Its transition matrices have positive determinants, so the two trivializations orient it. Let $S^2$ have the orientation as the boundary of the ball. The chart $\varphi_S$, the projection from the south pole, then preserves the orientation, and $\varphi_N$ reverses it.

Take the constant section $\mathbf{e}_1$ over the disc $|\varphi_N| \leq 1$, the lower half of the sphere. On the equator the other trivialization shows this section as $R_m(\theta)\mathbf{e}_1$, which is the complex number $e^{im\theta}$. Both charts have the same angle $\theta$ there. Let $v = \varphi_S(p)$, as a complex number. For $m \geq 0$ the function $v^m$, and for $m < 0$ the function $\bar{v}^{|m|}$, continues the section over the disc $|v| \leq 1$. For $m = 0$ there is no zero, and the number is $0$. For $m \neq 0$ the only zero is the north pole, and it has the degree $m$ on a small circle. If we split it into nondegenerate zeros, @lem:oint-direction gives
$$ e(E_{R_m}) = m . $$ {#eq:oint-clutching}
*The tangent bundle.* By @eq:vbd-ts2-clutching its coordinate frames are glued by a matrix with determinant $-1$, since $\varphi_N$ reverses the orientation. Reflect the second frame vector of $\varphi_N$. This multiplies the second column by $-1$, and the result is $-R_2(\theta)$, the rotation by $2\theta + \pi$. It has the winding number $2$, so $e(TS^2) = 2$. This is the sum of the indices of the height field.
:::

In $\mathbb{C}P^2$ the line $L$ has $L \cdot L = 1$, so its normal bundle has the Euler number $1$. It is the bundle $E_{R_1}$ up to isomorphism: the tube of $L$ is not a product, although $L$ is a sphere.

::: check chk:oint-duality
1. Let $S$ be a point in an oriented manifold $M$ of dimension $n$. What does @eq:oint-dual-rule say about $\eta_S$?
2. Let $S = S^1 \times \{q\}$ in $S^1 \times S^2$, and let $T = \{p\} \times S^2$. Give closed forms in the classes of $\eta_S$ and $\eta_T$, and compute $S \cdot T$ up to the sign.
3. Which bundles $E_{R_m}$ have a section without zeros?
:::
