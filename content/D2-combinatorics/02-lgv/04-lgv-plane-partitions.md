---
title: Plane partitions and lozenge tilings
---

A partition of D1 is a weakly decreasing sequence of numbers. A plane partition is a weakly decreasing array. This section counts the plane partitions that fit in a box. They have three faces: stacks of cubes, tilings of a hexagon by rhombi, and families of lattice paths that do not meet. The paths turn the count into a determinant.

## Plane partitions in a box

::: definition def:lgv-plane-partition (Plane partition)
Let $a, b, c \ge 1$. A **plane partition** in the $a \times b \times c$ box is an $a \times b$ array $\pi = (\pi_{ij})$ of integers with $0 \le \pi_{ij} \le c$ that decrease weakly along each row and down each column: $\pi_{ij} \ge \pi_{i,j+1}$ and $\pi_{ij} \ge \pi_{i+1,j}$. We write $\operatorname{PP}(a, b, c)$ for the number of them.
:::

::: lean def:lgv-plane-partition
:::

Each row of $\pi$ is a partition with at most $b$ parts, each at most $c$, as in @def:integer-partition, if we drop the zeros. So for $a = 1$ the count is the number of such partitions, $\operatorname{PP}(1, b, c) = \binom{b + c}{b}$ (@exr:lgv-one-row). The array
$$ \pi = \begin{pmatrix} 2 & 2 & 1 \\ 2 & 1 & 0 \end{pmatrix} $$
is a plane partition in the $2 \times 3 \times 2$ box. Put $\pi_{ij}$ unit cubes on the square $(i, j)$ of the floor of the box, as in @fig:lgv-cubes. The conditions say that the cubes are pushed into the back corner: with each cube, the stack contains the cubes behind it, to its left and below it.

::: figure fig:lgv-cubes {fig=d2-lgv-cubes width=0.8}
The plane partition $\pi$ as a stack of eight cubes in the corner of the $2 \times 3 \times 2$ box. The rows of $\pi$ run along one axis of the floor and the columns along the other, and $\pi_{ij}$ is the height of the stack on the square $(i, j)$. The faces of the three directions are coloured differently.
:::

This picture shows a symmetry that the array hides. A set of cubes in the box is a stack of this kind exactly when, with each cube, it contains all cubes with smaller or equal coordinates. That condition treats the three axes alike, so $\operatorname{PP}(a, b, c)$ does not change when we permute $a$, $b$ and $c$.

## Lozenge tilings

Draw the stack in the plane as the eye sees it from far away in the direction $(1, 1, 1)$. Let $e_1$, $e_2$ and $e_3$ be three unit vectors in the plane at angles of $120°$ to each other, with $e_3$ pointing up. Send the point $(x, y, z)$ of space to $x e_1 + y e_2 + z e_3$. The box goes to a hexagon $H(a, b, c)$ with the angles $120°$ and the sides $a$, $b$, $c$, $a$, $b$, $c$. Each unit square in space that is parallel to two of the axes goes to a rhombus with the sides 1 and the angles $60°$ and $120°$. Such a rhombus is a [lozenge]{.idx}.

::: definition def:lgv-lozenge-tiling (Lozenge tiling)
The lines in the plane parallel to $e_1$, $e_2$ and $e_3$ through the points $u e_1 + v e_2$ with $u, v \in \mathbb{Z}$ cut the plane into unit triangles. A lozenge is the union of two unit triangles with a common side. A **lozenge tiling** of a region is a set of lozenges that cover the region and have no common interior points.
:::

::: lean def:lgv-lozenge-tiling
:::

A lozenge has two sides parallel to two of the three vectors, so there are three kinds of lozenges. Note that $e_1 + e_2 + e_3 = 0$. So the short diagonal of a lozenge is parallel to the third vector, and each unit triangle has one side in each of the three directions. From the direction $(1, 1, 1)$ the eye sees the top of each stack and the faces that look along $+x$ and along $+y$. Where there are no cubes, it sees the floor and the two back walls. These faces form a lozenge tiling of $H(a, b, c)$, as in @fig:lgv-lozenges. There are $ab$ tops, $bc$ faces that look along $+x$ and $ca$ faces that look along $+y$.

::: figure fig:lgv-lozenges {fig=d2-lgv-lozenges width=0.62}
The plane partition $\pi$ as a lozenge tiling of the hexagon $H(2, 3, 2)$, with the lozenges of each kind coloured differently. The tops of the stacks and the floor give the lozenges of one colour.
:::

## Families of paths

The paths come from a lemma on two lattice paths side by side. For a lattice path, the heights of its steps E are the $y$-coordinates of these steps, in order.

