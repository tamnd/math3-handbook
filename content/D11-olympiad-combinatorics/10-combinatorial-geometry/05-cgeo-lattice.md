---
title: Lattice points
---

A lattice point is a point of the plane with integer coordinates. A lattice polygon is a polygon whose corners are lattice points. For a lattice polygon we write $I$ for the number of lattice points inside it and $B$ for the number of lattice points on its boundary. The corners count in $B$, and so do the lattice points inside the sides.

## Points on a segment

::: lemma lem:cgeo-segment (Lattice points on a segment)
Let $P$ and $Q$ be lattice points with $Q - P = (a, b) \ne (0, 0)$, and let $d = \gcd(a, b)$. Then the segment $PQ$ holds exactly $d + 1$ lattice points, and they cut it into $d$ equal parts.
:::

::: proof
Move $P$ to the origin. Write $a = d a'$ and $b = d b'$, so $\gcd(a', b') = 1$. The $d + 1$ points $k (a', b')$ for $k = 0, 1, \dots, d$ are lattice points on the segment, equally spaced. Conversely, let $t (a, b)$ with $0 \le t \le 1$ be a lattice point, so $ta$ and $tb$ are integers. By the [[greatest-common-divisor|Bézout identity]] there are integers $u$, $v$ with $u a' + v b' = 1$. Then $td = u (t a) + v (t b)$ is an integer, so $t = k/d$ for an integer $k$ with $0 \le k \le d$.
:::

So the lattice points on the boundary of a lattice polygon come from the sides: a side with vector $(a, b)$ adds $\gcd(a, b)$ points, its far end and the points inside it.

## Pick's theorem

