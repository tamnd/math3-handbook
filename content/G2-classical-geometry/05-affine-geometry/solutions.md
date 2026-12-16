---
title: Solutions
---

## Check yourself

::: answer chk:afg-spaces
1. $2P - Q$ is a point (weight sum $1$), $P + Q - 2R = (P - R) + (Q - R)$ is a vector (sum $0$), and $P + Q$ is neither (sum $2$).
2. $(1 - 2 - 3, 2, 3) = (-4, 2, 3)$.
3. The midpoint of $AB$.
:::

::: answer chk:afg-subspaces
1. The direction is the plane $x + y + z = 0$, and the dimension is $2$.
2. No. All four points lie in the plane $x + y + z = 1$.
3. No. They do not meet, since $z = 0$ on $\ell$ and $z = 1$ on $m$, and their directions differ. The lines are skew, and $\ell \vee m = \mathbb{R}^3$ has the dimension $3$.
:::

::: answer chk:afg-maps
1. $f(x, y) = (x + 2y, \ y)$, a bijection.
2. $(M, t)(N, s) = (2I, (1, 2))$ and $(N, s)(M, t) = (2I, (1, 1))$. They do not commute.
3. $C - B = (C - A) - (B - A) = 2 (B - A)$, so the ratio is $2$.
:::

::: answer chk:afg-fundamental
1. No. The line $y = x$ goes to the curve $x = y^3$.
2. The images $f(S_0) \subset \dots \subset f(S_k)$ are affine subspaces, each a proper subset of the next, so the dimensions increase at each step from $0$.
3. $(x, y) \mapsto (x^3, y^3)$ sends the line $y = mx$ onto $y = m^3 x$.
:::

::: answer chk:afg-ceva-menelaus
1. $\overline{AR}/\overline{RB} = 1/2$, so $R = \tfrac23 A + \tfrac13 B$.
2. $\overline{AR}/\overline{RB} = -1/2$, so $R = 2A - B$.
3. No: the weights of $(1 : 1 : -2)$ have the sum $0$. $(1 : 1 : -1)$ is the point $A + B - C$.
:::

::: answer chk:afg-convexity
1. Yes, it lies above the graph of $1/x$. No, it holds $(1, 1)$ and $(-1, -1)$ but not $(0, 0)$.
2. $\{ (0, 0), (2, 2) \}$ and $\{ (2, 0), (0, 2) \}$, which meet at $(1, 1)$.
3. Yes, by @thm:afg-helly. In space no: take the faces of a tetrahedron.
:::

::: answer chk:afg-compute
1. $2 \cdot 3 - 1 \cdot 1 = 5 > 0$, so they turn counterclockwise.
2. $(2/5, 2/5, 1/5)$.
3. $(0, 0)$, $(2, 0)$, $(1, 1)$. The test with $\le 0$ removes $(1, 0)$, which lies on an edge.
:::

## Exercises

::: solution exr:afg-centroid-incentre
The centroid is $(4/3, 1)$. With $a = 5$, $b = 3$, $c = 4$, the incentre is $(3B + 4C)/12 = (1, 1)$, at the distance $1$ from the three side lines.
:::

::: solution exr:afg-triangle-map
$f(x, y) = (-2x + 2, \ 2x + 2y - 2)$, and $f(0, 0) = (2, -2)$.
:::

::: solution exr:afg-span-three
The differences from $P = (1, 0, 0)$ are $(-1, 1, 1)$ and $(1, 1, 0)$, which are independent. The span is the plane $x - y + 2z = 1$.
:::

::: solution exr:afg-medians
In the equilateral triangle the point $G = (1, \sqrt3 / 3)$ lies on the three medians by symmetry, and the median from $A$ ends at $M = (3/2, \sqrt3/2)$ with $M - G = \tfrac12 (G - A)$. The affine bijection onto another triangle maps medians to medians and keeps the ratio $2$ by @prop:afg-ratio-kept.
:::

::: solution exr:afg-varignon-area
Twice the area of $ABCD$ is
$$ (B - A) \times (C - A) + (C - A) \times (D - A) = (C - A) \times (D - A) - (C - A) \times (B - A) = (C - A) \times (D - B) . $$
By @prop:afg-varignon, $L - K = \tfrac12 (C - A)$ and $N - K = \tfrac12 (D - B)$, so the parallelogram has the area $\tfrac14 |(C - A) \times (D - B)|$, which is half the area of $ABCD$.
:::

