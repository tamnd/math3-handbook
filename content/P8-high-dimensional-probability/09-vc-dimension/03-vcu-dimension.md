---
title: Sets that a class can cut out
---

For a class $\mathcal{A}$ of sets the signed sums of @thm:vcu-symmetrization depend only on the sets $A \cap \{X_1, \ldots, X_N\}$. Even if $\mathcal{A}$ is uncountable, there are at most $2^N$ of them. For half-lines and $N$ different points there are only $N + 1$. This number decides the size of the largest error.

::: definition def:vcu-dimension (Shattering, growth function, VC dimension) {lean="none: Mathlib has Finset.Shatters and Finset.vcDim for finite families only; the tie is planned"}
Let $\mathcal{A}$ be a nonempty class of subsets of a nonempty set $S$.

1. $\mathcal{A}$ cuts the subset $B$ out of the finite set $F \subset S$ if $B = A \cap F$ for some $A \in \mathcal{A}$. The set $F$ is a **shattered set** if $\mathcal{A}$ cuts out all its $2^{\lvert F \rvert}$ subsets.
2. The **growth function of a class** is $\Pi(N)$, the largest number of different vectors $(\mathbf{1}_A(x_1), \ldots, \mathbf{1}_A(x_N))$ with $A \in \mathcal{A}$, over all choices of $x_1, \ldots, x_N \in S$.
3. The **VC dimension** of $\mathcal{A}$ is the largest size of a shattered set, or $\infty$ if there are shattered sets of every size.
:::

The name is from Vladimir Vapnik and Alexey Chervonenkis. The empty set is always shattered, so the dimension is at least $0$. It is $0$ only for a class with one member, because two different sets $A$ and $A'$ shatter each point of $A \mathbin{\triangle} A'$. A subset of a shattered set is shattered. So $\Pi(N) = 2^N$ for $N$ up to the dimension, and $\Pi(N) < 2^N$ above it.

A proof that the dimension is $d$ has two parts: one shattered set with $d$ points, and a reason why no set with $d + 1$ points is shattered.

::: example ex:vcu-classes (Four classes)
*Half-lines* $(-\infty, t]$ have the dimension $1$. For $x < y$ no half-line cuts out $\{y\}$.

*Bounded intervals* have the dimension $2$. They shatter two points. For $x < y < z$ no interval cuts out $\{x, z\}$.

*Rectangles* $[a, b] \times [c, d]$ in the plane have the dimension $4$. @fig:vcu-rectangles shows four shattered points. Of five points take one that is farthest to the left, one farthest to the right, a highest and a lowest one. A rectangle that holds these, at most four, points holds all five.

*Compact convex sets* of the plane have the dimension $\infty$. Take $N$ points on a circle and any subset $B$ of them. The convex hull of $B$ meets the circle only in $B$ (@fig:vcu-convex).
:::

::: figure fig:vcu-rectangles {fig=p8-vcu-rectangles width=0.85 panels=2}
(a) Four points that the rectangles shatter. The drawn rectangles cut out one single point, two pairs and one triple. (b) The smallest rectangle around the four outer points holds the fifth point, so no rectangle cuts out the outer four.
:::

::: figure fig:vcu-convex {fig=p8-vcu-convex width=0.4}
Twelve points on a circle, and the polygon with corners at five of them (full dots). It holds none of the other seven (open dots).
:::

Half-spaces are the class behind linear rules for a decision. @fig:vcu-half-planes shows that half-planes shatter three points.

::: proposition prop:vcu-half-spaces (Half-spaces) {lean="none: planned for the line; Mathlib has no VC dimension of an infinite class"}
The half-spaces $\{x : \langle a, x \rangle \le b\}$ of $\mathbb{R}^n$ with $a \in \mathbb{R}^n$ and $b \in \mathbb{R}$ have the VC dimension $n + 1$. Those with $b = 0$ have the VC dimension $n$. Both statements also hold with $<$ in place of $\le$.
:::

::: figure fig:vcu-half-planes {fig=p8-vcu-half-planes width=0.95 panels=8}
The eight subsets of three points (full dots) with a half-plane (grey) for each.
:::

The bound from above is a fact of linear algebra, and it holds for many other classes.

::: proposition prop:vcu-linear (Positive sets of a linear space) {lean="none: Mathlib has no VC dimension of an infinite class"}
Let $L$ be a linear space of real functions on $S$ with the finite dimension $k$. Then the class of the sets $\{f > 0\}$ with $f \in L$ has the VC dimension $k$.
:::

The idea: at $k + 1$ points the vectors $(f(x_1), \ldots, f(x_{k+1}))$ do not fill $\mathbb{R}^{k+1}$, so they are orthogonal to some $v \ne 0$. Then the signs of $v$ are a pattern that no $f$ has. @exr:vcu-linear asks for the proof. For a part of a linear space the dimension can be smaller, and then $k$ is only an upper bound.

::: proof (Proof of @prop:vcu-half-spaces)
The complement of $\{x : \langle a, x \rangle \le b\}$ is $\{f > 0\}$ for $f(x) = \langle a, x \rangle - b$. These functions $f$ form a linear space of dimension $n + 1$, or $n$ for $b = 0$. By @prop:vcu-linear the complements have the VC dimension $n + 1$ or $n$, and a class and the class of the complements shatter the same sets (@exr:vcu-complement). The sets $\{x : \langle a, x \rangle < b\}$ are of the form $\{f > 0\}$ themselves.
:::

For the half-planes this gives $3$. @fig:vcu-four-points shows for the two possible positions of four points, with no three on a line, a subset that no half-plane cuts out.

::: figure fig:vcu-four-points {fig=p8-vcu-four-points width=0.8 panels=2}
Four points of the plane. (a) The full dots are two opposite corners. The segment between them meets the segment between the open dots. (b) The full dots are the corners of a triangle around the open dot. In both cases a half-plane with the full dots contains a point of the hull of the open dots, so it contains an open dot.
:::

The number of parameters of a class says nothing about its dimension.

::: example ex:vcu-sine (One parameter and infinite dimension)
For $m = 1, 2, 3, \ldots$ let $A_m = \{x \in \mathbb{R} : \sin(\pi m x) > 0\}$. This class shatters the points $x_i = 2^{-i}$, $i = 1, \ldots, N$, for every $N$. For a subset $B$ put $y_i = 1$ if $x_i \in B$ and $y_i = 0$ otherwise, and take $m = 1 + \sum_{i=1}^N (1 - y_i) 2^i$. Then $\sin(\pi m x_j) > 0$ if and only if $y_j = 1$ (@exr:vcu-sine). For example $N = 3$ and $B = \{\frac12, \frac18\}$ give $m = 5$, and the three sines are $1$, $-0.71$ and $0.92$.
:::

::: check chk:vcu-dimension
1. Find $\Pi(N)$ for the half-lines and for the bounded intervals of $\mathbb{R}$ (with the empty interval).
2. Two classes satisfy $\mathcal{A} \subset \mathcal{B}$. Compare their dimensions.
3. Which set of functions $L$ gives, by @prop:vcu-linear, a bound for the dimension of the class of all discs $\{x : \lvert x - c \rvert^2 < r^2\}$ of the plane? Which bound?
:::
