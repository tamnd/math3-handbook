---
title: Cubics with a rational point
---

The cubics $u^3 + v^3 = k$ of Diophantus and Euler have no term $y^2$ in sight. This section shows that a nonsingular cubic with a rational flex is a Weierstrass equation in disguise.

## Moving the flex to infinity

A *projective change of coordinates* over $K$ replaces $x$, $y$, $z$ by three linear forms in them, with coefficients in $K$ and an invertible matrix. It maps lines to lines, nonsingular cubics to nonsingular cubics, flexes to flexes, and $K$-points to $K$-points.

::: theorem thm:glaw-cubic-to-weierstrass (Nagell's reduction for a cubic with a rational flex)
Let $C$ be a nonsingular plane cubic over $K$, and let $P \in C(K)$ be a flex. Then a projective change of coordinates over $K$ takes $C$ to a Weierstrass equation, and $P$ to the point $O = [0 : 1 : 0]$.
:::

::: proof
Let $T$ be the tangent line at $P$. Its coefficients are the partial derivatives of the cubic at $P$, so it is defined over $K$.

Step 1: choose coordinates. Let the new $z$ cut out $T$, let the new $x$ vanish at $P$ and be independent of $z$, and let $y(P) \neq 0$. Then $P = [0 : 1 : 0]$ and $T$ is $z = 0$.

Step 2: read off the shape. Since $T$ meets $C$ only at $P$, the cubic form $F$ of $C$ has $F(x, y, 0) = cx^3$ with $c \neq 0$. So
$$ F = cx^3 + dy^2z + exyz + fyz^2 + gx^2z + hxz^2 + kz^3 . $$ {#eq:glaw-nagell-form}
At $P$ the only partial derivative that can be nonzero is $F_z = d$, so $d \neq 0$.

Step 3: scale. In the chart $z = 1$, put $x = -\tfrac{d}{c}X$ and $y = \tfrac{d}{c}Y$. Then $cx^3 = -\tfrac{d^3}{c^2}X^3$ and $dy^2 = \tfrac{d^3}{c^2}Y^2$. Dividing $F$ by $d^3/c^2$ gives
$$ Y^2 + a_1XY + a_3Y = X^3 + a_2X^2 + a_4X + a_6 , $$
with
$$ a_1 = -\frac{e}{d} , \quad a_2 = -\frac{g}{d} , \quad a_3 = \frac{cf}{d^2} , \quad a_4 = \frac{ch}{d^2} , \quad a_6 = -\frac{c^2k}{d^3} . $$
This is a Weierstrass equation, and the point $P$ at infinity in the direction of the $y$-axis is its point $O$.
:::

The flex matters, since $O$ is a flex and a linear change maps flexes to flexes. A cubic with a rational point that is not a flex still has a Weierstrass model, but the change is no longer linear. Nagell gave a construction for that case too [@nagell1928], and @exr:glaw-nagell follows it.

The change maps lines to lines and $P$ to $O$, so it carries the chord-and-tangent group of $C(K)$ with zero $P$ to the group of @def:glaw-group.

## The Fermat cubic

Take $u^3 + v^3 = kw^3$ with $k \in \mathbb{Q}$, $k \neq 0$; for $k = 1$ this is the Fermat cubic (@fig:glaw-fermat-cubic). The gradient at $[1 : -1 : 0]$ is $(3, 3, 0)$, so the tangent is $u + v = 0$. It meets the cubic where $-kw^3 = 0$, that is, at $[1 : -1 : 0]$ three times, so this point is a rational flex.

The proof of @thm:glaw-cubic-to-weierstrass gives the coordinates. Take $z = u + v$, which cuts out the tangent, $x = w$, which vanishes at the flex, and $y = u - v$. Then $u = (y + z)/2$ and $v = (z - y)/2$, and
$$ u^3 + v^3 = (u + v)\big( (u + v)^2 - 3uv \big) = z \cdot \frac{z^2 + 3y^2}{4} . $$
The cubic becomes $-4kx^3 + 3y^2z + z^3 = 0$, of the shape @eq:glaw-nagell-form with $c = -4k$, $d = 3$ and the constant term 1. Step 3 and a scaling with $u = \tfrac13$ give the next proposition, which can also be checked directly.

::: proposition prop:glaw-fermat-cubic (The Fermat cubic as a Weierstrass equation)
Let $k \in \mathbb{Q}$ with $k \neq 0$. The maps
$$ (u, v) \mapsto (X, Y) = \left( \frac{12k}{u + v}, \frac{36k(u - v)}{u + v} \right) , \qquad (X, Y) \mapsto (u, v) = \left( \frac{36k + Y}{6X}, \frac{36k - Y}{6X} \right) $$
are inverse bijections between the rational points of $u^3 + v^3 = k$ and the rational points of
$$ Y^2 = X^3 - 432k^2 $$ {#eq:glaw-fermat-model}
other than $O$. The point $[1 : -1 : 0]$ at infinity of the cubic corresponds to $O$.
:::

::: proof
A rational point of the affine cubic has $u + v \neq 0$, since $u + v = 0$ would give $u^3 + v^3 = 0 \neq k$. A rational point of @eq:glaw-fermat-model has $X \neq 0$, since $X = 0$ would give $Y^2 = -432k^2 < 0$. So both maps are defined.

Let $(X, Y)$ be on @eq:glaw-fermat-model and let $(u, v)$ be its image. Then $u + v = 12k/X$ and $uv = (1728k^2 - X^3)/(36X^2)$, so $(u + v)^2 - 3uv = X/12$ and $u^3 + v^3 = k$.

Since $u - v = Y/(3X)$, the first map sends $(u, v)$ back to $(X, Y)$. In the other order, $(36k + Y)/(6X) = 72ku/(72k) = u$, and in the same way the second coordinate is $v$. The image of the first map lies on @eq:glaw-fermat-model because the maps come from the change of coordinates above, which takes $[1 : -1 : 0]$ to $O$.
:::

For $k = 1$ the model is $Y^2 = X^3 - 432$, with $j = 0$. The points $(1, 0)$ and $(0, 1)$ go to $(12, 36)$ and $(12, -36)$. Euler proved that $u^3 + v^3 = w^3$ has no solution in nonzero integers [@weil1984]. In the language of this chapter, his theorem says that $Y^2 = X^3 - 432$ has exactly three rational points: $O$ and $(12, \pm 36)$. The tangent at $(12, 36)$, of slope 6, meets the curve only there, so $2(12, 36) = (12, -36)$, and the group is cyclic of order 3.

## Sums of two rational cubes

Which rational numbers are sums of two rational cubes? On the model, the swap of $u$ and $v$ is the map $P \mapsto -P$.

::: example ex:glaw-sum-cubes-nine (The number 9)
The point $(1, 2)$ of $u^3 + v^3 = 9$ goes to $P = (36, -108)$ on $Y^2 = X^3 - 34992$. Then $2P = (252, 3996)$ goes back to
$$ \left( \frac{20}{7} \right)^3 + \left( -\frac{17}{7} \right)^3 = \frac{8000 - 4913}{343} = \frac{3087}{343} = 9 . $$
Then $3P = (73, -595)$ gives $u = -271/438$ and $v = 919/438$, a third solution.
:::

::: example ex:glaw-sum-cubes-seven (The number 7)
The cubic $u^3 + v^3 = 7$ has the point $(2, -1)$, which goes to $P = (84, 756)$ on $Y^2 = X^3 - 21168$. Then $2P = (28, 28)$ goes back to $(5/3, 4/3)$, and indeed $125 + 64 = 7 \cdot 27$. Then $3P = (57, -405)$ gives $(-17/38, 73/38)$.
:::

The number 7 is not a sum of two positive integer cubes, but the group law finds two positive rational cubes in two steps. A single solution generates infinitely many unless it is a torsion point.

::: figure fig:glaw-fermat-cubic {fig=t4-glaw-fermat-cubic width=0.95}
Left: the real Fermat cubic $u^3 + v^3 = 1$, with its asymptote $u + v = 0$, which is the tangent at the flex $[1 : -1 : 0]$ at infinity. Right: its Weierstrass model $Y^2 = X^3 - 432$. The points $(1, 0)$ and $(0, 1)$ on the left correspond to $(12, 36)$ and $(12, -36)$ on the right, and the flex at infinity corresponds to $O$.
:::

::: check chk:glaw-nagell
1. In @eq:glaw-nagell-form, why is $d \neq 0$?
2. Which point of $Y^2 = X^3 - 432 \cdot 81$ corresponds to the solution $(2, 1)$ of $u^3 + v^3 = 9$?
3. What does the map $(u, v) \mapsto (v, u)$ do on the model?
:::
