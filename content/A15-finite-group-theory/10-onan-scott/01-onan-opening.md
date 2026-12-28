---
title: Two groups on 25 points
---

The points of this section are the 25 cells $(i, j)$ of a square board, with $i, j \in \{0, 1, 2, 3, 4\}$. We meet the two groups of @fig:onan-opening and look for the reason why they are so different.

## The group of the rows and columns

A pair $(a, b) \in S_5 \times S_5$ sends the cell $(i, j)$ to $(a(i), b(j))$. The reflection $s$ sends $(i, j)$ to $(j, i)$. Together these permutations form a group $G_1$. It is the [[wreath-product|wreath product]] $S_5 \wr S_2$ of @def:sdp-wreath, and it has $2 \cdot 120^2 = 28800$ elements.

*$G_1$ is primitive.* It is transitive. Let $B$ be a block that contains $(0, 0)$ and another cell $(i, j)$. The reflection $s$ fixes $(0, 0)$, so $sB = B$, and we may assume $i \ne 0$. Take $i' \notin \{0, i\}$ and let $a$ be the transposition $(0\ i')$. Then $(a, 1)$ fixes $(i, j) \in B$, so it maps $B$ to $B$, and $(i', 0) \in B$. The elements of $S_5 \times 1$ that fix $(0, 0)$ move $(i', 0)$ to each $(r, 0)$ with $r \ne 0$. So $B$ contains the cells $(r, 0)$ for all $r$, and by the reflection also all cells $(0, r)$. Now let $a \in S_5$ be arbitrary. Since $(0, 0)$ and $(a(0), 0)$ lie in $B$, the element $(a, 1)$ maps $B$ to $B$. It sends $(0, r)$ to $(a(0), r)$. So $B$ is the whole board.

## The group of the affine maps

Now read $(i, j)$ as a vector of $V = \mathbb{F}_5^2$. The maps $v \mapsto Av + b$ with $A \in \mathrm{GL}_2(5)$ and $b \in V$ form the group $G_2 = \mathrm{AGL}_2(5)$. There are $(25 - 1)(25 - 5) = 480$ matrices, so $G_2$ has $25 \cdot 480 = 12000$ elements. No subspace of dimension 1 is mapped to itself by all of $\mathrm{GL}_2(5)$. So $G_2$ is primitive by @thm:prim-affine.

Neither group is a part of the other in a hidden way. The order 12000 does not divide 28800, so $G_2$ is not isomorphic to a subgroup of $G_1$. The other direction is impossible because $G_1$ is larger.

## The two socles

Chapter 1 tells us to look at the minimal normal subgroups. In $G_2$ the translations form an abelian normal subgroup $V$ of order 25. It is regular, and by @thm:prim-two-minimal it is the only minimal normal subgroup.

In $G_1$ the group $N = A_5 \times A_5$ is normal. Its two factors are simple, and $s$ exchanges them. A normal subgroup of $G_1$ inside $N$ is a normal subgroup of $N$, so it is $1$, one factor or $N$, and $s$ excludes the factors. So $N$ is a minimal normal subgroup of order 3600. It is not regular, and by @thm:prim-two-minimal it is the only one. The stabilizer of $(0, 0)$ in $N$ is $A_4 \times A_4$, with 144 elements.

| | $G_1$ | $G_2$ |
| --- | --- | --- |
| order | 28800 | 12000 |
| socle | $A_5 \times A_5$, not abelian | $(\mathbb{Z}/5)^2$, abelian |
| order of the socle | 3600 | 25 |
| stabilizer of a point in the socle | $A_4 \times A_4$ | $1$ |
| rank | 3 | 2 |

The rank is the number of orbits of a point stabilizer. The stabilizer of $(0, 0)$ in $G_1$ has the orbits $\{(0, 0)\}$, the 8 other cells in row 0 or column 0, and the 16 remaining cells. The stabilizer in $G_2$ moves each vector other than $0$ to each other one.

## All primitive groups of degree 25

There are 28 primitive groups of degree 25 [@coutts2011; @oeisa000019]. Here and in the whole chapter we count two permutation groups only once if they differ by the names of the points. To say this exactly, let $G \le \operatorname{Sym}(X)$ and $H \le \operatorname{Sym}(Y)$. The two groups are *permutation isomorphic* if there is a bijection $f \colon X \to Y$ with $fGf^{-1} = H$. For $X = Y$ this means that $G$ and $H$ are conjugate in $\operatorname{Sym}(X)$.

The test `TestPlane` of the programs of this chapter lists the subgroups of $\mathrm{GL}_2(5)$ up to conjugacy. It finds 22 irreducible ones, so 22 primitive groups have the socle $(\mathbb{Z}/5)^2$. Four primitive groups have the socle $A_5 \times A_5$ in the action of $G_1$, see @exr:onan-socle-five. The other two are $A_{25}$ and $S_{25}$. This gives $22 + 4 + 2 = 28$, in agreement with the published number.

So degree 25 shows three kinds of primitive groups:

1. The socle is abelian and regular, as in $G_2$.
2. The socle is a nonabelian simple group, as in $A_{25}$ and $S_{25}$.
3. The socle is a product of several nonabelian simple groups, as in $G_1$. The points form a square or a cube of higher dimension, and the socle acts on each coordinate.

Is this all? No. The group $A_5 \times A_5$ acts primitively on the 60 elements of $A_5$ by $(a, b)x = axb^{-1}$, by @ex:prim-two-minimal. The points form no square, since 60 is not a square number. A socle with several nonabelian factors can thus act in different ways. The difference must lie in the stabilizer $N_x$ of a point in the socle. It is $A_4 \times A_4$ in the first example, and it is a copy of $A_5$ that lies across the two factors in the second one. In the next sections we find all possibilities for $N_x$.

::: check chk:onan-opening
1. Is the group $S_5 \times S_5$, without the reflection, primitive on the 25 cells? Give a block if it is not.
2. A primitive group of degree 25 has order 1200. Can its socle be $A_5 \times A_5$?
3. Which numbers $n \le 30$ are the degree of a primitive group with an abelian socle?
:::
