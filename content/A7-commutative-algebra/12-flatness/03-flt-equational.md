---
title: The equational criterion
---

In @sec:flt-opening a new relation $x \cdot u + xu \cdot (-1) = 0$ showed that the blow-up is not flat. The equational criterion says that this is the only way in which flatness can fail.

::: definition def:flt-trivial-relation (Trivial relation)
Let $M$ be an $A$-module, $a_1, \dots, a_n \in A$ and $x_1, \dots, x_n \in M$ with $\sum_i a_i x_i = 0$. This relation is a **trivial relation** when there are $y_1, \dots, y_q \in M$ and $b_{ij} \in A$ with
$$ x_i = \sum_{j = 1}^{q} b_{ij} y_j \ \text{ for all } i, \qquad \sum_{i = 1}^{n} a_i b_{ij} = 0 \ \text{ for all } j . $$ {#eq:flt-trivial}
:::

::: lean def:flt-trivial-relation
:::

The second set of equations takes place in $A$ and has nothing to do with $M$. It forces $\sum_i a_i x_i = \sum_j \bigl(\sum_i a_i b_{ij}\bigr) y_j = 0$. In matrix form, with rows $a = (a_i)$ and columns $x = (x_i)$, $y = (y_j)$, the relation $ax = 0$ is trivial when $x = By$ with $aB = 0$ (@fig:flt-equational). In $M = A$ every relation is trivial, with $q = 1$, $y_1 = 1$ and $b_{i1} = x_i$. In $M = \mathbb{Z}/2$ over $\mathbb{Z}$ the relation $2 \cdot \bar 1 = 0$ is not. It would need $b_{1j} \in \mathbb{Z}$ with $2 b_{1j} = 0$ and $\bar 1 = \sum_j b_{1j} y_j$, so all $b_{1j} = 0$ and $\bar 1 = 0$.

::: figure fig:flt-equational {fig=a7-flt-equational width=0.9}
A relation $ax = 0$ in $M$ and its factorization $x = By$ with $aB = 0$. The entries of $a$ and $B$ lie in $A$, and those of $x$ and $y$ in $M$. The numbers show $6x_1 - 4x_2 = 0$ in $M = \mathbb{Z}$, with $x = (4, 6)$, $B = (2, 3)$ and $y = 2$.
:::

::: theorem thm:flt-equational (The equational criterion)
For an $A$-module $M$ the following are equivalent.

1. $M$ is flat.
2. Every relation in $M$ is trivial.
3. Finitely many relations are trivial together: if $P$ is an $m \times n$ matrix over $A$ and $x \in M^n$ is a column with $Px = 0$, then $x = By$ for some $n \times q$ matrix $B$ over $A$ with $PB = 0$ and some $y \in M^q$.
:::

::: proof
*1 implies 3.* Let $K$ be the kernel of $P : A^n \to A^m$. The sequence $0 \to K \to A^n \to A^m$ is exact, so tensoring with $M$ gives an exact sequence
$$ 0 \longrightarrow K \otimes_A M \longrightarrow M^n \xrightarrow{\ P\ } M^m . $$ {#eq:flt-kernel}
Since $Px = 0$, the element $x$ is the image of some $\sum_{j = 1}^q b_j \otimes y_j$ with $b_j \in K$ and $y_j \in M$. Let $B$ be the matrix with the columns $b_1, \dots, b_q$. Then $PB = 0$ and $x = \sum_j b_j y_j = By$.

*3 implies 2.* This is the case $m = 1$.

*2 implies 1.* By @thm:flt-ideal-criterion it is enough to show that $\mu_I$ is injective for every ideal $I$. Let $z = \sum_i a_i \otimes x_i \in I \otimes_A M$ with $\sum_i a_i x_i = 0$. With @eq:flt-trivial,
$$ z = \sum_i a_i \otimes \sum_j b_{ij} y_j = \sum_j \Bigl(\sum_i a_i b_{ij}\Bigr) \otimes y_j = 0 , $$
since the $b_{ij}$ lie in $A$ and move across the tensor sign.
:::

::: lean thm:flt-equational
:::

This is the **equational criterion for flatness**. It turns flatness into a property of finite systems of linear equations: every solution in $M$ is a combination of solutions in $A$. Part 3 can also be derived from part 2 by hand, without tensor products (@exr:flt-equational).

## Building flat modules

Direct sums of flat modules and their direct summands are flat (A6, @prop:injf-projective-flat). The criterion adds direct limits. Let $(M_i)$ be modules indexed by a directed set, one in which any two indices lie below a third, with maps $M_i \to M_j$ for $i \le j$ that compose as they should. Their direct limit $M$ is a module with maps $M_i \to M$ that agree with the maps $M_i \to M_j$. Every element of $M$ is the image of an element of some $M_i$, and an element of $M_i$ goes to $0$ in $M$ only if it already goes to $0$ in some $M_j$. An example is a union of a family of submodules in which any two lie in a third.

::: proposition prop:flt-limits (Flat modules by construction)
1. A direct limit of flat $A$-modules is flat.
2. If $M$ is a flat $A$-module and $S \subseteq A$ a multiplicative set, then $S^{-1}M$ is a flat $A$-module.
:::

::: proof
1. Let $\sum_i a_i x_i = 0$ in the direct limit $M$, with finitely many $x_i$. They come from elements $x_i'$ of one $M_j$. The element $\sum_i a_i x_i'$ goes to $0$ in $M$, so after passing to a larger index it is $0$ in $M_j$. This relation is trivial, since $M_j$ is flat. The images in $M$ of the elements $y$ of @eq:flt-trivial, with the same $b_{ij}$, show that $\sum_i a_i x_i = 0$ is trivial.
2. Let $\sum_i a_i (x_i/s) = 0$ in $S^{-1}M$, with a common denominator. Then $\sum_i a_i (u x_i) = 0$ in $M$ for some $u \in S$. This relation is trivial, so $u x_i = \sum_j b_{ij} y_j$ with $\sum_i a_i b_{ij} = 0$. Hence $x_i/s = \sum_j b_{ij}\, y_j/(us)$, and the relation in $S^{-1}M$ is trivial.
:::

::: lean prop:flt-limits
:::

For example, $\mathbb{Q}$ is the union of the free groups $\frac{1}{n!}\mathbb{Z}$, so it is flat over $\mathbb{Z}$, although it is not projective (A6, @prop:injf-q-not-projective). Lazard proved a converse to part 1: every flat module is a direct limit of finitely generated free modules [@lazard1969]. We do not use it.

::: check chk:flt-equational
1. Write the relation $4 \cdot 3 - 6 \cdot 2 = 0$ in $M = \mathbb{Z}$ as a trivial relation.
2. Show that the relation $x \cdot \bar 1 = 0$ in the $k[x]$-module $k = k[x]/(x)$ is not trivial.
3. The ideal $(x, y)$ of $k[x, y]$ has the relation $y \cdot x - x \cdot y = 0$ between its generators. Is it trivial?
:::
