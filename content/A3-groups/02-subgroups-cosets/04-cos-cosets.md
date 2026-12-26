---
title: Cosets
---

The residue classes modulo 4 split the integers into four strips: the multiples of 4, the numbers that leave remainder 1, and so on. Each strip is the subgroup $4\mathbb{Z}$ shifted by a number. The same thing works in any group. Shift a subgroup $H$ by each element of the group, and the copies of $H$ fill the group without overlap. @fig:cos-cosets-d4 shows the copies of two subgroups of $D_4$ on its Cayley graph.

::: figure fig:cos-cosets-d4 {fig=a3-cos-cosets-d4 width=0.95}
The left cosets of $\langle s \rangle$ and of $\langle r^2 \rangle$ on the Cayley graph of $D_4$, one colour for each coset. The cosets of $\langle s \rangle$ are the four pairs joined by a dashed line for $s$. The cosets of $\langle r^2 \rangle$ are pairs of opposite vertices.
:::

## Left and right cosets

::: definition def:cos-left-coset (Coset)
Let $H$ be a subgroup of a group $G$ and $g$ an element of $G$. The **left coset** of $H$ by $g$ is the set $gH = \{gh : h \in H\}$, and the **right coset** is $Hg = \{hg : h \in H\}$. In a group written with $+$, the cosets are $a + H = \{a + h : h \in H\}$.
:::

::: lean def:cos-left-coset
:::

In an abelian group $gH = Hg$, and we speak of cosets. The coset $eH$ is $H$ itself. In the Cayley graph, $gH$ is the set of ends of the walks from $g$ that use only arrows labelled by elements of $H$. So the left cosets of $\langle s \rangle$ in $D_4$ are the pairs $\{r^k, r^k s\}$ joined by the lines for $s$.

::: example ex:cos-coset-examples (Cosets in familiar groups)
1. The cosets of $4\mathbb{Z}$ in $\mathbb{Z}$ are $4\mathbb{Z}$, $1 + 4\mathbb{Z}$, $2 + 4\mathbb{Z}$ and $3 + 4\mathbb{Z}$, the residue classes modulo 4 of F1.
2. In $D_n$, let $R = \langle r \rangle$ be the rotations. The left cosets are $R$ and $sR = \{s, sr, \dots, sr^{n-1}\}$, which is the set of the $n$ reflections. So $D_n$ is the union of the rotations and the reflections.
3. In $\mathbb{R}^2$ under addition, let $L$ be a line through the origin. Its cosets $\mathbf{v} + L$ are the lines parallel to $L$.
4. In $\mathbb{Z}/12$ the cosets of $\{0, 4, 8\}$ are $\{0, 4, 8\}$, $\{1, 5, 9\}$, $\{2, 6, 10\}$ and $\{3, 7, 11\}$.
:::

## The cosets form a partition

::: proposition prop:cos-cosets-partition (Cosets form a partition)
Let $H \le G$. The relation $a \sim b$, defined by $a^{-1} b \in H$, is an equivalence relation on $G$, and the class of $a$ is the left coset $aH$. So:

1. every element $a$ lies in exactly one left coset, namely $aH$;
2. two left cosets are equal or disjoint;
3. $aH = bH$ exactly when $a^{-1}b \in H$, exactly when $b \in aH$.
:::

::: proof
The relation is reflexive, since $a^{-1}a = e \in H$. It is symmetric: if $a^{-1}b \in H$, then $b^{-1}a = (a^{-1}b)^{-1} \in H$. It is transitive: if $a^{-1}b$ and $b^{-1}c$ lie in $H$, so does their product $a^{-1}c$. The class of $a$ is the set of $b$ with $a^{-1}b = h$ for some $h \in H$, that is, with $b = ah$. This is $aH$.

The classes of an equivalence relation partition the set (@thm:equivalence-partition), so every element lies in exactly one class, and two classes are equal or disjoint (@prop:class-equal-or-disjoint). Two classes are equal exactly when their elements are related, which is the third claim.
:::

::: lean prop:cos-cosets-partition
:::

::: proposition prop:cos-coset-size (All cosets have the size of the subgroup)
For each $g$ in $G$, the map $h \mapsto gh$ is a bijection from $H$ to $gH$. So every left coset of a finite subgroup $H$ has $|H|$ elements.
:::

::: proof
The map is onto $gH$ by the definition of $gH$. It is one to one by cancellation: $gh = gh'$ gives $h = h'$.
:::

::: lean prop:cos-coset-size
:::

The same proofs work for right cosets, with the relation $ab^{-1} \in H$. To list the left cosets of $H$, take an element $g_1$ and write out $g_1 H$, then take an element $g_2$ not yet listed and write out $g_2 H$, and so on. The elements $g_1, g_2, \dots$ are [coset representatives]{.idx}, one for each coset.

## Left cosets and right cosets differ

In an abelian group the left and the right cosets agree. In $S_3$ they need not. Let $H = \langle (1\ 2) \rangle = \{e, (1\ 2)\}$. Multiplying from right to left:
$$ (1\ 3)H = \{(1\ 3), (1\ 2\ 3)\}, \qquad H(1\ 3) = \{(1\ 3), (1\ 3\ 2)\} , $$
$$ (2\ 3)H = \{(2\ 3), (1\ 3\ 2)\}, \qquad H(2\ 3) = \{(2\ 3), (1\ 2\ 3)\} . $$
So $(1\ 3)H \neq H(1\ 3)$, and of the three left cosets only $H$ is a right coset. @fig:cos-left-right draws both partitions.

::: figure fig:cos-left-right {fig=a3-cos-left-right width=0.9}
The left cosets (left) and the right cosets (right) of $H = \langle (1\ 2) \rangle$ in $S_3$. The six elements sit at the same places in both panels, and each coset is a line in its own colour. Only $H$ is in both partitions.
:::

The two partitions still have the same number of parts, here three. The inverse map $x \mapsto x^{-1}$ sends $gH$ to $\{h^{-1}g^{-1}\} = Hg^{-1}$, so it carries the left cosets one to one onto the right cosets. Chapter 3 studies the subgroups for which the two partitions agree.

::: definition def:cos-index (Index)
The **index** of a subgroup $H$ in $G$, written $[G : H]$, is the number of left cosets of $H$ in $G$. It may be infinite.
:::

::: lean def:cos-index
:::

By the argument above, $[G : H]$ is also the number of right cosets. For example $[\mathbb{Z} : 4\mathbb{Z}] = 4$, $[D_n : \langle r \rangle] = 2$, $[S_3 : \langle (1\ 2) \rangle] = 3$ and $[G : \{e\}] = |G|$. A line $L$ through the origin has infinite index in $\mathbb{R}^2$, and so does $\mathbb{Z}$ in $\mathbb{R}$.

::: check chk:cos-cosets
1. List the cosets of $\{0, 6\}$ in $\mathbb{Z}/12$. What is the index?
2. In $D_4$, find $r\langle s \rangle$ and $\langle s \rangle r$.
3. Is $\{1, 3\}$ a coset of $\langle 3 \rangle$ in $\mathbb{Z}/6$?
:::