::: solution exr:afg-area-ratio
The edge vectors $u$, $v$ of a triangle go to $Mu$, $Mv$, and $Mu \times Mv = \det M \, (u \times v)$. So areas are multiplied by $|\det M|$. For the medians, map the triangle to an equilateral one, where the six small triangles are congruent.
:::

::: solution exr:afg-agl-line
There are $p(p - 1)$ maps $x \mapsto ax + b$ with $a \ne 0$. By @prop:afg-semidirect, $|\mathrm{AGL}_2(\mathbb{F}_q)| = q^2 (q^2 - 1)(q^2 - q)$, which is $24$ for $q = 2$.
:::

::: solution exr:afg-helly-nonconvex
Take three disjoint discs and the three unions of two of them. For four connected sets, let $p_1, p_2, p_3, p_4$ be the corners of a square in order, and let $S_i$ be the path along the two sides of the square that do not end at $p_i$. Then $S_1 \cap S_3 = \{ p_2, p_4 \}$ and $S_2 \cap S_4 = \{ p_1, p_3 \}$. The proof needs $C_k$ convex to conclude $\operatorname{conv} \{ X_i : i \in I \} \subseteq C_k$.
:::

::: hint exr:afg-fundamental-rationals
Steps 1 to 3 use only the field operations and $2 \ne 0$, so they hold over $\mathbb{Q}$. Step 3 gives an automorphism $\varphi$ of $\mathbb{Q}$. Then $\varphi(1) = 1$ and $q \varphi(p/q) = \varphi(p) = p$, so $\varphi$ is the identity.
:::

::: hint exr:afg-caratheodory
The $k \ge n + 2$ points have a dependence with some $c_i > 0$. Let $t$ be the least $\lambda_i / c_i$ with $c_i > 0$. The weights $\lambda_i - t c_i$ give $X$, and one of them is $0$.
:::

::: hint exr:afg-helly-infinite
(1) For intervals $[a_i, b_i]$ that meet two by two, each $a_i \le$ each $b_j$, so $\max_i a_i$ lies in all of them. (2) Fix $K$ in the family. The sets $K \cap C$ are closed in the compact set $K$, and by @thm:afg-helly each finite number of them meet. (3) No number is at least $k$ for each $k$.
:::

::: hint exr:afg-f2-bijections
(1) There are $4! = 24$ bijections and $24$ affine bijections. (2) The map fixes the affine basis $(0, 1, 0)$, $(0, 0, 1)$, $(1, 1, 0)$, $(0, 1, 1)$ and is not the identity. (3) Over $\mathbb{F}_2$ each set contains the line through each two of its points, and Step 1 divides by $2$. The four points of a plane have the sum $0$. The image of the plane $x = 0$ has the sum $(1, 0, 0)$.
:::

::: hint exr:afg-helly-discs
If the discs meet, the leftmost common point is the leftmost point of one disc or a crossing of two circles. Test these points against all discs, with a small tolerance.
:::

::: hint exr:afg-mobius-areas
(1) Write $X_i = A + y_i (B - A) + z_i (C - A)$ and expand $(X_2 - X_1) \times (X_3 - X_1)$. (2) The cevians meet two by two at $(4 : 1 : 2)$, $(2 : 4 : 1)$ and $(1 : 2 : 4)$, and the determinant is $49 = 7^3 / 7$.
:::

::: hint exr:afg-helly-sharp
Let $v_0, \dots, v_n$ be an affine basis of $\mathbb{R}^n$ and let $F_i$ be the convex hull of all $v_j$ with $j \ne i$, the face opposite $v_i$. Each $n$ faces meet in a corner. A point in all faces has all barycentric coordinates $0$.
:::

::: hint exr:afg-radon-sharp
A Radon partition gives a dependence $\sum_i c_i X_i = 0$ with $\sum_i c_i = 0$. For four points, no three on one line, the dependences form a line and no $c_i$ is $0$, so the signs fix the partition. Three signs of one kind and one of the other give (a), and two of each kind give (b).
:::
