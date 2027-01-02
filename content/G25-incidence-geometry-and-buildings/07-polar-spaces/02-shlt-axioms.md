---
title: One or all
---

In this section we turn the sentence of @sec:shlt-opening into axioms. We work in a [[partial-linear-space|partial linear space]] (@def:plax-partial-linear), and we treat each line as the set of its points. So each line has at least two points, and two different points lie on at most one line.

## Collinear points and subspaces

Two points $x$ and $y$ are collinear, and we write $x \sim y$, if $x = y$ or $x$ and $y$ lie on a common line. For a point $x$ let $x^\perp$ be the set of the points $y$ with $y \sim x$. So $x \in x^\perp$. For a set $X$ of points let $X^\perp$ be the set of the points that are collinear with each point of $X$. So $X^\perp$ is the intersection of the sets $x^\perp$ with $x \in X$, and $\emptyset^\perp$ is the set of all points. For two different collinear points $a$ and $b$ we write $ab$ for the line through them.

A subspace is a set $S$ of points such that each line with two points in $S$ lies in $S$. The set of all points is a subspace, and an intersection of subspaces is a subspace. So for each set $X$ of points there is a smallest subspace that contains $X$. We write $\langle X \rangle$ for it, and $\langle p, X \rangle$ for $\langle \{p\} \cup X \rangle$. The empty set, a single point and a line are subspaces.

## The axioms

::: definition def:shlt-polar-space (Axiomatic polar space) {lean="none: this library has not stated it yet"}
An **axiomatic polar space** is a partial linear space with at least one line that satisfies three axioms:

- P1: each line has at least three points;
- P2: if $p$ is a point and $L$ is a line with $p \notin L$, then $p$ is collinear with exactly one point of $L$ or with all points of $L$;
- P3: no point is collinear with all points.

The axiom P2 is the **one-or-all axiom**.
:::

@fig:shlt-one-or-all shows the two cases of P2. If $p \notin L$ is collinear with two points of $L$, then it is collinear with all of them. The axiom does not allow a point that sees no point of a line. So the affine tower of @sec:shlt-opening is not a polar space, because of the parallel lines. Its projective completion is one. In the grid the case "all" does not occur.

::: figure fig:shlt-one-or-all {fig=g25-shlt-one-or-all width=0.8}
The two cases of the one-or-all axiom P2. (a) The point $p$ is collinear with exactly one point $x$ of the line $L$. (b) The point $p$ is collinear with all points of $L$, and the lines from $p$ to $L$ fill a plane.
:::

The axiom P3 excludes a trivial case. Take any projective space and call it a polar space with all points collinear. It satisfies P1 and P2, but it has no structure beyond the projective space. P3 says that each point has a point that it does not see.

::: lemma lem:shlt-span (The sets $X^\perp$ are subspaces) {lean="none: this library has not stated it yet"}
Let $X$ be a set of points of a partial linear space that satisfies P2.

1. $X^\perp$ is a subspace.
2. If any two points of $X$ are collinear, then any two points of $\langle X \rangle$ are collinear.
:::

::: proof
1. Let $L$ be a line with two points $a, b \in X^\perp$, and let $x \in X$. If $x \in L$, then each point of $L$ is collinear with $x$. If $x \notin L$, then $x$ is collinear with the two points $a$ and $b$ of $L$, so by P2 with all points of $L$. So $L \subseteq x^\perp$ for each $x \in X$, and $L \subseteq X^\perp$.
2. Each point of $X$ is collinear with each point of $X$, so $X \subseteq X^\perp$. By part 1 the set $X^\perp$ is a subspace, so $\langle X \rangle \subseteq X^\perp$. This means that each point of $X$ is collinear with each point of $\langle X \rangle$, so $X \subseteq \langle X \rangle^\perp$. Again by part 1, $\langle X \rangle \subseteq \langle X \rangle^\perp$.
:::

## Singular subspaces and rank

::: definition def:shlt-rank (Singular subspace, rank) {lean="none: this library has not stated it yet"}
A **singular subspace** of an axiomatic polar space is a subspace in which any two points are collinear. The **rank** of the polar space is the largest number $n$ such that there is a chain
$$ S_1 \subset S_2 \subset \dots \subset S_n $$
of $n$ different nonempty singular subspaces. If there is no largest number, the rank is infinite.
:::

A single point is a singular subspace, and so is a line. So a point $x$ on a line $L$ gives the chain $\{x\} \subset L$, and the rank is at least $2$. In this chapter the rank is always finite. This is an assumption in each statement about axiomatic polar spaces. @thm:shlt-singular will show that each singular subspace is a projective space, and then the rank $n$ means that the largest singular subspaces have the projective dimension $n - 1$.

