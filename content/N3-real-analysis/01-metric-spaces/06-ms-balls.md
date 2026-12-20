---
title: Balls, bounded sets and diameter
---

In N1 a limit was defined with intervals: $a_n \to L$ when each interval $(L - \varepsilon, L + \varepsilon)$ contains $a_n$ for all large $n$. The interval is the set of the numbers at distance less than $\varepsilon$ from $L$. In a metric space the same set is a ball.

::: definition def:ms-ball (Open and closed balls)
Let $(X, d)$ be a metric space, $x \in X$ and $r > 0$. The **open ball** of radius $r$ about $x$ is
$$ B(x, r) = \{ y \in X : d(x, y) < r \} , $$
and the **closed ball** of radius $r$ about $x$ is
$$ \overline{B}(x, r) = \{ y \in X : d(x, y) \le r \} . $$
:::

::: lean def:ms-ball
:::

Each ball contains its centre $x$, since $d(x, x) = 0 < r$. In $\mathbb{R}$ the open ball $B(x, r)$ is the interval $(x - r, x + r)$ and the closed ball is $[x - r, x + r]$. In the plane the balls of radius 1 about the origin are the three sets of @fig:ms-opening, one for each of the metrics $d_1$, $d_2$ and $d_\infty$. In a subspace $Y$ of $X$, the ball about a point $y$ of $Y$ is the ball of $X$ cut down to $Y$: it is $B(y, r) \cap Y$. In $[0, 1]$ as a subspace of $\mathbb{R}$, for instance, the open ball of radius $\tfrac12$ about $0$ is $[0, \tfrac12)$.

## A gallery of balls

In other metrics the balls take shapes far from discs, and the shapes tell much about a metric.

::: example ex:ms-ball-gallery (Balls in several metrics)
1. In the discrete metric, $B(x, r) = \{x\}$ for $r \le 1$ and $B(x, r) = X$ for $r > 1$. The closed ball $\overline{B}(x, 1)$ is all of $X$, while the open ball of the same radius is $\{x\}$.
2. In the 3-adic distance on $\mathbb{Z}$, the open ball $B(0, 1)$ is the set of the integers $n$ with $|n|_3 < 1$, that is the multiples of 3. It contains $-6$, $-3$, 0, 3 and 6, and none of the integers between them.
:::

For one more example, picture a country in which each railway line runs through the capital, as the lines of France were once said to run through Paris. Put the capital at the origin $P$ of the plane, and write $\lVert x \rVert$ for the Euclidean length of a point $x$. If two points $x$ and $y$ lie on a common line through $P$, a train goes straight from one to the other, and the distance is $\lVert x - y \rVert$. Otherwise the trip goes through the capital, and the distance is $\lVert x \rVert + \lVert y \rVert$. This is the [French railway metric]{.idx}, and @exr:ms-railway proves that it is a metric.

Let $x$ be a point with $\lVert x \rVert = 1$, and take the radius $r = 2$. A point $y$ off the line through $P$ and $x$ lies in $B(x, 2)$ when $1 + \lVert y \rVert < 2$, so when $\lVert y \rVert < 1$. A point on that line lies in the ball when $\lVert y - x \rVert < 2$. So the ball is the open disc of radius 1 about $P$ together with a segment of the line, from distance 1 behind $P$ to distance 3 beyond it, as in @fig:ms-balls-gallery (b).

::: figure fig:ms-balls-gallery {fig=n3-ms-balls-gallery width=0.95}
Open balls in three metrics. (a) In the discrete metric on the plane, $B(x, 1)$ is the point $x$ and $B(x, 2)$ is the whole plane $X$. (b) In the French railway metric with the hub $P$, the ball $B(x, 2)$ about a point $x$ with $\lVert x \rVert = 1$ is an open disc about $P$ and a segment of the line through $P$ and $x$. The hollow end points are not in the ball. (c) In the 3-adic distance on $\mathbb{Z}$, the ball $B(0, 1)$ is the set $3\mathbb{Z}$ of the multiples of 3.
:::

## Bounded sets and the diameter

::: definition def:ms-bounded (Bounded set)
A set $A$ of a metric space $X$ is a **bounded set** when it lies in some ball: there are a point $x \in X$ and a radius $r > 0$ with $A \subseteq B(x, r)$. The empty set is bounded.
:::

::: lean def:ms-bounded
:::

So a set $A$ is **bounded** when the distances from one point to the points of $A$ have an upper bound. The choice of the point does not matter. If $A \subseteq B(x, r)$ and $z$ is any other point, then each $a \in A$ has $d(z, a) \le d(z, x) + d(x, a) < d(z, x) + r$, so $A \subseteq B(z, r + d(z, x))$. In $\mathbb{R}$ the bounded sets are the sets of N1 with a lower and an upper bound (@def:reals-bounded).

Whether a set is bounded depends on the metric. The line $\mathbb{R}$ is not bounded with the usual metric. With the metric $|\arctan x - \arctan y|$ of @ex:ms-metric-from-injection it lies in the ball of radius 4 about 0, so it is bounded. In the discrete metric each set is bounded. A size of a set that does not depend on a centre is its diameter.

::: definition def:ms-diameter (Diameter)
The **diameter** of a nonempty set $A$ of a metric space is
$$ \operatorname{diam} A = \sup \{ d(x, y) : x, y \in A \} , $$
a nonnegative number or $\infty$. The diameter of the empty set is 0.
:::

