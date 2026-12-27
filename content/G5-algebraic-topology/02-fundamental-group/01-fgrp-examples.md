---
title: Loops on a torus
---

On the torus of @fig:fgrp-opening the small loop $c$ shrinks to its basepoint, and the meridian $a$ and the longitude $b$ seem not to. Chapter 1 cannot prove this. Each loop is a map from a contractible interval, so as maps of $[0, 1]$ all three are homotopic to a constant. The deformation that we want keeps the ends of the loop at the basepoint. This section recalls paths and loops, and it shows why the ends must stay fixed.

## Paths and loops

As in Chapter 1, a map is a continuous function, and $I = [0, 1]$. A *path* in a space $X$ is a map $f \colon I \to X$. It goes from $f(0)$ to $f(1)$. N3 defines paths in metric spaces (@def:mcon-path), and G1 uses the same definition for spaces: $X$ is path-connected when each two points are joined by a path (@def:tcon-path-connected).

::: definition def:fgrp-loop (Loop at a point)
Let $x_0 \in X$. A **loop at a point** $x_0$ is a path $f \colon I \to X$ with $f(0) = f(1) = x_0$. The point $x_0$ is the basepoint of the loop. The constant loop $c_{x_0}$ has the value $x_0$ at each $s \in I$.
:::

::: lean def:fgrp-loop
:::

A loop at $x_0$ is the same as a map from the circle. The quotient map $\omega_1 \colon I \to S^1$, $\omega_1(s) = (\cos 2\pi s, \sin 2\pi s)$, glues $0$ to $1$ and induces a homeomorphism $I/\{0 \sim 1\} \cong S^1$ (@prop:spq-circle). A loop $f$ has $f(0) = f(1)$, so by @thm:spq-quotient-universal there is exactly one map $\hat{f} \colon S^1 \to X$ with $\hat{f} \circ \omega_1 = f$, and $\hat{f}(1, 0) = x_0$. Conversely, each map $g \colon S^1 \to X$ with $g(1, 0) = x_0$ gives the loop $g \circ \omega_1$.

::: example ex:fgrp-circle-loops (Loops in the circle)
For each integer $n$ let
$$ \omega_n(s) = (\cos 2\pi n s, \sin 2\pi n s) \qquad (s \in I) . $$ {#eq:fgrp-omega}
It is a loop in $S^1$ at $(1, 0)$. For $n > 0$ it goes $n$ times round the circle counterclockwise, for $n < 0$ it goes $|n|$ times clockwise, and $\omega_0$ is the constant loop. If we read $\mathbb{R}^2$ as $\mathbb{C}$, then $\omega_n(s) = e^{2\pi i n s} = \omega_1(s)^n$. Section 2.5 proves that no two of these loops deform into each other with the basepoint fixed.
:::

::: example ex:fgrp-torus-loops (Loops on the torus)
By G1, the torus $T^2$, the square with the word $a b a^{-1} b^{-1}$, is homeomorphic to $S^1 \times S^1$ (@prop:spq-circle and the paragraph after it). Take the basepoint $x_0 = ((1, 0), (1, 0))$. The loops
$$ a(s) = (\omega_1(s), (1, 0)) , \qquad b(s) = ((1, 0), \omega_1(s)) $$
are continuous by @thm:spq-product-universal. In the square, $a$ runs along the bottom edge and $b$ along the left edge, and each corner of the square is $x_0$. For integers $m$ and $n$ the loop $s \mapsto (\omega_m(s), \omega_n(s))$ goes $m$ times round in the first factor and $n$ times in the second. In the square it is the segment from $(0, 0)$ to $(m, n)$, read modulo $1$ in each coordinate.
:::

The Klein bottle $K$ of Chapter 1 is the square with the word $a b a b^{-1}$ (@sec:htpy-examples). Its square differs from that of the torus only in the direction of one edge $a$. All four corners again become one point, and the two letters give two loops $a$ and $b$ at it. Chapter 3 computes the group of $K$. There the word gives the relation $a b a b^{-1} = 1$, that is, $b^{-1} a b = a^{-1}$. Chapter 3 shows that $a$ and $b$ do not commute, so $K$ and $T^2$ have different groups.

On the sphere $S^2$, by contrast, a loop at the north pole should shrink to the pole over the sphere, as a rubber band slides off a ball. Section 2.6 proves this when the loop misses a point. The general case needs care, since a loop can pass through each point of $S^2$.

## Why the ends stay fixed

Let $f$ be a path from $x_0$ to $x_1$. The formula
$$ H(s, t) = f((1 - t) s) $$
is a homotopy from $f$ to the constant path at $x_0$. It is continuous, since it is $f$ composed with a continuous map $I \times I \to I$. At time $t$ the path is $f$ on $[0, 1 - t]$, run at the speed $1 - t$. So as maps $I \to X$ all paths in $X$ that start at $x_0$ are homotopic, and the relation $\simeq$ of Chapter 1 sees nothing of the loops on the torus. The homotopy $H$ moves the end point along $f$ back to $x_0$. If we forbid this and keep both ends fixed for all $t$, then the question of @fig:fgrp-opening becomes a real one.

Fixing the ends has a second use. Two loops at $x_0$ can be run one after the other, and the result is again a loop at $x_0$. Section 2.2 makes this a product, and Section 2.3 shows that the classes of loops form a group under it.

One could also let the basepoint move, and deform a loop as a map $S^1 \to X$, with the homotopy of Chapter 1. This relation is coarser. Section 2.4 shows that it changes the class of a loop only by a conjugation in the group (@thm:fgrp-homotopy-invariance). On the torus the group is abelian, so there the two relations agree, and the meridian does not shrink even when its basepoint may move.

::: check chk:fgrp-examples
1. Write the loop $\omega_3$ of @eq:fgrp-omega as a power of $\omega_1$ in $\mathbb{C}$. How many times does $\omega_{-2}$ pass through the point $(-1, 0)$?
2. Let $f$ be a loop at $x_0$. Is the homotopy $H(s, t) = f((1 - t) s)$ a homotopy of loops at $x_0$, that is, is $H(1, t) = x_0$ for all $t$?
3. In the square of the torus, which loop of @ex:fgrp-torus-loops is the diagonal from $(0, 0)$ to $(1, 1)$?
:::
