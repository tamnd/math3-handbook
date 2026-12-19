---
title: Weierstrass equations
---

This section studies the long form of @sec:glaw-formulas, which works in every characteristic. It attaches the quantities that decide when the curve is nonsingular.

## The general equation

::: definition def:glaw-weierstrass (Weierstrass equation)
Let $K$ be a field. A **Weierstrass equation** over $K$ is an equation
$$ y^2 + a_1xy + a_3y = x^3 + a_2x^2 + a_4x + a_6 $$ {#eq:glaw-weierstrass}
with $a_1, a_2, a_3, a_4, a_6 \in K$. Its projective form is
$$ y^2z + a_1xyz + a_3yz^2 = x^3 + a_2x^2z + a_4xz^2 + a_6z^3 . $$
We write the equation as $[a_1, a_2, a_3, a_4, a_6]$.
:::

The line $z = 0$ meets the curve only at $O = [0 : 1 : 0]$, three times, and the derivative with respect to $z$ at $O$ is 1. So $O$ is a nonsingular flex of every Weierstrass equation.

## Completing the square and the cube

Let the characteristic of $K$ be different from 2. Put $\eta = 2y + a_1x + a_3$. Then $\eta^2 = 4y^2 + 4y(a_1x + a_3) + (a_1x + a_3)^2$, and @eq:glaw-weierstrass turns the first two terms into $4(x^3 + a_2x^2 + a_4x + a_6)$. So
$$ \eta^2 = 4x^3 + b_2x^2 + 2b_4x + b_6 , $$ {#eq:glaw-square}
with
$$ b_2 = a_1^2 + 4a_2 , \qquad b_4 = 2a_4 + a_1a_3 , \qquad b_6 = a_3^2 + 4a_6 . $$
Let the characteristic also be different from 3. The substitution $x = x' - b_2/12$ removes the term $b_2x^2$. To keep integers, write $x = (X - 3b_2)/36$ and $\eta = Y/108$. Then @eq:glaw-square becomes
$$ Y^2 = X^3 - 27c_4X - 54c_6 , $$ {#eq:glaw-short-from-long}
with
$$ c_4 = b_2^2 - 24b_4 , \qquad c_6 = -b_2^3 + 36b_2b_4 - 216b_6 . $$
@exr:glaw-xy-weierstrass carries this out for $y^2 + xy = x^3 - 1$.

## The discriminant

One more quantity is needed. Put
$$ b_8 = a_1^2a_6 + 4a_2a_6 - a_1a_3a_4 + a_2a_3^2 - a_4^2 . $$

::: definition def:glaw-discriminant (The discriminant and the quantities b and c)
For the Weierstrass equation $[a_1, a_2, a_3, a_4, a_6]$, the quantities $b_2, b_4, b_6, b_8$ and $c_4, c_6$ are the polynomials in the $a_i$ given above. The **discriminant of the Weierstrass equation** is
$$ \Delta = -b_2^2b_8 - 8b_4^3 - 27b_6^2 + 9b_2b_4b_6 . $$ {#eq:glaw-delta}
:::

These are polynomials in the $a_i$ with integer coefficients, so they make sense over every field. A page of algebra confirms two identities:
$$ 4b_8 = b_2b_6 - b_4^2 , \qquad 1728\Delta = c_4^3 - c_6^2 . $$ {#eq:glaw-identities}
The quantities $b_i$ and $c_i$ have weight $i$, and $\Delta$ has weight 12. For the short form $[0, 0, 0, a, b]$ one finds $c_4 = -48a$, $c_6 = -864b$ and $\Delta = -16(4a^3 + 27b^2)$.

When the characteristic is not 2, write @eq:glaw-square as $\eta^2 = 4f(x)$ with $f$ monic. A direct expansion gives $\Delta = 16 \operatorname{disc}(f)$, where $\operatorname{disc}(f)$ is the [[polynomial-discriminant|discriminant of the polynomial]] (@def:cgal-discriminant).

The running curves of this volume have these values.

| curve | $[a_1, a_2, a_3, a_4, a_6]$ | $c_4$ | $c_6$ | $\Delta$ |
|:---|:---|---:|---:|---:|
| $y^2 = x^3 - 2$ | $[0, 0, 0, 0, -2]$ | 0 | 1728 | $-1728$ |
| $y^2 = x^3 + 1$ | $[0, 0, 0, 0, 1]$ | 0 | $-864$ | $-432$ |
| $y^2 = x^3 - x$ | $[0, 0, 0, -1, 0]$ | 48 | 0 | 64 |
| $y^2 + y = x^3 - x$ | $[0, 0, 1, -1, 0]$ | 48 | $-216$ | 37 |
| $y^2 + xy = x^3 - 1$ | $[1, 0, 0, 0, -1]$ | 1 | 863 | $-431$ |

For the curve of conductor 37, $b_4 = -2$, $b_6 = 1$ and $\Delta = 64 - 27 = 37$.

## Nonsingular equations

::: definition def:glaw-elliptic-curve (Elliptic curve over a field)
An **elliptic curve over a field** $K$ is a Weierstrass equation over $K$ whose projective curve is nonsingular, together with its point $O = [0 : 1 : 0]$. Its group $E(K)$ is the set of the points of the curve with coordinates in $K$, with the operation of @def:glaw-group.
:::

The definition of the law uses only lines, the flex $O$ and irreducibility, so it makes sense for the long form. Associativity in characteristic 2 and 3 is not covered by @sec:glaw-associativity; see [@silverman2009, Proposition III.3.4(e)].

::: theorem thm:glaw-nonsingular-delta (The discriminant detects singular points)
A Weierstrass equation over $K$ is nonsingular if and only if $\Delta \neq 0$.
:::

::: proof
Since $O$ is nonsingular, only affine points matter, and we may take $K$ algebraically closed. Let $F$ be the difference of the two sides of @eq:glaw-weierstrass.

Let the characteristic be different from 2. In the coordinates $(x, \eta)$ the curve is $\eta^2 = 4f(x)$, and a point is singular exactly when $\eta = 0$ and $x$ is a double root of $f$. Such a root exists exactly when $\Delta = 16\operatorname{disc}(f) = 0$.

Let the characteristic be 2. Then $F_y = a_1x + a_3$ and $F_x = a_1y + x^2 + a_4$, since $2 = 0$ and $3 = 1$ in $K$. Reducing @eq:glaw-delta modulo 2 gives $\Delta = a_1^4b_8 + a_3^4 + a_1^3a_3^3$, with $b_8 = a_1^2a_6 + a_1a_3a_4 + a_2a_3^2 + a_4^2$.

If $a_1 = 0$, then $\Delta = a_3^4$. When $a_3 \neq 0$ the partial $F_y = a_3$ never vanishes, and the curve is nonsingular. When $a_3 = 0$, take $x_0$ with $x_0^2 = a_4$, and $y_0$ with $y_0^2 = x_0^3 + a_2x_0^2 + a_4x_0 + a_6$. Then $(x_0, y_0)$ is a singular point.

If $a_1 \neq 0$, then $F_y = 0$ and $F_x = 0$ have the single solution $x_0 = a_3/a_1$, $y_0 = (x_0^2 + a_4)/a_1$. The curve is singular exactly when $F(x_0, y_0) = 0$. Expanding gives $a_1^6 F(x_0, y_0) = \Delta$ in characteristic 2, and the claim follows.
:::

In characteristic 2 the short form has $a_1 = a_3 = 0$, so $\Delta = 0$, while $y^2 + y = x^3$ has $\Delta = 1$.

::: example ex:glaw-delta-f5 (The same equation over two fields)
Over $\mathbb{F}_5$ the curve $y^2 = x^3 + x + 1$ has $\Delta = -496 \equiv 4$, so it is an elliptic curve, and @sec:glaw-fields finds its nine points. Next take $y^2 = x^3 + 2x + 2$. Over $\mathbb{Q}$ it has $\Delta = -16(32 + 108) = -2240 = -2^6 \cdot 5 \cdot 7$, which is not 0. Over $\mathbb{F}_5$ the same equation has $\Delta = 0$. Indeed $x^3 + 2x + 2 \equiv (x - 1)^2(x + 2) \pmod 5$. Chapter 3 calls 5 a prime of bad reduction.
:::

## The algorithm

::: algorithm alg:glaw-invariants (The invariants of a Weierstrass equation)
Input: the coefficients $a_1, a_2, a_3, a_4, a_6$ in a field $K$.
1. $b_2 \gets a_1^2 + 4a_2$; $b_4 \gets 2a_4 + a_1a_3$; $b_6 \gets a_3^2 + 4a_6$
2. $b_8 \gets a_1^2a_6 + 4a_2a_6 - a_1a_3a_4 + a_2a_3^2 - a_4^2$
3. $c_4 \gets b_2^2 - 24b_4$; $c_6 \gets -b_2^3 + 36b_2b_4 - 216b_6$
4. $\Delta \gets -b_2^2b_8 - 8b_4^3 - 27b_6^2 + 9b_2b_4b_6$
5. if $\Delta \neq 0$: $j \gets c_4^3/\Delta$ (@sec:glaw-j-invariant)
6. return $b_2, b_4, b_6, b_8, c_4, c_6, \Delta$ and $j$
:::

The methods `Invariants` and `J` in `examples/T4/ellcurve/invariants.go` carry out these steps over $\mathbb{Q}$ and $\mathbb{F}_p$. The tests check the table above and @eq:glaw-identities.

::: check chk:glaw-weierstrass
1. Write $y^2 + xy + y = x^3$ as $[a_1, a_2, a_3, a_4, a_6]$ and find $b_2$, $b_4$, $b_6$.
2. Is the curve $y^2 = x^3 + 1$ nonsingular over $\mathbb{F}_3$?
3. Why does the coefficient $a_5$ not appear?
:::