::: lean def:ms-diameter
:::

A nonempty set is bounded exactly when its diameter is finite. If $A \subseteq B(x, r)$, then $d(a, b) \le d(a, x) + d(x, b) < 2r$ for all $a$ and $b$ in $A$, so $\operatorname{diam} A \le 2r$. Conversely, if $\operatorname{diam} A = D$ is finite and $a \in A$, then each point of $A$ is at distance at most $D$ from $a$, so $A \subseteq B(a, D + 1)$.

::: example ex:ms-diameters (Diameters)
1. In $\mathbb{R}^n$ with $d_2$, the ball $B(x, r)$ has diameter $2r$: the points $x \pm t\,e$ with a unit vector $e$ and $t < r$ are at distance $2t$, which comes as close to $2r$ as we like. The diameter of an open interval $(a, b)$ is $b - a$, although no two of its points are at that distance.
2. The square $[0, 1]^2$ has diameter $\sqrt{2}$ for $d_2$, $2$ for $d_1$ and $1$ for $d_\infty$, each reached by two opposite corners.
3. In the discrete metric, a set with at least two points has diameter 1. In particular $B(x, 2) = X$ has diameter 1, far less than twice its radius.
4. In an ultrametric space, $\operatorname{diam} \overline{B}(x, r) \le r$, since two points $y$ and $z$ of the ball have $d(y, z) \le \max(d(y, x), d(x, z)) \le r$.
:::

## The distance from a point to a set

The distance from a town to a coast, or from a point to a line in the plane, is a distance from a point to a set. It is the least distance from the point to a point of the set, if there is a least one.

::: definition def:ms-distance-to-set (Distance from a point to a set)
Let $A$ be a nonempty set of a metric space $X$, and $x \in X$. The **distance to a set** $A$ from the point $x$ is
$$ d(x, A) = \inf \{ d(x, a) : a \in A \} . $$
:::

::: lean def:ms-distance-to-set
:::

The infimum exists, since the distances are at least 0 (@def:reals-infimum). The number $d(x, A)$ is the radius of the largest open ball about $x$ that misses $A$. The ball $B(x, d(x, A))$ contains no point of $A$, since each $a \in A$ has $d(x, a) \ge d(x, A)$. Each larger ball $B(x, r)$ with $r > d(x, A)$ does contain a point of $A$, since $r$ is not a lower bound of the distances (@fig:ms-distance-to-set).

::: figure fig:ms-distance-to-set {fig=n3-ms-distance-to-set width=0.65}
The distance $d(x, A)$ from a point $x$ to a set $A$ of the plane. The dashed circle bounds the largest open ball about $x$ that misses $A$, and it touches $A$ at the nearest point $a$. A second point $y$ has $d(y, A) \le d(y, x) + d(x, A)$: a way from $y$ to $A$ through $x$ is no shorter than the best way.
:::

::: example ex:ms-distance-to-set (Distances to sets)
1. In $\mathbb{R}$, $d(x, \mathbb{Z})$ is the distance from $x$ to the nearest integer. So $d(2.3, \mathbb{Z}) = 0.3$ and $d(2.5, \mathbb{Z}) = 0.5$.
2. In $\mathbb{R}$, $d(\sqrt{2}, \mathbb{Q}) = 0$, since each interval about $\sqrt 2$ contains rational numbers, although $\sqrt{2}$ is not in $\mathbb{Q}$. In the same way $d(0, (0, 1]) = 0$. So $d(x, A) = 0$ does not imply $x \in A$, and the infimum need not be a minimum. Chapter 2 calls the points with $d(x, A) = 0$ the closure of $A$.
:::

The distance to a set changes slowly when the point moves.

::: proposition prop:ms-distance-to-set-lipschitz (The distance to a set is a Lipschitz function)
Let $A$ be a nonempty set of a metric space $X$. For all $x$ and $y$ in $X$,
$$ |d(x, A) - d(y, A)| \le d(x, y) . $$
:::

::: proof
For each $a \in A$, the triangle inequality gives $d(x, A) \le d(x, a) \le d(x, y) + d(y, a)$. So $d(x, A) - d(x, y)$ is a lower bound of the numbers $d(y, a)$ with $a \in A$. The infimum is the greatest lower bound, so $d(x, A) - d(x, y) \le d(y, A)$, that is $d(x, A) - d(y, A) \le d(x, y)$. Exchanging $x$ and $y$ gives the bound for $d(y, A) - d(x, A)$.
:::

::: lean prop:ms-distance-to-set-lipschitz
:::

For $A = \{z\}$ this is @prop:ms-reverse-triangle. In the language of N1, the function $x \mapsto d(x, A)$ satisfies a Lipschitz condition with constant 1. Chapter 5 uses this function to build continuous functions with given values on two disjoint closed sets.

::: check chk:ms-balls
1. Describe the open ball $B(0, 1)$ of $\mathbb{R}$ with the metric $|\arctan x - \arctan y|$.
2. Compute the diameter of the set $\{(0, 0), (3, 0), (0, 4)\}$ for $d_1$, $d_2$ and $d_\infty$.
3. In the plane with $d_2$, compute the distance from the point $(3, 4)$ to the closed disc $\overline{B}(0, 1)$, and to the circle of radius 1 about the origin.
:::
