---
title: Curves that disappear
---

A soap film on a wire is a surface of least area. The direct method takes surfaces $S_1, S_2, \dots$ with the same boundary, whose areas go to the least value, and looks for a limit. This section shows two ways in which a limit of sets goes wrong, and one way in which it goes right.

## Small circles

Let $C_{k,1}, \dots, C_{k,k}$ be the circles of @fig:curr-opening, each run counterclockwise. They bound discs $D_{k,i}$ of radius $1/k$, which do not overlap. For a smooth $1$-form $\omega = a \, dx + b \, dy$, Stokes's theorem gives
$$ \sum_{i=1}^k \int_{C_{k,i}} \omega = \sum_{i=1}^k \int_{D_{k,i}} \Big( \frac{\partial b}{\partial x} - \frac{\partial a}{\partial y} \Big) dx \, dy . $$
The right side is at most $k \cdot \frac{\pi}{k^2} = \frac{\pi}{k}$ times the maximum of $\big| \frac{\partial b}{\partial x} - \frac{\partial a}{\partial y} \big|$ on the square. So the circles act on every smooth form less and less. As functionals they converge to $0$.

Other limits do not agree. If the circles are spread evenly, their union converges to the full square as a set, and their length converges weak-star to a multiple of area. Functionals forget the small circles, and this is right: they bound almost nothing.

## Thin tentacles

The second example is in the problem of least area itself. The surface of least area with the unit circle in $\mathbb{R}^3$ as boundary is the flat disc $D$. Take $k$ points of $D$. At each point cut out a disc of radius $k^{-2}$, and put a thin closed cylinder of height $1$ on the hole, with a lid. Call this surface with $k$ tentacles $S_k$.

::: figure fig:curr-tentacle {fig=n20-curr-tentacle width=0.95}
The surface $S_k$ seen from the side, with the radius of the tentacles enlarged. (a) A few tentacles. (b) More and thinner ones. The added area is $2\pi/k$. The tentacles enclose the volume $\pi/k^3$ and reach up to the height $1$ over a denser and denser set of points.
:::

The lids replace the holes, so only the sides add area:
$$ \operatorname{area}(S_k) = \pi + k \cdot 2\pi k^{-2} \cdot 1 = \pi + \frac{2\pi}{k} . $$
So $S_1, S_2, \dots$ is a sequence with the right boundary, and its area goes to the least value. If the points become dense in $D$, the surfaces of @fig:curr-tentacle converge as sets to the solid cylinder $D \times [0, 1]$. No subsequence tends to the disc.

For a smooth $2$-form $\omega$ on $\mathbb{R}^3$ the difference is small. The part of $S_k$ that is not in $D$, together with the $k$ small discs, is the boundary of the solid tentacles. Their volume is $k \cdot \pi k^{-4} = \pi/k^3$. By Stokes's theorem
$$ \Big| \int_{S_k} \omega - \int_D \omega \Big| \le \frac{\pi}{k^3} \max |d\omega| \to 0 . $$
As functionals the surfaces converge to the disc.

## What we keep

In both examples the difference of two surfaces is the boundary of something of small volume. This idea becomes the flat norm of @sec:curr-flat-norm. There is a price. In the first example the limit has less length than each member of the sequence. The mass of a limit can be smaller, and we shall see that it cannot be larger.

To measure a functional on forms we first measure forms at one point (@sec:curr-comass).

::: check chk:curr-opening
1. Replace the radius $1/k$ of the $k$ circles by $1/\sqrt{k}$. What does the estimate by discs give? Is it still an estimate that goes to $0$?
2. Why does the lid of a tentacle add no area?
3. Give a sequence of closed curves whose length goes to infinity while they converge to $0$ as functionals.
:::
