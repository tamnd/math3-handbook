---
title: Cubics
---

## Cubics with three terms

A cubic has ten coefficients, and an invertible matrix has nine entries. So we expect that one number is left over, and that cubics have no single normal form, in contrast to smooth conics. What form can we reach?

::: example ex:pcrv-fermat-weierstrass (The Fermat cubic in another form)
Let $\operatorname{char} k \ne 2, 3$ and $F = x^3 + y^3 + z^3$. The point $[1 : -1 : 0]$ is a flex with the tangent $x + y = 0$. Put $u = x + y$ and $v = x - y$. Then $x^3 + y^3 = \frac{1}{4}(u^3 + 3uv^2)$, so
$$ F = \tfrac{3}{4}uv^2 + \tfrac{1}{4}u^3 + z^3 . $$
With $u = -\frac{4}{3}w$ this becomes $F = -\bigl(v^2w - z^3 + \frac{16}{27}w^3\bigr)$. So the curve is $v^2w = z^3 - \frac{16}{27}w^3$. The flex has moved to infinity.
:::

::: theorem thm:pcrv-cubics (Normal form of cubics) {lean="none: this library has only one direction of the smoothness criterion, not the normal form"}
Let $\operatorname{char} k \ne 2, 3$. Let $F$ be an irreducible cubic.

