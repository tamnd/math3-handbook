---
title: Cartan's formula
---

A rotation of the sphere moves a small cell to a cell of the same area. The flow that pushes each point up its meridian, toward the north pole, squeezes the cells. @fig:dfm-cartan shows both. Chapter 7 measured such changes by the Lie derivative: a tensor field is kept by a flow exactly when its Lie derivative is $0$ (@thm:tlie-invariance). For forms, the Lie derivative has a formula in $d$ and $i_X$, with no flow in it. This section proves that formula and uses it on the two flows of the figure.

::: figure fig:dfm-cartan {fig=g4-dfm-cartan width=1.0}
Two flows on $S^2$ and the area form $\omega$. (a) The rotation field $X = -y \, \partial_x + x \, \partial_y$ carries the cell of longitude in $[-0.3, 0.2]$ and latitude in $[0.1, 0.6]$ to the cell turned by the angle $1.2$. The two cells have the same area, and $\mathcal{L}_X \omega = 0$. (b) The gradient field $Y$ of the height $z$ moves each point up its meridian. Its flow carries the cell of longitude in $[0.4, 0.9]$ and latitude in $[-0.25, 0.25]$ on the equator to a cell toward the north pole at the time $t = 1.2$. The area shrinks: at a point of the equator the factor is $\operatorname{sech}^2 t$, which is $0.305$ at $t = 1.2$, and $\mathcal{L}_Y \omega = -2z \, \omega$.
:::

## The Lie derivative of a form

Let $X$ be a vector field on $M$ with the flow $\theta$. Chapter 7 defined the Lie derivative of a covariant tensor field $A$ by $(\mathcal{L}_X A)_p = \frac{d}{dt}\big|_{t=0} (\theta_t^* A)_p$ (@def:tlie-lie-derivative). For a $k$-form $\omega$, each $\theta_t^*\omega$ is a $k$-form by @def:dfm-pullback. The alternating tensors at $p$ form a subspace, and the derivative of a curve in a subspace stays in it. So $\mathcal{L}_X \omega$ is again a $k$-form. It has three rules, for forms $\alpha \in \Omega^k(M)$ and $\beta$.

1. $\mathcal{L}_X f = Xf$ for a function $f$.
2. $\mathcal{L}_X(\alpha \wedge \beta) = \mathcal{L}_X \alpha \wedge \beta + \alpha \wedge \mathcal{L}_X \beta$.
3. $\mathcal{L}_X(d\alpha) = d(\mathcal{L}_X \alpha)$.

Rule 1 is @eq:tlie-lie-function. For rule 2, $\theta_t^*(\alpha \wedge \beta) = \theta_t^*\alpha \wedge \theta_t^*\beta$ by rule 2 of @sec:dfm-pullback, and the wedge is bilinear, so the derivative in $t$ follows the product rule. For rule 3, $\theta_t^*(d\alpha) = d(\theta_t^*\alpha)$ by @thm:dfm-pullback-d. In a chart, the components of $\theta_t^*\alpha$ are smooth in $(t, x)$, so the derivative in $t$ at $0$ commutes with the partial derivatives in $x$ that make up $d$. Chapter 7 proved rule 3 on functions, $\mathcal{L}_X(df) = d(Xf)$ (@prop:tlie-lie-d).