::: lemma lem:lgv-side-by-side (Paths side by side) {lean="none: needs planar lattice-path geometry"}
Let $L$ be a lattice path from $(x_0, y_0)$ whose steps E lie at the heights $h_1 \le \dots \le h_r$. Let $L'$ be a lattice path from $(x_0 + 1, y'_0)$ with $y'_0 \le y_0$, whose steps E lie at the heights $h'_1 \le \dots \le h'_{r'}$ with $r' \ge r$. Then $L$ and $L'$ do not meet if and only if $h'_t < h_t$ for $t = 1, \dots, r$. In this case, at each height that both paths reach, all points of $L'$ lie to the right of all points of $L$.
:::

::: proof
At a height $h$ that it reaches, $L$ has the points $(x, h)$ with $x_0 + \lvert \{ t : h_t < h \} \rvert \le x \le x_0 + \lvert \{ t : h_t \le h \} \rvert$, and $L'$ the same with $x_0 + 1$ and the $h'_t$.

Suppose $h'_t < h_t$ for all $t \le r$. Each $t$ with $h_t \le h$ has $h'_t < h$. So the least $x$ of $L'$ at the height $h$ is at least $x_0 + 1 + \lvert \{ t : h_t \le h \} \rvert$, which is one more than the largest $x$ of $L$. So the points of $L'$ lie to the right, and the paths do not meet.

Suppose instead that $h'_t \ge h_t$ for some $t \le r$, and take the least such $t$. Put $h = h_t$. Both paths reach the height $h$, since $y'_0 \le y_0 \le h \le h'_t$. For $s < t$ we have $h'_s < h_s \le h$, and $h'_s \ge h'_t \ge h$ for $s \ge t$. So the least $x$ of $L'$ at the height $h$ is $x_0 + 1 + (t - 1) = x_0 + t$. The steps E of $L$ at the heights $h_1, \dots, h_t$ are all at most $h$, so the largest $x$ of $L$ there is at least $x_0 + t$, and its least $x$ is at most $x_0 + t - 1$. So the point $(x_0 + t, h)$ lies on both paths.
:::

::: proposition prop:lgv-plane-partition-tiling (Three pictures of a plane partition) {lean="none: three bijections, long"}
For $i = 1, \dots, a$ let $A_i = (i, -i)$ and $B_i = (i + b, c - i)$. There are bijections between the plane partitions in the $a \times b \times c$ box, the lozenge tilings of $H(a, b, c)$, and the lists of lattice paths $L_i$ from $A_i$ to $B_i$, $i = 1, \dots, a$, that do not meet.
:::

::: proof
*Plane partitions and paths.* Send row $i$ of $\pi$ to the path $L_i$ from $A_i$ whose steps E lie at the heights $\pi_{ib} - i \le \pi_{i,b-1} - i \le \dots \le \pi_{i1} - i$. These heights lie between $-i$ and $c - i$, so $L_i$ has $b$ steps E and $c$ steps N, and it ends at $B_i$. Each list of weakly decreasing rows with entries in $\{0, \dots, c\}$ gives one list of paths from the $A_i$ to the $B_i$, and conversely. Apply @lem:lgv-side-by-side to $L = L_i$ and $L' = L_{i+1}$, which starts at $A_i + (1, -1)$. The condition $h'_t < h_t$ reads $\pi_{i+1,j} - i - 1 < \pi_{ij} - i$, that is, $\pi_{i+1,j} \le \pi_{ij}$. So $L_i$ and $L_{i+1}$ do not meet exactly when rows $i$ and $i + 1$ satisfy the condition on the columns. Path $L_i$ reaches the heights from $-i$ to $c - i$, so a height that $L_i$ and $L_j$ reach, $i < j$, is reached by all paths between them. If all neighbours $L_i$, $L_{i+1}$ avoid each other, then at each such height the paths lie from left to right in the order $L_i, L_{i+1}, \dots, L_j$, so no two paths meet.

*Tilings and paths.* Call a lozenge with a side parallel to $e_1$ a lozenge of the first or second kind: its sides are parallel to $e_1, e_2$ or to $e_1, e_3$. It has two sides parallel to $e_1$, an upper one and a lower one. Take an edge parallel to $e_1$ inside $H(a, b, c)$. The unit triangle below it has no other side parallel to $e_1$. So in a tiling it lies in a lozenge of the third kind across the edge, or in a lozenge of the first or second kind with the edge as its upper side. The same holds for the triangle above the edge. Thus either the edge is the short diagonal of a lozenge of the third kind, or it is the lower side of one lozenge of the first two kinds and the upper side of another. An edge on the two sides of length $a$ of the hexagon has only one triangle inside, so it is always of the second type.

So a chain of lozenges of the first two kinds goes down from each edge on the upper side of length $a$. Each lozenge of the chain leads from its upper side to its lower side, and the chain ends on the lower side of length $a$. Crossing a lozenge of the first kind moves the edge by $e_2$, and one of the second kind by $-e_3$. Write the left end of an edge as $p_0 + u e_2 - v e_3$ with integers $u$ and $v$, for a fixed point $p_0$. Then the chain is a lattice path in the coordinates $(u, v)$, with E for the first kind and N for the second. With the right $p_0$, the edges of the upper side, counted from its lower end, sit at $A_1, \dots, A_a$, and those of the lower side at $B_1, \dots, B_a$. Two chains share no edge, so the paths do not meet.

