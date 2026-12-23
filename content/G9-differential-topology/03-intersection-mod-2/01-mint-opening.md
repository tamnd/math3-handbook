---
title: Even or odd
---

Why is the number of crossings in the plane even? This section answers for polygons, where no theory is needed. Then it shows what goes wrong on the torus.

## Two polygons in the plane

Let $P$ and $Q$ be closed polygons in the plane. Suppose that no corner of one lies on the other. Choose a point $\mathbf{o}$ that lies on no line through two different points among the corners of $P$ and $Q$. Then no corner of $Q$ lies on a segment from $\mathbf{o}$ to a corner of $P$, and $\mathbf{o}$ is not on $Q$.

Let $\mathbf{p}_1, \dots, \mathbf{p}_m$ be the corners of $P$ in their order, and let $T_i$ be the triangle $\mathbf{o}\mathbf{p}_i\mathbf{p}_{i+1}$ with $\mathbf{p}_{m+1} = \mathbf{p}_1$. Walk once along $Q$. At each crossing with the boundary of $T_i$ you go into the triangle or out of it, and you end where you began. So $Q$ crosses the boundary of each $T_i$ an even number of times. Now add these numbers for all $i$. A crossing of $Q$ with a segment $\mathbf{o}\mathbf{p}_i$ is counted twice, since the segment is a side of $T_{i-1}$ and of $T_i$. A crossing with a side of $P$ is counted once. So the number of crossings of $Q$ with $P$ is even.

The proof fills $P$ with triangles, and the triangles may overlap. This is the idea of the chapter: a map that can be filled has an even number. @thm:mint-boundary states it for manifolds.

## The torus

On the torus $T^2 = \mathbb{R}^2/\mathbb{Z}^2$ the meridian $x = 0$ and the parallel $y = 0$ meet in one point, and they are transverse there. So the parallel cannot be filled by triangles, and a proof as above must fail. In @fig:mint-opening (c) the parallel is bent, and it has three crossings with the meridian. The two new crossings came as a pair, when the curve touched the meridian and went through it. This is the general picture, and @thm:mint-homotopy proves it: a crossing can disappear only together with a second one.

So the parity belongs to the surface and to the way in which the curves go round it, not to the drawing. The next section defines it for a compact manifold $X$ with a map into $N$ and a submanifold $Z$ of $N$, if
$$ \dim X + \dim Z = \dim N . $$ {#eq:mint-dimensions}
Then transverse intersections are points. The picture of two curves in a surface hides other cases with the same equation. A closed curve meets a surface in $\mathbb{R}^3$ in points. Two surfaces meet in points in dimension $4$, where no drawing shows them.

::: check chk:mint-opening
1. A circle and a triangle in the plane have five crossings. What is wrong?
2. In the proof for polygons, where do we use that the plane is not a torus?
3. A closed curve on the torus crosses the meridian $x = 0$ three times, always in the direction of growing $x$. How often does it go round the torus in the direction of $x$? Can it be moved off the meridian?
:::
