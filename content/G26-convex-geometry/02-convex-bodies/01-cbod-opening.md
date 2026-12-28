---
title: A coin that is not round
---

## The Reuleaux triangle

Take an equilateral triangle with side $1$ and corners $p_1, p_2, p_3$. Draw the arc of radius $1$ about $p_1$ from $p_2$ to $p_3$, and the two other arcs in the same way. The three arcs bound a convex set $R$, the *Reuleaux triangle* of width $1$. Each point of an arc has the distance $1$ from the opposite corner.

Put $R$ between two parallel lines that touch it (@fig:cbod-reuleaux). One line touches a corner, say $p_1$, and the other line touches the arc about $p_1$. A line that touches a circle is orthogonal to the radius at the point of contact. So the radius from $p_1$ to this point is orthogonal to both lines, and the lines have the distance $1$. This holds in each direction. A disc of diameter $1$ has the same property, and a coin of either shape passes through a slot of width $1$ in each position.

::: figure fig:cbod-reuleaux {fig=g26-cbod-reuleaux width=0.9}
The Reuleaux triangle of width $1$ in three positions, turned by $0^\circ$, $20^\circ$ and $45^\circ$. In each position it lies between the two lines $y = 0$ and $y = 1$ and touches both. One line touches a corner and the other line touches the arc about this corner.
:::

The two bodies differ in area. The set $R$ is the union of the three sectors of radius $1$ and angle $\pi/3$ about the corners. Each sector has the area $\pi/6$. The three sectors cover the triangle three times and the rest of $R$ once. The triangle has the area $\sqrt{3}/4$, so
$$ \operatorname{vol}(R) = 3 \cdot \frac{\pi}{6} - 2 \cdot \frac{\sqrt{3}}{4} = \frac{\pi - \sqrt{3}}{2} \approx 0.7048 . $$ {#eq:cbod-reuleaux-area}
The disc of diameter $1$ has the area $\pi/4 \approx 0.7854$. So the widths in all directions do not determine a body. Which function of the direction does?

## Support lines and the support function

Fix a direction, that is a unit vector $u$. Push a line orthogonal to $u$ from far away in the direction $-u$ toward the body $K$, and stop when it touches $K$. The line is then $\{x : \langle x, u \rangle = h_K(u)\}$ with
$$ h_K(u) = \max_{x \in K} \langle x, u \rangle . $$
The number $h_K(u)$ is the signed distance of the line from the origin. The width of $K$ in the direction $u$ is $h_K(u) + h_K(-u)$, the distance between the two lines orthogonal to $u$. For the Reuleaux triangle the sum is $1$ for each $u$, but the single values $h_R(u)$ depend on $u$ in a way that a disc does not copy. Section @sec:cbod-width finds $h_R$ in six pieces.

We will see that $K$ is the set of points that lie behind all these lines, so $h_K$ determines $K$ (@thm:cbod-support). Sums of bodies become sums of functions, and the distance of two bodies becomes the largest difference of two functions. Questions about bodies become questions about one class of convex functions.

## Bodies and the letters of this chapter

All sets of this chapter lie in $\mathbb{R}^n$ with the inner product $\langle x, y \rangle$ and the norm $|x|$. We take $n \ge 1$, and we say so where a statement needs $n \ge 2$.

::: definition def:cbod-convex-body (Convex body) {lean="none: Mathlib has it as ConvexBody"}
A **convex body** is a nonempty compact convex set $K \subseteq \mathbb{R}^n$. The body can have interior points or not. A point and a segment are convex bodies. We write $\mathcal{K}^n$ for the set of all convex bodies in $\mathbb{R}^n$.
:::

Each statement of this volume says if it needs interior points. In $\mathbb{R}^1$ the convex bodies are the closed intervals $[a, b]$ with $a \le b$.

We write $B = \{x : |x| \le 1\}$ for the closed unit ball and $S^{n-1} = \{x : |x| = 1\}$ for the unit sphere. Let $\kappa_n$ be the volume of $B$ and $\omega_n = n \kappa_n$ the area of $S^{n-1}$. Note that N6 writes $\omega_n$ for the volume of $B$, so that its @prop:cvar-sphere-area reads $\sigma(S^{n-1}) = n \omega_n$ there. In this volume $\omega_n$ is always the area of the sphere. We write $\operatorname{vol}(K)$ for the Lebesgue measure of $K$, and $B(x, r) = x + rB$ for the closed ball with centre $x$ and radius $r$.

::: check chk:cbod-opening
1. Find the perimeter of the Reuleaux triangle of width $1$, and compare it with the perimeter of the disc of diameter $1$.
2. Find $h_K(u)$ for the disc $K = B(0, 1/2)$ and for the disc $B(c, 1/2)$ with centre $c$.
3. A square has side $1$. Find its width in the direction of a side and in the direction of a diagonal.
:::
