---
title: The cycle index
---

By @eq:pol-colour-count, the colourings up to $G$ depend only on the number of cycles of each element of $G$. Pólya's theorem in the next section needs a little more: the number of cycles of each length. This section puts these numbers into one polynomial and computes it for the groups of the chapter.

## Cycle types

Let $g$ be a permutation of a set $X$ with $n$ elements. By D1, $X$ splits into the cycles of $g$ in one way. Let $m_j(g)$ be the number of cycles of length $j$. The vector $m(g) = (m_1, \dots, m_n)$ is the [cycle type]{.idx} of $g$, and $\sum_j j \, m_j = n$. So the cycle type is an integer partition of $n$ with $m_j$ parts equal to $j$. The number of cycles is $c(g) = \sum_j m_j$.

::: definition def:pol-cycle-index (Cycle index)
Let $G$ be a permutation group on a set with $n$ elements, and let $p_1, p_2, \dots, p_n$ be variables. The **cycle index** of $G$ is the polynomial
$$ Z(G) = \frac{1}{\lvert G \rvert} \sum_{g \in G} p_1^{m_1(g)} p_2^{m_2(g)} \cdots p_n^{m_n(g)} . $$
:::

::: lean def:pol-cycle-index
:::

Each element gives a monomial of degree $c(g)$, with weight $n$ when $p_j$ counts $j$. The identity gives $p_1^n$. The coefficients are positive rationals that add up to 1. With all $p_j = k$, each monomial becomes $k^{c(g)}$. So @eq:pol-colour-count says that the number of colourings of $X$ with $k$ colours up to $G$ is the value of $Z(G)$ at $p_1 = p_2 = \dots = k$.