For the grid of @ex:shlt-grid the singular subspaces are the empty set, the points and the lines, since two points in different rows and in different columns are not collinear. So the grid has rank $2$. In rank $2$ the case "all" of P2 never occurs.

::: proposition prop:shlt-rank-two (Rank two) {lean="none: this library has not stated it yet"}
Let $\mathcal{S}$ be an axiomatic polar space of rank $2$.

1. If $p$ is a point and $L$ is a line with $p \notin L$, then $p$ is collinear with exactly one point of $L$.
2. Each point lies on at least two lines.
:::

::: proof
1. Let $p$ be collinear with all points of $L$. Then any two points of $X = L \cup \{p\}$ are collinear, and by @lem:shlt-span the subspace $\langle X \rangle$ is singular. For $x \in L$ the chain $\{x\} \subset L \subset \langle X \rangle$ has three members. This is not possible in rank $2$. So by P2 the point $p$ is collinear with exactly one point of $L$.
2. Let $p$ be a point. There is a line $L_0$. If $p \notin L_0$, then $p$ is collinear with a point $x_0$ of $L_0$, and $p x_0$ is a line through $p$. So $p$ lies on a line $L$. By P3 there is a point $z$ with $z \not\sim p$. By part 1 the point $z$ is collinear with exactly one point $x$ of $L$, and $x \ne p$. Let $M = zx$. Then $M \ne L$, since $z \notin L$, and so $L \cap M = \{x\}$.

    By P3 there is a point $u$ with $u \not\sim x$. Then $u$ is on neither $L$ nor $M$. By part 1 it is collinear with exactly one point $y$ of $L$ and exactly one point $v$ of $M$. If $y = p$, then $pu$ is a line through $p$, and it is not $L$, since $u \notin L$. So let $y \ne p$, and let $K = uv$. The point $p$ is not on $K$, since the only point of $L$ that is collinear with $u$ is $y$. By part 1 the point $p$ is collinear with exactly one point $k$ of $K$.

    We show that $k \notin L$. If $k \in L$, then $k \sim u$ gives $k = y$, so $y \in K$ and $y \sim v$. Now $y \ne x$, so $y \notin M$, and $y$ is collinear with the two different points $x$ and $v$ of $M$. This is not possible by part 1. So $k \notin L$, and $k \ne p$ since $p \notin K$. The line $pk$ is a second line through $p$.
:::

So a polar space of rank $2$ has the grid property of @sec:shlt-opening, and the grid itself has two lines through each point. The polar spaces of rank $2$ are the generalized quadrangles, which are the subject of the next chapter. In the grid the count of part 2 is exact.

::: example ex:shlt-small (Counting points in rank two)
Let $\mathcal{S}$ be a finite polar space of rank $2$ with exactly $s + 1$ points on each line and exactly $t + 1$ lines through each point. Fix a line $L$. By part 1 each point off $L$ is collinear with exactly one point $x$ of $L$, so it lies on one of the $t$ lines through $x$ other than $L$. Each of these lines has $s$ points off $L$. A point off $L$ cannot lie on two of these lines, since then it would be collinear with two points of $L$. So $\mathcal{S}$ has
$$ (s + 1) + (s + 1) t s = (s + 1)(1 + s t) $$
points. The grid over $\mathbb{F}_q$ has $s = q$ and $t = 1$, and the formula gives $(q + 1)^2$. For $s = t = 2$ it gives $15$. In @sec:shlt-forms we meet a polar space with these numbers.
:::

## Other axioms

Cameron gives the axioms of Buekenhout and Shult as BS1 to BS4 [@cameronpps]. He states, and proves in part, that they are equivalent to the older axioms of Tits, which speak about subspaces of all dimensions. His BS1, BS2 and BS4 are our P1, P3 and P2, and his BS3 says that each chain of singular subspaces is finite. There is one difference. We assume that two points lie on at most one line, because we start from a partial linear space. Buekenhout and Shult do not assume this. Cameron reports that they must first show it, and he calls that proof "surprisingly tricky". With our assumption this part is not needed, and the rest of the theory is the same. The notes of this chapter say more about the history.

::: check chk:shlt-axioms
1. In the grid over $\mathbb{F}_3$, let $p$ be a point and $L$ a line that does not contain $p$. How many points of $L$ are collinear with $p$? How many points of the grid are collinear with $p$?
2. Take the points and lines of $\mathbf{P}^3(\mathbb{F}_2)$. Which of the axioms P1, P2, P3 hold?
3. In a polar space, let $x \sim y$ with $x \ne y$. Is $\{x, y\}^\perp$ a subspace? Is it singular?
:::