These rules compute $\mathcal{L}_X$ in a chart. By rule 3, $\mathcal{L}_X(dx^i) = d(Xx^i) = dX^i$. By rules 1 and 2,
$$ \mathcal{L}_X\big( f \, dx^{i_1} \wedge \dots \wedge dx^{i_k} \big) = (Xf) \, dx^{i_1} \wedge \dots \wedge dx^{i_k} + \sum_{r=1}^k f \, dx^{i_1} \wedge \dots \wedge dX^{i_r} \wedge \dots \wedge dx^{i_k} . $$ {#eq:dfm-lie-coordinates}
This is step 3 of @alg:dfm-d.

## Cartan's formula

A second operator with the same three rules is built from $d$ and the interior product.

::: theorem thm:dfm-cartan (Cartan's formula)
For a vector field $X$ and a form $\omega$ on $M$,
$$ \mathcal{L}_X \omega = d(i_X \omega) + i_X(d\omega) . $$ {#eq:dfm-cartan}
:::

This identity is **Cartan's formula**. On a function $f$ it reads $\mathcal{L}_X f = i_X(df) = df(X) = Xf$, since $i_X f = 0$. On a $1$-form $\omega$ it reads $(\mathcal{L}_X \omega)(Y) = Y(\omega(X)) + d\omega(X, Y)$. With @eq:dfm-invariant-formula, this is $X(\omega(Y)) - \omega([X, Y])$, the formula @eq:tlie-lie-formula of Chapter 7 for $k = 1$.

::: proof
Let $P = d \, i_X + i_X \, d$. We show that $P$ has the three rules of $\mathcal{L}_X$. Rule 1 holds by the computation above. For rule 3, $d^2 = 0$ gives $P d\alpha = d \, i_X \, d\alpha = d P\alpha$. For rule 2, let $\alpha$ have the degree $k$. By @eq:dfm-interior-antiderivation and property 2 of @thm:dfm-exterior-derivative,
$$ d \, i_X(\alpha \wedge \beta) = d(i_X\alpha) \wedge \beta + (-1)^{k-1} i_X\alpha \wedge d\beta + (-1)^k d\alpha \wedge i_X\beta + \alpha \wedge d(i_X\beta) , $$
$$ i_X \, d(\alpha \wedge \beta) = i_X(d\alpha) \wedge \beta + (-1)^{k+1} d\alpha \wedge i_X\beta + (-1)^k i_X\alpha \wedge d\beta + \alpha \wedge i_X(d\beta) . $$
In the sum, the middle terms cancel in pairs, and $P(\alpha \wedge \beta) = P\alpha \wedge \beta + \alpha \wedge P\beta$.

Both $P$ and $\mathcal{L}_X$ are local, since $d$, $i_X$ and the flow near $p$ see only the form near $p$. Fix $p$ in a chart $(U, (x^i))$, where $\omega = \sum_I \omega_I \, dx^I$, and take a bump function $\psi$ that is $1$ near $p$ and supported in $U$, as in the proof of @thm:dfm-exterior-derivative. Near $p$, $\omega$ equals the global form $\tilde{\omega} = \sum_I (\psi \omega_I) \, d(\psi x^{i_1}) \wedge \dots \wedge d(\psi x^{i_k})$, a sum of terms of the shape below. For a form $f \, dg^1 \wedge \dots \wedge dg^k$ with global functions $f$ and $g^j$, rules 1 to 3 give $P$ and $\mathcal{L}_X$ the same value,
$$ (Xf) \, dg^1 \wedge \dots \wedge dg^k + \sum_{r=1}^{k} f \, dg^1 \wedge \dots \wedge d(Xg^r) \wedge \dots \wedge dg^k . $$
So $P\tilde{\omega} = \mathcal{L}_X \tilde{\omega}$, and by locality $(P\omega)_p = (\mathcal{L}_X \omega)_p$. So $P = \mathcal{L}_X$.
:::

The proof shows a pattern. An operator on $\Omega(M)$ that is local, follows a product rule and commutes with $d$ is fixed by its values on functions. The formula has three uses. It computes $\mathcal{L}_X$ with no flow. It shows that $\mathcal{L}_X \omega$ is exact when $\omega$ is closed. And it reduces questions about flows to questions about $d$, as in the rest of this section. The package checks @eq:dfm-cartan on $100$ random forms of the degrees $0$ to $4$ on $\mathbb{R}^4$ with random polynomial fields. There $\mathcal{L}_X$ comes from @eq:dfm-lie-coordinates, so the test compares two independent computations. The same test confirms rule 3.

## The rotation keeps the area form

Let $X = (-y, x, 0)$ be the rotation field of $S^2$ (@ex:vff-sphere-rotation), and $\omega$ the area form. On $\mathbb{R}^3$, @eq:dfm-interior-covectors gives
$$ i_X \Phi = -xz \, dx - yz \, dy + (x^2 + y^2) \, dz . $$
On the tangent spaces of $S^2$, $x \, dx + y \, dy + z \, dz = \frac12 d(x^2 + y^2 + z^2) = 0$. So $-z(x \, dx + y \, dy) = z^2 \, dz$ there, and
$$ i_X \omega = (x^2 + y^2 + z^2) \, dz = dz . $$ {#eq:dfm-rotation-interior}
Then Cartan's formula gives $\mathcal{L}_X \omega = d(dz) + i_X(d\omega) = 0$, since $d\omega = 0$ on a surface. By @thm:tlie-invariance the rotations keep $\omega$, as in panel (a) of @fig:dfm-cartan. In $\mathbb{R}^3$ the same holds for $\Phi$, but both terms of the formula contribute. The first term is $d(i_X \Phi) = 3x \, dx \wedge dz + 3y \, dy \wedge dz$. The second is $i_X(d\Phi) = 3 \, i_X \mathrm{vol} = -3x \, dx \wedge dz - 3y \, dy \wedge dz$, by @eq:dfm-d-phi. They cancel, and $\mathcal{L}_X \Phi = 0$, as the package confirms.

The gradient field $Y = e_3 - z \, p$ of the height $z$ (@prop:tlie-gradient-height) behaves differently. Its value $\omega(Y, w) = \det(p, e_3 - zp, w) = \det(p, e_3, w) = (p \times e_3) \cdot w$, so
$$ i_Y \omega = y \, dx - x \, dy , \qquad \mathcal{L}_Y \omega = d(y \, dx - x \, dy) = -2 \, dx \wedge dy = -2z \, \omega . $$ {#eq:dfm-gradient-lie}
For the last step, $dx \wedge dy(v, w) = e_3 \cdot (v \times w)$, and $v \times w = \omega(v, w) \, p$ for tangent vectors, so $dx \wedge dy = z \, \omega$ on $S^2$. The rate $-2z$ is negative on the northern half, where the flow squeezes the cells. A point that starts on the equator has $z(t) = \tanh t$ along the flow. The area near it shrinks by $\exp\big( -\int_0^t 2\tanh s \, ds \big) = \operatorname{sech}^2 t$, as panel (b) shows.

## Flows that keep the volume

On $\mathbb{R}^n$ let $\mathrm{vol} = dx^1 \wedge \dots \wedge dx^n$. For a vector field $X$, @eq:dfm-interior-covectors gives
$$ i_X \mathrm{vol} = \sum_{i=1}^n (-1)^{i-1} X^i \, dx^1 \wedge \dots \wedge \widehat{dx^i} \wedge \dots \wedge dx^n . $$

::: proposition prop:dfm-divergence-free (Divergence and volume)
For a vector field $X$ on an open set of $\mathbb{R}^n$, $\mathcal{L}_X \mathrm{vol} = (\operatorname{div} X) \, \mathrm{vol}$. So the flow of $X$ keeps the volume form if and only if $\operatorname{div} X = 0$.
:::

::: proof
By Cartan's formula and $d \, \mathrm{vol} = 0$, $\mathcal{L}_X \mathrm{vol} = d(i_X \mathrm{vol})$. In $d\big( X^i \, dx^1 \wedge \dots \wedge \widehat{dx^i} \wedge \dots \wedge dx^n \big)$ only the term $\partial_i X^i \, dx^i$ of $dX^i$ survives. Moving $dx^i$ to its place costs $i - 1$ swaps, which cancels the sign $(-1)^{i-1}$. So $d(i_X \mathrm{vol}) = \sum_i \partial_i X^i \, \mathrm{vol}$. The second claim is @thm:tlie-invariance.
:::

On $\mathbb{R}^3$, $i_X \mathrm{vol}$ is the flux form $\Phi_X$, and the proposition is the third formula of @prop:dfm-grad-curl-div. The field $G = (yz, x^2 z, xy)$ has $\operatorname{div} G = 0$, and the package confirms $\mathcal{L}_G \mathrm{vol} = 0$ from @eq:dfm-lie-coordinates. For a random polynomial field it confirms $\mathcal{L}_X \mathrm{vol} = (\operatorname{div} X) \, \mathrm{vol}$. The flow of a field without divergence moves a region to a region of the same volume. N2 read $\operatorname{div} X$ as the rate at which the flow spreads out, and the proposition makes that reading exact.

::: check chk:dfm-cartan
1. Use Cartan's formula to compute $\mathcal{L}_X(dx \wedge dy)$ on $\mathbb{R}^2$ for $X = x \, \partial_x$. Check it against the flow $\theta_t(x, y) = (e^t x, y)$.
2. Does the flow of $X = (x, -y, 0)$ keep the volume of $\mathbb{R}^3$? And the flow of $(x, y, z)$?
3. Show that $\mathcal{L}_X \omega$ is exact when $\omega$ is closed.
:::
