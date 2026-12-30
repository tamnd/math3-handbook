---
title: Partially ordered groups
---

In this chapter we write groups multiplicatively, with identity $1$, unless the group is a group of numbers. We write $a < b$ when $a \le b$ and $a \ne b$.

::: definition def:ogh-po-group (Partially ordered group) {lean="none: Mathlib states this with PartialOrder, MulLeftMono and MulRightMono at commit fc4f59e577f; the tie waits for Math3/A14/Ch05OrderedGroups.lean"}
A **partially ordered group** is a [[group|group]] $G$ with a [[partial-order|partial order]] $\le$ such that $a \le b$ gives $ca \le cb$ and $ac \le bc$ for all $c \in G$. Its **positive cone** is the set
$$ G^+ = \{ g \in G : 1 \le g \} . $$ {#eq:ogh-cone}
:::

Two inequalities multiply: if $a \le b$ and $c \le d$, then $ac \le bc \le bd$. Strict inequalities survive multiplication too. If $a < b$, then $ca \le cb$, and $ca \ne cb$ because $x \mapsto cx$ is injective. In the same way $ac < bc$.

For a subset $P$ of $G$ we write $P^{-1} = \{ p^{-1} : p \in P \}$ and $PP = \{ pq : p, q \in P \}$.

::: proposition prop:ogh-cone (Positive cones) {lean="none: Mathlib has PartialOrder.ofSubmonoid for abelian groups at commit fc4f59e577f; the tie waits for Math3/A14/Ch05OrderedGroups.lean"}
Let $G$ be a group.

1. If $\le$ makes $G$ a partially ordered group, then $P = G^+$ satisfies $PP \subseteq P$, $P \cap P^{-1} = \{1\}$ and $g P g^{-1} = P$ for all $g \in G$.
2. Let $P \subseteq G$ satisfy these three conditions. Put $a \le_P b$ when $a^{-1} b \in P$. Then $\le_P$ makes $G$ a partially ordered group with positive cone $P$.
3. The maps of (1) and (2) are inverse bijections. They match the orders that make $G$ a partially ordered group with the subsets that have the three conditions.
4. The order $\le_P$ is total exactly when $P \cup P^{-1} = G$.
:::

::: proof
(1) Let $1 \le p$ and $1 \le q$. Multiply the second inequality by $p$ on the left: $p \le pq$. So $1 \le pq$. Let $p \in P \cap P^{-1}$. Then $1 \le p$ and $1 \le p^{-1}$, and the second gives $p \le 1$. So $p = 1$ by antisymmetry, and $1 \in P$ by reflexivity. If $1 \le p$, then $1 = g 1 g^{-1} \le g p g^{-1}$. So $g P g^{-1} \subseteq P$ for each $g$. With $g^{-1}$ in place of $g$ this gives $g^{-1} P g \subseteq P$, that is, $P \subseteq g P g^{-1}$.

(2) The set $P \cap P^{-1} = \{1\}$ contains $1$, so $a^{-1} a = 1 \in P$ and $\le_P$ is reflexive. If $a^{-1} b \in P$ and $b^{-1} a \in P$, then $a^{-1} b$ lies in $P \cap P^{-1}$, so $a = b$. If $a^{-1} b$ and $b^{-1} c$ lie in $P$, then $a^{-1} c = (a^{-1} b)(b^{-1} c) \in PP \subseteq P$. So $\le_P$ is a partial order. Let $a \le_P b$ and $c \in G$. Then $(ca)^{-1}(cb) = a^{-1} b \in P$, and $(ac)^{-1}(bc) = c^{-1}(a^{-1} b) c \in c^{-1} P c = P$. Finally $1 \le_P g$ exactly when $g \in P$.

(3) By (2), the cone of $\le_P$ is $P$. Conversely, start from an order $\le$ of a partially ordered group. Multiplication by $a^{-1}$ on the left, and back by $a$, shows that $a \le b$ exactly when $1 \le a^{-1} b$. So $\le$ is the order $\le_P$ for $P = G^+$.

(4) Let $\le_P$ be total and $g \in G$. Compare $1$ with $g$: either $g \in P$ or $g^{-1} \in P$. Conversely, let $P \cup P^{-1} = G$ and $a, b \in G$. Then $a^{-1} b \in P$ or $b^{-1} a = (a^{-1} b)^{-1} \in P$, so $a \le_P b$ or $b \le_P a$.
:::

::: definition def:ogh-ordered-group (Ordered group) {lean="none: Mathlib states this with LinearOrder, MulLeftMono and MulRightMono at commit fc4f59e577f; the tie waits for Math3/A14/Ch05OrderedGroups.lean"}
An **ordered group** is a partially ordered group whose order is a [[total-order|total order]].
:::

In an abelian group $g P g^{-1} = P$ holds for every $P$. So the orders of an abelian group correspond to the subsets $P$ with $PP \subseteq P$ and $P \cap P^{-1} = \{1\}$.

::: example ex:ogh-po-examples (Three partially ordered groups)
(1) Order $\mathbb{Z}^n$ by coordinates: $u \le v$ when $u_i \le v_i$ for each $i$. The positive cone is $\mathbb{N}^n$, where $\mathbb{N} = \{0, 1, 2, \dots\}$. For $n \ge 2$ the order is not total, since neither $(1, -1)$ nor $(-1, 1)$ lies in $\mathbb{N}^n$.

(2) The lexicographic order on $\mathbb{Z} \times \mathbb{Z}$ has the positive cone
$$ P = \{ (a, b) : a > 0 \} \cup \{ (0, b) : b \ge 0 \} . $$ {#eq:ogh-lex-cone}
Let $(a, b)$ and $(a', b')$ lie in $P$. Then $a + a' \ge 0$. If $a + a' > 0$, the sum lies in $P$. Otherwise $a = a' = 0$ and $b + b' \ge 0$. So $P + P \subseteq P$. If $(a, b) \in P$ and $(-a, -b) \in P$, then $a \ge 0$ and $-a \ge 0$, so $a = 0$, and then $b = 0$ in the same way. For each $(a, b)$, either $(a, b)$ or $(-a, -b)$ lies in $P$. So it is an ordered group, as @fig:ogh-cone shows.

(3) Let $X$ be a topological space and $C(X)$ the additive group of the [[continuous-function|continuous functions]] $X \to \mathbb{R}$. Put $f \le g$ when $f(t) \le g(t)$ for all $t \in X$. The positive cone is the set of the functions with values $\ge 0$. For $X = [0, 1]$ the order is not total: neither $t \mapsto t - 1/2$ nor its negative is $\ge 0$.
:::

::: example ex:ogh-affine (A group that is not abelian)
Let $\mathrm{Aff}$ be the group of the maps $T_{a,b} \colon t \mapsto at + b$ of $\mathbb{R}$ with $a > 0$, under composition. Then $T_{a,b} T_{a',b'} = T_{aa', ab' + b}$ and $T_{a,b}^{-1} = T_{1/a, -b/a}$. Let $P$ be the set of the $T_{a,b}$ with $a > 1$, or with $a = 1$ and $b \ge 0$. The product formula gives $PP \subseteq P$: $aa' > 1$ unless $a = a' = 1$, and then $ab' + b = b' + b \ge 0$. If $T_{a,b}$ and its inverse lie in $P$, then $a \ge 1$ and $1/a \ge 1$, so $a = 1$, and then $b \ge 0$ and $-b \ge 0$. So $P \cap P^{-1} = \{T_{1,0}\}$, and $P \cup P^{-1} = \mathrm{Aff}$. Conjugation keeps the slope, and $T_{c,d} T_{1,b} T_{c,d}^{-1} = T_{1,cb}$ with $c > 0$. So $gPg^{-1} = P$, and $\mathrm{Aff}$ is an ordered group that is not abelian.
:::

::: figure fig:ogh-cone {fig=a14-ogh-cone width=0.6}
The positive cone of $\mathbb{Z} \times \mathbb{Z}$ with the lexicographic order: the points $(a, b)$ with $a > 0$ and the points $(0, b)$ with $b \ge 0$. The cone and its negative meet in $(0, 0)$ and cover $\mathbb{Z}^2$.
:::

::: check chk:ogh-po-groups

1. Show that $P = \{1\}$ satisfies the three conditions of @prop:ogh-cone. Which order does it give?
2. Is the set of the $(a, b) \in \mathbb{Z}^2$ with $a + b \ge 0$ a positive cone?
:::
