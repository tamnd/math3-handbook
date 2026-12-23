---
title: Large families without a sunflower
---

## Products

Let $\mathcal{F}$ and $\mathcal{G}$ be families such that no member of $\mathcal{F}$ meets a member of $\mathcal{G}$. Their *product* is the family
$$ \mathcal{F} * \mathcal{G} = \{ A \cup B : A \in \mathcal{F}, \; B \in \mathcal{G} \} . $$
The sets $A$ and $B$ can be read off from $A \cup B$, so the product has $\lvert \mathcal{F} \rvert \, \lvert \mathcal{G} \rvert$ members. If the ground sets of two families overlap, we first give new names to the points of one of them.

::: proposition prop:sunf-product (Products have no new sunflowers)
Let $r \ge 2$. Let $\mathcal{F}$ be $w_1$-uniform and $\mathcal{G}$ be $w_2$-uniform, both nonempty and without a sunflower with $r$ petals, and let no member of $\mathcal{F}$ meet a member of $\mathcal{G}$. Then $\mathcal{F} * \mathcal{G}$ is a $(w_1 + w_2)$-uniform family without a sunflower with $r$ petals. So for all $w_1, w_2 \ge 0$
$$ f_r(w_1 + w_2) \ge f_r(w_1) \, f_r(w_2) . $$ {#eq:sunf-product}
:::

::: proof
Suppose that the distinct sets $A_1 \cup B_1, \dots, A_r \cup B_r$ form a sunflower with the kernel $K$. Let $K'$ be the part of $K$ in the ground set of $\mathcal{F}$. Then $A_i \cap A_j = K'$ for all $i \ne j$.

If the sets $A_1, \dots, A_r$ were distinct, they would be a sunflower in $\mathcal{F}$. So $A_i = A_j$ for some $i \ne j$, and $K' = A_i$. Every $A_l$ contains $K' = A_i$, because $K'$ is an intersection of $A_l$ with another set of the list. All these sets have $w_1$ points, so all of them are equal. In the same way all $B_l$ are equal. Then the sets $A_l \cup B_l$ are not distinct, a contradiction.
:::

::: example ex:sunf-thirty-six (36 sets of size 4)
Let $\mathcal{F}$ be the six edges of the two triangles, and let $\mathcal{G}$ be a second copy of it on six new points. @fig:sunf-product shows the product as a table. It has $6 \cdot 6 = 36$ members with 4 points each, on 12 points together. No three of them form a sunflower. The blocks of size 2 would give only $2^4 = 16$ sets, and the upper bound @eq:sunf-erdos-rado is $4! \cdot 2^4 = 384$.
:::

::: figure fig:sunf-product {fig=d7-sunf-product width=1}
The product of two families. The rows belong to the six edges of two triangles on $1, \dots, 6$, the columns to the six edges of two triangles on $a, \dots, f$. Each cell is one member with four points. In the marked row all members contain $12$, and their parts in $a, \dots, f$ are the six edges again.
:::

By induction, a $w_0$-uniform family with $m$ members and without a sunflower with $r$ petals gives $f_r(q w_0) \ge m^q$ for each $q \ge 1$. So the number that counts is $m^{1/w_0}$, the growth for each point. For three petals the blocks give 2, and the two triangles give $\sqrt 6 = 2.449\ldots$

::: pitfall pit:sunf-nonuniform (All members need the same size)
@prop:sunf-product is false for families with members of different sizes. Let $\mathcal{F} = \{\emptyset, \{1\}\}$ and $\mathcal{G} = \{\emptyset, \{2\}\}$. They have two members each, so neither has a sunflower with three petals. But the product contains $\emptyset$, $\{1\}$ and $\{2\}$, and these sets form a sunflower with the empty kernel. In the proof the step "contains $A_i$ and has the same size, so it is equal" fails.
:::

## Copies

The next construction works for families in which every two members meet. In Chapter 6 they are called intersecting.

::: proposition prop:sunf-copies (Disjoint copies)
Let $r \ge 2$, $w \ge 1$, and let $\mathcal{F}$ be a $w$-uniform family without a sunflower with $r$ petals in which every two members have a common point. Then the union of $r - 1$ copies of $\mathcal{F}$ on pairwise disjoint ground sets has no sunflower with $r$ petals. So $f_r(w) \ge (r-1) \lvert \mathcal{F} \rvert$.
:::

::: proof
Suppose that $r$ members of the union form a sunflower. Two of them lie in the same copy, and they have a common point. So the kernel contains a point of this copy, and all $r$ members lie in this copy. But the copy has no sunflower with $r$ petals.
:::

The two triangles are an example, with $r = 3$ and one triangle as $\mathcal{F}$. For larger odd $r$ there is a better family of pairs, as the next example shows.

::: example ex:sunf-complete-graphs (Pairs for odd $r$)
Let $r \ge 3$ be odd, and take two disjoint copies of the complete graph $K_r$. Each vertex has degree $r - 1$, so no $r$ edges share a point. Each copy has at most $\frac{r-1}{2}$ pairwise disjoint edges, so there are no $r$ disjoint edges. The family has $2 \binom r2 = r(r-1)$ members. So $f_r(2) \ge r(r-1)$ for odd $r$. By @prop:sunf-product the growth for each point is at least $\sqrt{r(r-1)}$, which is more than the $r - 1$ of the blocks. For $r = 5$ the two copies have 20 edges, and the blocks give 16.
:::

## Triples

For triples and three petals, @eq:sunf-product with $w_1 = 2$ and $w_2 = 1$ gives $f_3(3) \ge 6 \cdot 2 = 12$. More is possible. There are ten triples in $[6]$ in which every two triples meet, and which have no sunflower with three petals. @exr:sunf-six-points finds them. Two copies of them on 12 points are a family with 20 members by @prop:sunf-copies.

This number is the truth: $f_3(3) = 20$. H. Abbott and B. Gardner proved this [@abbottgardner1969], and we state it without proof. The growth is $20^{1/3} = 2.714\ldots$, better than $\sqrt 6$. Abbott, Hanson and Sauer found families with still larger growth [@abbott1972]: for three petals $f_3(w)^{1/w}$ comes at least as close as we want to $\sqrt{10} = 3.162\ldots$ when $w$ is large.

::: remark rem:sunf-growth (The conjecture as one number)
Fix $r \ge 2$ and let $g(w) = f_r(w)^{1/w}$ for $w \ge 1$. By @eq:sunf-product, $g(q w_0) \ge g(w_0)$ for each $q \ge 1$. For $w = q w_0 + s$ with $0 \le s < w_0$ we have $f_r(w) \ge f_r(w_0)^q$, and $q / w \to 1/w_0$ as $w \to \infty$. So for large $w$ no value $g(w)$ is much smaller than $g(w_0)$, and $g(w)$ tends to its supremum, which may be infinite. The sunflower conjecture says that this limit is finite for each $r$. Each family without a sunflower gives a lower bound for the limit.
:::

::: check chk:sunf-lower
1. How many members does the best product for $w = 5$ and three petals have, if you use $f_3(1) = 2$, $f_3(2) = 6$ and $f_3(3) = 20$?
2. Why must the kernel in the proof of @prop:sunf-copies have a point? Give an example which shows that the copies may fail if two members of $\mathcal{F}$ are disjoint.
3. Let $\mathcal{F}$ be the family of the pairs $12$, $13$, $23$. Is the product $\mathcal{F} * \mathcal{F}'$, with a copy $\mathcal{F}'$ on new points, a family in which every two members meet? Which lower bound for $f_3(4)$ do two copies of it give?
:::
