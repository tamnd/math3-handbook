---
title: The classical root systems
---

Rank $2$ has four root systems. In every rank $n \geq 1$ there are systems that come from integer vectors, and they belong to the classical algebras.

## Four series

::: proposition prop:rsys-classical (The root systems $A_n$, $B_n$, $C_n$, $D_n$) {lean="none: Mathlib does not construct the root systems of types A, B, C and D"}
Let $E = \mathbb{R}^n$ for the types $B_n$, $C_n$ and $D_n$. For $A_n$ let $E$ be the space of the vectors in $\mathbb{R}^{n+1}$ with coordinate sum $0$. The following sets are root systems of rank $n$ with the given bases. In the lists $i \neq j$, and all choices of signs occur.

| Type | Roots | Number | Base |
| --- | --- | --- | --- |
| $A_n$, $n \geq 1$ | $\varepsilon_i - \varepsilon_j$ | $n(n + 1)$ | $\varepsilon_1 - \varepsilon_2, \dots, \varepsilon_n - \varepsilon_{n+1}$ |
| $B_n$, $n \geq 1$ | $\pm\varepsilon_i \pm \varepsilon_j$ and $\pm\varepsilon_i$ | $2n^2$ | $\varepsilon_1 - \varepsilon_2, \dots, \varepsilon_{n-1} - \varepsilon_n, \varepsilon_n$ |
| $C_n$, $n \geq 1$ | $\pm\varepsilon_i \pm \varepsilon_j$ and $\pm2\varepsilon_i$ | $2n^2$ | $\varepsilon_1 - \varepsilon_2, \dots, \varepsilon_{n-1} - \varepsilon_n, 2\varepsilon_n$ |
| $D_n$, $n \geq 2$ | $\pm\varepsilon_i \pm \varepsilon_j$ | $2n(n - 1)$ | $\varepsilon_1 - \varepsilon_2, \dots, \varepsilon_{n-1} - \varepsilon_n, \varepsilon_{n-1} + \varepsilon_n$ |

The dual of $B_n$ is $C_n$, and the dual of $C_n$ is $B_n$. All these root systems are irreducible except $D_2$, which is $A_1 \times A_1$.
:::

