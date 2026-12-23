---
title: Not every Lipschitz function concentrates
---

In Gauss space every $1$-Lipschitz function has bounded fluctuations, in every dimension (@thm:cms-gauss). Is this also true for the vertices of the cube?

Let $X$ be uniform on $\{0, 1\}^n$ with $n$ even, and let $A$ be the set of the points with at most $\frac n2$ ones. Then $\mathbb{P}(A) \ge \frac12$, by symmetry. On this cube $\lvert x - y \rvert = \sqrt{d_H(x, y)}$, because each coordinate that differs adds $1$ to $\lvert x - y \rvert^2$. A point with $\frac n2 + k$ ones differs from each point of $A$ in at least $k$ coordinates, and from some point of $A$ in $k$ coordinates. So its Euclidean distance to $A$ is $\sqrt k$.

Take $n = 10^4$ and $k = \sqrt n = 100$. The points with at least $5{,}100$ ones have a distance of at least $10$ to $A$, and $\mathbb{P}(X \text{ has at least } 5{,}100 \text{ ones}) = 0.023$. For each $n$ the points with at least $\frac n2 + \sqrt n$ ones have a distance of at least $n^{1/4}$, and their probability tends to $1 - \Phi(2) = 0.023$ (@thm:clt). The function $f(x) = d(x, A)$ is $1$-Lipschitz and has the median $0$. Its fluctuations have the order $n^{1/4}$, and they are not bounded.

No $1$-Lipschitz function on this cube does worse. Let $A = \{ f \le Mf \}$. If $f(x) \ge Mf + t$, then $\lvert x - y \rvert \ge t$ for all $y \in A$, so $d_H(x, A) \ge t^2$. The bound @eq:cms-cube-sets for the Hamming distance, which is the same on $\{0, 1\}^n$ and on $\{-1, 1\}^n$, then gives a small probability as soon as $t^2$ is large against $\sqrt n$. So for general Lipschitz functions the bounded differences give the right order.

What is special about the set $A$? It has only vertices, and all points between them are missing. Let $K$ be the set of all averages $\sum_j \lambda_j y_j$ of points $y_j$ of $A$, with $\lambda_j \ge 0$ and $\sum_j \lambda_j = 1$. This is the smallest convex set that contains $A$. Let $x$ have $m = \frac n2 + k$ ones. Change $k$ of the ones to $0$ and take the average over all $\binom mk$ choices. The result is a point $z$ of $K$ with the value $1 - \frac km$ in place of each $1$ of $x$, so
$$ \lvert x - z \rvert = \sqrt{m \cdot \frac{k^2}{m^2}} = \frac{k}{\sqrt{n/2 + k}} . $$ {#eq:tcd-hull-distance}
For $n = 10^4$ and $k = 100$ this is $1.40$. For every $n$ and $k = \sqrt n$ it is below $\sqrt2$. @fig:tcd-opening compares the two distances.

::: figure fig:tcd-opening {fig=p8-tcd-opening width=1.0 panels=2}
The cube $\{0, 1\}^n$ for $n = 10^4$. Left: the law of the number of ones, with the part from $5{,}100$ on shaded, which has the probability $0.023$. Right: the distance from a point with this number of ones to the set $A$ (solid) and to the smallest convex set $K$ that contains $A$ (dashed). At $5{,}100$ ones they are $10$ and $1.40$.
:::

The distance from $x$ to $K$ is at least $t > 0$ only if $k \ge t \sqrt{n/2}$. This has at most the probability $e^{-t^2}$ (@thm:hoeffding), in every dimension. So nearly all points are near the convex set $K$, although some of them are far from $A$. This suggests that convex sets, and convex functions, have concentration without the dimension. The proof goes through a new distance. It is defined for all sets in all product spaces, and for convex sets in a cube it bounds the Euclidean distance.

::: check chk:tcd-opening
1. What is the largest Euclidean distance from a point of $\{0, 1\}^n$ to the set $A$ for $n = 10^4$, and what is the distance of the same point to $K$?
2. Show that no point of $K$ is nearer to $x$ than the point $z$ of @eq:tcd-hull-distance.
3. The function $f(x) = d(x, A)$ is $1$-Lipschitz on $\{0, 1\}^n$. Which bound for $\mathbb{P}(f(X) \ge 20)$ with $n = 10^4$ does @eq:cms-cube-sets give?
:::
