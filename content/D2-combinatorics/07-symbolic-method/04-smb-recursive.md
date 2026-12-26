---
title: Recursive classes
---

A binary tree is empty, or a root with two binary trees. The class appears on both sides of its own description, and the dictionary turns the description into an equation for the generating function. This section solves such equations for plane trees, for the paths of Motzkin and Schröder, and for the bracketings of Schröder, and reads off the first coefficients.

## Equations for classes

The binary trees of D1 satisfy $\mathcal{B} = \mathcal{E} + \mathcal{Z} \times \mathcal{B} \times \mathcal{B}$, with the nodes as atoms, so $B(x) = 1 + x B(x)^2$. This is @prop:gf-catalan-equation, now read off a description. A plane tree (@def:invol-plane-tree) is a root with a sequence of plane trees, so with the vertices as atoms
$$ \mathcal{P} = \mathcal{Z} \times \operatorname{SEQ}(\mathcal{P}) , \qquad P(x) = \frac{x}{1 - P(x)} . $$ {#eq:smb-plane-trees}
So $P^2 - P + x = 0$, and the root of this quadratic with the constant term 0 is $P = (1 - \sqrt{1 - 4x})/2 = x C(x)$. The plane trees with $n$ vertices are counted by $C_{n-1}$, as Chapter 1 found with $n - 1$ edges.

Why does such an equation have only one solution, and why is it the series of the class? In @eq:smb-plane-trees the coefficient of $x^n$ on the right depends only on $p_1, \dots, p_{n-1}$, because the factor $x$ raises each degree by one. So the equation computes $p_1, p_2, \dots$ one after the other, and it has exactly one solution with $p_0 = 0$. The class satisfies the equation, so its series is this solution. The same holds whenever each object is built from smaller objects of the class. A quadratic has two roots, and this argument picks the right one, the root that is a power series with the right constant term.

## Motzkin paths

A [Motzkin path]{.idx} of length $n$ uses the steps $U = (1, 1)$, $D = (1, -1)$ and $H = (1, 0)$, from $(0, 0)$ to $(n, 0)$, and never goes below the horizontal axis. The **Motzkin number** $M_n$ is the number of Motzkin paths of length $n$. @fig:smb-motzkin draws the nine paths of length 4.

::: figure fig:smb-motzkin {fig=d2-smb-motzkin width=1.0}
The 9 Motzkin paths of length 4. The steps $U$ and $D$ are coloured in one colour and the level steps $H$ in another. Deleting the level steps leaves a Dyck path. It is the empty path in one case and the path of semilength 1 in six cases, and the last two give the two paths of semilength 2.
:::

::: proposition prop:smb-motzkin (Motzkin numbers) {lean="none: needs the class of Motzkin trees and the square root series"}
The series $M(x) = \sum_n M_n x^n$ satisfies $M = 1 + x M + x^2 M^2$, so
$$ M(x) = \frac{1 - x - \sqrt{1 - 2x - 3x^2}}{2x^2} , \qquad M_n = \sum_{k \ge 0} \binom{n}{2k} C_k . $$ {#eq:smb-motzkin}
The first values are $1, 1, 2, 4, 9, 21, 51, 127, 323, 835$.
:::

::: proof
A Motzkin path is empty, or it starts with $H$ followed by a Motzkin path, or it starts with $U$. In the last case let $D$ be the step of the first return to the axis. The path is $U P_1 D P_2$, with $P_1$ the part between, lifted by one, and $P_2$ the rest. Both are Motzkin paths, and each choice of $P_1$ and $P_2$ gives a path. So
$$ \mathcal{M} = \mathcal{E} + \mathcal{Z} \times \mathcal{M} + \mathcal{Z} \times \mathcal{M} \times \mathcal{Z} \times \mathcal{M} , $$
with the steps as atoms, and $M = 1 + xM + x^2 M^2$. The root of $x^2 M^2 - (1 - x) M + 1 = 0$ that is a power series is the one in @eq:smb-motzkin, by the argument above.

For the sum, delete the level steps of a Motzkin path. The steps $U$ and $D$ that remain form a Dyck path, since deleting level steps changes no height of the other steps. A path with $2k$ such steps is a choice of their $2k$ positions among the $n$ steps and of a Dyck path of semilength $k$. So there are $\binom{n}{2k} C_k$ such paths.
:::

The same equation counts the [unary-binary trees]{.idx}, the plane trees in which each vertex has at most two children. Such a tree $T$ is a root with zero, one or two subtrees, so $T = x(1 + T + T^2)$, and $T = x M(x)$. Chapter 2 used the Motzkin numbers for Hankel determinants, and Chapter 11 finds their growth, about $3^n$ times a power of $n$.

## Schröder paths and bracketings

A large Schröder path of size $n$ uses the steps $U = (1, 1)$, $D = (1, -1)$ and the flat step $F = (2, 0)$, from $(0, 0)$ to $(2n, 0)$, and never goes below the axis. The **large Schröder number** $r_n$ is the number of these paths. A Schröder path without the step $F$ is a Dyck path, so $r_n \ge C_n$. @fig:smb-schroeder shows the 22 paths of size 3.

::: figure fig:smb-schroeder {fig=d2-smb-schroeder width=1.0}
The 22 large Schröder paths of size 3, sorted by the number of flat steps: 5 paths with none, which are the Dyck paths, 10 with one, 6 with two and 1 with three. The flat steps are coloured.
:::

::: proposition prop:smb-schroeder (Schröder numbers) {lean="none: this library has only the equation of the series, not the paths and the trees"}
1. The series $R(x) = \sum_n r_n x^n$ satisfies $R = 1 + xR + xR^2$, so
$$ R(x) = \frac{1 - x - \sqrt{1 - 6x + x^2}}{2x} , $$ {#eq:smb-schroeder}
with the values $1, 2, 6, 22, 90, 394, 1806$.
2. Let $s_n$ be the number of plane trees with $n + 1$ leaves in which each vertex that is not a leaf has at least two children. Then $r_n = 2 s_n$ for $n \ge 1$.
:::

::: proof
1. A path is empty, or it starts with $F$, or it has the form $U P_1 D P_2$ as for Motzkin paths. Here a step $F$ and a pair $U, D$ both have the size 1, so $R = 1 + xR + xR^2$, and @eq:smb-schroeder is the root that is a power series.

2. Let $\mathcal{S}$ be the class of these trees, with the leaves as atoms. A tree is a leaf, or a root with a sequence of at least two trees, so $\mathcal{S} = \mathcal{Z} + \operatorname{SEQ}_{\ge 2}(\mathcal{S})$ and
$$ S = x + \frac{S^2}{1 - S} , \qquad \text{that is,} \qquad 2S^2 - (1 + x) S + x = 0 . $$
This equation has exactly one solution with the constant term 0, as above. Put $S = x(1 + R)/2$. Then
$$ 2S^2 - (1 + x) S + x = \frac{x}{2} \bigl( x(1 + R)^2 - (1 + x)(1 + R) + 2 \bigr) = \frac{x}{2} \bigl( xR^2 + xR + 1 - R \bigr) = 0 $$
by part 1. So $S = x(1 + R)/2$. The coefficient of $x^{n+1}$ gives $s_n = r_n/2$ for $n \ge 1$.
:::

The trees of part 2 are the bracketings of a word of $n + 1$ letters, where a bracket may hold any number of terms from two on. For three letters they are $abc$, $(ab)c$ and $a(bc)$, so $s_2 = 3$. E. Schröder counted them in 1870, and the numbers $s_n$ are the [little Schröder numbers]{.idx} $1, 1, 3, 11, 45, 197, 903, 4279, 20793, 103049$. The last one, for ten letters, is in a text of Plutarch, as the notes tell.

The Go package `examples/D2/symbolic` computes $M_n$ and $r_n$ from the equations, by comparing the coefficients of $x^n$. For $R$ this gives $r_n = r_{n-1} + \sum_{k=0}^{n-1} r_k r_{n-1-k}$. Its tests compare them for small $n$ with a search over all paths.

::: check chk:smb-recursive
1. Use $M = 1 + xM + x^2 M^2$ to compute $M_5$ from $M_0, \dots, M_4$.
2. Check $M_4 = 9$ with the sum in @eq:smb-motzkin.
3. List the 11 bracketings of four letters $abcd$.
:::
