---
title: Dihedral groups
---

The square has 8 symmetries, the triangle 6 and the snowflake, which has the symmetries of a regular hexagon, 12. This section proves the pattern for every regular polygon: a regular $n$-gon has exactly $2n$ symmetries. They are built from one turn and one reflection.

## Three points fix a symmetry

::: lemma lem:grp-three-points (Three points fix a map that keeps distances)
Let $g$ be a map of the plane to itself that keeps distances. If $g$ fixes three points $A$, $B$, $C$ that do not lie on one line, then $g$ is the identity. So two such maps that agree at $A$, $B$ and $C$ are equal.
:::

::: proof
Let $P$ be any point and $P' = g(P)$. Then $|P' - A| = |g(P) - g(A)| = |P - A|$, and the same holds for $B$ and $C$. Suppose $P' \neq P$. The points at equal distance from $P$ and from $P'$ form a line, the perpendicular bisector of the segment $PP'$. So $A$, $B$ and $C$ lie on that line, which is false. Hence $P' = P$ for every $P$. For the second claim, let $g$ and $h$ be bijections that keep distances and agree at $A$, $B$, $C$. Then $h^{-1}g$ keeps distances and fixes the three points, so $h^{-1}g = e$ and $g = h$.
:::

## The rotation and the reflection

Let $n \geq 3$, and let $P$ be a regular $n$-gon with the centre $O$. Number its corners $p_1, p_2, \dots, p_n$ counterclockwise. We read the indices modulo $n$, so $p_{n+1} = p_1$ and $p_0 = p_n$.

::: definition def:grp-dihedral (Dihedral group)
The **dihedral group** $D_n$ is the group of the symmetries of a regular $n$-gon, with composition as the operation. In it, $r$ is the turn about the centre by $360/n$ degrees counterclockwise, and $s$ is the reflection in the line through the centre and the corner $p_1$.
:::

::: lean def:grp-dihedral
:::

The turn $r$ sends each corner $p_k$ to $p_{k+1}$. The reflection $s$ fixes $p_1$ and sends $p_k$ to $p_{2-k}$: it swaps $p_2$ with $p_n$, $p_3$ with $p_{n-1}$, and so on. Some books write $D_{2n}$ for this group, with its order in the index. The name comes from the Greek for "two faces": a regular polygon cut from card has two faces, and the reflections turn it over.

::: theorem thm:grp-dihedral-elements (The elements of $D_n$)
The group $D_n$ has exactly $2n$ elements,
$$ e, \ r, \ r^2, \ \dots, \ r^{n-1}, \qquad s, \ rs, \ r^2 s, \ \dots, \ r^{n-1} s . $$
The $r^k$ are the turns by $360k/n$ degrees, and the $r^k s$ are reflections.
:::

::: proof
Let $g$ be a symmetry of $P$. As in @sec:grp-symmetries, $g$ maps corners to corners, since a corner is a point of $P$ that lies inside no segment in $P$. The distance from $p_i$ to $p_j$ is smallest when the two are neighbours, that is, when $j = i \pm 1$. So $g$ maps neighbours to neighbours. Say $g(p_1) = p_{1+k}$. Then $g(p_2)$ is a neighbour of $p_{1+k}$, so it is $p_{2+k}$ or $p_k$.

In the first case $g$ agrees with $r^k$ at $p_1$ and $p_2$. It also agrees at $p_3$: this is the neighbour of $p_2$ other than $p_1$, so $g(p_3)$ is the neighbour of $p_{2+k}$ other than $p_{1+k}$, which is $p_{3+k}$. The points $p_1$, $p_2$, $p_3$ do not lie on a line, so $g = r^k$ by @lem:grp-three-points. In the second case $g$ agrees with $r^k s$ at $p_1$ and $p_2$, since $r^k s$ sends $p_1$ to $p_{1+k}$ and $p_2$ to $p_{n+k} = p_k$. The same argument gives $g = r^k s$.

So every symmetry is in the list. The $2n$ elements of the list are distinct, since they send the pair $(p_1, p_2)$ to $2n$ different pairs. Each $r^k s$ reverses the order of the corners around the centre, so it is not a turn. The matrices at the end of this section show that it is a reflection.
:::

::: lean thm:grp-dihedral-elements
:::

## Computing in D_n

A product in $D_n$ can be computed from three rules.

::: proposition prop:grp-dihedral-relations (The rules of $D_n$)
In $D_n$,
$$ r^n = e, \qquad s^2 = e, \qquad srs = r^{-1} . $$
Hence $s r^k = r^{-k} s$ for every integer $k$, and every reflection $r^k s$ is its own inverse.
:::

