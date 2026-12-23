---
title: Three petals
---

## Sunflowers of pairs

Recall that $r$ distinct sets form a [[sunflower]] with $r$ petals if all their pairwise intersections are the same set $K$ (@def:kkc-sunflower). The set $K$ is the *kernel*. The *petals* are the sets without the points of $K$, and they are pairwise disjoint. Conversely, let distinct sets all contain $K$, and let their parts outside $K$ be pairwise disjoint. Then they form a sunflower with the kernel $K$.

A family is *$w$-uniform* if each of its members has $w$ points. A 2-uniform family is a graph without isolated vertices, and its members are the edges. Three edges form a sunflower in two cases. The kernel has one point, and then the three edges share this point. Or the kernel is empty, and then the edges are pairwise disjoint. The kernel cannot have two points, since the edges are distinct.

::: example ex:sunf-pairs (At most six pairs)
Let a graph contain no sunflower with three petals. Then each vertex has degree at most 2, and no three edges are pairwise disjoint. We show that it has at most 6 edges.

Since the degrees are at most 2, each connected component is a path or a cycle. A path with $m \ge 1$ edges contains $\lceil m/2 \rceil$ pairwise disjoint edges, and a cycle with $m \ge 3$ edges contains $\lfloor m/2 \rfloor$ of them. In both cases the number is at least $m/3$. It is equal to $m/3$ only for the cycle with 3 edges.

Choose such disjoint edges in every component. Together they are pairwise disjoint, so there are at most 2 of them. So the graph has at most $3 \cdot 2 = 6$ edges. If it has 6, then every component is a triangle, and there are two triangles.
:::

So the picture in @fig:sunf-opening is the only largest family, up to the names of the points. The bound of Erdős and Rado says that more than $w! \, (r-1)^w$ distinct $w$-sets hold a sunflower with $r$ petals (@thm:kkc-erdos-rado). For $w = 2$ and $r = 3$ this is $2 \cdot 4 = 8$, so the general bound is not exact even here.

## The question

::: definition def:sunf-extremal-number (The largest size without a sunflower)
Let $r \ge 2$ and $w \ge 0$. The number $f_r(w)$ is the largest number of members of a $w$-uniform family that has no sunflower with $r$ petals.
:::

The points may come from any set, and their number is not limited. The maximum exists because of @thm:kkc-erdos-rado, which gives
$$ f_r(w) \le w! \, (r-1)^w . $$ {#eq:sunf-erdos-rado}
We leave out $r = 1$, since one set is already a sunflower with one petal. Some values are easy:

- $f_r(0) = 1$, since $\emptyset$ is the only set with no points;
- $f_r(1) = r - 1$, since any $r$ single points form a sunflower with the empty kernel;
- $f_2(w) = 1$, since any two distinct sets form a sunflower with two petals;
- $f_3(2) = 6$ by @ex:sunf-pairs.

The upper bound @eq:sunf-erdos-rado grows faster than $C^w$ for each constant $C$. From D4 we know a lower bound that does not. Take $w$ disjoint blocks with $r - 1$ points each. The $(r-1)^w$ sets with one point in every block have no sunflower with $r$ petals. So $f_r(w) \ge (r-1)^w$. The *sunflower conjecture* of Erdős and Rado says that for each $r$ there is a constant $C_r$ with $f_r(w) \le C_r^w$ for all $w \ge 1$ [@erdosrado1960].

What happens for triples and three petals? The blocks give a family with $2^3 = 8$ members. The upper bound is $3! \cdot 2^3 = 48$. So the truth for $w = 3$ lies between 8 and 48. The next section improves the lower bound in two steps and gives the true value.

## What the chapter does

@sec:sunf-lower builds large families without sunflowers from small ones. @sec:sunf-spread improves @eq:sunf-erdos-rado for large $w$, and @sec:sunf-history says from which $w$ on the new bound is better.

Then we use sunflowers as a tool. @sec:sunf-delta-systems replaces the members of a family by kernels, and so finds the largest families in which every two members share $t$ points. @sec:sunf-cube asks for the largest family of subsets of $[n]$ without a sunflower, where the members may have different sizes.

@sec:sunf-entropy and @sec:sunf-union-closed are about a different question. They can be read without the rest of the chapter. @sec:sunf-computing has the programs.

::: check chk:sunf-opening
1. Find a sunflower with three petals in the family $12$, $23$, $34$, $45$, $15$, $13$. (We write $12$ for the set $\{1, 2\}$.)
2. Find a sunflower with three petals among the sets $\{1, 2\}$, $\{1, 3\}$, $\{1, 2, 4\}$, $\{1\}$, $\{2, 3\}$. Why can its kernel be a member of the sunflower?
3. Let $\mathcal{F}$ be a $w$-uniform family with $w \ge 1$ and without a sunflower with three petals. Take all members that contain a point $x$, and remove $x$ from each of them. Why do the new sets have no sunflower with three petals, and how many can there be?
:::
