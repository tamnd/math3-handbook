---
title: Small boundaries
---

A point on a curve is cut off from the rest by two points, and a point of the plane by a circle. This section turns that remark into a test of dimension.

## Poincaré's idea

In 1912 Poincaré wrote that a line is cut by points, a surface by lines and space by surfaces, and that this order of cuts gives the number of dimensions [@hurewicz1941, Chapter I, §1]. He gave no exact definition. Brouwer gave one in 1913 [@brouwer1913]. In 1922 Menger and Urysohn found the same idea again, independently, and built a theory on it [@hurewicz1941, Chapter I, §1].

Their definition looks at boundaries of small neighbourhoods (@fig:indd-opening).

1. On a curve, a small open arc around a point $x$ has a boundary of two points.
2. In the plane, a small open disc around $x$ has a circle as its boundary.
3. In space, a small open ball has a sphere as its boundary.

A finite set of points should have dimension $0$, a circle dimension $1$, a sphere dimension $2$. So the dimension at $x$ is at most $n$ when $x$ has arbitrarily small neighbourhoods whose boundaries have dimension at most $n - 1$. The recursion starts with the empty set, which gets dimension $-1$.

::: figure fig:indd-opening {fig=g27-indd-opening width=0.95}
On the left, a curve and a point $x$ on it. A small open arc around $x$ has two boundary points. On the right, a small open disc around a point of the plane has a circle as its boundary.
:::

## The rational points of the plane

The test gives a surprise at once. Let $\mathbb{Q}^2$ be the set of the points of the plane with two rational coordinates. It is dense in the plane, so one might expect dimension $2$, or $1$ because it has many holes.

Take a point $(a, b) \in \mathbb{Q}^2$ and $\varepsilon > 0$. Choose irrational numbers $s, s', t, t'$ with $a - \varepsilon < s < a < s' < a + \varepsilon$ and $b - \varepsilon < t < b < t' < b + \varepsilon$. Let $U$ be the set of the points of $\mathbb{Q}^2$ in the open square $(s, s') \times (t, t')$. Its boundary in $\mathbb{Q}^2$ lies on the four sides of the square. Each point of a side has an irrational coordinate, so it is not in $\mathbb{Q}^2$. So $U$ has an empty boundary, and the test gives dimension $0$.

The same argument works for the set of the points with two irrational coordinates, with squares whose corners have rational coordinates. So the plane is a union of two pieces of dimension $0$ and the set of the points with exactly one rational coordinate. An exercise of Section 5.4 shows that the third piece also has dimension $0$ (@exr:indd-exactly-one). The plane is not a union of two such pieces, but the proof of this needs the tools of a later chapter.

::: check chk:indd-opening
1. Find the boundary of the interval $(a, b)$ in $\mathbb{R}$, and the boundary of $(a, b) \cap \mathbb{Q}$ in $\mathbb{Q}$ when $a$ and $b$ are irrational.
2. Find a nonempty subset of $\mathbb{Q}$, other than $\mathbb{Q}$, that is open and closed in $\mathbb{Q}$.
3. Why does a side of the square $(s, s') \times (t, t')$ above contain no point of $\mathbb{Q}^2$?
:::
