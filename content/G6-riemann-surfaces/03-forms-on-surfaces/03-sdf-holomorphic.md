---
title: Holomorphic and meromorphic differentials
---

This section defines the differentials of Section 3.1 and their orders in general. It then writes down $g$ linearly independent ones without poles on a hyperelliptic surface of genus $g$ and on a smooth plane curve.

## Definitions

::: definition def:sdf-holomorphic-differential (Holomorphic differential)
A **holomorphic differential** on a Riemann surface $X$ is a form $\omega$ of type $(1, 0)$ that is $f(z) \, dz$ with $f$ holomorphic in each chart $z$. The complex vector space of the holomorphic differentials on $X$ is written $\Omega(X)$.
:::

::: lean def:sdf-holomorphic-differential
:::

By @eq:sdf-chart-change, if $\omega = f \, dz = g \, dw$, then $f = g \, w'$ with $w'$ holomorphic. So it is enough to check the charts of one atlas. If $\omega$ is holomorphic and $h$ is a holomorphic function, then $h \omega$ is a holomorphic differential, and so is $dh$ by @prop:sdf-holomorphic-dbar.

::: definition def:sdf-meromorphic-differential (Meromorphic differential)
A **meromorphic differential** on $X$ is a holomorphic differential $\omega$ on $X \setminus P$, where $P \subset X$ is a set without limit points in $X$, with this property. In a chart $z$ at each $p \in P$ the coefficient $f$ of $\omega = f \, dz$ has a pole at $p$. The points of $P$ are the poles of $\omega$.
:::

::: lean def:sdf-meromorphic-differential
:::

::: definition def:sdf-order (Order of a differential)
Let $\omega$ be a meromorphic differential that is not $0$, and let $\omega = f \, dz$ in a chart $z$ at $p$. The order $\operatorname{ord}_p \omega$ is the order at $p$ of the meromorphic function $f$ (@eq:rsurf-order). The point $p$ is a zero of order $k$ if $\operatorname{ord}_p \omega = k > 0$, and a pole of order $k$ if $\operatorname{ord}_p \omega = -k < 0$.
:::

::: lean def:sdf-order
:::

In another chart $g = f / w'$, and $w'$ is holomorphic and not $0$ at $p$. So the order does not depend on the chart. The order is finite: if $f$ were $0$ near $p$, the set of points near which $\omega$ is $0$ would be open and not empty. By @prop:rsurf-identity in charts it would also be closed, and $\omega$ would be $0$ on the connected surface $X$. In the same way, the zeros of $\omega$ have no limit point. So on a compact $X$ there are finitely many zeros and poles.

::: proposition prop:sdf-quotient (Quotient of two differentials) {lean="none: the proof that the quotient of two differentials does not depend on the chart and is meromorphic on the whole surface is long and is not in Mathlib"}
Let $\omega$ and $\eta$ be meromorphic differentials on $X$ with $\eta \neq 0$. There is exactly one meromorphic function $\varphi$ on $X$ with $\omega = \varphi \, \eta$. If $\omega \neq 0$, then $\operatorname{ord}_p \omega = \operatorname{ord}_p \varphi + \operatorname{ord}_p \eta$ at each point.
:::

::: proof
In a chart $\omega = f \, dz$ and $\eta = h \, dz$, and $\varphi = f/h$ is meromorphic. In another chart both $f$ and $h$ are divided by the same function $w'$, so the quotient is the same. The functions fit together to $\varphi$ on $X$. The rule for the orders is the rule for quotients of functions.
:::

So one nonzero meromorphic differential $\eta$ gives all of them, as the products $\varphi \eta$. On $\mathbb{P}^1$ they are the forms $R(z) \, dz$ with a rational function $R$, by @prop:rsurf-sphere-functions. On $\mathbb{C}/\Lambda$ they are the forms $f \, dz$ with an elliptic function $f$.

## The differential of a meromorphic function

