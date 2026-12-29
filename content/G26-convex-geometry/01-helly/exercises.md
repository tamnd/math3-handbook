---
title: Exercises
---

::: exercise exr:cvxh-five-hulls {level=1}
Find the convex hull of each set in the plane: the points $(0, 0)$ and $(2, 1)$; the unit circle; the points $(0, 0)$, $(1, 0)$ and $(2, 0)$; the parabola $y = x^2$; the union of the two axes.
:::

::: exercise exr:cvxh-relint {level=1}
Find the relative interior and the interior of a segment in $\mathbb{R}^2$, of a closed disc in a plane of $\mathbb{R}^3$, and of one point of $\mathbb{R}^n$.
:::

::: exercise exr:cvxh-radon-four {level=1}
Find an affine relation of $(0, 0)$, $(4, 0)$, $(0, 4)$ and $(1, 1)$, and from it a Radon partition and its point. Compare with the program.
:::

::: exercise exr:cvxh-closed-plus-compact {level=1}
Let $A \subseteq \mathbb{R}^n$ be closed and convex, and let $B$ be compact and convex. Prove that $A + B = \{a + b : a \in A, b \in B\}$ is closed and convex. Show that the sum of $\{xy \ge 1, x > 0\}$ and the $x$-axis is not closed.
:::

::: exercise exr:cvxh-intervals {level=1}
Let $m \ge 2$ intervals of any kind in $\mathbb{R}$ be given, open, closed or half-open, bounded or not. Each two of them meet. Prove that all of them have a common point. Show by the intervals $(0, 1/k]$ that the number must be finite.
:::

::: exercise exr:cvxh-ten-points {level=2 compute=true}
Run the program on the ten points $x_1 = (0, 0)$, $x_2 = (9, 1)$, $x_3 = (10, 6)$, $x_4 = (6, 10)$, $x_5 = (1, 8)$, $x_6 = (3, 3)$, $x_7 = (7, 4)$, $x_8 = (4, 7)$, $x_9 = (2, 5)$, $x_{10} = (8, 8)$. Prove by hand that the point that it finds has depth at least $4$.
:::

::: exercise exr:cvxh-translates {level=2}
Let $K \subseteq \mathbb{R}^n$, and let $C_1, \dots, C_m$ be convex with $m \ge n + 1$. Each $n + 1$ of the sets $C_i$ contain a common translate $v + K$. Prove that one translate of $K$ lies in all of them.
:::

::: exercise exr:cvxh-no-interior {level=2}
Prove that a convex set in $\mathbb{R}^2$ without interior points lies in a line.
:::

::: exercise exr:cvxh-prescribed {level=2}
Let $x \in \operatorname{conv} A$ with $A \subseteq \mathbb{R}^n$, and let $a \in A$. Prove that $x$ is a convex combination of $a$ and at most $n$ other points of $A$.
:::

::: exercise exr:cvxh-lean-radon {level=2 lean=true}
Let $a \le b \le c$ be real numbers. Check the affine relation $(c - b)a - (c - a)b + (b - a)c = 0$, and read a Radon partition from it. Prove both facts in Lean, with the Mathlib hull `convexHull`.
:::

::: exercise exr:cvxh-unique-coordinates {level=2}
Let $v_0, \dots, v_n$ be affinely independent. Prove that each point of their simplex is a convex combination of them in exactly one way.
:::

::: exercise exr:cvxh-exposed {level=2}
A point $x$ of a convex set $C$ is *exposed* if a supporting hyperplane $H$ has $C \cap H = \{x\}$. Prove that exposed points are extreme, and that each extreme point of the hull of a finite set is exposed. Find an extreme point of the hull of the discs of radius $1$ about $(\pm 1, 0)$ that is not exposed.
:::

::: exercise exr:cvxh-hexagon {level=3}
Let $A \subseteq \mathbb{R}^2$ have diameter $1$. Prove that $A$ lies in a regular hexagon whose opposite sides are at the distance $1$. Compare its circumradius with @thm:cvxh-jung.
:::

::: exercise exr:cvxh-arcs {level=3}
Consider finitely many closed arcs on the unit circle. Prove that if each arc is shorter than $2\pi/3$ and each two of them meet, then all of them have a common point. Show that three arcs of the length $2\pi/3$ can fail. For each $m \ge 3$, find $m$ arcs of which each $m - 1$ meet but all $m$ do not.
:::

::: exercise exr:cvxh-tverberg-sharp {level=3}
Show that the number $N$ in @thm:cvxh-tverberg is the best one: find $(r - 1)(n + 1)$ points of $\mathbb{R}^n$, with repeats, that have no Tverberg partition into $r$ parts.
:::

::: exercise exr:cvxh-kirchberger-sharp {level=3}
Find $n + 2$ points in $\mathbb{R}^n$ in two sets $P$ and $Q$ that cannot be separated strictly, while each $n + 1$ of the points can. So $n + 2$ in @thm:cvxh-kirchberger is the best number.
:::

::: exercise exr:cvxh-steinitz {level=3}
Let $0 \in \operatorname{int}\operatorname{conv} A$ for a set $A \subseteq \mathbb{R}^n$. Prove that $0 \in \operatorname{int}\operatorname{conv} B$ for a set $B \subseteq A$ with at most $2n$ points. Show by $\pm e_1, \dots, \pm e_n$ that $2n$ is the best number.
:::

::: exercise exr:cvxh-fractional-helly {level=4}
Let $C_1, \dots, C_N$ be compact convex sets in $\mathbb{R}^n$ with $N \ge n + 1$, and let $0 < \alpha \le 1$. At least $\alpha\binom{N}{n + 1}$ of the families of $n + 1$ sets have a common point. Prove that some point lies in at least $\alpha N/(n + 1)$ of the sets. Use the lexicographic least point of an intersection.
:::

## Talk about it

1. Helly's theorem tests $n + 1$ sets at a time. Which facts of the proof change if the sets are not convex?
2. Carathéodory's theorem counts points, and Steinitz' theorem counts points for interior points. Why is the second number $2n$ and not $n + 1$?
3. The centre point has two proofs in this chapter. Which one tells you more about the point?

Project: write a program that finds a Tverberg partition of $(r - 1)(n + 1) + 1$ points by the proof of @thm:cvxh-tverberg. Build the tensor points, run a colourful search for a rainbow set whose hull contains $0$, and read off the parts. Compare its speed with the search of the chapter.