::: proof
*The bases.* In each row the given base has $n$ elements. We write each root, or its negative, as a combination of them with integer coefficients $\geq 0$. For $i < j$,
$$ \varepsilon_i - \varepsilon_j = (\varepsilon_i - \varepsilon_{i+1}) + \dots + (\varepsilon_{j-1} - \varepsilon_j) . $$ {#eq:rsys-sum-of-simple}
This is all for $A_n$. For $B_n$ we have $\varepsilon_i = (\varepsilon_i - \varepsilon_n) + \varepsilon_n$ and $\varepsilon_i + \varepsilon_j$ is the sum of $\varepsilon_i$ and $\varepsilon_j$. For $C_n$ we have $2\varepsilon_i = 2(\varepsilon_i - \varepsilon_n) + 2\varepsilon_n$ and $\varepsilon_i + \varepsilon_j = (\varepsilon_i - \varepsilon_j) + 2\varepsilon_j$. For $D_n$ and $i < j < n$ we have $\varepsilon_i + \varepsilon_j = (\varepsilon_i - \varepsilon_{n-1}) + (\varepsilon_j - \varepsilon_n) + (\varepsilon_{n-1} + \varepsilon_n)$. For $i < n - 1$ we have $\varepsilon_i + \varepsilon_n = (\varepsilon_i - \varepsilon_{n-1}) + (\varepsilon_{n-1} + \varepsilon_n)$. Differences $\varepsilon_i - \varepsilon_i$ in these formulas are $0$. This proves (B2). Each set of roots spans $E$: in $A_n$ a vector $v$ with coordinate sum $0$ is $\sum_{i=1}^n (v_1 + \dots + v_i)(\varepsilon_i - \varepsilon_{i+1})$, and in the other types $E$ is the span of the $\varepsilon_i$, which are combinations of roots. So $n$ vectors span $E$ with $\dim E = n$, and (B1) holds.

*The axioms for $A_n$, $B_n$ and $D_n$.* Let $M$ be the set of the vectors of $E$ with integer coordinates. A vector of $M$ with $(v, v) = 2$ has two coordinates $\pm1$ and otherwise $0$, and one with $(v, v) = 1$ has one coordinate $\pm1$. So
$$ A_n, D_n = \{v \in M : (v, v) = 2\}, \qquad B_n = \{v \in M : (v, v) \in \{1, 2\}\} . $$ {#eq:rsys-short-vectors}
These sets are finite and do not contain $0$, and they span $E$. For two such vectors, $(\beta, \alpha)$ is an integer and $(\alpha, \alpha)$ is $1$ or $2$, so $\langle\beta, \alpha\rangle = 2(\beta, \alpha)/(\alpha, \alpha) \in \mathbb{Z}$. This is (R4). So $s_\alpha(\beta) = \beta - \langle\beta, \alpha\rangle\alpha$ is in $M$ and has the same length as $\beta$, and (R3) holds. Let $\alpha$ and $c\alpha$ both be in the set. Their nonzero coordinates are $\pm1$, so $c = \pm1$. This is (R2).

*$C_n$ and duality.* In $B_n$ the coroot of $\pm\varepsilon_i$ is $\pm2\varepsilon_i$, and the coroot of $\pm\varepsilon_i \pm \varepsilon_j$ is the same vector. So $B_n^\vee = C_n$. By @prop:rsys-dual, $C_n$ is a root system and $C_n^\vee = B_n$.

*The numbers.* There are $(n + 1)n$ ordered pairs $i \neq j$ in $A_n$. There are $\tfrac12n(n - 1)$ sets $\{i, j\}$ with four choices of signs, so $D_n$ has $2n(n - 1)$ roots. For $B_n$ and $C_n$ we add $2n$ and get $2n^2$.

*Irreducibility.* We use @prop:rsys-irreducible-base. In $A_n$, $B_n$ and $C_n$ each element of the base is not orthogonal to the next one. So if $\Delta$ is the union of two orthogonal subsets, all of $\Delta$ is in one of them, and the other is empty. In $D_n$ with $n \geq 3$ the same holds for the first $n - 1$ elements, and $\varepsilon_{n-1} + \varepsilon_n$ is not orthogonal to $\varepsilon_{n-2} - \varepsilon_{n-1}$. In $D_2$ the two elements of the base are orthogonal.
:::

## The classical algebras again

By @prop:rtsp-classical-roots and @eq:rtsp-classical-form, the roots of $\mathfrak{so}_{2n+1}$, $\mathfrak{sp}_{2n}$ and $\mathfrak{so}_{2n}$ are these vectors, and the inner product is a multiple of the standard one. So their root systems are $B_n$, $C_n$ and $D_n$. For $\mathfrak{sl}_{n+1}$ the formula of @ex:rtsp-hexagon gives $t_{\varepsilon_i - \varepsilon_j} = \tfrac{1}{2(n + 1)}(E_{ii} - E_{jj})$. So the inner product of two roots is $\tfrac{1}{2(n+1)}$ times the standard one, and the root system is $A_n$. Except for $\mathfrak{so}_2$ these algebras are semisimple (@ex:kill-semisimple). By @thm:rsys-simple-irreducible the algebras $\mathfrak{sl}_{n+1}$, $\mathfrak{so}_{2n+1}$ and $\mathfrak{sp}_{2n}$ with $n \geq 1$, and $\mathfrak{so}_{2n}$ with $n \geq 3$, are simple.

In small ranks some names coincide. $A_1$, $B_1$ and $C_1$ are isomorphic, and so are $B_2$ and $C_2$ by @thm:rsys-rank-two. Also $A_3$ and $D_3$ are isomorphic (@exr:rsys-a3-d3).

::: example ex:rsys-rank-three (Three dimensions)
The root system $A_3$ has $12$ roots, all of the same length. In the coordinates of $D_3$ they are the vectors $\pm\varepsilon_i \pm \varepsilon_j$ in $\mathbb{R}^3$. These are the middles of the $12$ edges of a cube with the corners $(\pm1, \pm1, \pm1)$. They are the corners of a solid with $8$ triangles and $6$ squares, the cuboctahedron (@fig:rsys-a3).

The edges are the pairs of roots with the angle $60^\circ$, so with the inner product $1$. Such roots agree in one nonzero coordinate, and their other nonzero coordinates stand in different places. The three roots $\varepsilon_1 + \varepsilon_2$, $\varepsilon_1 + \varepsilon_3$, $\varepsilon_2 + \varepsilon_3$ form a triangle at the corner $(1, 1, 1)$ of the cube. The four roots $\varepsilon_1 \pm \varepsilon_2$, $\varepsilon_1 \pm \varepsilon_3$ form a square on the face $x_1 = 1$. The other corners and faces give the other triangles and squares. Each edge lies in one triangle and one square, so there are $8 \cdot 3 = 6 \cdot 4 = 24$ edges.

If we add the six vectors $\pm\varepsilon_i$, the centers of the faces of the cube, we get the $18$ roots of $B_3$ (@fig:rsys-b3).
:::

::: figure fig:rsys-a3 {fig=a9-rsys-a3 width=0.55}
The $12$ roots of $A_3$ in the coordinates of $D_3$. They are the corners of a cuboctahedron, with its edges in gray. The base $\alpha_1 = \varepsilon_2 - \varepsilon_3$, $\alpha_2 = \varepsilon_1 - \varepsilon_2$, $\alpha_3 = \varepsilon_2 + \varepsilon_3$ of @exr:rsys-a3-d3 is drawn in color.
:::

::: figure fig:rsys-b3 {fig=a9-rsys-b3 width=0.55}
The $18$ roots of $B_3$: the $12$ long roots point to the middles of the edges of the cube, and the $6$ short roots, in color, point to the centers of its faces.
:::

There are five more irreducible root systems. $G_2$ is one of them. The others have the names $F_4$, $E_6$, $E_7$ and $E_8$, with $48$, $72$, $126$ and $240$ roots. Chapter 9 constructs them and proves that the list is complete.

::: check chk:rsys-classical
1. Find the positive roots of $B_3$ for the base of @prop:rsys-classical, and the height of $\varepsilon_1 + \varepsilon_2$.
2. How many roots do $B_4$, $C_4$ and $D_4$ have? How many of the roots of $C_4$ are long?
3. Why is $B_n$ for $n \geq 2$ not equal to its dual, and why are $B_3$ and $C_3$ not isomorphic?
:::
