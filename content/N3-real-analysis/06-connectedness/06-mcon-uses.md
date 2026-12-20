---
title: Using connectedness
---

Connectedness is a topological property, so it can show that two spaces are not homeomorphic. Applied to the whole space, it separates few spaces: $\mathbb{R}$, $\mathbb{R}^2$ and the circle are all connected. Applied to the space with a point removed, it separates many more.

## Cut points

::: definition def:mcon-cut-point (Cut point)
Let $X$ be a connected metric space. A point $p \in X$ is a **cut point** of $X$ when $X \setminus \{ p \}$ is not connected.
:::

::: lean def:mcon-cut-point
:::

::: proposition prop:mcon-cut-points (Homeomorphisms keep cut points)
Let $h \colon X \to Y$ be a homeomorphism and let $p \in X$. Then $X \setminus \{ p \}$ and $Y \setminus \{ h(p) \}$ are homeomorphic, and they have the same number of components. In particular, if $X$ is connected, then $p$ is a cut point of $X$ exactly when $h(p)$ is a cut point of $Y$.
:::

::: proof
The restriction of $h$ to $X \setminus \{ p \}$ is a continuous bijection onto $Y \setminus \{ h(p) \}$, and its inverse is the restriction of $h^{-1}$, which is continuous too. So the two spaces are homeomorphic. A homeomorphism $g$ sends each component $C$ onto a component: $g(C)$ is connected by @thm:mcon-image, so it lies in a component $D$, and $g^{-1}(D)$ is a connected set that contains $C$, so it is $C$. So $g$ gives a bijection between the components of the two spaces.
:::

::: lean prop:mcon-cut-points
:::

The number of components of $X \setminus \{ p \}$ is a property of the point $p$ that a homeomorphism keeps. So two homeomorphic spaces have, for each $k$, the same number of points whose removal leaves $k$ components.

::: example ex:mcon-line-plane (The line and the plane)
The line $\mathbb{R}$ and the plane $\mathbb{R}^2$ are not homeomorphic. Each point of $\mathbb{R}$ is a cut point, since $\mathbb{R} \setminus \{ p \}$ is not an interval. The plane has no cut point. Let $x, y$ be points of $\mathbb{R}^2 \setminus \{ p \}$. If the segment from $x$ to $y$ misses $p$, it joins them. Otherwise take a point $z$ off the line through $x$ and $y$. The segments from $x$ to $z$ and from $z$ to $y$ miss $p$, and together they join $x$ to $y$. So $\mathbb{R}^2 \setminus \{ p \}$ is path-connected, and it is connected by @thm:mcon-path-connected. The same argument works in $\mathbb{R}^n$ for each $n \ge 2$.
:::

The argument does not tell $\mathbb{R}^2$ from $\mathbb{R}^3$, since neither has a cut point. That they are not homeomorphic is a theorem of Brouwer, and its proof needs the tools of algebraic topology.

::: example ex:mcon-intervals-circle (Intervals and the circle)
1. The intervals $[0, 1]$, $[0, 1)$ and $(0, 1)$ are pairwise not homeomorphic. Each point of $(0, 1)$ is a cut point. The interval $[0, 1)$ has one point that is not a cut point, the point $0$, and $[0, 1]$ has two, the points $0$ and $1$.
2. The circle $S$ has no cut point. If $p = (\cos s, \sin s)$, then $S \setminus \{ p \}$ is the image of the interval $(s, s + 2\pi)$ by the map $t \mapsto (\cos t, \sin t)$, so it is connected. Each interval with more than one point has cut points, so $S$ is not homeomorphic to any interval. This is the result of @exr:mcont-circle-interval.
:::

## The letters of the alphabet

Draw the capital letters as unions of segments and arcs in the plane, as in @fig:mcon-letters. Which of them are homeomorphic? The cut points answer most of these questions.

::: example ex:mcon-letters (The letters T, O and X)
1. In the letter T, removing the point where the three arms meet leaves three components. Removing any other point leaves at most two.
2. In the letter O, a circle, removing any point leaves one component.
3. In the letter X, removing the crossing point leaves four components.

So T has a point of order three and X has a point of order four, and O has no cut point. By @prop:mcon-cut-points no two of the three letters are homeomorphic.
:::

::: figure fig:mcon-letters {fig=n3-mcon-letters width=0.7}
The letters T, O and X with a point removed, shown hollow. The colours mark the components that remain: three for T, one for O and four for X.
:::

@exr:mcon-letters sorts the whole alphabet in the same way. Some pairs need more than the cut points. The letters I and S are homeomorphic: each is the image of $[0, 1]$ by a continuous injection, which is a homeomorphism onto its image by @thm:mcont-compact-bijection. So both are homeomorphic to $[0, 1]$.

## Fixed points and constant maps

Connectedness also gives existence results, through @cor:mcon-ivt.

::: example ex:mcon-fixed-point (A fixed point on an interval)
Let $f \colon [0, 1] \to [0, 1]$ be continuous. The function $g(x) = f(x) - x$ is continuous, with $g(0) = f(0) \ge 0$ and $g(1) = f(1) - 1 \le 0$. By @cor:mcon-ivt there is an $x$ with $g(x) = 0$, that is, $f(x) = x$. This is @prop:fixed-point-interval of N1.
:::

A space $X$ has the [fixed point property]{.idx} when each continuous map $X \to X$ has a fixed point. This is a topological property. If $h \colon X \to Y$ is a homeomorphism and $f \colon Y \to Y$ is continuous, then $h^{-1} \circ f \circ h$ has a fixed point $x$, and $h(x)$ is a fixed point of $f$. The circle does not have the property, since a rotation by the angle $\pi$ moves each point. So this is a second proof that the circle and $[0, 1]$ are not homeomorphic.

The last use joins connectedness with total disconnectedness.

::: proposition prop:mcon-constant (Continuous maps to totally disconnected spaces)
Let $X$ be connected and let $Y$ be totally disconnected. Each continuous map $f \colon X \to Y$ is constant.
:::

::: proof
The image $f(X)$ is connected by @thm:mcon-image. A connected subset of $Y$ lies in one component, which is a point. So $f(X)$ has at most one point.
:::

::: lean prop:mcon-constant
:::

So a continuous function $f \colon \mathbb{R} \to \mathbb{R}$ that takes only rational values is constant, since its values form a connected subset of $\mathbb{Q}$. The same holds for continuous maps from an interval to the Cantor set or to $\mathbb{Q}_p$.

::: check chk:mcon-uses
1. Which points of the letter L are cut points? How many points of the letter E leave three components when removed?
2. Let $L = ([0, 1) \times \{ 0 \}) \cup (\{ 0 \} \times [0, 1))$, an L with open arms. Is $L$ homeomorphic to $(0, 1)$? Is it homeomorphic to $[0, 1)$?
3. Does $(0, 1)$ have the fixed point property? Does $\mathbb{R}$?
:::
