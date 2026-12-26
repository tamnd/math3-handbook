---
title: Families of sets
---

The last two counts look at families of subsets of $\{1, \dots, n\}$, that is, at sets of points in the [[power-set|power set]]. In each case we count pairs of a set of the family and an auxiliary object, a chain or a circle. Each auxiliary object can hold only a few sets of the family, and each set lies in many auxiliary objects. Both theorems are problems here; their home is D7 Chapter 6, in the extremal theory of families of sets.

## Chains and Sperner's bound

A family of subsets of $\{1, \dots, n\}$ is an antichain if no set of the family is a proper subset of another. The $\binom{n}{k}$ subsets of size $k$ form an antichain, since two different sets of the same size cannot contain each other. How large can an antichain be? The answer is the largest binomial coefficient, $\binom{n}{\lfloor n/2 \rfloor}$, and the proof below counts chains.

A maximal chain is a sequence of sets
$$ \varnothing = C_0 \subset C_1 \subset C_2 \subset \dots \subset C_n = \{1, \dots, n\} , $$
where each $C_i$ has $i$ elements. Each step adds one element, so a maximal chain is the same as an order of the $n$ elements: the element added first, then the second, and so on. So there are $n!$ maximal chains. @fig:dbc-chains draws the 16 subsets of $\{1, 2, 3, 4\}$ and the chains through one of them.

::: figure fig:dbc-chains {fig=d11-dbc-chains}
The subsets of $\{1, 2, 3, 4\}$ in five levels by size, with a line between two sets when one is the other with one element added. A maximal chain climbs from $\varnothing$ to $\{1, 2, 3, 4\}$ along the lines; there are $4! = 24$ of them. The four chains through $\{1, 2\}$ are thick: the first two steps add 1 and 2 in some order, and the last two add 3 and 4 in some order, so $2! \cdot 2! = 4$.
:::

A set $A$ with $k$ elements lies in exactly $k! \, (n - k)!$ maximal chains. Below $A$, the chain adds the elements of $A$ in some order, in $k!$ ways. Above $A$, it adds the other $n - k$ elements in some order, in $(n - k)!$ ways.

::: theorem thm:dbc-lym (The LYM inequality)
Let $\mathcal{F}$ be an antichain of subsets of $\{1, \dots, n\}$. Then
$$ \sum_{A \in \mathcal{F}} \frac{1}{\binom{n}{\lvert A \rvert}} \le 1 . $$
:::

::: proof
Count the pairs $(\mathcal{C}, A)$ where $\mathcal{C}$ is a maximal chain and $A \in \mathcal{F}$ is a set of $\mathcal{C}$.

By chains: two sets of one chain are comparable, since one contains the other. So a chain holds at most one set of the antichain $\mathcal{F}$, and the number of pairs is at most $n!$.

By sets: a set $A$ of size $k$ lies in $k! \, (n - k)!$ chains. So the number of pairs is $\sum_{A \in \mathcal{F}} \lvert A \rvert! \, (n - \lvert A \rvert)!$. Together,
$$ \sum_{A \in \mathcal{F}} \lvert A \rvert! \, (n - \lvert A \rvert)! \le n! . $$
Divide by $n!$, and use $\frac{k! \, (n - k)!}{n!} = 1 / \binom{n}{k}$.
:::

::: lean thm:dbc-lym
:::

Each term on the left is at least $1 / \binom{n}{\lfloor n/2 \rfloor}$, since the middle binomial coefficient is the largest. So the theorem gives Sperner's bound: an antichain of subsets of $\{1, \dots, n\}$ has at most $\binom{n}{\lfloor n/2 \rfloor}$ sets. @exr:dbc-sperner works out the details and the case of equality.

The proof counts with weights in disguise. Read it as an expectation: choose a maximal chain at random, and let $X$ be the number of sets of $\mathcal{F}$ on it. Then $X \le 1$, and by linearity $\mathbb{E}[X]$ is the sum over $A \in \mathcal{F}$ of the probability that the chain passes through $A$, which is $1 / \binom{n}{\lvert A \rvert}$. So the left side of the theorem is $\mathbb{E}[X] \le 1$.

## Katona's circle

A family $\mathcal{F}$ of sets is intersecting if each two sets of $\mathcal{F}$ have a common element. All the $k$-element subsets of $\{1, \dots, n\}$ that contain the element 1 form an intersecting family, the star of 1, with $\binom{n - 1}{k - 1}$ sets. When $n < 2k$ every two $k$-sets meet, so the star is not the largest. When $n \ge 2k$ it is, and the proof below counts arcs on a circle.

