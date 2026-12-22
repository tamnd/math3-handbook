---
title: Closed subschemes and nilpotents
---

## An ideal gives a closed piece

A closed set of $\operatorname{Spec} A$ is $V(I)$ for some ideal $I$, and many ideals give the same set. For the point $0$ on the line over $k$ we can take $(x)$, $(x^2)$ or $(x^3)$. As rings $k[x]/(x)$, $k[x]/(x^2)$ and $k[x]/(x^3)$ are different. So $\operatorname{Spec} A/I$ is a finer object than the closed set. By @cor:aff-duality the quotient map $A \to A/I$ gives a morphism $i : \operatorname{Spec} A/I \to \operatorname{Spec} A$. We call $\operatorname{Spec} A/I$ with this morphism the *closed subscheme of $\operatorname{Spec} A$ of the ideal $I$*. Chapter 4 gives the definition for all schemes.

::: proposition prop:aff-closed (The closed subscheme of an ideal)
Let $I$ be an ideal of $A$, let $X = \operatorname{Spec} A$, $Z = \operatorname{Spec} A/I$, and let $i : Z \to X$ be the morphism of $A \to A/I$.

1. $i$ is a homeomorphism from $Z$ onto the closed set $V(I)$.
2. The morphism $i^\flat : \mathcal{O}_X \to i_\ast\mathcal{O}_Z$ is an epimorphism of sheaves. On $D(a)$ it is the surjective map $A_a \to A_a/IA_a$.
3. Let $T$ be a locally ringed space, and let $g : T \to X$ be the morphism of $\varphi : A \to \Gamma(T, \mathcal{O}_T)$. Then $g$ factors as $i \circ h$ exactly when $\varphi(I) = 0$, and in this case $h$ is unique.
4. For ideals $I$ and $J$ the morphism $\operatorname{Spec} A/J \to X$ factors through $\operatorname{Spec} A/I$ exactly when $I \subseteq J$.
:::

::: proof
Part 1 is part 2 of @prop:prsp-functorial. For part 2, the homomorphism on $D(a)$ is $A_a \to (A/I)_{\bar a}$ by @cor:aff-duality, and $(A/I)_{\bar a} = A_a/IA_a$ by @prop:lclz-operations. It is onto. A morphism of sheaves that is onto on all sets of a basis is onto on the stalks. For part 3 we use @thm:aff-adjunction for $X$ and for $Z$. The factorizations of $g$ through $i$ are the factorizations of $\varphi$ through $A \to A/I$. There is one if $\varphi(I) = 0$, and none otherwise. Part 4 is part 3 for $T = \operatorname{Spec} A/J$, where $\varphi : A \to A/J$ has the kernel $J$.
:::

So the closed subschemes of $\operatorname{Spec} A$ keep the ideal, and not only its radical. The larger the ideal, the smaller the subscheme. Among all closed subschemes with the points $V(I)$ there is a smallest one. It belongs to the ideal $\operatorname{rad}(I)$, and it is the only one whose ring has no nilpotent element except $0$.

## Points with a direction

::: definition def:aff-thickening (Dual numbers and infinitesimal thickenings)
The ring of **dual numbers** over a ring $R$ is $R[\varepsilon] = R[x]/(x^2)$, where $\varepsilon$ is the class of $x$. So $\varepsilon^2 = 0$, and each element is $a + b\varepsilon$ with unique $a, b \in R$.

Let $I$ be a nilpotent ideal of a ring $A$, that is, $I^n = 0$ for some $n \ge 1$. Then $\operatorname{Spec} A$ is an **infinitesimal thickening** of its closed subscheme $\operatorname{Spec} A/I$. It is a thickening of *first order* if $I^2 = 0$.
:::

A nilpotent ideal lies in each prime ideal, so $V(I) = \operatorname{Spec} A$. A closed subscheme and its thickening have the same points and the same open sets, and they differ only in their functions. The scheme $\operatorname{Spec} k[\varepsilon]$ is a thickening of first order of $\operatorname{Spec} k$, with $I = (\varepsilon)$. The scheme $\operatorname{Spec}\mathbb{Z}/9$ is a thickening of first order of $\operatorname{Spec}\mathbb{F}_3$, with $I = (3)$. The second one is not of the form $k[\varepsilon]$, since $3 \cdot 1 \ne 0$ in $\mathbb{Z}/9$.

