---
title: The same shape from far away
---

Let us compare three pairs of spaces, and look only at large distances.

The integers $\mathbb{Z}$ lie in the line $\mathbb{R}$. No map $\mathbb{R} \to \mathbb{Z}$ keeps all distances, since it cannot be injective. But the map that rounds down changes each distance by at most $1$. If $|x - y| = 1000$, such an error does not matter.

The group $\mathbb{Z}^2$ lies in the plane. Its word metric for the generators $(1, 0)$ and $(0, 1)$ is $|x| + |y|$, and the plane has the distance $\sqrt{x^2 + y^2}$. From $(0, 0)$ to $(n, n)$ these are $2n$ and $\sqrt2 \, n$. The difference grows with $n$, but the factor is never larger than $\sqrt2$.

In the third pair both spaces are trees. Let $T_k$ be the tree in which each vertex has the valence $k$. At the distance $n \geq 1$ from a vertex, $T_3$ has $3 \cdot 2^{n-1}$ vertices and $T_4$ has $4 \cdot 3^{n-1}$. Large balls in $T_4$ have many more vertices, so no map from $T_4$ to $T_3$ changes all distances by at most a constant. But Section 2.2 finds a map from $T_3$ to $T_4$ that changes them by a factor of at most $2$ and an error of at most $1$ and reaches every vertex of $T_4$.

So we allow both a factor and an error. We ask nothing at small distances: the map need not be continuous or injective. Section 2.5 lists what still survives.

::: check chk:qiso-opening
1. By how much can the map $\mathbb{R} \to \mathbb{Z}$ that rounds to the nearest integer change a distance?
2. Is there a map $\mathbb{Z}^2 \to \mathbb{R}^2$ that changes all distances, from $|x| + |y|$ to $\sqrt{x^2 + y^2}$, by at most a constant and has the form $(x, y) \mapsto (ax, by)$?
:::
