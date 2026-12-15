---
title: Beyond 15
---

Order 16 has fourteen groups, and @fig:cls-counts shows how the count of groups of order $n$ jumps at the powers of 2. This section states what is known about the orders $p^3$ and 16, and about larger orders. It also shows where the order profile stops being enough.

::: figure fig:cls-counts {fig=a3-cls-counts width=0.95}
The number of groups of order $n$ for $n = 1, \dots, 32$. The blue lower part of each bar counts the abelian groups, from @prop:fab-count-p-power, and the orange upper part the others. The tall bars are at $n = 16$ (14 groups), $n = 24$ (15 groups) and $n = 32$ (51 groups).
:::

## Order p cubed

For $p = 2$, @thm:cls-order-eight found five groups of order $p^3$: three abelian ones, $D_4$ and $Q_8$. The count is the same for every prime.

::: proposition prop:cls-p-cubed (Groups of order p cubed)
Let $p$ be a prime. There are exactly five groups of order $p^3$ up to isomorphism. Three are abelian: $\mathbb{Z}/p^3$, $\mathbb{Z}/p^2 \times \mathbb{Z}/p$ and $(\mathbb{Z}/p)^3$. For $p = 2$ the other two are $D_4$ and $Q_8$. For odd $p$ one is the group $U_3(\mathbb{F}_p)$ of unitriangular $3 \times 3$ matrices, in which every element except $e$ has order $p$. The other is the semidirect product $\mathbb{Z}/p^2 \rtimes_\varphi \mathbb{Z}/p$ with $\varphi_1(x) = (1 + p) x$, which has elements of order $p^2$.
:::

We do not prove this here. The abelian part is @prop:fab-count-p-power with $p(3) = 3$. The matrix group is the group of @exr:act-heisenberg and @def:syl-unitriangular. Hölder determined the groups of order $p^3$ in 1893, together with the orders $p^4$, $p q^2$ and $p q r$ [@holder1893]. @exr:cls-p-cubed outlines the proof for odd $p$.

## Order 16

The fourteen groups of order 16 include the five abelian groups $\mathbb{Z}/16$, $\mathbb{Z}/8 \times \mathbb{Z}/2$, $\mathbb{Z}/4 \times \mathbb{Z}/4$, $\mathbb{Z}/4 \times (\mathbb{Z}/2)^2$ and $(\mathbb{Z}/2)^4$, one for each partition of 4. Among the others are $D_4 \times \mathbb{Z}/2$, $Q_8 \times \mathbb{Z}/2$, and the three products $\mathbb{Z}/8 \rtimes \mathbb{Z}/2$ of Chapter 7 that are not abelian, one of which is $D_8$. One more shows that the order profile fails at this order.

::: example ex:cls-sixteen (Two groups with the same profile)
Let $G = \mathbb{Z}/4 \rtimes_\varphi \mathbb{Z}/4$ with $\varphi_1(x) = -x$. Write $x = (1, 0)$ and $y = (0, 1)$, so that $y x y^{-1} = x^{-1}$ and every element is $x^i y^j$.

1. If $j$ is odd, then $(x^i y^j)^2 = x^i x^{-i} y^{2j} = y^2$, so the 8 elements $x^i y^j$ with $j$ odd have order 4.
2. The element $y^2$ acts as the identity, so the 8 elements $x^i y^j$ with $j$ even form a subgroup isomorphic to $\mathbb{Z}/4 \times \mathbb{Z}/2$. It has three elements of order 2 and four of order 4.

So $G$ has the profile $1{:}1 \ 2{:}3 \ 4{:}12$. The abelian group $\mathbb{Z}/4 \times \mathbb{Z}/4$ has the same profile: an element has order at most 2 exactly when both entries lie in $\{0, 2\}$. But $\mathbb{Z}/4 \times \mathbb{Z}/4$ is abelian and $G$ is not, so they are not isomorphic. The center of $G$ is $\{e, x^2, y^2, x^2 y^2\}$, and the center of $\mathbb{Z}/4 \times \mathbb{Z}/4$ has all 16 elements.
:::

So @prop:cls-profiles-differ fails at order 16, the first order after the range of the table. The tests of the package `smallgroups` check the example: they find the same profile and different centers. To tell groups apart at larger orders you add other invariants, such as the center, the number of subgroups, or the profiles of the quotients. The test of @alg:cls-isomorphic settles each single case.

## Larger orders

The counts grow fast at the powers of 2. There are 51 groups of order 32, 267 of order 64, 2328 of order 128, 56092 of order 256 and 10494213 of order 512. For order 1024 the count is about $4.9 \cdot 10^{10}$. These values are the sequence A000001 of the On-Line Encyclopedia of Integer Sequences.

Besche, Eick and O'Brien constructed the groups of every order up to 2000 by computer [@besche2002]. Their results are the small groups library of the computer algebra systems GAP and Magma, which lists the groups of each order up to 2000 except 1024. In these systems you can ask for the groups of order 24 and get all 15 of them.

::: check chk:cls-beyond
1. How many abelian groups of order 32 are there? Of order 24?
2. In $\mathbb{Z}/4 \rtimes \mathbb{Z}/4$ as in @ex:cls-sixteen, show that $x$ and $y$ do not commute.
3. Show that $1 + p$ has order $p$ in $U(p^2)$, by expanding $(1 + p)^k$ with the binomial theorem.
:::