Place the elements $1, \dots, n$ around a circle in some order. A cyclic order is such a placement up to rotation; there are $(n - 1)!$ of them. An arc of a cyclic order is a set of $k$ elements that sit next to each other on the circle. Each cyclic order has exactly $n$ arcs, one starting at each place. @fig:dbc-katona shows the case $n = 7$ and $k = 3$.

::: figure fig:dbc-katona {fig=d11-dbc-katona}
Katona's circle for $n = 7$ and $k = 3$, with the places $0, 1, \dots, 6$. The thick arc is $A = \{0, 1, 2\}$. Every other arc that meets $A$ starts at 1 or 2, or ends at 0 or 1. They form two pairs of disjoint arcs, the solid arc and the dashed arc of each colour. An intersecting family of arcs that holds $A$ can hold one arc of each pair, so it has at most $1 + 2 = 3$ arcs.
:::

::: lemma lem:dbc-katona (Arcs of one circle)
Let $n \ge 2k$, and fix a cyclic order of $\{1, \dots, n\}$. An intersecting family holds at most $k$ of its arcs.
:::

::: proof
Suppose the family holds some arc $A$; otherwise there is nothing to prove. Number the places of the circle $0, 1, \dots, n - 1$, so that $A$ takes the places $0, 1, \dots, k - 1$. Any other arc of the family meets $A$, so it starts at one of the places $1, \dots, k - 1$, or it ends at one of the places $0, \dots, k - 2$, as in @fig:dbc-katona. For $i = 1, \dots, k - 1$, pair the arc that starts at place $i$ with the arc that ends at place $i - 1$. The first takes the places $i, \dots, i + k - 1$, and the second the places $i - k, \dots, i - 1$ around the circle. These two arcs are disjoint, since $n \ge 2k$ leaves room for $2k$ different places. So the family holds at most one arc of each of the $k - 1$ pairs, and at most $1 + (k - 1) = k$ arcs in all.
:::

::: theorem thm:dbc-ekr (The Erdős-Ko-Rado theorem)
Let $n \ge 2k$, and let $\mathcal{F}$ be an intersecting family of $k$-element subsets of $\{1, \dots, n\}$. Then $\lvert \mathcal{F} \rvert \le \binom{n - 1}{k - 1}$.
:::

::: proof
Count the pairs $(\pi, A)$ where $\pi$ is a cyclic order and $A \in \mathcal{F}$ is an arc of $\pi$.

By cyclic orders: there are $(n - 1)!$ of them, and by @lem:dbc-katona each one has at most $k$ arcs in $\mathcal{F}$. So the number of pairs is at most $k \, (n - 1)!$.

By sets: a set $A$ of $k$ elements is an arc of a cyclic order when its elements sit together. Glue them into one block. The block and the other $n - k$ elements, $n - k + 1$ objects in all, have $(n - k)!$ cyclic orders, and inside the block the elements of $A$ have $k!$ orders. So $A$ is an arc of exactly $k! \, (n - k)!$ cyclic orders. Together,
$$ \lvert \mathcal{F} \rvert \, k! \, (n - k)! \le k \, (n - 1)! , \qquad \text{so} \qquad \lvert \mathcal{F} \rvert \le \frac{k \, (n - 1)!}{k! \, (n - k)!} = \frac{(n - 1)!}{(k - 1)! \, (n - k)!} = \binom{n - 1}{k - 1} . $$
:::

::: lean thm:dbc-ekr
:::

The proof has the same shape as the proof of @thm:dbc-lym. There the auxiliary objects were the $n!$ orders and their chains, and here they are the $(n - 1)!$ cyclic orders and their arcs. In each case a symmetric family of objects covers every set of the same size equally often, and one object can hold only a few sets of the family. The star of 1 shows that the bound is sharp, and @exr:dbc-ekr-star shows that the condition $n \ge 2k$ is needed.

::: check chk:dbc-families
1. In @fig:dbc-chains, check that each level holds sets that lie on a total of 24 chains, so that each level meets the bound of the proof with equality.
2. List the $(4 - 1)! = 6$ cyclic orders of $\{1, 2, 3, 4\}$, and for $k = 2$ find the cyclic orders in which $\{1, 2\}$ is an arc. Compare with $k! \, (n - k)!$.
3. For $n = 4$ and $k = 2$, find an intersecting family of three 2-element sets that is not a star.
:::
