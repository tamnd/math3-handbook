---
title: Counting faces
---

## Five solids and three numbers

Count the corners, the edges and the flat sides of a solid. Call the three numbers $V$, $E$ and $F$. For the five regular solids of space the counts are in this table.

| Solid | $V$ | $E$ | $F$ | $V - E + F$ |
| --- | --- | --- | --- | --- |
| tetrahedron | $4$ | $6$ | $4$ | $2$ |
| cube | $8$ | $12$ | $6$ | $2$ |
| octahedron | $6$ | $12$ | $8$ | $2$ |
| dodecahedron | $20$ | $30$ | $12$ | $2$ |
| icosahedron | $12$ | $30$ | $20$ | $2$ |

The last column is always $2$. The cube $[-1, 1]^3$ shows one reason for the pattern. Its $8$ corners are the points $(\pm 1, \pm 1, \pm 1)$, and its $6$ sides are the sets $x_i = \pm 1$. Each of its $12$ edges is given by one free coordinate and a choice of signs for the other two, so $E = 3 \cdot 4$.

The corners, edges and sides of a polytope are its faces of dimension $0$, $1$ and $2$ (@def:pltp-face). In this chapter $P$ is a polytope, and we count its faces of each dimension.

::: definition def:fltc-f-vector (Face numbers) {lean="none: Mathlib has no faces of polytopes"}
Let $P$ be a polytope of dimension $d \ge 0$. For $-1 \le i \le d$ let $f_i(P)$ be the number of faces of $P$ of dimension $i$. The **f-vector** of $P$ is $f(P) = (f_0(P), f_1(P), \dots, f_{d-1}(P))$.
:::

The empty face is the only face of dimension $-1$, and $P$ is the only face of dimension $d$ (@prop:pltp-faces, part 3). So $f_{-1}(P) = 1$ and $f_d(P) = 1$ always, and the f-vector leaves them out. A polygon with $k$ corners has $f = (k, k)$. The cube has $f = (8, 12, 6)$. We write $f_i$ in place of $f_i(P)$ when only one polytope is in view.

## Dimension four

The same counts can be done in $\mathbb{R}^4$. Three polytopes are the most useful examples.

1. The simplex $\operatorname{conv}\{0, e_1, e_2, e_3, e_4\}$. Each set of $k + 1$ of its $5$ corners spans a face of dimension $k$, so $f = (5, 10, 10, 5)$.
2. The cube $[0, 1]^4$. A face of dimension $k$ fixes $4 - k$ coordinates at $0$ or $1$, so $f_k = \binom{4}{k} 2^{4-k}$ and $f = (16, 32, 24, 8)$.
3. The 24-cell, the hull of the $24$ points that have two coordinates $\pm 1$ and two coordinates $0$. Its facets lie on the $8$ planes $\pm x_i = 1$ and on the $16$ planes $\pm x_1 \pm x_2 \pm x_3 \pm x_4 = 2$. Each facet is an octahedron, and $f = (24, 96, 96, 24)$.

Our program finds all three f-vectors from the lists of corners. In each case
$$ f_0 - f_1 + f_2 - f_3 = 0 . $$
For the simplex this is $5 - 10 + 10 - 5 = 0$, for the cube $16 - 32 + 24 - 8 = 0$, and for the 24-cell $24 - 96 + 96 - 24 = 0$. In dimension $3$ the sum is $2$, and in dimension $4$ it is $0$. Section 4.4 proves that
$$ f_0 - f_1 + f_2 - \dots + (-1)^{d-1} f_{d-1} = 1 - (-1)^d $$
for each polytope of dimension $d$.

## Three questions

The examples lead to the three questions of this chapter.

1. Which linear equations hold for the face numbers of all polytopes of dimension $d$? Section 4.4 shows that each of them follows from Euler's relation. Simple polytopes satisfy more relations, and Section 4.5 finds them with the h-vector.
2. Which triples $(V, E, F)$ are the counts of a polytope of dimension $3$? Section 4.6 gives the full answer, and @fig:fltc-region shows it. For example, no polytope of dimension $3$ has $7$ edges.
3. How many facets can a polytope with $n$ vertices have? In dimension $3$ the answer is $2n - 4$. In dimension $4$ a polytope with $7$ vertices can have $14$ facets, and the upper bound theorem of Section 4.8 shows that $14$ is the largest number.

::: check chk:fltc-opening

1. Find the f-vector of a pyramid over a square, and check $V - E + F = 2$.
2. How many faces of dimension $k$ has the cube $[0, 1]^5$? Find $f_0$ and $f_4$.
3. What is $f_{-1} - f_0 + f_1 - f_2 + f_3 - f_4$ for the simplex $\operatorname{conv}\{0, e_1, \dots, e_4\}$?
:::