Conversely, take paths $L_1, \dots, L_a$ that do not meet, and place the lozenges of the first two kinds along them. Two of these lozenges cannot overlap, since a common triangle would put its side parallel to $e_1$ on both chains. Every other unit triangle of $H(a, b, c)$ has its side parallel to $e_1$ off the paths, so this side is not on the boundary. So the triangle pairs with its neighbour across this side to a lozenge of the third kind, and this is the only way to complete the tiling. So tilings and families of paths determine each other.
:::

@fig:lgv-lozenge-paths shows the two chains of the tiling of @fig:lgv-lozenges. Chain $k$ runs in the slab $k - 1 \le x \le k$ of the box. It follows the profile of row $k$ of $\pi$, with a top for each entry of the row and a side face for each step down.

::: figure fig:lgv-lozenge-paths {fig=d2-lgv-lozenge-paths width=0.62}
The tiling of @fig:lgv-lozenges with its two chains of lozenges, coloured. Each chain starts at an edge of the upper right side, crosses three tops and two side faces, and ends on the lower left side.
:::

## MacMahon's formula

::: theorem thm:lgv-macmahon-box (MacMahon's box formula) {lean="none: rests on LGV and a determinant evaluation"}
For $a, b, c \ge 1$,
$$ \operatorname{PP}(a, b, c) = \det \left( \binom{b + c}{b - i + j} \right)_{i,j=1}^{a} = \prod_{i=1}^{a} \prod_{j=1}^{b} \prod_{k=1}^{c} \frac{i + j + k - 1}{i + j + k - 2} . $$ {#eq:lgv-macmahon}
:::

::: proof
The points $A_1, \dots, A_a$ are in southeast order, and so are $B_1, \dots, B_a$. A path from $A_i$ to $B_j$ has $b - i + j$ steps E and $c + i - j$ steps N, so by @eq:lgv-lattice-count the path matrix is the matrix in @eq:lgv-macmahon. By @prop:lgv-plane-partition-tiling, @lem:lgv-crossing and @thm:lgv-noncrossing-count, the determinant counts the plane partitions.

We prove the product for $a = 1$ and leave $a = 2$ to @exr:lgv-macmahon-two. For $a = 1$ the product over $k$ telescopes: $\prod_{k=1}^{c} \frac{j + k}{j + k - 1} = \frac{j + c}{j}$. Then $\prod_{j=1}^{b} \frac{j + c}{j} = \binom{b + c}{b}$, which is the determinant of the $1 \times 1$ matrix.

The product does not change when we permute $a$, $b$ and $c$, and neither does $\operatorname{PP}(a, b, c)$. So the cases $a = 1$ and $a = 2$ also give the cases $c = 1$ and $c = 2$.
:::

The product for all $a$ needs an evaluation of the determinant, which is longer, and we do not give it here; see [@stanley1999, Chapter 7]. The test `TestBox` checks the three numbers of @eq:lgv-macmahon against each other for all $a, b, c \le 5$. The count of plane partitions there runs over the possible rows, and the product is computed exactly with rational numbers:

```go file=examples/D2/lgv/box.go region=macmahon
p := big.NewRat(1, 1)
for i := 1; i <= a; i++ {
    for j := 1; j <= b; j++ {
        for k := 1; k <= c; k++ {
            p.Mul(p, big.NewRat(int64(i+j+k-1), int64(i+j+k-2)))
        }
    }
}
```

::: corollary cor:lgv-tilings-of-hexagon (Tilings of a hexagon) {lean="none: rests on MacMahon"}
The number of lozenge tilings of $H(a, b, c)$ is the product in @eq:lgv-macmahon. In particular $H(1, 1, 1)$ has 2 tilings, $H(2, 2, 2)$ has 20 and $H(3, 3, 3)$ has 980.
:::

::: proof
The first claim is @prop:lgv-plane-partition-tiling with @thm:lgv-macmahon-box. For $a = b = c = n$ the product is $\prod_{i,j,k=1}^{n} \frac{i + j + k - 1}{i + j + k - 2}$, which gives 2, 20 and 980 for $n = 1, 2, 3$.
:::

The two tilings of $H(1, 1, 1)$ are the hexagon seen as one cube and as an empty corner. The determinant also gives the numbers in a few lines: for $a = b = c = 2$ it is $\binom{4}{2}^2 - \binom{4}{1}\binom{4}{3} = 36 - 16 = 20$.

::: check chk:lgv-plane-partitions
1. List the six plane partitions in the $2 \times 2 \times 1$ box and check $\operatorname{PP}(2, 2, 1) = \det \begin{pmatrix} 3 & 1 \\ 3 & 3 \end{pmatrix}$.
2. Find the two paths of the plane partition $\pi$ of @fig:lgv-cubes, from $A_1 = (1, -1)$ and $A_2 = (2, -2)$.
:::
