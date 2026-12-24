---
title: When is a cobordism a cylinder?
---

The cylinder $V \times [0, 1]$ is the dullest cobordism from $V$ to $V$. Put in some standard pairs of handles, slide the handles over each other, and move the attaching spheres. You still have the cylinder, but nobody can see it, as in @fig:hcob-opening. Now you get such a list of handles from somebody else. How do you find out whether it is a cylinder?

## A test that is easy to compute

A cylinder shrinks to its lower end, so $H_*(V \times [0, 1], V \times 0) = 0$. This is a test. From the list of handles we get the matrices $D_\lambda$, and they give $H_*(W, V)$ by a finite computation. Look at some cobordisms $W$ from $V$ to $V'$, with the number $c_\lambda$ of handles of index $\lambda$.

| $W$ | $V$ and $V'$ | $c_0, c_1, c_2, \dots$ | $H_*(W, V)$ |
| --- | --- | --- | --- |
| annulus, built as a cylinder | circles | $0, 0, 0$ | $0$ |
| annulus, with one strip and one lid | circles | $0, 1, 1$ | $0$ |
| torus with two holes | circles | $0, 2, 0$ | $H_1 = \mathbb{Z}^2$ |
| $S^2 \times D^4$ without a small ball in its interior | $S^5$ and $S^2 \times S^3$ | $0, 0, 1, 0, 0, 0, 0$ | $H_2 = \mathbb{Z}$ |

In the third and in the fourth row the group is not $0$, so these cobordisms are no cylinders. In the first two rows it is $0$. Is that enough? In dimension $2$ it is, by the classification of surfaces. In general the answer is no: @sec:hcob-spheres has a cobordism of dimension $6$ between two spheres that passes the test and is no cylinder. Its fundamental group is not trivial. The surprise is that this is the only obstacle. If all fundamental groups are trivial and the dimension is at least $6$, the test decides.

## What we gain

Such a theorem turns algebra into geometry. Homology groups say nothing about smooth maps, and still they will give us a diffeomorphism. One consequence is about spheres. Take a closed simply connected manifold that has the homology of $S^n$, and cut out two small discs. The rest is a cobordism between two spheres that passes the test. If it is a cylinder, then the manifold is made of two discs, and it is homeomorphic to the sphere.

## The plan

We remove handles in pairs until there is none left. @fig:hcob-plan shows the order.

::: figure fig:hcob-plan {fig=g9-hcob-plan width=1.0}
The four steps of the proof for $n = 8$. Each row shows the indices that are left before a step, and the arrows show the step. First the handles of the indices $0$ and $n$ go, then those of the indices $1$ and $n - 1$. Then the matrices remove the indices from below, $2$ with $3$ and so on. The last two indices $n - 3$ and $n - 2$ go after we turn the cobordism upside down.
:::

1. When can two handles be removed together? If the attaching sphere of the upper one meets the belt sphere of the lower one in exactly one point. This is @sec:hcob-first.
2. The matrix knows the number of these points with signs only. When can we remove two points with opposite signs? There is a disc between them, and the dimension must be large enough for it. This is @sec:hcob-whitney.
3. What about the handles of index $0$ and $1$? A loop can run over a 1-handle, and we need the fundamental group (@sec:hcob-second).
4. The numbers in the matrix need not be $\pm 1$. Slides change the basis, and then the matrix becomes an identity matrix (@sec:hcob-matrix).

After the proof come the consequences for discs and spheres (@sec:hcob-spheres), the limits of the theorem (@sec:hcob-limits) and a program for the matrices (@sec:hcob-computing).

::: check chk:hcob-opening
1. For the annulus with one strip and one lid, write down the matrix $D_2$.
2. Why is $H_2(W, V) = \mathbb{Z}$ in the last row of the table?
3. Does $H_*(W, V) = 0$ imply that $V$ and $V'$ have the same Euler characteristic?
:::