::: theorem thm:cgeo-pick (Pick's theorem)
The area of every lattice polygon is

$$
I + \frac{B}{2} - 1.
$$ {#eq:cgeo-pick}
:::

@fig:cgeo-pick shows the formula on a polygon with 9 corners and the step of the proof for triangles. The theorem appeared in 1899 [@pick1899]. The proof shows that the area and the formula change in the same way when we cut a polygon in two, and then checks them on small pieces.

::: figure fig:cgeo-pick {fig=d11-cgeo-pick}
Left: a lattice polygon with 9 corners. It holds $I = 19$ lattice points inside, the filled dots, and $B = 16$ on the boundary, the hollow dots, and its area is $19 + 8 - 1 = 26$. Right: the triangle with corners $(0, 0)$, $(5, 2)$ and $(2, 4)$ is the $5 \times 4$ rectangle minus three right triangles, shaded. Its area is $20 - 5 - 4 - 3 = 8 = 7 + 2 - 1$.
:::

::: proof
Write $f(P) = I + B/2 - 1$ for a lattice polygon $P$. The proof has four steps.

*Step 1: $f$ adds up.* Let a segment between two lattice points of the boundary of $P$ cut $P$ into two lattice polygons $P_1$ and $P_2$, and let the segment hold $k$ lattice points. Its two ends lie on the boundary of $P$, and its other $k - 2$ lattice points lie inside $P$ but on the boundaries of $P_1$ and $P_2$. So

$$
I = I_1 + I_2 + (k - 2), \qquad B = B_1 + B_2 - 2k + 2,
$$

since the $k$ points of the segment are counted in both $B_1$ and $B_2$, and only the two ends belong to $B$. Then $f(P) = I_1 + I_2 + \frac{B_1 + B_2}{2} - 2 = f(P_1) + f(P_2)$. The area adds up in the same way. So if two of $P$, $P_1$, $P_2$ satisfy Pick's formula, the third does too.

*Step 2: rectangles.* Let $R$ be a rectangle with sides $a$ and $b$ along the grid lines. Then $I = (a - 1)(b - 1)$ and $B = 2a + 2b$, so $f(R) = ab$, which is the area.

*Step 3: triangles.* A diagonal of the rectangle $R$ cuts it into two right triangles with legs $a$ and $b$. The half turn about the centre of $R$ maps the lattice to itself and swaps the two triangles, so they have the same value of $f$. By Step 1 each has $f = ab/2$, which is its area. A general lattice triangle $T$ lies in the smallest rectangle with sides on the grid lines that holds it. In the usual case of @fig:cgeo-pick, the rectangle is $T$ together with three right triangles of this kind, glued along sides of $T$. Step 1 applied three times gives Pick's formula for $T$. The other cases, where $T$ has a side along a grid line or the rectangle needs a further small rectangle, go in the same way (@exr:cgeo-pick-cases).

*Step 4: polygons.* Triangulate $P$ by @thm:cgeo-triangulation. The triangles are lattice triangles, since their corners are corners of $P$. We use induction on the number of triangles. If there are two or more, a diagonal of the triangulation cuts $P$ into two triangulated lattice polygons with fewer triangles, and Step 1 finishes the step.
:::

::: corollary cor:cgeo-empty (Empty lattice triangles)
A lattice triangle with no lattice points other than its corners, inside or on its sides, has area $1/2$.
:::

::: proof
Here $I = 0$ and $B = 3$, and @eq:cgeo-pick gives $0 + 3/2 - 1 = 1/2$.
:::

Pick's theorem does not extend to three dimensions. In 1957 Reeve found lattice tetrahedra with no lattice points except their corners and with volumes as large as we like [@reeve1957]; @exr:cgeo-reeve asks for them.

## Visible points

Stand at the origin of an orchard with a tree at every other lattice point. A tree at $(a, b)$ is visible when no other tree stands on the open segment from the origin to $(a, b)$.

::: proposition prop:cgeo-visible (Visible lattice points)
A lattice point $(a, b) \ne (0, 0)$ is visible from the origin exactly when $\gcd(a, b) = 1$.
:::

::: proof
By @lem:cgeo-segment the segment from the origin to $(a, b)$ holds $\gcd(a, b) + 1$ lattice points. Its two ends are two of them, so the open segment holds $\gcd(a, b) - 1$ trees. This is zero exactly when $\gcd(a, b) = 1$.
:::

::: lean prop:cgeo-visible
:::

::: example ex:cgeo-hidden-block (A hidden block)
For every $n \ge 1$ there is an $n \times n$ block of lattice points, none of them visible from the origin.

We want integers $a, b > 0$ such that $\gcd(a + i, b + j) > 1$ for all $i, j$ in $\{0, 1, \dots, n - 1\}$. Take $n^2$ different primes $p_{ij}$, one for each pair $(i, j)$. By the [[chinese-remainder-theorem|Chinese remainder theorem]] there is an $a > 0$ with $a \equiv -i \pmod{p_{ij}}$ for all pairs, since the moduli are coprime. In the same way there is a $b > 0$ with $b \equiv -j \pmod{p_{ij}}$ for all pairs. Then $p_{ij}$ divides both $a + i$ and $b + j$, and by @prop:cgeo-visible the point $(a + i, b + j)$ is hidden. For $n = 2$ the primes $p_{00} = 2$, $p_{01} = 7$, $p_{10} = 5$ and $p_{11} = 3$ give $a = 14$ and $b = 20$, and the block of $(14, 20)$, $(14, 21)$, $(15, 20)$, $(15, 21)$ is hidden.
:::

The visible points are not rare: @exr:cgeo-visible-count counts them in a small square, and about $6/\pi^2$, or 61 percent, of the points in a large square are visible.

::: check chk:cgeo-lattice
1. The triangle with corners $(0, 0)$, $(4, 0)$ and $(0, 6)$ has how many lattice points on its boundary and how many inside?
2. Is the point $(12, 18)$ visible from the origin? How many lattice points does the segment from the origin to it hold?
3. The square with corners $(0, 0)$, $(1, 2)$, $(-1, 3)$ and $(-2, 1)$ has what area, and what are $B$ and $I$?
4. In Step 1 of the proof of @thm:cgeo-pick, why does the count of $I$ gain $k - 2$ and not $k$?
:::