1. After a projective change of coordinates and multiplication by a constant,
$$ F = y^2z - x^3 - axz^2 - bz^3 \qquad \text{with } a, b \in k . $$ {#eq:pcrv-normal-cubic}
2. For all $a, b \in k$ the form @eq:pcrv-normal-cubic is irreducible. It is smooth if and only if $4a^3 + 27b^2 \ne 0$.
3. An irreducible cubic that is not smooth has exactly one singular point, a node or a cusp. If it is a node, then $F$ becomes $y^2z - x^3 - x^2z$ after a change of coordinates and multiplication by a constant. If it is a cusp, then $F$ becomes $y^2z - x^3$ in this way.
:::

@fig:pcrv-cubics shows the possible real shapes.

::: figure fig:pcrv-cubics {fig=g7-pcrv-cubics width=0.95}
Four real cubics $y^2 = x^3 + ax + b$ with the values of $4a^3 + 27b^2$. From the left $(a, b)$ is $(-3, 1)$, $(-3, 3)$, $(-3, 2)$ and $(0, 0)$. The first two are smooth, the third has a node and the last a cusp.
:::

::: proof
*The smooth case of 1.* Let $F$ be smooth. By @cor:pcrv-flex it has a flex. Choose coordinates in which the flex is $[0 : 1 : 0]$ and its tangent is $z = 0$. Since $F$ is irreducible, $z$ does not divide $F$. So $F(x, y, 0)$ is a nonzero form of degree $3$ with a zero of order $3$ at $x = 0$, that is, $F(x, y, 0) = cx^3$ with $c \ne 0$. All other terms contain $z$. In the affine part $y = 1$ the linear part of $F$ at the origin is a multiple of $z$ that is not $0$. So the term $y^2z$ has a coefficient $\alpha \ne 0$, and
$$ F = \alpha y^2z + yz(\beta x + \gamma z) + cx^3 + c_1x^2z + c_2xz^2 + c_3z^3 . $$
Replace $y$ by $y - (\beta x + \gamma z)/(2\alpha)$. This removes the terms with $yz$ and changes only $c_1, c_2, c_3$. Replace $x$ by $x - c_1z/(3c)$. This removes the term $x^2z$. Now $F = \alpha y^2z + cx^3 + c_2'xz^2 + c_3'z^3$. Replace $z$ by $-(c/\alpha)z$ and divide by $-c$. This gives @eq:pcrv-normal-cubic.

*Proof of 2.* A factorization of @eq:pcrv-normal-cubic gives one of $f = y^2 - x^3 - ax - b$, because $z$ does not divide the form (@lem:pvar-homogenization). As a polynomial in $y$ over $k[x]$, $f$ is monic of degree $2$. A nontrivial factorization would be $(y - g)(y + g)$ with $g \in k[x]$ and $g^2 = x^3 + ax + b$. But $g^2$ has even degree. So the form is irreducible.

For $z = 0$ we get $x^3 = 0$, so $[0 : 1 : 0]$ is the only point at infinity. It is smooth because of the term $y^2z$. In the affine plane let $c(x) = x^3 + ax + b$. The derivatives of $f$ are $2y$ and $-c'(x)$. So a singular point is a point $(r, 0)$ with $c(r) = c'(r) = 0$, that is, with a multiple root $r$ of $c$. If $r$ is a multiple root, then $c = (x - r)^2(x + 2r)$, since the sum of the roots is $0$. So
$$ a = -3r^2 , \qquad b = 2r^3 , \qquad 4a^3 + 27b^2 = -108r^6 + 108r^6 = 0 . $$ {#eq:pcrv-multiple-root}
Conversely, let $4a^3 + 27b^2 = 0$. If $a = 0$, then $b = 0$ and $r = 0$ is a multiple root. If $a \ne 0$, put $r = -3b/(2a)$. Then $r^2 = 9b^2/(4a^2) = -a/3$ because $27b^2 = -4a^3$, and $2r^3 = 2r \cdot r^2 = b$. So $a = -3r^2$ and $b = 2r^3$, and $r$ is a multiple root of $c = (x - r)^2(x + 2r)$. This proves 2.

*Proof of 3.* Let $F$ be singular at $p$. If $q$ were a second singular point, the line through $p$ and $q$ would be a component by @prop:pcrv-lines, since $2 + 2 > 3$. But $F$ is irreducible of degree $3$. So $p$ is the only singular point. Put $p$ at $[0 : 0 : 1]$. The terms $z^3$, $xz^2$, $yz^2$ do not occur, so
$$ F = z\,Q(x, y) + B(x, y) , \qquad \deg Q = 2 , \quad \deg B = 3 . $$
If $Q = 0$, then $F = B$ is a product of three linear forms (@prop:pvar-line-hypersurface), a contradiction. So $p$ is a double point. The form $Q$ has two different linear factors or a double one, and after a linear change of $x$ and $y$ it is $xy$ or $y^2$.

Let $Q = xy$ and $B = \alpha x^3 + \beta x^2y + \gamma xy^2 + \delta y^3$. Replace $z$ by $z - \beta x - \gamma y$. Then $F = xyz + \alpha x^3 + \delta y^3$. Here $\alpha \ne 0$ and $\delta \ne 0$, since otherwise $y$ or $x$ divides $F$. Dividing $x$ and $y$ by cube roots of $\alpha$ and $\delta$ and scaling $z$, we get $F = xyz + x^3 + y^3$. So all irreducible cubics with a node are the same curve up to a change of coordinates. The cubic $y^2z - x^3 - x^2z$ is one of them: it is irreducible as in 2, and its lowest part at $[0 : 0 : 1]$ is $y^2 - x^2$.

Let $Q = y^2$ and $B$ as before. Then $\alpha \ne 0$, since otherwise $y$ divides $F$. Replace $x$ by $x - \beta y/(3\alpha)$. This removes the term $x^2y$. Replace $z$ by $z$ minus a linear combination of $x$ and $y$. This removes $xy^2$ and $y^3$. So $F = y^2z + \alpha x^3$, and with $-\alpha z$ in place of $z$ we get $-\alpha(y^2z - x^3)$. In the affine part $z = 1$ this is $y^2 = x^3$, so $p$ is a cusp.

*The singular case of 1.* The cuspidal cubic has the form @eq:pcrv-normal-cubic with $a = b = 0$. In $y^2z - x^3 - x^2z$ replace $x$ by $x - \frac{1}{3}z$. Since
$$ \left(x - \tfrac{1}{3}\right)^3 + \left(x - \tfrac{1}{3}\right)^2 = x^3 - \tfrac{1}{3}x + \tfrac{2}{27} , $$ {#eq:pcrv-node-normal}
we get the normal form with $a = -\frac{1}{3}$ and $b = \frac{2}{27}$.
:::

As a check, the numbers of @eq:pcrv-node-normal give $4a^3 + 27b^2 = -\frac{4}{27} + \frac{4}{27} = 0$. So one normal form covers both singular cubics: it has a cusp for $a = b = 0$ and a node for all other $a, b$ with $4a^3 + 27b^2 = 0$, since then $r \ne 0$ in @eq:pcrv-multiple-root and $y^2 = 3ru^2 + u^3$ with $u = x - r$.

The number $-(4a^3 + 27b^2)$ is the discriminant of the polynomial $x^3 + ax + b$ (@def:cgal-discriminant). For three different real roots it is positive, and the real curve has two pieces, as in the first picture of @fig:pcrv-cubics.

## What the normal form does not say

The numbers $a$ and $b$ are not determined by the curve. Replace $x$ by $s^2x$ and $y$ by $s^3y$ with $s \ne 0$ and divide by $s^6$. This turns $(a, b)$ into $(a/s^4, b/s^6)$. For example, $s = \frac{1}{3}$ turns the number $-\frac{16}{27}$ of @ex:pcrv-fermat-weierstrass into $-432$. So $x^3 + y^3 + z^3 = 0$ is also the curve $y^2 = x^3 - 432$. For a smooth cubic the ratio $a^3 / (4a^3 + 27b^2)$ does not change under such a replacement. One can show that it depends only on the curve. It is the number that we expected to be left over, and we do not need more about it here.

::: check chk:pcrv-cubics
1. For which $b \in k$ is $y^2 = x^3 - 3x + b$ smooth, where $\operatorname{char} k \ne 2, 3$?
2. Is $y^2z = x^3 + x^2z + z^3$ smooth for $k = \mathbb{C}$?
3. Which reducible cubics have a double point but no triple point? Give two examples that are not projectively equivalent.
:::
