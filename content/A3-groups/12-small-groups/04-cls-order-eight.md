---
title: Order 8
---

Order 8 is the first order with a group that is not abelian and not dihedral. @fig:cls-profiles-eight shows the profiles of the five groups that you know. They are all different, so these five groups are pairwise not isomorphic. This section proves that every group of order 8 is one of them.

::: figure fig:cls-profiles-eight {fig=a3-cls-profiles-eight width=0.95}
The order profiles of the five groups of order 8. Each bar counts the elements of order $d = 1, 2, 4, 8$. Blue charts are abelian groups and orange charts are not. The number of elements of order 2 is 1, 3, 7, 5 and 1, and the two groups with one element of order 2 differ in the elements of order 8.
:::

## The quaternion group

Of the five groups, $Q_8$ is the least familiar. Its elements are $\pm 1$, $\pm i$, $\pm j$ and $\pm k$, with the rules of @def:cos-quaternion. @fig:cls-q8-units gives a way to remember them. Put $i$, $j$ and $k$ on a circle with arrows $i \to j \to k \to i$. The product of two of them in the direction of the arrows is the third, and the product against the arrows is minus the third: $ij = k$ and $ji = -k$.

::: figure fig:cls-q8-units {fig=a3-cls-q8-units width=0.9}
The quaternion group. (a) The rule for products: $ij = k$, $jk = i$, $ki = j$, and against the arrows the sign changes. (b) Each of $i$, $j$, $k$ generates a cyclic subgroup $\{1, u, -1, -u\}$ of order 4, drawn as a diamond $1 \to u \to -1 \to -u \to 1$. All three share the elements $1$ and $-1$.
:::

The element $-1$ is the only element of order 2, and the three subgroups $\langle i \rangle$, $\langle j \rangle$ and $\langle k \rangle$ of order 4 all contain it. So $Q_8$ has six subgroups: $\{1\}$, $\{\pm 1\}$, the three of order 4, and $Q_8$. Each of them is normal, although $Q_8$ is not abelian: a subgroup of order 4 has index 2, and $\{\pm 1\}$ is the center.

## The classification

::: theorem thm:cls-order-eight (Groups of order 8)
Every group of order 8 is isomorphic to exactly one of
$$ \mathbb{Z}/8, \qquad \mathbb{Z}/4 \times \mathbb{Z}/2, \qquad \mathbb{Z}/2 \times \mathbb{Z}/2 \times \mathbb{Z}/2, \qquad D_4, \qquad Q_8 . $$
:::

::: proof
The five groups have the profiles
$$ 1{:}1 \ 2{:}1 \ 4{:}2 \ 8{:}4, \quad 1{:}1 \ 2{:}3 \ 4{:}4, \quad 1{:}1 \ 2{:}7, \quad 1{:}1 \ 2{:}5 \ 4{:}2, \quad 1{:}1 \ 2{:}1 \ 4{:}6 , $$
which are all different, so no two of them are isomorphic. It remains to show that every group $G$ of order 8 is isomorphic to one of them.

If $G$ is abelian, then by @prop:fab-count-p-power it is one of the $p(3) = 3$ abelian groups $\mathbb{Z}/8$, $\mathbb{Z}/4 \times \mathbb{Z}/2$ and $(\mathbb{Z}/2)^3$, one for each of the partitions $3$, $2 + 1$ and $1 + 1 + 1$.

Let $G$ be not abelian. Then $G$ has no element of order 8, since it would generate $G$. Not every element satisfies $g^2 = e$, since then $G$ would be abelian (@exr:grp-exponent-two). By Lagrange's theorem the orders are 1, 2 or 4, so there is an element $x$ of order 4. Let $N = \langle x \rangle$. It has index 2, so it is normal. Take any $y \notin N$. Then $G = N \cup N y$, and every element is $x^m y^n$ with $0 \leq m < 4$ and $0 \leq n \leq 1$.

As $N$ is normal, $y x y^{-1}$ lies in $N$, and it has order 4, so it is $x$ or $x^3$. If it were $x$, then $y$ would commute with $x$, and $G$ would be abelian, since $x$ and $y$ generate it. So $y x y^{-1} = x^{-1}$, that is, $y x = x^{-1} y$.

By @lem:cos-index-two-squares, $y^2 \in N$. The element $y^2$ commutes with $y$, so $y y^2 y^{-1} = y^2$. But conjugation by $y$ inverts every element of $N$, so $y^2 = y^{-2}$, and $y^4 = e$. The elements of $N$ that equal their own inverse are $e$ and $x^2$. So there are two cases.

1. *$y^2 = e$.* The rules $x^4 = e$, $y^2 = e$ and $y x = x^{-1} y$ give the product of any two elements $x^m y^n$ in the form $x^{m'} y^{n'}$. The elements $r$ and $s$ of $D_4$ satisfy the same three rules (@prop:pres-dihedral). So the map $x^m y^n \mapsto r^m s^n$ respects products, and it is a bijection, so $G \cong D_4$.
2. *$y^2 = x^2$.* The rules are now $x^4 = e$, $y^2 = x^2$ and $y x = x^{-1} y$. In $Q_8$ the elements $i$ and $j$ satisfy them: $i^4 = 1$, $j^2 = -1 = i^2$, and $j i = -k = i^{-1} j$, since $i^{-1} j = -ij = -k$. As in case 1, $x^m y^n \mapsto i^m j^n$ is an isomorphism, and $G \cong Q_8$.
:::

The proof reduces a group of order 8 to a few relations between two generators. Case 1 is the presentation $\langle x, y \mid x^4, y^2, (yx)^2 \rangle$ of $D_4$, and case 2 is the presentation of $Q_8$ in @exr:pres-quaternion. The step that forces $y^2 \in \{e, x^2\}$ uses only that conjugation by $y$ inverts $N$.

## Subgroups

The five groups also differ in their subgroups, and @fig:cls-lattices-eight draws them. The cyclic group $\mathbb{Z}/8$ has one subgroup of each order 1, 2, 4, 8 (@thm:cos-cyclic-subgroups). The group $(\mathbb{Z}/2)^3$ has the most. Each of its seven elements of order 2 gives a subgroup of order 2, and the subgroups of order 4 are the seven planes of the vector space $(\mathbb{Z}/2)^3$ over the field $\mathbb{Z}/2$.

::: figure fig:cls-lattices-eight {fig=a3-cls-lattices-eight width=0.95}
The subgroups of the five groups of order 8, in rows by order 1, 2, 4, 8. A line joins two subgroups when one has index 2 in the other. The numbers of subgroups are 4, 8, 16, 10 and 6. The trivial group and the whole group are blue.
:::

The subgroup counts 4, 8, 16, 10, 6 are again all different, so they give a second proof that the five groups are not isomorphic. They are harder to compute by hand than the profile, and the package `smallgroups` counts them.

::: check chk:cls-order-eight
1. Find the order profile of $D_4$ from the eight symmetries of a square.
2. In $Q_8$, compute $(i j)^2$, $i j i^{-1}$ and $k j$.
3. The group $U(24)$ has order 8. Show that $x^2 = 1$ for every $x$ in it, and name it.
:::
