---
title: Three discs and a hole
---

Take the four intervals $[0, 4]$, $[1, 6]$, $[3, 5]$ and $[2, 7]$ on the line. Each two of them meet. For example, $[0, 4]$ and $[3, 5]$ have the common part $[3, 4]$. The largest left end is $3$, and the smallest right end is $4$. So all four intervals contain $[3, 4]$. On the line this always happens.

::: proposition prop:cvxh-intervals (Intervals that meet two by two) {lean="none: a short fact about intervals that this chapter does not state in Lean"}
Let $[a_1, b_1], \dots, [a_m, b_m]$ be finitely many closed intervals in $\mathbb{R}$, and suppose that each two of them have a common point. Then the largest left end $a_k = \max_i a_i$ lies in all of them.
:::

::: proof
Fix $i$. The intervals $[a_i, b_i]$ and $[a_k, b_k]$ have a common point $x$. Then $a_k \le x \le b_i$. Also $a_i \le a_k$, since $a_k$ is the largest left end. So $a_i \le a_k \le b_i$, and $a_k \in [a_i, b_i]$.
:::

The proof needs closed intervals. The open intervals $(0, 2)$ and $(1, 3)$ meet, but the largest left end $1$ is not in $(1, 3)$. Here a common point exists all the same. Exercise @exr:cvxh-intervals asks what remains true for intervals of all kinds.

## Discs in the plane

In the plane the same question has a new answer. Put three closed discs of radius $1$ about the corners $c_1, c_2, c_3$ of an equilateral triangle with side $1.8$ (@fig:cvxh-discs, left). Each two discs meet, since their centres have the distance $1.8 < 2$. But the three discs have no common point. Let $g$ be the centre of the triangle. Then $\lVert c_i - g \rVert^2 = 1.8^2/3 = 1.08$, and $\sum_i (c_i - g) = 0$. For each point $p$ we expand the squares:
$$\sum_{i=1}^{3} \lVert p - c_i \rVert^2 = 3\lVert p - g \rVert^2 + 2\Big\langle p - g, \sum_{i=1}^{3} (g - c_i)\Big\rangle + \sum_{i=1}^{3} \lVert c_i - g \rVert^2 \ge 3.24.$$
So $\lVert p - c_i \rVert^2 > 1$ for some $i$, and $p$ is not in that disc. The three discs surround a hole about $g$.

::: figure fig:cvxh-discs {fig=g26-cvxh-discs width=0.9}
Left: three unit discs about the corners of an equilateral triangle with side $1.8$. Each two discs meet, but no point lies in all three. The small circle marks the centre of the triangle, inside the hole. Right: four unit discs about the points $(\pm 0.65, \pm 0.65)$. Each three of them meet, and the shaded part lies in all four.
:::

Now take four unit discs about the points $(\pm 0.65, \pm 0.65)$ (@fig:cvxh-discs, right). The origin has the distance $0.65\sqrt{2} \approx 0.9192 < 1$ from each centre, so it lies in all four discs. The drawing suggests a rule: in the plane, if each three of finitely many convex sets meet, then all of them meet. This rule is Helly's theorem for $n = 2$ (@thm:cvxh-helly).

## How many sets must we test?

On the line we tested pairs, and in the plane we test triples. In $\mathbb{R}^n$ we must test $n + 1$ sets at a time, and $n$ sets are not enough. Take the $n + 1$ half-spaces
$$A_0 = \{x : x_1 + \dots + x_n \le -1\}, \qquad A_i = \{x : x_i \ge 0\} \quad (i = 1, \dots, n).$$
If we omit $A_0$, the origin lies in the other $n$ sets. If we omit $A_j$ with $j \ge 1$, the point $-e_j$ lies in the other $n$ sets, since its coordinate sum is $-1$. But no point lies in all $n + 1$ sets: if $x_i \ge 0$ for all $i$, then $x_1 + \dots + x_n \ge 0 > -1$.

The plan of the chapter follows from these examples. Section @sec:cvxh-hulls defines hulls and the dimension of a convex set. Section @sec:cvxh-caratheodory writes points of a hull with few points, and @sec:cvxh-radon-helly proves the theorems of Radon and Helly. Section @sec:cvxh-uses applies Helly's theorem. Sections @sec:cvxh-separation and @sec:cvxh-extreme separate convex sets and study their extreme points. Section @sec:cvxh-tverberg adds colours and proves Tverberg's theorem.

::: check chk:cvxh-opening
1. Find the largest left end of the intervals $[1, 5]$, $[2, 8]$, $[4, 6]$, $[0, 4.5]$ and $[3, 9]$, and the common part of all five.
2. Two open intervals $(a, b)$ and $(c, d)$ meet. Show that their common part is again an open interval, and say where the proof of @prop:cvxh-intervals fails for them.
3. Find three half-planes in $\mathbb{R}^2$ of which each two meet, with no common point of all three.
:::