::: example ex:aff-thickenings (Thickenings of a point)
1. *On the line.* The closed subscheme $\operatorname{Spec} k[x]/(x^n)$ of the line has one point. The restriction of a polynomial $c_0 + c_1x + c_2x^2 + \dots$ to it is $c_0 + \dots + c_{n - 1}x^{n - 1}$. So it remembers the Taylor polynomial of degree at most $n - 1$. For growing $n$ these subschemes form a chain, each contained in the next one.
2. *In the plane.* Let $\mathfrak{m} = (x, y) \subseteq k[x, y]$. The ring $k[x, y]/\mathfrak{m}^2$ has the basis $1, x, y$, and the restriction of $F$ to its spectrum is
$$ F(0, 0) + F_x(0, 0) \, x + F_y(0, 0) \, y . $$
This thickening remembers the value at the origin and all derivatives of first order.
3. *A direction.* Let $(u, v) \ne (0, 0)$ in $k^2$. The homomorphism $k[x, y] \to k[\varepsilon]$ with $x \mapsto u\varepsilon$, $y \mapsto v\varepsilon$ is onto. Its kernel contains $\mathfrak{m}^2$ and the linear form $vx - uy$. So it gives a closed subscheme $\operatorname{Spec} k[\varepsilon]$ inside the thickening in part 2. The restriction of $F$ to it is $F(0, 0) + (uF_x(0, 0) + vF_y(0, 0)) \varepsilon$, a value and one derivative in the direction $(u, v)$. Proportional vectors give the same subscheme. The thickening in part 2 contains one such subscheme for each line through the origin (@fig:aff-thickening).
:::

::: figure fig:aff-thickening {fig=g13-aff-thickening width=0.95}
Left: the point $0$ on the line and its thickenings, with a basis of each ring over $k$. Right: a point in the plane, its thickening of first order, and three closed subschemes $\operatorname{Spec} k[\varepsilon]$ in it. Each of these has one point and one direction. All schemes on the left have the same space, so the size in the picture stands for the ring.
:::

By @thm:aff-adjunction a morphism from $\operatorname{Spec} k[\varepsilon]$ to a plane curve is a pair of dual numbers that solves the equation. This gives the tangent vectors without any limit.

::: proposition prop:aff-tangent-vectors (Maps from the double point)
Let $k$ be a field, $F \in k[x, y]$ and $A = k[x, y]/(F)$. The homomorphisms of $k$-algebras $A \to k[\varepsilon]$ correspond to the pairs of a point $(a, b) \in k^2$ with $F(a, b) = 0$ and a vector $(u, v) \in k^2$ with $F_x(a, b) u + F_y(a, b) v = 0$.
:::

