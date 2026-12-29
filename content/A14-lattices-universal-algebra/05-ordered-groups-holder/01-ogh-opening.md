---
title: Two copies of ℤ
---

Order the pairs of integers as words in a dictionary. Put $(a, b) < (c, d)$ when $a < c$, or when $a = c$ and $b < d$. This is the lexicographic order on $\mathbb{Z} \times \mathbb{Z}$. It is a total order. It is also kept by addition: if $(a, b) < (c, d)$, then $(a + s, b + t) < (c + s, d + t)$ for each $(s, t)$, since the same case of the definition holds.

The integers and the reals are groups with a total order that addition keeps. Does $\mathbb{Z} \times \mathbb{Z}$ with this order sit inside $\mathbb{R}$? Precisely, is there an injective homomorphism $f \colon \mathbb{Z} \times \mathbb{Z} \to \mathbb{R}$ with $f(u) \le f(v)$ whenever $u \le v$?

There is none. Suppose $f$ is such a map. Since $(0, 0) < (0, 1)$, we get $0 = f(0, 0) \le f(0, 1)$, and $f(0, 1) \ne 0$ since $f$ is injective. So $s = f(0, 1) > 0$. For each $n \ge 1$ we have $(0, n) < (1, 0)$, so
$$ n s = f(0, n) \le f(1, 0) . $$ {#eq:ogh-opening}
This holds for all $n$, which contradicts the Archimedean property of $\mathbb{R}$ (@thm:reals-archimedean). @fig:ogh-opening shows the obstacle: the element $(0, 1)$ is infinitely small with respect to $(1, 0)$.

Hölder's theorem says that this obstacle is the only one (@thm:ogh-holder). Sections 2 to 4 set up the language, and Section 5 proves the theorem. Sections 6 to 8 treat convex subgroups, the abelian groups that have an order, and ordered fields.

::: check chk:ogh-opening

1. With the lexicographic order, list the pairs $(a, b)$ with $(0, 0) < (a, b) < (1, 0)$.
2. Order $\mathbb{Z} \times \mathbb{Z}$ by $(a, b) < (c, d)$ when $b < d$, or $b = d$ and $a < c$. Which element is now infinitely small with respect to which?
:::