For the corners of a square under $D_4$, the identity gives $p_1^4$. The turns by one and three places are 4-cycles, and the turn by two places has two 2-cycles. Two reflections have axes through opposite corners, and they fix two corners and swap the other two. The other two reflections have axes through the midpoints of opposite sides, and they swap the corners in two pairs. So
$$ Z(D_4) = \tfrac{1}{8} \bigl( p_1^4 + 2 p_4 + 3 p_2^2 + 2 p_1^2 p_2 \bigr) , $$ {#eq:pol-square}
and there are $(16 + 4 + 12 + 16)/8 = 6$ colourings of the corners with two colours up to $D_4$.

## Cyclic and dihedral groups

::: proposition prop:pol-cyclic-cycle-index (The cyclic group) {lean="none: needs the cycle type of a rotation of `ZMod n`"}
$$ Z(C_n) = \frac{1}{n} \sum_{d \mid n} \varphi(d) \, p_d^{n/d} . $$
:::

::: proof
By the proof of @thm:pol-necklaces, $\rho^r$ has $\gcd(r, n)$ cycles of length $n/\gcd(r, n)$, and $\varphi(d)$ turns have $\gcd(r, n) = n/d$.
:::

::: proposition prop:pol-dihedral-cycle-index (The dihedral group) {lean="none: rests on the cyclic case and the reflections"}
For $n \ge 3$,
$$ Z(D_n) = \frac{1}{2} Z(C_n) + \begin{cases} \tfrac{1}{2} \, p_1 \, p_2^{(n-1)/2} & n \text{ odd} , \\ \tfrac{1}{4} \bigl( p_2^{n/2} + p_1^2 \, p_2^{(n-2)/2} \bigr) & n \text{ even} . \end{cases} $$
:::

::: proof
The turns give $\frac{n}{2n} Z(C_n)$. The cycles of the reflections are in the proof of @thm:pol-bracelets.
:::

With all $p_j = k$, the two propositions give @eq:pol-necklaces and @eq:pol-bracelets again. For $n = 4$ the dihedral formula is @eq:pol-square.

## The symmetric group

The cycle index of $S_n$ needs the number of permutations of each cycle type. For a cycle type $m = (m_1, \dots, m_n)$ with $\sum_j j \, m_j = n$, let
$$ z_m = 1^{m_1} m_1! \; 2^{m_2} m_2! \cdots n^{m_n} m_n! . $$

::: lemma lem:pol-cycle-type-count (Permutations of a given cycle type)
The number of permutations of $[n]$ with cycle type $m$ is $n!/z_m$. Hence
$$ Z(S_n) = \sum_{m} \frac{p_1^{m_1} p_2^{m_2} \cdots p_n^{m_n}}{z_m} , $$ {#eq:pol-symmetric}
where the sum runs over the cycle types $m$ with $\sum_j j \, m_j = n$.
:::

::: proof
Write a pattern of empty brackets: $m_1$ brackets with one place, then $m_2$ brackets with two places, and so on. Fill the $n$ places with the numbers $1, \dots, n$ in one of $n!$ orders, and read each bracket as a cycle. Each permutation of cycle type $m$ arises. It arises $z_m$ times: each cycle of length $j$ can start at any of its $j$ places, and the $m_j$ cycles of length $j$ can come in any of $m_j!$ orders.
:::

::: lean lem:pol-cycle-type-count
:::

For $n = 3$ the cycle types are $(3, 0, 0)$, $(1, 1, 0)$ and $(0, 0, 1)$, with $z_m = 6$, $2$ and $3$. So
$$ Z(S_3) = \tfrac{1}{6} \bigl( p_1^3 + 3 p_1 p_2 + 2 p_3 \bigr) , \qquad Z(S_4) = \tfrac{1}{24} \bigl( p_1^4 + 6 p_1^2 p_2 + 3 p_2^2 + 8 p_1 p_3 + 6 p_4 \bigr) . $$ {#eq:pol-s3-s4}
With all $p_j = k$, $Z(S_n)$ counts the colourings of $n$ places with $k$ colours up to every permutation of the places. Such a colouring is fixed by its number of places of each colour, so it is a multiset of size $n$ from $k$ colours. So $Z(S_n)$ at $p_j = k$ is $\binom{n + k - 1}{n}$, a count of D1. @sec:pol-trees returns to $Z(S_n)$ as a generating function.

## The rotations of a cube

The 24 rotations of a cube are of five kinds, by their axis. @fig:pol-cube-rotations draws one rotation of each kind.

::: figure fig:pol-cube-rotations {fig=d2-pol-cube-rotations width=1.0}
The five kinds of rotations of a cube, with one axis of each kind drawn dashed. From left to right, they are the identity and the quarter turns about the axis through the centres of two opposite faces. Then come the half turns about the same axis and the turns by a third about a long diagonal. Last are the half turns about the axis through the midpoints of two opposite edges. The number under each cube is the number of rotations of the kind, and the coloured faces are the ones that the rotation fixes.
:::

1. The identity: 1 rotation.
2. A turn by $90$ or $270$ degrees about an axis through the centres of two opposite faces: 3 axes and 2 angles, so 6 rotations.
3. A turn by $180$ degrees about the same axes: 3 rotations.
4. A turn by $120$ or $240$ degrees about a long diagonal, through two opposite corners: 4 axes and 2 angles, so 8 rotations.
5. A turn by $180$ degrees about an axis through the midpoints of two opposite edges: 6 axes, so 6 rotations.

The kinds hold $1 + 6 + 3 + 8 + 6 = 24$ rotations, which is the order found in @sec:pol-groups. So the list is complete.

::: proposition prop:pol-cube (The rotations of a cube) {lean="none: needs the rotation group of the cube as a permutation group"}
The cycle indices of the group of rotations of a cube on its faces, its corners and its edges are
$$ \begin{aligned} Z_{\text{faces}} &= \tfrac{1}{24} \bigl( p_1^6 + 6 p_1^2 p_4 + 3 p_1^2 p_2^2 + 8 p_3^2 + 6 p_2^3 \bigr) , \\ Z_{\text{corners}} &= \tfrac{1}{24} \bigl( p_1^8 + 6 p_4^2 + 3 p_2^4 + 8 p_1^2 p_3^2 + 6 p_2^4 \bigr) , \\ Z_{\text{edges}} &= \tfrac{1}{24} \bigl( p_1^{12} + 6 p_4^3 + 3 p_2^6 + 8 p_3^4 + 6 p_1^2 p_2^5 \bigr) . \end{aligned} $$ {#eq:pol-cube}
:::

::: proof
Take the five kinds in order. A quarter turn about a face axis fixes the two faces on the axis and moves the four side faces in a 4-cycle. It moves the 4 corners of the top face in a 4-cycle and the 4 corners of the bottom in another. It moves the edges in three 4-cycles: the top 4, the bottom 4 and the 4 vertical edges. A half turn about a face axis squares these cycles: each 4-cycle becomes two 2-cycles.

A turn by a third about a long diagonal fixes the two corners on the axis. The three faces at one of these corners form a 3-cycle, and so do the three faces at the other. The other 6 corners form two 3-cycles, and the 12 edges form four 3-cycles. A half turn about an edge axis fixes the two edges on the axis and swaps the other 10 edges in pairs. It moves no face and no corner to itself, so the faces form three 2-cycles and the corners four 2-cycles.
:::

With all $p_j = 2$, the three cycle indices give 10 colourings of the faces, 23 of the corners and 218 of the edges with two colours. With $p_j = 3$, the faces give
$$ \tfrac{1}{24} \bigl( 729 + 6 \cdot 27 + 3 \cdot 81 + 8 \cdot 9 + 6 \cdot 27 \bigr) = \tfrac{1368}{24} = 57 . $$
`CubeRotations` in `examples/D2/polya` builds the 24 rotations from two quarter turns, as permutations of the faces, corners and edges, and its tests check @eq:pol-cube and these counts.

::: check chk:pol-cycle-index
1. Write down $Z(C_6)$ and $Z(D_6)$.
2. Find the cycle type of the permutation $(1\,2)(3\,4\,5)$ of $[5]$, and the number of permutations of $[5]$ with the same cycle type.
3. Count the colourings of the corners of a cube with three colours.
:::
