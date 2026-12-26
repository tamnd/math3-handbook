---
title: The rising water
---

We follow the water of @fig:mrse-opening step by step and write down what happens. The rest of the chapter proves that the list is complete.

## Four moments

Let $R > r > 0$, and let the torus be the surface
$$ \bigl( (R + r\cos u) \sin v, \ r \sin u, \ (R + r\cos u)\cos v \bigr) , \qquad u, v \in \mathbb{R}/2\pi\mathbb{Z} . $$ {#eq:mrse-torus}
Its axis is horizontal, so the ring stands. Let $h = (R + r\cos u)\cos v$ be the height, and let $T_a$ be the part with $h \leq a$. The derivatives are
$$ h_u = -r \sin u \cos v , \qquad h_v = -(R + r \cos u) \sin v . $$
Both vanish exactly if $\sin v = 0$ and $\sin u = 0$. This gives the lowest point, the lowest point of the hole, the highest point of the hole and the highest point, at the heights $-R-r$, $-R+r$, $R-r$ and $R+r$.

| Level $a$ | $T_a$ | $\chi(T_a)$ | What came in |
| --- | --- | --- | --- |
| $a < -R-r$ | empty | $0$ | nothing |
| $-R-r < a < -R+r$ | a disc | $1$ | a point |
| $-R+r < a < R-r$ | an annulus | $0$ | a segment |
| $R-r < a < R+r$ | a torus with a hole | $-1$ | a segment |
| $a \geq R+r$ | the torus | $0$ | a disc |

The last column describes the change up to homotopy. At the height $-R+r$ two parts of the edge of the disc meet. After this moment the part under water is a disc with a strip that joins two places of its edge. We can shrink the strip to its middle line, a segment that is attached to the disc at its two ends. At $R-r$ the same happens again. At the top a disc closes the hole.

## What we shall prove

Near each of the four points the height looks like a quadratic form. At the bottom it is $s^2 + t^2$ plus a constant, at the two points of the hole $-s^2 + t^2$, and at the top $-s^2 - t^2$. The number of minus signs is $0$, $1$, $1$, $2$. This is the dimension of what came in: a point, a segment, a segment and a disc. This number is the index of the critical point.

The chapter proves three things about a function $f$ on a manifold $M$ whose critical points are all of this kind.

1. If $f^{-1}([a, b])$ is compact and no critical value lies in $[a, b]$, then $f \leq a$ and $f \leq b$ are diffeomorphic (@sec:mrse-regular).
2. If $f^{-1}([a, b])$ is compact and contains one critical point, of index $\lambda$ and with $a < f < b$ there, then $f \leq b$ is $f \leq a$ with one cell of dimension $\lambda$, up to homotopy (@sec:mrse-cells).
3. Each manifold has such functions, and they are the usual case (@sec:mrse-existence).

So the table above shows all that can happen, on each manifold and in each dimension. The third column already shows a use of it: $\chi$ goes up by $1$ at a point and at a disc, and it goes down by $1$ at a segment. For the torus the sum is $1 - 1 - 1 + 1 = 0$, although we have chosen only one of its many height functions.

::: check chk:mrse-opening
1. A sphere stands on a table, and a dent is pressed into its top, so that it holds a small lake. Which critical points does the height have, and what comes in at each of them?
2. What comes in at the four critical points if we turn the ring of @eq:mrse-torus upside down?
3. Suppose that a height function on a closed surface has one lowest point, one highest point and $k$ points where a segment comes in. What is $\chi$?
:::