Let $f$ be a meromorphic function on $X$ that is not constant. Then $df$ is a meromorphic differential. In a chart $z$ centred at $p$ write $f = c + a z^k + \cdots$ with $a \neq 0$ and $k \geq 1$ if $f(p) = c$ is finite, and $f = a z^{-n} + \cdots$ if $p$ is a pole of order $n$. Differentiation gives
$$ \operatorname{ord}_p (df) = \begin{cases} k - 1 & \text{if } f(p) \text{ is finite and } f \text{ has multiplicity } k \text{ at } p , \\ - n - 1 & \text{if } p \text{ is a pole of order } n . \end{cases} $$ {#eq:sdf-order-df}
So $df$ has no simple pole. The quotient $df/f$ has only simple poles, at the zeros and poles of $f$: if $m = \operatorname{ord}_p f \neq 0$, then $f = z^m h$ with $h(p) \neq 0$, and $df/f = m \, dz/z + dh/h$.

## Hyperelliptic surfaces

Let $h$ be a polynomial with distinct roots, of degree $2g + 1$ or $2g + 2$ with $g \geq 1$. Let $X$ be the compact surface $y^2 = h(x)$, glued as in Section 2.4 from the two affine curves
$$ y^2 = h(x) , \qquad v^2 = k(u) = u^{2g + 2} \, h(1/u) , \qquad u = \frac{1}{x} , \quad v = \frac{y}{x^{g + 1}} . $$ {#eq:sdf-hyperelliptic-charts}
The polynomial $k$ again has distinct roots, and $X$ has genus $g$ (@prop:brc-hyperelliptic-genus).

::: proposition prop:sdf-hyperelliptic-differentials (Differentials on $y^2 = h(x)$) {lean="none: the proof needs the charts of y² = h(x) and the genus, which Mathlib does not have"}
The differentials
$$ \frac{dx}{y} , \quad \frac{x \, dx}{y} , \quad \dots , \quad \frac{x^{g - 1} \, dx}{y} $$ {#eq:sdf-hyperelliptic-differentials}
on $X$ are holomorphic and linearly independent. For $j \geq g$ the differential $x^j \, dx/y$ has a pole over $x = \infty$.
:::

::: proof
First take the affine curve $y^2 = h(x)$. Where $y \neq 0$, $x$ is a chart, and $dx/y$ is holomorphic without zeros. Where $y = 0$, $y$ is a chart and $h'(x) \neq 0$, and $2 y \, dy = h'(x) \, dx$ gives $dx/y = 2 \, dy/h'(x)$, again holomorphic without zeros. So $x^j \, dx/y$ is holomorphic on this curve for each $j \geq 0$. The same argument on $v^2 = k(u)$ shows that $du/v$ is holomorphic there without zeros. Now $dx = - du/u^2$ and $y = v/u^{g + 1}$, so
$$ \frac{x^j \, dx}{y} = - u^{-j} \, \frac{du}{u^2} \, \frac{u^{g + 1}}{v} = - u^{g - 1 - j} \, \frac{du}{v} . $$ {#eq:sdf-hyperelliptic-infinity}
For $0 \leq j \leq g - 1$ this has no pole at the points with $u = 0$. For $j \geq g$ it has a pole there. If $\sum c_j x^j \, dx/y = 0$, then the polynomial $\sum c_j x^j$ vanishes at infinitely many points, so all $c_j$ are $0$.
:::

## Smooth plane curves

Let $C \subset \mathbb{P}^2$ be a smooth projective plane curve of degree $d$, given by $F(X, Y, Z)$, and let $f(x, y) = F(x, y, 1)$ define its affine part. By @prop:brc-plane-curve-genus, $C$ is connected, so it is a compact Riemann surface, and its genus is $(d - 1)(d - 2)/2$. On the affine part $f_x \, dx + f_y \, dy = 0$, since $f = 0$ there. So
$$ \frac{dx}{f_y} = - \frac{dy}{f_x} $$ {#eq:sdf-plane-form}
where both denominators are not $0$. For a polynomial $P(x, y)$ let $\omega_P$ be the differential on the affine part that is $P \, dx/f_y$ where $f_y \neq 0$ and $- P \, dy/f_x$ where $f_x \neq 0$. By smoothness these two sets cover the affine part. Neither $f_x$ nor $f_y$ is $0$ on all of $C$ when $d \geq 2$. For example, if $f_y$ were, the irreducible $F$ would divide $F_Y$, which has lower degree, so $F_Y = 0$. Then $F$ would be a polynomial in $X$ and $Z$, and $(0 : 1 : 0)$ would be a singular point of $C$.

::: theorem thm:sdf-plane-curve-differentials (Differentials on a smooth plane curve) {lean="none: the proof needs the complex manifold structure on a smooth plane curve, which Mathlib does not have"}
Let $C$ be a smooth projective plane curve of degree $d \geq 3$. For each polynomial $P(x, y)$ of degree at most $d - 3$, $\omega_P$ extends to a holomorphic differential on $C$. If $P \neq 0$, then $\omega_P \neq 0$. So the $\omega_P$ form a vector space of dimension $(d - 1)(d - 2)/2$ in $\Omega(C)$.
:::

::: proof
*The affine part.* Where $f_y \neq 0$, $x$ is a chart by @thm:rsurf-affine-curve, and $\omega_P = P \, dx/f_y$ is holomorphic. Where $f_x \neq 0$, $y$ is a chart, and $- P \, dy/f_x$ is holomorphic.

*The points at infinity.* Such a point has $Z = 0$, and $X \neq 0$ or $Y \neq 0$. Exchanging $x$ and $y$ replaces $\omega_P$ by $- \omega_P$ for the exchanged polynomials, so let $X \neq 0$. Use the coordinates $s = Y/X$ and $t = Z/X$, in which $C$ is $G(s, t) = F(1, s, t) = 0$ and $x = 1/t$, $y = s/t$. Since $F$ is homogeneous of degree $d$ and $F_Y$ of degree $d - 1$,
$$ G_s(s, t) = F_Y(1, s, t) = t^{d - 1} f_y(1/t, s/t) . $$
Since $\deg P \leq d - 3$, $Q(s, t) = t^{d - 3} P(1/t, s/t)$ is a polynomial. With $dx = - dt/t^2$,
$$ \omega_P = \frac{P \, dx}{f_y} = - \frac{t^{3 - d} \, Q}{t^{1 - d} \, G_s} \, \frac{dt}{t^2} = - \frac{Q \, dt}{G_s} . $$ {#eq:sdf-plane-infinity}
This holds where $t \neq 0$ and $G_s \neq 0$. Where $t \neq 0$ and $G_t \neq 0$, $G_s \, ds + G_t \, dt = 0$ turns it into $Q \, ds/G_t$. By the first step, applied to $G$ and $Q$, the last two expressions define a holomorphic differential on the part $X \neq 0$ of $C$, points with $t = 0$ included. It agrees with $\omega_P$ where $t \neq 0$ and $f_y \neq 0$, so by @prop:rsurf-identity wherever $t \neq 0$.

*Independence.* Let $\omega_P = 0$. Near a point of the affine part one of $dx/f_y$ and $- dy/f_x$ is a differential without zeros, so $P = 0$ at each point of the affine part, an infinite set. The polynomial $f$ is irreducible, since $F$ is irreducible (@exr:rsurf-irreducible) and is not a multiple of $Z$. If $P \neq 0$, then $f$ does not divide $P$, because $\deg P < d$. Then $f$ and $P$ have finitely many common zeros, a contradiction. The polynomials of degree at most $d - 3$ have the basis $x^a y^b$ with $a + b \leq d - 3$, which has $\binom{d - 1}{2}$ elements.
:::

::: example ex:sdf-klein-fermat (The Klein quartic and the Fermat curves)
For the Klein quartic $f = x^3 y + y^3 + x$, $d = 4$ and $f_y = x^3 + 3 y^2$. The three differentials $dx/f_y$, $x \, dx/f_y$ and $y \, dx/f_y$ are holomorphic and linearly independent, and the genus is $3$. On the Fermat curve $x^d + y^d = 1$, $f_y = d \, y^{d - 1}$. So the forms $x^a y^b \, dx/y^{d - 1}$ with $a + b \leq d - 3$ are holomorphic. For $d = 3$ this is the one form $dx/y^2$.
:::

In both families the number found is the genus $g$. By @exr:sdf-upper-bound $\dim \Omega(X) \leq g$, so @eq:sdf-hyperelliptic-differentials is a basis of $\Omega(X)$, and the $\omega_P$ are all of $\Omega(C)$. Chapter 4 proves $\dim \Omega(X) = g$ for each compact surface $X$ of genus $g$.

::: check chk:sdf-holomorphic
1. Find the orders of $z^2 \, dz/(z - 1)$ at each point of $\mathbb{P}^1$.
2. Write a basis of the space @eq:sdf-hyperelliptic-differentials for $y^2 = x^8 - 1$, and find the zeros of $dx/y$.
3. On the Fermat curve of degree $4$, write the three forms of @thm:sdf-plane-curve-differentials.
:::