::: proof
The turn $r^n$ is by $360$ degrees, which is $e$. A reflection done twice is $e$. For the third rule, compare $srs$ and $r^{-1}$ at two neighbouring corners. The map $srs$ sends $p_1$ to $s(r(p_1)) = s(p_2) = p_n$, and $p_2$ to $s(r(p_n)) = s(p_1) = p_1$. The turn $r^{-1}$ sends $p_1$ to $p_n$ and $p_2$ to $p_1$ as well. As in the proof of @thm:grp-dihedral-elements, a symmetry is fixed by the images of two neighbouring corners, so $srs = r^{-1}$.

From $srs = r^{-1}$ and $s = s^{-1}$ we get $sr = r^{-1}s$. Then $sr^k = r^{-1}sr^{k-1} = \dots = r^{-k}s$ for $k \geq 1$, and the case $k < 0$ follows by taking inverses. Finally $(r^k s)(r^k s) = r^k r^{-k} s s = e$.
:::

::: lean prop:grp-dihedral-relations
:::

@fig:grp-dihedral-polygon traces the third rule on a pentagon. With the rules, every product reduces to the normal form $r^a$ or $r^a s$. For all integers $a$ and $b$,
$$ r^a \cdot r^b = r^{a+b}, \quad r^a \cdot r^b s = r^{a+b} s, \quad r^a s \cdot r^b = r^{a-b} s, \quad r^a s \cdot r^b s = r^{a-b} , $$ {#eq:grp-dihedral-products}
with the exponents read modulo $n$. For example, in $D_4$, $(rs)(r^3 s) = r^{1-3} = r^{-2} = r^2$.

::: figure fig:grp-dihedral-polygon {fig=a3-grp-dihedral-polygon width=0.95}
The rule $srs = r^{-1}$ on a regular pentagon. From the left: the start, after $s$ (the reflection in the dashed vertical axis), after $r$ (the turn by $72$ degrees counterclockwise), and after $s$ again. The last pentagon is the first one turned by one step clockwise.
:::

::: example ex:grp-dihedral-table-rule (Reading the table of the triangle)
For $n = 3$, @eq:grp-dihedral-products gives the table of @fig:grp-triangle-table. The row $s$ and the column $r$ hold $s \cdot r = r^0 s \cdot r^1 = r^{-1} s = r^2 s$. The row $r^2 s$ and the column $rs$ hold $r^{2-1} = r$. The four formulas are the four blocks of the figure: turn times turn is a turn, and reflection times reflection is a turn.
:::

## D_n as a group of matrices

Put the centre of the polygon at the origin and the corner $p_1$ at $(1, 0)$. Then the corners are $p_k = (\cos\theta_k, \sin\theta_k)$ with $\theta_k = 2\pi(k - 1)/n$. Let $\theta = 2\pi/n$. The turn $r$ and the reflection $s$ in the horizontal axis are the orthogonal matrices
$$ r = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}, \qquad s = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix} . $$
Their products are
$$ r^k = \begin{bmatrix} \cos k\theta & -\sin k\theta \\ \sin k\theta & \cos k\theta \end{bmatrix}, \qquad r^k s = \begin{bmatrix} \cos k\theta & \sin k\theta \\ \sin k\theta & -\cos k\theta \end{bmatrix} . $$
By @prop:orth-two-by-two, the matrix $r^k s$ is the reflection in the line through the origin at the angle $k\theta/2 = \pi k/n$. So the axes of the $n$ reflections are spaced by $180/n$ degrees. For odd $n$ each axis passes through one corner and the midpoint of the opposite side. For even $n$, half of the axes pass through two opposite corners and half through the midpoints of two opposite sides, as for the square in @fig:grp-opening.

Thus $D_n$ is a set of $2n$ matrices in $\mathrm{O}(2)$, closed under products and inverses. The turns $r^k$ have determinant $1$ and the reflections $r^k s$ have determinant $-1$. Since the determinant of a product is the product of the determinants, a product of two reflections is a turn, as the triangle table showed.

The same rules make sense for $n = 2$. A "polygon" with two corners is a segment, and the group generated by the half turn $r$ and the reflection $s$ is the Klein four-group of the rectangle. Some books also allow $n = 1$, and then $D_1$ has two elements, $e$ and $s$.

::: check chk:grp-dihedral
1. Write $r^3 s r^2$ in $D_5$ in the normal form $r^a s$.
2. What is the inverse of $r^2$ in $D_6$? And of $r^2 s$?
3. Which elements of $D_4$ commute with every element of $D_4$?
:::
