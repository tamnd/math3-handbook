---
title: Families with t common elements
---

## Replacing sunflowers by kernels

Sunflowers are also a tool. If a family has a sunflower with many petals, then a small set cannot meet all petals. So the small set sees the kernel, and we may replace all petals by the kernel.

::: lemma lem:sunf-kernel (A small set misses a petal)
Let $B_1, \dots, B_s$ be a sunflower with $s \ge 2$ petals and the kernel $K$, and let $C$ be a set with fewer than $s$ points. Then $C \cap B_i = C \cap K$ for some $i$.
:::

::: proof
The petals $B_i \setminus K$ are pairwise disjoint, so each point of $C$ lies in at most one of them. Since $\lvert C \rvert < s$, some petal contains no point of $C$.
:::

A family is *$t$-intersecting* if every two of its members have at least $t$ common points. We ask for the largest $t$-intersecting families of $k$-sets in $[n]$. One candidate is a *star*: all $k$-sets that contain a fixed set with $t$ points. It has $\binom{n-t}{k-t}$ members. For large $n$ nothing is larger. In the theorem $n$ is at least the explicit number
$$ n_0(k, t) = t + 1 + (k - t) \, S , \qquad S = \sum_{j=t+1}^{k} j! \, k^j . $$ {#eq:sunf-n-zero}

::: theorem thm:sunf-t-intersecting (Every two members share t points)
Let $1 \le t \le k$ and $n \ge n_0(k, t)$. Let $\mathcal{F}$ be a $t$-intersecting family of $k$-sets in $[n]$. Then
$$ \lvert \mathcal{F} \rvert \le \binom{n - t}{k - t} , $$
and equality holds only if $\mathcal{F}$ is the family of all $k$-sets in $[n]$ that contain a fixed set with $t$ points.
:::

::: proof
Plan: describe $\mathcal{F}$ by a small family $\mathcal{B}$ of generating sets. As long as $\mathcal{B}$ has a sunflower with $k + 1$ petals, replace the petals by the kernel. At the end $\mathcal{B}$ is bounded in terms of $k$, and we count the members of $\mathcal{F}$ that contain a set in $\mathcal{B}$.

We may assume that $\mathcal{F}$ is not empty. Call a family $\mathcal{B}$ of sets with at most $k$ points a *base* if

- each member of $\mathcal{F}$ contains a member of $\mathcal{B}$, and
- $\lvert B \cap B' \rvert \ge t$ for all $B, B' \in \mathcal{B}$, with $B = B'$ allowed.

The second condition says for $B = B'$ that every member of a base has at least $t$ points. The family $\mathcal{F}$ is a base, since $k \ge t$.

*Step 1, the replacement.* Let a base $\mathcal{B}$ contain a sunflower $B_1, \dots, B_{k+1}$ with the kernel $K$. Remove these $k + 1$ sets from $\mathcal{B}$ and put $K$ in. The new family is a base too. A member of $\mathcal{F}$ that contained $B_i$ contains $K$. We have $\lvert K \rvert = \lvert B_1 \cap B_2 \rvert \ge t$. Let $C$ be another member. It has at most $k$ points, so $C \cap K = C \cap B_i$ for some $i$ by @lem:sunf-kernel. Hence $\lvert C \cap K \rvert \ge t$.

The new base has fewer members, since $k + 1 \ge 2$ sets are replaced by at most one. So after finitely many steps we reach a base $\mathcal{B}$ without a sunflower with $k + 1$ petals. By @thm:kkc-erdos-rado with $r = k + 1$ it has at most $j! \, k^j$ members of size $j$, for each $j$.

*Step 2, a base set with $t$ points.* Suppose that some $D \in \mathcal{B}$ has $t$ points. Every $B \in \mathcal{B}$ satisfies $\lvert B \cap D \rvert \ge t$, so $D \subseteq B$. Then every member of $\mathcal{F}$ contains $D$. So $\mathcal{F}$ is a part of the star of $D$, and the theorem holds, with equality only for the whole star.

*Step 3, all base sets are larger.* Now let every member of $\mathcal{B}$ have at least $t + 1$ points. Then $k > t$, since $\mathcal{B}$ is not empty. A set with $j$ points lies in $\binom{n-j}{k-j}$ of the $k$-sets in $[n]$. This number does not increase with $j$, because $\binom{n-j-1}{k-j-1} = \frac{k-j}{n-j} \binom{n-j}{k-j}$. So
$$ \lvert \mathcal{F} \rvert \le \sum_{j=t+1}^{k} j! \, k^j \binom{n-j}{k-j} \le S \binom{n-t-1}{k-t-1} = \frac{(k-t) \, S}{n - t} \binom{n-t}{k-t} . $$
By @eq:sunf-n-zero, $n - t > (k-t) S$. So $\lvert \mathcal{F} \rvert < \binom{n-t}{k-t}$.
:::

The replacement of sunflowers by their kernels is called the **delta-system method**, since sunflowers are also called delta-systems. It turns a family on a large ground set into a base with a size that depends only on $k$. @fig:sunf-kernel shows the two cases at the end.

::: figure fig:sunf-kernel {fig=d7-sunf-kernel width=1}
The end of the proof for $k = 3$ and $t = 1$. (a) The base contains the set $\{1\}$, and all members of $\mathcal{F}$ go through the point 1. There can be about $\frac{n^2}{2}$ of them. (b) The base is $12$, $13$, $23$. Each member contains one of these pairs and one more point, so there are at most $3(n - 2)$ of them.
:::

The case $k = t$ is contained in the theorem. Two distinct $k$-sets cannot share $k$ points, so $\mathcal{F}$ has at most one member, and this is the star of a set with $k$ points.

::: example ex:sunf-base (Two sizes)
Let $k = 3$ and $t = 1$, and let $\mathcal{F}$ be the family of all triples in $[n]$ with at least two points in $\{1, 2, 3\}$. Every two members meet. The family $\{12, 13, 23\}$ is a base, and it has no sunflower with $4$ petals. No point lies in all members. The number of members is $3(n - 3) + 1$. This grows like $n$, while the star of a point has $\binom{n-1}{2}$ members, which grows like $\frac{n^2}{2}$. For $n = 10$ the numbers are 22 and 36.
:::

::: pitfall pit:sunf-petals (Why k + 1 petals and not k)
With $k$ petals the replacement can fail. Let $k = 2$ and $t = 1$, and look at the base $12$, $13$, $23$. The sets $12$ and $13$ form a sunflower with two petals and the kernel $\{1\}$. If we replace them by $\{1\}$, the new family contains $\{1\}$ and $\{2, 3\}$, and these are disjoint. The set $C = \{2, 3\}$ has $k$ points and meets each of the $k$ petals.
:::

## How large must n be?

The number $n_0(k, t)$ is far from best possible. For $k = 2$ and $t = 1$ we have $S = 2! \cdot 2^2 = 8$ and $n_0 = 1 + 1 + 1 \cdot 8 = 10$. The truth is that the bound holds from $n = 4$ on. For $n = 3$ the three edges of a triangle are too many, since the star has only two. For $n = 4$ the triangle and the star both have three edges, so only stars reach the bound from $n = 5$ on. For $k = 3$ and $t = 1$ we have $S = 2! \cdot 3^2 + 3! \cdot 3^3 = 180$ and $n_0 = 2 + 2 \cdot 180 = 362$, while the theorem of Erdős, Ko and Rado (@thm:sset-ekr) needs only $n \ge 6$ for the bound. In general @thm:sset-ahlswede-khachatrian of Chapter 6 gives the maximum for all $n$, and the star is largest exactly for $n \ge (t+1)(k-t+1)$.

But the method works for many other conditions, where no such exact theorem is known. P. Frankl and Z. Füredi used it for families in which one size of the intersection is forbidden.

::: theorem thm:sunf-frankl-furedi (Frankl and Füredi, stated without proof)
Let $l \ge 0$ and $k \ge 2l + 2$. There is a number $n_1(k)$ with the following property. Let $n \ge n_1(k)$, and let $\mathcal{F}$ be a family of $k$-sets in $[n]$ such that no two distinct members have exactly $l$ common points. Then $\lvert \mathcal{F} \rvert \le \binom{n-l-1}{k-l-1}$ [@franklfuredi1985].
:::

The star of a set with $l + 1$ points shows that the bound is best possible. Two members of a family as in the theorem may share fewer than $l$ points. So the condition allows much more than $(l+1)$-intersecting families, but for large $n$ the maximum is the same.

::: check chk:sunf-delta-systems
1. Compute $n_0(3, 2)$.
2. Let $k = 2$, $t = 1$, and let $\mathcal{F}$ be the family of the pairs $\{1, x\}$ with $2 \le x \le 10$. Describe a first replacement. Does the proof end with Step 2 or with Step 3?
3. Where does the proof of @thm:sunf-t-intersecting use that the members of a base have at most $k$ points?
:::
