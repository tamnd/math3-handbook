---
title: Small matroids and pictures
---

A matroid of small rank can be drawn. This section draws matroids of rank 3 as points and lines, and one matroid of rank 4 by its planes. It meets the uniform matroids, the Fano matroid and the matroid of Vámos, collects the words of the chapter in one table, and counts the matroids with few elements.

## Simple matroids and their pictures

Loops and parallel elements add little to the structure: a loop lies in every flat, and parallel elements lie in the same flats. So pictures and lists of matroids often leave them out.

::: definition def:mtd-simple (Simple matroid) {lean="none: Mathlib has no simple matroids at commit fc4f59e577f; planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
A matroid is a **simple matroid** if it has no loops and no parallel elements, that is, if each set with at most two elements is independent.
:::

In a simple matroid the flats of rank 0 and 1 are $\emptyset$ and the single elements. A simple matroid of rank 3 is drawn as follows. Each element is a point. Each flat of rank 2 with at least three elements is a line through its points; the flats of rank 2 with two points are not drawn. Three points are dependent exactly when they lie on one drawn line. Two different lines of the picture meet in at most one point, since two points lie in only one flat of rank 2, the closure of the pair. Lines need not be straight. For rank 4 the same idea uses planes: four points are dependent exactly when they lie in one drawn plane.

The matroid of @sec:mtd-opening is simple of rank 3. Its picture is two lines $abc$ and $cde$ that meet in the point $c$. The circuit $abde$ needs no line: four points in rank 3 are always dependent. The cycle matroid of $K_4$ is drawn as six points on four lines, one for each triangle, with each point on two lines.

## Uniform matroids

::: definition def:mtd-uniform (Uniform matroid) {lean="none: Mathlib has no uniform matroids at commit fc4f59e577f; see @exr:mtd-lean-uniform; planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Let $0 \le k \le n$. The **uniform matroid** $U_{k,n}$ is the matroid on $\{1, \dots, n\}$ whose independent sets are the sets with at most $k$ elements.
:::

The laws are easy to check. For (I3), if $\lvert I \rvert < \lvert J \rvert \le k$, each $e \in J \setminus I$ gives $\lvert I \cup \{e\} \rvert \le k$. The bases are the sets with $k$ elements, the circuits are the sets with $k + 1$ elements, and $r(A) = \min(\lvert A \rvert, k)$. The free matroid is $U_{n,n}$, and the trivial matroid is $U_{0,n}$. For $k \ge 2$ the matroid $U_{k,n}$ is simple. The picture of $U_{2,4}$ is four points on one line; the picture of $U_{3,n}$ is $n$ points with no line, no three in a line.

Each $U_{k,n}$ is representable over $\mathbb{Q}$: the vectors $(1, t, t^2, \dots, t^{k-1})$ for $t = 1, \dots, n$ have the property that each $k$ of them are independent, by the determinant of Vandermonde (@exr:vandermonde). But $U_{2,4}$ is not representable over $\mathbb{F}_2$: four vectors of a plane over $\mathbb{F}_2$, with no two dependent, would be four different nonzero vectors, and the plane $\mathbb{F}_2^2$ has only three. So the field matters.

## The Fano matroid and the non-Fano matroid

::: definition def:mtd-fano (Fano matroid) {lean="none: Mathlib has no Fano matroid at commit fc4f59e577f; planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
The **Fano matroid** $F_7$ is the vector matroid over $\mathbb{F}_2$ of the seven nonzero vectors of $\mathbb{F}_2^3$, the columns of
$$ \begin{pmatrix} 1 & 0 & 0 & 1 & 1 & 0 & 1 \\ 0 & 1 & 0 & 1 & 0 & 1 & 1 \\ 0 & 0 & 1 & 0 & 1 & 1 & 1 \end{pmatrix} . $$
The *non-Fano matroid* $F_7^-$ is the vector matroid of the same seven columns over $\mathbb{Q}$.
:::

In $F_7$, three different nonzero vectors $u$, $v$, $w$ are dependent exactly when $w = u + v$. Each pair $u$, $v$ gives one such triple, so there are $\binom{7}{2} / 3 = 7$ dependent triples, the seven lines of the Fano plane in @fig:mtd-fano. Each two points lie on exactly one line, and each two lines meet in exactly one point. Over $\mathbb{Q}$ six of these triples stay dependent; for example $(1,1,0) = (1,0,0) + (0,1,0)$. The seventh triple $(1,1,0)$, $(1,0,1)$, $(0,1,1)$ has the determinant $-2$, which is $0$ over $\mathbb{F}_2$ but not over $\mathbb{Q}$. A determinant of these vectors that is $0$ over $\mathbb{Q}$ is also $0$ over $\mathbb{F}_2$, so no other triple becomes dependent. So $F_7^-$ is the Fano matroid without one line. Chapter 10 proves that $F_7$ is representable over a field exactly when $1 + 1 = 0$ in it, and $F_7^-$ exactly when $1 + 1 \neq 0$.

::: figure fig:mtd-fano {fig=d13-mtd-fano width=0.8}
Left: the Fano matroid. Its seven points are the nonzero vectors of $\mathbb{F}_2^3$, and its seven lines are the three sides, the three lines through the center, and the circle through $110$, $101$ and $011$. Three points are dependent exactly when they lie on one line. Right: the non-Fano matroid, the same seven vectors over $\mathbb{Q}$. The circle is gone, since $110$, $101$ and $011$ are independent over $\mathbb{Q}$.
:::

## The matroid of Vámos

The next matroid has rank 4 and is given by the sets of four points that lie in a plane. We first show that a short list of such sets always gives a matroid.

::: lemma lem:mtd-sparse (A matroid from a few dependent sets) {lean="none: planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Let $r \ge 1$, let $E$ be a finite set, and let $\mathcal{H}$ be a family of subsets of $E$ with $r$ elements, any two of which have at most $r - 2$ common elements. Let $\mathcal{I}$ consist of the sets with fewer than $r$ elements and the sets with $r$ elements that are not in $\mathcal{H}$. Then $(E, \mathcal{I})$ is a matroid. Its circuits are the members of $\mathcal{H}$ and the sets with $r + 1$ elements that contain no member of $\mathcal{H}$.
:::

::: proof
The empty set has $0 < r$ elements, so (I1) holds. A proper subset of a set with at most $r$ elements has fewer than $r$ elements, so (I2) holds. For (I3), let $I, J \in \mathcal{I}$ with $\lvert I \rvert < \lvert J \rvert \le r$. If $\lvert I \rvert \le r - 2$, each $e \in J \setminus I$ gives a set $I \cup \{e\}$ with fewer than $r$ elements. Let $\lvert I \rvert = r - 1$, so $\lvert J \rvert = r$. If $J \setminus I = \{e\}$ has one element, then $I \cup \{e\} = J \in \mathcal{I}$. If $J \setminus I$ has at least two elements, take two of them, $e \neq f$. Then $I \cup \{e\}$ and $I \cup \{f\}$ have the $r - 1$ common elements of $I$, so they are not both in $\mathcal{H}$, and one of them is in $\mathcal{I}$.

The dependent sets are the members of $\mathcal{H}$ and the sets with more than $r$ elements. A member of $\mathcal{H}$ is a circuit, since its proper subsets have fewer than $r$ elements. A set with $r + 1$ elements is a circuit exactly when no subset with $r$ elements is dependent, that is, when it contains no member of $\mathcal{H}$. A larger set contains a set with $r + 1$ elements, which is dependent, so it is not a circuit.
:::

::: definition def:mtd-vamos (Vámos matroid) {lean="none: Mathlib has no Vámos matroid at commit fc4f59e577f; planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Let $E = \{a, a', b, b', c, c', d, d'\}$ and let $\mathcal{H}$ hold the five sets
$$ aa'bb', \quad aa'cc', \quad aa'dd', \quad bb'cc', \quad bb'dd' . $$ {#eq:mtd-vamos-planes}
The **Vámos matroid** $V_8$ is the matroid on $E$ given by @lem:mtd-sparse with $r = 4$ and this family $\mathcal{H}$.
:::

Of the six sets that join two of the pairs $aa'$, $bb'$, $cc'$, $dd'$, five are in $\mathcal{H}$, and the sixth, $cc'dd'$, is not. @fig:mtd-vamos shows the five planes and the missing one.

::: proposition prop:mtd-vamos (The Vámos matroid) {lean="none: planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
The Vámos matroid $V_8$ is a simple matroid of rank 4 on eight elements. Its dependent sets with four elements are exactly the five sets @eq:mtd-vamos-planes; in particular $cc'dd'$ is a base. It has $65$ bases and $41$ circuits: $5$ with four elements and $36$ with five.
:::

::: proof
Two different sets of @eq:mtd-vamos-planes share at most one of the pairs, so they have at most $2 = r - 2$ common elements. So @lem:mtd-sparse applies, and $V_8$ is a matroid. Each set with at most three elements is independent, so $V_8$ is simple, and the set $cc'dd'$ with four elements is independent, so the rank is 4. The dependent sets with four elements are the members of $\mathcal{H}$, and the bases are the $\binom{8}{4} - 5 = 70 - 5 = 65$ other sets with four elements. By the lemma the circuits are the five members of $\mathcal{H}$ and the sets with five elements that contain no member of $\mathcal{H}$. A set with five elements cannot contain two members of $\mathcal{H}$, since their union has at least six elements. Each member of $\mathcal{H}$ lies in $4$ sets with five elements. So $5 \cdot 4 = 20$ of the $\binom{8}{5} = 56$ sets with five elements contain a member of $\mathcal{H}$, and $56 - 20 = 36$ are circuits.
:::

Think of eight points in space, with the five sets @eq:mtd-vamos-planes in five planes. Then geometry forces $c, c', d, d'$ into one plane too, so no vectors give $V_8$. Here is the argument over any field $\mathbb{K}$. Suppose that a map $\varphi$ into a vector space over $\mathbb{K}$ gives $V_8$. The span of the eight vectors has dimension 4, so we may take it to be $\mathbb{K}^4$. For $x \in \{a, b, c, d\}$ let $L_x$ be the span of $\varphi(x)$ and $\varphi(x')$, a subspace of dimension 2. For each set $xx'yy'$ in $\mathcal{H}$ the sum $L_x + L_y$ has dimension 3, so $L_x \cap L_y$ has dimension 1 by @thm:dimension-of-sum. The subspace $L_c$ does not lie in $L_a + L_b$, since otherwise the independent set $aa'bc$ would have rank 3. So $L_a + L_b + L_c = \mathbb{K}^4$, and $L_c \cap (L_a + L_b)$ has dimension $2 + 3 - 4 = 1$. This line contains the lines $L_c \cap L_a$ and $L_c \cap L_b$, so all three are equal, and the line lies in $L_a \cap L_b$. The intersection $L_a \cap L_b$ also has dimension 1, since $aa'bb' \in \mathcal{H}$, so it is equal to this line. So $L_c \supseteq L_a \cap L_b$, and in the same way $L_d \supseteq L_a \cap L_b$. Then $L_c \cap L_d \neq 0$, so $L_c + L_d$ has dimension at most 3, and the base $cc'dd'$ would be dependent. So $V_8$ is representable over no field, and the laws of a matroid capture more than linear algebra. Chapter 10 comes back to this with the inequality of Ingleton.

::: figure fig:mtd-vamos {fig=d13-mtd-vamos width=0.9}
The matroid of Vámos on the four pairs $aa'$, $bb'$, $cc'$, $dd'$. The first five panels shade the five dependent sets $aa'bb'$, $aa'cc'$, $aa'dd'$, $bb'cc'$ and $bb'dd'$, the planes of the picture in rank 4. The last panel outlines $cc'dd'$ with a dashed line: it is not a plane, and it is a base.
:::

## A dictionary

The table collects the words of this chapter for the three main sources of matroids: vectors $\varphi(e)$ over a field, the edges of a multigraph $G$, and a family $(A_1, \dots, A_m)$ with its bipartite graph $\Delta$.

| Notion | Vectors | Edges of $G$ | Transversals |
|---|---|---|---|
| independent set | linearly independent | forest | partial transversal |
| base | basis of the span | spanning tree in each component | set covered by a maximum matching |
| rank $r(A)$ | dimension of the span | $n - c(A)$ | most elements of $A$ that one matching covers |
| circuit | support of a minimal relation | cycle | minimal set that no matching covers |
| loop | zero vector | loop | element of no $A_i$ |
| parallel pair | nonzero multiples | parallel edges | two elements that lie in one $A_i$ and in no other |
| closure | vectors in the span | @exr:mtd-graph-closure | elements that do not raise the rank |
| flat | the elements in a subspace | a set that is its own closure | a set that is its own closure |

## How many matroids?

Count matroids up to isomorphism. On $0$ elements there is $1$, and on $1$ element there are $2$: the element is a loop or not. On $2$ elements there are $4$: $U_{0,2}$, $U_{1,2}$, $U_{2,2}$, and one loop with one element that is not a loop. On $3$ elements there are $8$. Rank 0 and rank 3 give one each, $U_{0,3}$ and $U_{3,3}$. Rank 1 gives three: the elements that are not loops form one class of parallel elements, with 1, 2 or 3 members. Rank 2 gives three: $U_{2,3}$; a parallel pair and one more element; two independent elements and a loop. On $4$ elements there are $17$, with $1, 4, 7, 4, 1$ of the ranks $0, 1, 2, 3, 4$; @exr:mtd-small-count finds them with a computer. Mayhew and Royle listed all matroids with at most nine elements [@mayhewroyle2008]. The numbers for $0, 1, \dots, 9$ elements are
$$ 1, \ 2, \ 4, \ 8, \ 17, \ 38, \ 98, \ 306, \ 1724, \ 383172 . $$
We do not prove the values for five or more elements. The step from 1724 to 383172 shows how fast the numbers grow.

## What comes next

The flats of a matroid, ordered by inclusion, form a lattice, as @prop:mtd-flats and @prop:dml-closure-operator show. For $M(K_4)$ it has $1, 6, 7, 1$ elements by rank, as in @fig:mtd-flats, the same numbers as the partitions of a set with four elements by four minus their number of blocks. Chapter 9 explains this: the lattices of flats are exactly the geometric lattices, and the lattice of flats of $M(K_n)$ is the lattice of the partitions of an $n$-set.

::: check chk:mtd-small

1. Draw the picture of the matroid of @sec:mtd-opening after removing $a$, and of $M(K_4)$.
2. Is $U_{2,3}$ the cycle matroid of a graph? Is $U_{2,4}$? (For $U_{2,4}$, look at the circuits with three elements.)
3. Check that $\{a, b, c, c'\}$ is a base of $V_8$, and that $\{a, a', b, b', c\}$ is not a circuit.
:::
