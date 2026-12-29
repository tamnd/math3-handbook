---
title: The volume of a parallel body
---

## Parallel bodies

In this chapter $\operatorname{vol}$ is Lebesgue measure on $\mathbb{R}^n$, $B$ is the closed unit ball and $\kappa_n = \operatorname{vol}(B)$. We put $\kappa_0 = 1$, and @thm:volume-ball gives $\kappa_1 = 2$, $\kappa_2 = \pi$ and $\kappa_3 = 4\pi/3$. For a convex body $K$, $h_K$ is its support function and $F(K, u)$ is its face in the direction $u$ (@def:cbod-support-function). We take $n \ge 1$. The results on the sphere and on projections need $n \ge 2$, and they say so.

For a convex body $K$ and $t \ge 0$ the body $K + tB$ is the **parallel body** of $K$ at the distance $t$. It is the set of points at distance at most $t$ from $K$. Indeed, if $x = k + tb$ with $k \in K$ and $|b| \le 1$, then $|x - k| \le t$. Conversely, let $d(x, K) \le t$. The set $K$ is compact, so a point $k \in K$ has $|x - k| = d(x, K)$. For $t > 0$ the point $b = (x - k)/t$ lies in $B$ and $x = k + tb$; for $t = 0$ we have $x = k$.

The volume of a parallel body is the subject of this chapter. We compute it first for a cube, where the body falls into simple parts.

::: example ex:mixv-cube (The parallel body of a cube)
Let $Q = [0, 1]^n$. Then for all $t \ge 0$
$$ \operatorname{vol}(Q + tB) = \sum_{k=0}^n \binom{n}{k} \kappa_k t^k . $$ {#eq:mixv-cube}
For $n = 3$ this is $1 + 6t + 3\pi t^2 + \frac{4\pi}{3} t^3$, and for $n = 2$ it is $1 + 4t + \pi t^2$.

For a real number $s$ let $d(s)$ be its distance to the interval $[0, 1]$. For $y \in Q$ we have $|x - y|^2 = \sum_i (x_i - y_i)^2$, and each term is smallest for the nearest point $y_i$ of $[0, 1]$ to $x_i$. So $d(x, Q)^2 = \sum_i d(x_i)^2$.

For a point $x$ let $J(x)$ be the set of indices $i$ with $x_i \notin [0, 1]$. Fix a set $J$ of $k$ indices and a choice, for each $i \in J$, of the side $x_i < 0$ or $x_i > 1$. Let $A$ be the set of points of $Q + tB$ with $J(x) = J$ and these sides. For $i \in J$ put $y_i = -x_i$ on the side $x_i < 0$ and $y_i = x_i - 1$ on the side $x_i > 1$. Then $y_i = d(x_i) > 0$, and $x \in A$ means: $x_i \in [0, 1]$ for $i \notin J$, all $y_i > 0$, and $\sum_{i \in J} y_i^2 \le t^2$.

After a change of the order of the coordinates, $A$ is the product of $[0, 1]^{n - k}$ and a set that a reflection and a translation carry onto $C = \{ y \in tB_k : y_1, \dots, y_k > 0 \}$. Here $B_k$ is the unit ball of $\mathbb{R}^k$. The $2^k$ open orthants of $\mathbb{R}^k$ go into each other under the reflections $y_i \mapsto -y_i$, which keep volume (@thm:cvar-linear). The coordinate hyperplanes are null sets, so $\operatorname{vol}_k(C) = 2^{-k} \kappa_k t^k$ (@prop:omeas-dilation). The volume of a product is the product of the volumes (@thm:fub-tonelli), so $\operatorname{vol}(A) = 2^{-k} \kappa_k t^k$.

The sets $A$ do not overlap, and they cover $Q + tB$. For each $k$ there are $\binom{n}{k}$ sets $J$ and $2^k$ choices of sides. The sum of their volumes is @eq:mixv-cube.
:::

## The parts of the cube

Look at the case $n = 3$ in @fig:mixv-cube. The part with $k = 0$ is the cube itself. The parts with $k = 1$ are six slabs of thickness $t$ on the six faces, and their volume $6t$ is $t$ times the area of the surface. The parts with $k = 2$ are twelve quarters of a cylinder of radius $t$ and length $1$, one at each edge. Their volume $12 \cdot \frac{\pi}{4} t^2 = 3\pi t^2$ is $\frac{\pi}{4} t^2$ times the total length of the edges. The parts with $k = 3$ are eight eighths of a ball at the vertices, and they make one ball of radius $t$.

So the coefficients of the polynomial measure the cube: its volume, the area of its surface, the length of its edges, and the number of its vertices in a weighted form. In the plane the same count gives $1 + 4t + \pi t^2$: the number $4$ is the perimeter of the square, and the four quarter discs make one disc.

The cube is a special body, but the result is not special. For each convex body $K$ the volume of $K + tB$ is a polynomial of degree $n$ in $t$; this is Steiner's formula (@thm:mixv-steiner). The proof uses a more general fact. For convex bodies $K_1, \dots, K_m$ the volume of $\lambda_1 K_1 + \dots + \lambda_m K_m$ is a homogeneous polynomial of degree $n$ in $\lambda_1, \dots, \lambda_m \ge 0$ (@thm:mixv-polynomial). Its coefficients are the mixed volumes $V(K_1, \dots, K_n)$ of @def:mixv-mixed-volume. For the cube and the ball in $\mathbb{R}^3$, @eq:mixv-cube will read
$$ \operatorname{vol}(Q + tB) = V(Q, Q, Q) + 3V(Q, Q, B) t + 3V(Q, B, B) t^2 + V(B, B, B) t^3 , $$
so $V(Q, Q, B) = 2$, $V(Q, B, B) = \pi$ and $V(B, B, B) = \kappa_3$.

A body need not have interior points. The segment $I = [0, 1] \times \{0\}$ in the plane has the parallel body $I + tB$, a rectangle of area $2t$ with two half discs at its ends. So $\operatorname{vol}(I + tB) = 2t + \pi t^2$. The coefficient of $t$ is twice the length of $I$: a flat body has two sides.

::: check chk:mixv-opening

1. Write out @eq:mixv-cube for $n = 1$, and check it with the interval $[-t, 1 + t]$.
2. The square $Q = [0, 1]^2$ and $t = 1/2$: find the area of $Q + tB$ from the parts in @fig:mixv-cube, and compare with @eq:mixv-cube.
3. In @ex:mixv-cube, why can we ignore the points with $x_i = 0$ or $x_i = 1$ for some $i$, when we compute the volume of a part $A$?
:::
