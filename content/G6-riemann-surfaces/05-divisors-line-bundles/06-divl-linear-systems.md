---
title: Linear systems and maps to projective space
---

Two functions $f$ and $1$ give a map $(f : 1)$ to $\mathbb{P}^1$. In the same way a basis of $L(D)$ gives a map to a projective space. This section reads the map off from the divisors.

## The divisors in a class

::: definition def:divl-linear-system (Complete linear system)
Let $D$ be a divisor on the compact Riemann surface $X$. The **complete linear system** of $D$ is the set
$$ |D| = \{ E \in \operatorname{Div}(X) : E \geq 0 , \ E \sim D \} . $$ {#eq:divl-linear-system}
A point $p \in X$ is a **base point of the linear system** $|D|$ if $E \geq p$ for every $E \in |D|$. The system is base point free if it is not empty and has no base point.
:::

::: lean def:divl-linear-system
:::

If $f \in L(D)$ is not $0$, then $\operatorname{div} f + D$ is effective and equivalent to $D$, and each element of $|D|$ has this form. By @thm:divl-principal-degree two functions give the same divisor exactly when they differ by a constant factor. So
$$ (L(D) \setminus \{ 0 \})/(\mathbb{C} \setminus \{ 0 \}) \to |D| , \qquad f \mapsto \operatorname{div} f + D , $$ {#eq:divl-projective-system}
is a bijection. It makes $|D|$ a projective space of dimension $l(D) - 1$, and $|D|$ is empty if $l(D) = 0$. A projective subspace of some $|D|$ is a **linear system of divisors**. We use only complete ones.

The divisor $\operatorname{div} f + D$ is at least $p$ exactly when $f \in L(D - p)$. So $p$ is a base point of $|D|$ if and only if $L(D - p) = L(D)$. By part 3 of @thm:divl-dimension-bound, $|D|$ is base point free if and only if
$$ l(D) \geq 1 \quad \text{and} \quad l(D - p) = l(D) - 1 \text{ for each } p \in X . $$ {#eq:divl-base-point-free}
For example, on $y^2 = x^5 - 1$ we have $L(3 \infty) = L(2 \infty)$ by @eq:divl-genus-two-dimensions, so $\infty$ is a base point of $|3 \infty|$. On a torus $|[0]|$ has one element, the point $[0]$, which is a base point. For $n \geq 2$ the system $|n [0]|$ is base point free, since $l(n [0] - p) = n - 1$ by @prop:divl-torus-spaces.

## The map of a linear system

The space $\mathbb{P}^n$ is the set of the lines through $0$ in $\mathbb{C}^{n + 1}$, with homogeneous coordinates $(X_0 : \dots : X_n)$. It is the $\mathbb{C}P^n$ of G5. A map $\varphi \colon X \to \mathbb{P}^n$ is holomorphic if near each point it is $(F_0 : \dots : F_n)$ with holomorphic functions $F_j$ that have no common zero. It is an immersion at $p$ if, for an index $k$ with $F_k(p) \neq 0$, one of the quotients $F_j/F_k$ has a nonzero derivative at $p$ in a chart. A holomorphic map that is injective and an immersion everywhere is an embedding.

::: theorem thm:divl-linear-system-map (The map of a linear system) {lean="none: Mathlib has no complex manifold structure on projective space"}
Let $D$ be a divisor on the compact Riemann surface $X$ with $l(D) = n + 1 \geq 1$, and let $f_0, \dots, f_n$ be a basis of $L(D)$.

1. There is exactly one holomorphic map $\varphi_D \colon X \to \mathbb{P}^n$ with $\varphi_D(p) = (f_0(p) : \dots : f_n(p))$ at each point $p$ that is no pole of an $f_j$ and no common zero of the $f_j$.
2. Another basis of $L(D)$ gives the map $A \circ \varphi_D$, where $A$ is an invertible linear map of $\mathbb{C}^{n + 1}$ acting on $\mathbb{P}^n$.
3. The image $\varphi_D(X)$ lies in no hyperplane. Suppose that $|D|$ is base point free, let $a \in \mathbb{C}^{n + 1}$ be nonzero, and let $H$ be the hyperplane $\sum_j a_j X_j = 0$. Then $\varphi_D^{-1}(H)$ is the set of the points of the divisor
$$ \operatorname{div} \Big( \sum_j a_j f_j \Big) + D \in |D| . $$ {#eq:divl-hyperplane-divisor}
:::

::: proof
1. Let $p \in X$, let $z$ be a chart centred at $p$, and let $m$ be the least of the orders $\operatorname{ord}_p f_j$. The functions $F_j = z^{-m} f_j$ are holomorphic near $p$, and at least one of them is not $0$ at $p$. For $q \neq p$ near $p$ the numbers $F_j(q)$ and $f_j(q)$ differ by the common factor $z(q)^{-m}$. So $(F_0 : \dots : F_n)$ is holomorphic near $p$ and has the required values. Two such maps agree outside a finite set, so by continuity they agree.
2. Another basis is $f_j' = \sum_k A_{jk} f_k$ with an invertible matrix $A$. So the two sides agree outside a finite set, and both are continuous.
3. Let $f = \sum_j a_j f_j$, which is not $0$ since the $f_j$ are independent. If the image were in $H$, $f$ would vanish outside a finite set. Now let $|D|$ be base point free. For $p \in X$ no $f_j$ has order less than $- D(p)$ at $p$, and some $f_j$ has order exactly $- D(p)$, since otherwise $L(D) = L(D - p)$. So $m = - D(p)$ in step 1. The point $\varphi_D(p)$ lies in $H$ exactly when $z^{D(p)} f$ vanishes at $p$. This says that $\operatorname{ord}_p f + D(p) > 0$.
:::

If $p$ is a base point of $|D|$, then $L(D - p) = L(D)$ and $\varphi_{D - p} = \varphi_D$. So base points can be removed from $D$ without a change of the map.

## Examples

::: example ex:divl-rational-normal-curve (Rational normal curves)
On $\mathbb{P}^1$ the basis $1, z, \dots, z^n$ of $L(n \infty)$ with $n \geq 1$ gives
$$ \varphi(z) = (1 : z : z^2 : \dots : z^n) , \qquad \varphi(\infty) = (0 : \dots : 0 : 1) , $$ {#eq:divl-rational-normal-curve}
since near $\infty$ the map is $(w^n : \dots : w : 1)$ with $w = 1/z$. The quotient of the first two coordinates is $z$, and that of the last two at $\infty$ is $w$. So $\varphi$ is an embedding. The image is the *rational normal curve* of degree $n$: a hyperplane meets it in the $n$ zeros of a polynomial of degree at most $n$, where missing zeros are at $\infty$. For $n = 2$ it is the conic $X_0 X_2 = X_1^2$, and for $n = 3$ the *twisted cubic* in $\mathbb{P}^3$ (@fig:divl-twisted-cubic).
:::

::: figure fig:divl-twisted-cubic {fig=g6-divl-twisted-cubic width=0.62}
The real points $(t, t^2, t^3)$ of the twisted cubic for $-1 \leq t \leq 1$, with their projection $(t, t^2)$ to the bottom plane, an arc of a parabola. The plane through the three marked points of the curve meets it in no other point.
:::

::: example ex:divl-genus-two-map (Genus 2)
Let $X$ be the surface $y^2 = x^5 - 1$. The basis $1, x$ of $L(2 \infty)$ gives $(1 : x)$, which is the function $1/x$ in our notation $(t : 1)$. So up to the order of the coordinates $\varphi_{2 \infty}$ is the function $x \colon X \to \mathbb{P}^1$ of degree $2$. It is not injective, since $x(P) = x(\sigma(P))$. The divisors in $|2 \infty|$ are the fibres $P + \sigma(P)$. Since $\infty$ is a base point of $|3 \infty|$, the system $|3 \infty|$ gives the same map. The basis $1, x, x^2$ of $L(4 \infty)$ gives a map of $X$ onto a conic, again two to one. With $|5 \infty|$ the function $y$ enters, and $(1 : x : x^2 : y)$ is an embedding of $X$ into $\mathbb{P}^3$. On the affine part $x$ and $y$ are coordinates, and one of them is a chart. At $\infty$ the map is $(1/y : x/y : x^2/y : 1)$, where $x^2/y$ has order $-4 + 5 = 1$, so it is an immersion there. No other point goes to $(0 : 0 : 0 : 1)$.
:::

## The torus as a cubic curve

::: proposition prop:divl-torus-cubic (The torus is a smooth plane cubic) {lean="none: this library has not stated the embedding of the torus as a cubic curve yet"}
Let $X = \mathbb{C}/\Lambda$, and let $g_2, g_3$ be the invariants of $\Lambda$. The basis $\wp, \wp', 1$ of $L(3 [0])$ gives the map
$$ \varphi(z) = (\wp(z) : \wp'(z) : 1) , \qquad \varphi(0) = (0 : 1 : 0) . $$ {#eq:divl-torus-cubic}
It is an embedding of $X$ into $\mathbb{P}^2$. Its image is the smooth projective plane curve
$$ E : \quad Y^2 Z = 4 X^3 - g_2 X Z^2 - g_3 Z^3 , $$ {#eq:divl-cubic}
and $\varphi \colon X \to E$ is biholomorphic.
:::

::: proof
*The map.* By @prop:divl-torus-spaces the three functions form a basis, and away from $[0]$ the map is @eq:divl-torus-cubic. Near $0$ we have $\wp = z^{-2} + \cdots$ and $\wp' = - 2 z^{-3} + \cdots$. So
$$ \varphi(z) = \Big( \frac{\wp}{\wp'} : 1 : \frac{1}{\wp'} \Big) , \qquad \frac{\wp}{\wp'} = - \frac{z}{2} + \cdots , \quad \frac{1}{\wp'} = - \frac{z^3}{2} + \cdots . $$ {#eq:divl-cubic-at-zero}
This gives $\varphi(0) = (0 : 1 : 0)$.

*Injective, with image $E$.* The points of $E$ with $Z = 1$ are the points of the affine curve $y^2 = 4x^3 - g_2 x - g_3$. For $Z = 0$ the equation gives $X = 0$, so $(0 : 1 : 0)$ is the only other point of $E$. By @prop:ell-torus-curve, $\varphi$ is a bijection from $X$ onto $E$.

*Immersion.* At $[0]$ the quotient $\wp/\wp'$ has the derivative $- \frac{1}{2}$ by @eq:divl-cubic-at-zero. At $z \notin \Lambda$ we need $\wp'(z) \neq 0$ or $\wp''(z) \neq 0$. By @prop:ell-distinct-roots the zeros of $\wp'$, the half periods, are simple. So $\wp'' \neq 0$ there.

*Smoothness.* Let $F = Y^2 Z - 4 X^3 + g_2 X Z^2 + g_3 Z^3$. At $(0 : 1 : 0)$, $F_Z = Y^2 = 1$. At a point with $Z = 1$ and $F_X = F_Y = 0$ we would have $y = 0$ and $12 x^2 = g_2$, so $x$ would be a multiple root of $4x^3 - g_2 x - g_3$. This polynomial has distinct roots by @prop:ell-distinct-roots. So $E$ is smooth. As the image of $X$ it is connected, so it is a compact Riemann surface by @thm:rsurf-projective-curve. On $E$ one of the quotients of coordinates is a chart near each point. So $\varphi \colon X \to E$ is holomorphic, and a bijective holomorphic map has a holomorphic inverse by @thm:rsurf-local-normal-form.
:::

Here the hyperplanes are lines. By part 3 of @thm:divl-linear-system-map the line $\alpha X + \beta Y + \gamma Z = 0$ meets $E$ in the three points of an effective divisor $[a] + [b] + [c] \sim 3 [0]$, repetitions allowed. By @prop:divl-torus-classes this says that $a + b + c = 0$. So three points of $E$ lie on a line exactly when their sum on the torus is $0$ (@fig:divl-cubic). This is the chord construction of the group law in N5, now read from a linear system. A line through $(0 : 1 : 0)$ other than $Z = 0$ is vertical, and it is the case $c = 0$, $b = -a$. The line $Z = 0$ is the case $a = b = c = 0$.

::: figure fig:divl-cubic {fig=g6-divl-cubic width=0.62}
The real points of the cubic $y^2 = 4x^3 - 4x$ in the chart $Z = 1$. The solid line meets it in the images of three points $a$, $b$, $c$ of the torus with $a + b + c = 0$. The dashed vertical line meets it in the images of $c$ and $-c$, and in the point $(0 : 1 : 0)$ at infinity, the image of $0$.
:::

::: check chk:divl-linear-systems
1. On $\mathbb{P}^1$ describe $|2 \infty|$ as a projective space, and find the divisor of the polynomial $z$ in it.
2. On a torus let $p \neq q$. Show that $|[p] - [q]|$ is empty.
3. Find the points of the torus at which the tangent line of $E$ meets $E$ in this point with multiplicity $3$.
:::