::: proof
Such a homomorphism sends $x$ to $a + u\varepsilon$ and $y$ to $b + v\varepsilon$ for some $a, b, u, v \in k$, and the condition is $F(a + u\varepsilon, b + v\varepsilon) = 0$. For a monomial $x^my^n$ we have $(a + u\varepsilon)^m = a^m + ma^{m - 1}u\varepsilon$ because $\varepsilon^2 = 0$, and the same for $y$. So the monomial goes to $a^mb^n + (ma^{m - 1}b^nu + na^mb^{n - 1}v)\varepsilon$. Take the sum over all terms of $F$:
$$ F(a + u\varepsilon, b + v\varepsilon) = F(a, b) + \left( F_x(a, b) u + F_y(a, b) v \right) \varepsilon . $$ {#eq:aff-taylor}
This is $0$ exactly when both coefficients are $0$.
:::

For the parabola $F = y - x^2$ at the origin the condition is $v = 0$, so the vectors are the multiples of $(1, 0)$. For $F = xy$ at the origin there is no condition: all vectors of the plane are allowed. This agrees with the tangent spaces of G7. Chapter 10 builds the differentials of a morphism on this computation.

## A line with an embedded point

Nilpotent functions can live on a part of a space only.

::: example ex:aff-embedded (Three ideals with one zero set)
In the plane over $k$ look at the ideals
$$ (x^2) \subseteq (x^2, xy) \subseteq (x) . $$
A prime that contains $x^2$ contains $x$, so each of the three closed sets is the line $x = 0$. The closed subschemes are different (@fig:aff-embedded).

1. $k[x, y]/(x) = k[y]$ is the ring of the line.
2. $k[x, y]/(x^2)$ has the basis $y^j, xy^j$ with $j \ge 0$. A function $F$ restricts to $F(0, y) + F_x(0, y) \, x$. This is a line with a direction at each point.
3. $A = k[x, y]/(x^2, xy)$ has the basis $x, 1, y, y^2, \dots$. A function restricts to $F(0, y) + F_x(0, 0) \, x$. So the direction is seen only at the origin.

In $A$ the function $x$ is not $0$, but $xy = 0$. On $D(y)$ the element $y$ is a unit, so $x$ is $0$ in $A_y$. Hence $x$ is $0$ on the line without the origin. The support of $x$ (@prop:lrs-support) is the origin, and $\operatorname{Spec} A$ is the line with one thickened point on it. Away from this point the ring has no nilpotent functions: $A_y = k[y]_y$.
:::

::: figure fig:aff-embedded {fig=g13-aff-embedded width=0.95}
Three closed subschemes of the plane with the same points, the line $x = 0$. Left: the line. Middle: the ideal $(x^2, xy)$ gives the line with one thickened point. Right: the ideal $(x^2)$ thickens the line at every point. An arrow stands for a derivative that a function on the subscheme remembers.
:::

The next result says where such functions come from. For affine schemes, "zero at every point" and "nilpotent" are the same condition. So the picture with a line and an arrow never hides a function that is $0$ on the line and has no power equal to $0$.

::: proposition prop:aff-restrict (When a function is zero on a basic open set)
Let $X = \operatorname{Spec} A$ and $s, f \in A$. If $s$ is $0$ on $D(f)$, then $f^n s = 0$ in $A$ for some $n \ge 0$. If $s$ has the value $0$ at all points of $D(f)$, then $f s$ is nilpotent.
:::

::: proof
The restriction of $s$ to $D(f)$ is $s/1 \in A_f$. It is $0$ exactly when a power of $f$ kills $s$. For the second claim, $fs$ has the value $0$ at the points of $D(f)$ because of $s$, and at the other points because of $f$. So it is nilpotent by @thm:prsp-nilradical.
:::

In @ex:aff-embedded the function $x$ is $0$ on $D(y)$, and $n = 1$ is enough. In $k[x, y]/(x^2, xy^3)$ it is $n = 3$.

## Intersections remember contact

For two closed sets we have $V(I) \cap V(J) = V(I + J)$. So the ideal $I + J$ is the natural candidate for the intersection of two closed subschemes. Part 3 of @prop:aff-closed confirms this: a morphism to $X$ factors through both subschemes exactly when $\varphi(I) = 0$ and $\varphi(J) = 0$, that is, when $\varphi(I + J) = 0$. We call $\operatorname{Spec} A/(I + J)$ the *scheme-theoretic intersection* of the two.

::: example ex:aff-tangent-line (A parabola and its lines)
Let $k$ be a field, let $I = (y - x^2)$, and let $J = (y - mx)$ be the ideal of a line through the origin with slope $m \in k$. Then
$$ k[x, y]/(I + J) = k[x]/(x^2 - mx) = k[x]/\big( x(x - m) \big) . $$
If $m \ne 0$, then this ring is $k \times k$ by @thm:rcrt-crt, and the intersection consists of the two points $(0, 0)$ and $(m, m^2)$. If $m = 0$, then it is $k[\varepsilon]$, one point with a direction. As sets the intersections are different. As schemes they form a family: the dimension over $k$ is $2$ for each $m$.

The restriction of a function $F$ to the intersection for $m = 0$ is $F(0, 0) + F_x(0, 0)\varepsilon$. So the scheme remembers the direction $(1, 0)$ of the common tangent. For the line $x = 0$ the ring is $k[y]/(y) = k$. This line is not tangent, and its second point with the parabola is at infinity.
:::

The same works over $\mathbb{Z}$. The intersection of the curves $x^2 + 1 = 0$ and $2x - 1 = 0$ in the affine line over $\mathbb{Z}$ has the ring $\mathbb{Z}[x]/(x^2 + 1, 2x - 1)$. In it $5 = 4(x^2 + 1) - (2x + 1)(2x - 1) = 0$, and then $x = 6x = 3 \cdot 2x = 3$. So the ring is $\mathbb{Z}/5$, and the curves meet in the one point $(5, x - 3)$, without contact. You can see this point in @fig:aff-zx.

::: check chk:aff-nilpotents
1. Order the closed subschemes of $\operatorname{Spec}\mathbb{Z}$ that belong to $(4)$, $(6)$, $(12)$ and $(2)$ by inclusion.
2. Which polynomials $F \in k[x, y]$ restrict to $0$ on $\operatorname{Spec} k[x, y]/(x^2, xy)$?
3. Find the intersection of the circle $x^2 + y^2 = 1$ with the line $y = 1$ as a scheme, over a field $k$.
4. Is $\operatorname{Spec}\mathbb{Z}/12$ an infinitesimal thickening of $\operatorname{Spec}\mathbb{Z}/6$? Is it one of $\operatorname{Spec}\mathbb{Z}/4$?
:::
