---
title: A needle that turns
---

## The problem of Kakeya

The question of the first page is the **[[kakeya-needle-problem|Kakeya needle problem]]**. Kakeya asked it in 1917. Precisely, we look for a set $K \subseteq \mathbb{R}^2$ and a continuous motion of a unit segment inside $K$. At the end the segment is where it was at the start, but its ends have changed places.

In a disc of diameter $1$ the needle turns around its center. In an equilateral triangle of height $1$ it turns around the vertices, one after the other (@exr:hkk-triangle). Pál proved that no convex set of a smaller area is enough [@pal1921]. If the set need not be convex, it can be smaller.

::: example ex:hkk-deltoid (The deltoid)
Let a circle of radius $\frac14$ roll inside a circle of radius $\frac34$. A point of the small circle runs through the curve
$$ z(\theta) = \tfrac12 e^{i\theta} + \tfrac14 e^{-2i\theta} \qquad (0 \le \theta \le 2\pi) , $$
the **deltoid**. The points $z(-\frac\theta2)$ and $z(-\frac\theta2 + \pi)$ are $\frac14 e^{i\theta} \pm \frac12 e^{-i\theta/2}$. So the segment between them has the length $1$ and the direction $e^{-i\theta/2}$. It lies on the tangent of the curve at $z(\theta)$. When $\theta$ runs from $0$ to $2\pi$, the segment turns by the angle $\pi$ inside the deltoid. The area is $\frac\pi8$ (@exr:hkk-deltoid).
:::

For some years it seemed that the deltoid was the best region. But the needle problem has no least area.

## Two sets

The motion is not the main difficulty. The central object is a small set with segments in all directions.

::: definition def:hkk-besicovitch-set (Besicovitch set) {lean="none: Mathlib has no Besicovitch sets"}
A **[[besicovitch-set]]** in $\mathbb{R}^n$ is a set of measure $0$ that contains a unit segment in every direction $e \in S^{n-1}$.
:::

Besicovitch had constructed such a set in the plane before he knew Kakeya's question. He then solved the needle problem in 1928 with the same idea [@besicovitch1928]. A set with a unit segment in every direction, of any measure, is often called a *Kakeya set*. For $n = 1$ it contains an interval of length $1$, so there are no Besicovitch sets on the line. For $n \ge 2$ their existence is a surprise, because the plane needs two dimensions of segments: one for the direction and one for the length.

We build the set in two steps. Section 12.2 cuts a triangle into thin triangles and slides them on top of each other. This keeps all directions and makes the area small. Section 12.3 repeats this at smaller and smaller scales, and compactness gives a set of area $0$.

After that we use the construction in analysis. A bound for an operator on $L^p$ often has a geometric test: we apply the operator to the indicator function of a union of thin tubes. The overlap of the tubes is then the overlap of the triangles.

::: check chk:hkk-opening
1. Through which angle does the needle turn at each vertex of the triangle?
2. Why does the disc of diameter $1$ contain a unit segment in every direction, but no disc of smaller diameter?
3. Let $K$ contain a unit segment in every direction with an angle in $[0, \frac\pi2]$ to the horizontal axis. Construct a set of area at most $2|K|$ with a unit segment in every direction.
:::
