---
title: Energy levels
---

A solution of the flow of $H$ stays in one level set $\{ H = c \}$ if $H$ does not depend on the time. In this section we fix the level and forget the function. The path of the orbits is still visible.

A *hypersurface* $S$ in $(M, \omega)$ is an embedded submanifold of dimension $2n - 1$. For $x \in S$ the complement $(T_xS)^\omega$ is a line, and it lies in $T_xS$. To see this, let $v$ span the line. Then $T_xS$ is the complement of $v$, and $\omega(v, v) = 0$.

::: definition def:hflw-characteristic (Characteristics) {lean="none: Mathlib has no foliations and no symplectic manifolds"}
Let $S$ be a hypersurface in $(M, \omega)$. The line $\ell_x = (T_xS)^\omega \subseteq T_xS$ is the kernel of $\omega|_S$ at $x$. The maximal connected curves in $S$ that are tangent to these lines are the characteristics of $S$. Together they form the **characteristic foliation of a hypersurface**.
:::

Let $c$ be a regular value of $H$ whose level $\{ H = c \}$ is not empty. By @thm:sie-regular-level-set this level is a hypersurface, and we call it a *regular level*. Each hypersurface is locally of this form.

::: proposition prop:hflw-characteristics (Orbits of a level) {lean="none: Mathlib has no foliations and no symplectic manifolds"}
Let $S$ be a regular level of $H$.

1. $X_H$ is tangent to $S$, has no zero on $S$, and spans $\ell_x$ at each $x \in S$. So the orbits of $X_H$ on $S$ are the characteristics.
2. Let $K$ be another function that is constant on $S$ and has $dK \ne 0$ at each point of $S$. Then $X_K = gX_H$ on $S$ for a smooth function $g$ without zeros. The orbits of $K$ on $S$ are the same curves. The number $|g|$ is the ratio of the speeds, and the sign of $g$ says if the directions agree.
:::

::: proof
For $v \in T_xS = \ker dH_x$ we have $\omega(X_H, v) = dH(v) = 0$. So $X_H(x) \in \ell_x$, and it is not $0$ because $dH_x \ne 0$. A maximal integral curve of a field that spans the lines is a maximal curve tangent to them. This is part 1. In part 2 the forms $dK_x$ and $dH_x$ have the same kernel $T_xS$, so $dK_x = g(x)\,dH_x$ with $g(x) \ne 0$. The function $g$ is smooth, since in a chart it is a quotient of components with a nonzero denominator. The field of $K$ is then $gX_H$ at the points of $S$. By part 1 for both functions, the orbits of both are the characteristics.
:::

@fig:hflw-levels shows this in the plane. The flow of $H$ passes each point of the circle with the same speed. The flow of $K$ runs through the same circle and is slow where the levels of $K$ are far from each other.

::: figure fig:hflw-levels {fig=g16-hflw-levels width=0.95}
Two functions on $\mathbb{R}^2$ with the common level $|z| = 1$, drawn as a thick circle. Thin curves are other levels. (a) $H = \frac12|z|^2$ with the field $X_H$ on the circle. (b) $K = (H - \frac12)(1 + \frac12q)$ with the field $X_K = (1 + \frac12q)X_H$ on the circle. The directions agree, and the lengths of the arrows differ.
:::

So the existence of a closed orbit on $S$ is a property of $S$ and not of $H$. The period depends on $H$.

## Volume on a level

::: proposition prop:hflw-level-volume (The invariant volume) {lean="none: Mathlib has no integration of differential forms on manifolds"}
Let $S$ be a regular level of $H$. There is exactly one form $\sigma_S$ of degree $2n - 1$ on $S$ such that $\omega^n = dH \wedge \sigma$ at the points of $S$ for each form $\sigma$ near $S$ that restricts to $\sigma_S$. It is nowhere $0$. If $S$ is compact, the flow of $X_H$ on $S$ exists for all times and keeps $\sigma_S$.
:::

::: proof
Choose a Riemannian metric on $M$. Near $S$ the field $Y = \nabla H/|\nabla H|^2$ satisfies $dH(Y) = 1$. Since $dH \wedge \omega^n = 0$, the product rule of $i_Y$ gives $\omega^n = dH \wedge i_Y\omega^n$. So $\sigma = i_Y\omega^n$ is one choice. For vectors $v_2, \dots, v_{2n}$ in $T_xS = \ker dH_x$ and any form $\sigma$ of degree $2n - 1$ we have
$$ (dH \wedge \sigma)(Y, v_2, \dots, v_{2n}) = \sigma(v_2, \dots, v_{2n}) . $$ {#eq:hflw-level-form}
So $\omega^n = dH \wedge \sigma$ at $x$ fixes the restriction $\sigma_S$ of $\sigma$ to $T_xS$. If $v_2, \dots, v_{2n}$ is a basis of $T_xS$, then with $Y$ it is a basis of $T_xM$. So the left side is not $0$, and $\sigma_S$ is nowhere $0$. Conversely, @eq:hflw-level-form shows that each $\sigma$ with the restriction $\sigma_S$ satisfies the equation, because both sides are $2n$-forms.

Let $S$ be compact. The field $X_H$ on $S$ is complete (@thm:vff-compact-complete). Near $S$ and for $|t|$ small the flow $\varphi_t$ keeps $\omega^n$ and $H$. So $\omega^n = dH \wedge \varphi_t^*\sigma$, and the uniqueness gives $\varphi_t^*\sigma_S = \sigma_S$. Then this holds for all $t$, by composition.
:::

On a level in $\mathbb{R}^{2n}$ this volume is, up to the factor $n!$, the usual area of the hypersurface divided by $|\nabla H|$.

::: corollary cor:hflw-recurrence (Recurrence on a level) {lean="none: Mathlib has recurrence for measure-preserving maps, but no invariant volume on a level"}
Let $S$ be a compact regular level of $H$ with the flow $\varphi_t$, let $U \subseteq S$ be open and not empty, and let $T > 0$. Then there is an integer $k \ge 1$ with $\varphi_{kT}(U) \cap U \ne \emptyset$.
:::

::: proof
We orient $S$ by $\sigma_S$. The sets $\varphi_{jT}(U)$, $j = 0, 1, 2, \dots$, all have the same volume, and it is positive. The volume of $S$ is finite. So two of the sets meet, say for $i < j$. Apply $\varphi_{-iT}$ to a common point, and take $k = j - i$.
:::

This is the theorem of Poincaré for a level. In @thm:hmec-poincare-recurrence C8 has it for bounded open sets of $\mathbb{R}^{2n}$, and the same argument shows that almost every point comes back near to itself. But to come back near is less than to close up.

## Is there a closed orbit?

Does each compact regular level contain a closed orbit? In dimension $2$ it does, because a compact level is a finite union of circles without a zero of $X_H$. In dimension $4$ the next example shows that a closed manifold can have a level with no closed orbit.

::: example ex:hflw-linear-flow (A level without a closed orbit)
On $T^4 = \mathbb{R}^4/\mathbb{Z}^4$ with the coordinates $x_1, \dots, x_4$ let
$$ \omega = dx_2 \wedge dx_1 + (dx_3 - \sqrt2\,dx_2) \wedge (dx_4 - \sqrt3\,dx_2) , \qquad v = (0, 1, \sqrt2, \sqrt3) . $$ {#eq:hflw-irrational-form}
The coefficients are constant, so $\omega$ is closed. Moreover $\omega^2 = 2\,dx_2 \wedge dx_1 \wedge dx_3 \wedge dx_4 \ne 0$, so $\omega$ is symplectic. The forms $dx_3 - \sqrt2\,dx_2$ and $dx_4 - \sqrt3\,dx_2$ are $0$ on $v$, and $dx_2(v) = 1$. Hence $i_v\omega = dx_1$.

Let $H = \frac{1}{2\pi}\sin 2\pi x_1$. Then $X_H = \cos(2\pi x_1)\,v$. The level $H = 0$ consists of two tori $T^3$, given by $x_1 = 0$ and $x_1 = \frac12$, and on them $X_H$ is $v$ and $-v$. A closed orbit with the period $T > 0$ would give $Tv \in \mathbb{Z}^4$. Then $T$ and $\sqrt2\,T$ are integers, which is impossible because $\sqrt2$ is irrational. So this compact regular level has no closed orbit. In fact each orbit is dense in its torus, by @prop:larn-weyl.
:::

For $\omega_0$ and the same function the orbits on the level are closed: $X_H$ is then a multiple of the coordinate field of the partner of $x_1$. So the symplectic form matters, and not only the level. In $\mathbb{R}^{2n}$ all closed forms are exact and this construction is not possible. There the question is more difficult. In 2003 Ginzburg and Gürel gave a proper function of class $C^2$ on $\mathbb{R}^4$ with a regular level that has no closed orbit [@ginzburggurel2003]. So for functions of class $C^2$ a condition on $S$ is needed. Chapter 8 studies the hypersurfaces with a contact form, and Chapter 11 shows for smooth functions on $\mathbb{R}^{2n}$ that many levels near a compact regular level have a closed orbit.

::: check chk:hflw-levels
1. Let $H = \pi|z|^2$ on $\mathbb{R}^{2n}$. What are the characteristics of the sphere $|z| = r$, and what are the periods for $H$ and for $H^2$?
2. Let $S$ be a compact regular level of $H$, and let $X_H$ have the period $1$ on all of $S$. Is the same true for each $K$ as in @prop:hflw-characteristics?
3. For $n = 1$ show that $\sigma_S(X_H) = -1$. So what is $|\int_S\sigma_S|$ if $S$ is a circle?
:::
