---
title: Images, unions and closures
---

The intervals are the first connected sets. This section builds more from them, with three tools: continuous images, unions that share points, and closures. Each proof uses the test of @prop:mcon-two-values with maps to $\{ 0, 1 \}$.

## Continuous images

::: theorem thm:mcon-image (Continuous images of connected sets)
Let $f \colon X \to Y$ be continuous and let $A \subseteq X$ be connected. Then $f(A)$ is a connected set.
:::

::: proof
Let $g \colon f(A) \to \{ 0, 1 \}$ be continuous. The map $g \circ f$ from the subspace $A$ to $\{ 0, 1 \}$ is continuous, so it is constant, since $A$ is connected. Each point of $f(A)$ is $f(a)$ for some $a \in A$, so $g$ is constant on $f(A)$. So $f(A)$ passes the test of @prop:mcon-two-values.
:::

::: lean thm:mcon-image
:::

A homeomorphism and its inverse both send connected sets to connected sets. So connectedness is a topological property in the sense of @def:mcont-topological-property. For a real function, the theorem with @thm:mcon-intervals gives the N1 result that the image of an interval is an interval (@cor:int-image-interval).

::: example ex:mcon-images (Connected sets as images)
1. The circle $S = \{ (\cos t, \sin t) : t \in [0, 2\pi] \}$ is the image of $[0, 2\pi]$ by a continuous map, so it is a connected set.
2. Let $f$ be continuous on an interval $I$. The graph $\{ (x, f(x)) : x \in I \}$ is the image of $I$ by the continuous map $x \mapsto (x, f(x))$, so it is a connected set.
3. The segment $[x, y] = \{ x + t (y - x) : t \in [0, 1] \}$ between two points of $\mathbb{R}^n$ is the image of $[0, 1]$, so it is a connected set.
:::

::: example ex:mcon-opposite-points (Opposite points of a circle)
Let $f$ be a continuous real function on the circle $S$, such as a temperature along the equator. We show that some two opposite points have the same value. Let $g(p) = f(p) - f(-p)$ for $p \in S$. Then $g$ is continuous and $g(-p) = -g(p)$. So $g$ takes a value $\ge 0$ and a value $\le 0$, and $0$ lies between them. By @cor:mcon-ivt there is a $p$ with $g(p) = 0$, which is $f(p) = f(-p)$.
:::

## Unions

The union of two connected sets can fall apart, as $[0, 1] \cup [2, 3]$ shows. If the two sets share a point, as in @fig:mcon-union-common-point, the union stays in one piece.

::: proposition prop:mcon-unions (Unions of connected sets)
1. Let $(A_i)_{i \in I}$ be connected sets with a common point $p$. Then $\bigcup_{i} A_i$ is a connected set.
2. Let $A_0$ be connected and let each of the connected sets $A_i$ meet $A_0$. Then $A_0 \cup \bigcup_{i} A_i$ is a connected set.
:::

::: proof
*Part 1.* Let $g$ be a continuous map from $B = \bigcup_i A_i$ to $\{ 0, 1 \}$. On each connected set $A_i$ the map $g$ is constant, and its value there is $g(p)$. Each point of $B$ lies in some $A_i$, so $g$ is constant, and @prop:mcon-two-values applies.

*Part 2.* If $A_0$ is empty, there are no sets $A_i$ and there is nothing to prove. Otherwise take $p \in A_0$. For each $i$, pick a point $q_i \in A_0 \cap A_i$. Part 1 with the common point $q_i$ shows that $A_0 \cup A_i$ is a connected set. These sets all contain $p$, and part 1 applies to them again.
:::

::: lean prop:mcon-unions
:::

::: figure fig:mcon-union-common-point {fig=n3-mcon-union-common-point width=0.6}
A segment $A_1$, a circle $A_2$ and a wavy curve $A_3$, each connected, through a common point $p$. Their union is a connected set.
:::

The first part gives the connected spaces of $\mathbb{R}^n$ that we use most. Each line $\{ t v : t \in \mathbb{R} \}$ through $0$ is the image of $\mathbb{R}$, so it is a connected set, and all of them contain $0$. So $\mathbb{R}^n$ is a connected space. In the same way, an open or closed ball of $\mathbb{R}^n$ with centre $c$ is the union of the segments from $c$ to its points. Each such segment lies in the ball, since the point $c + t (x - c)$ has distance $t \lVert x - c \rVert \le \lVert x - c \rVert$ from $c$. So each ball of $\mathbb{R}^n$ is a connected set.

## Closures

::: proposition prop:mcon-closure (Sets between a connected set and its closure)
Let $A$ be a connected set and let $A \subseteq B \subseteq \overline{A}$. Then $B$ is a connected set. In particular, $\overline{A}$ is a connected set.
:::

::: proof
Let $g \colon B \to \{ 0, 1 \}$ be continuous. If $A$ is empty, then so is $B$. Otherwise $g$ is constant on $A$, with a value $v$. Each $b \in B$ is in $\overline{A}$, so by @thm:mtop-closure-limits there is a sequence $(a_n)$ in $A$ with $a_n \to b$. Since $g$ is continuous, $g(b) = \lim g(a_n) = v$. So $g$ is constant on $B$.
:::

::: lean prop:mcon-closure
:::

Adding limit points to a connected set keeps it connected. The interval $(0, 1)$ gives the intervals $(0, 1]$, $[0, 1)$ and $[0, 1]$ in this way. A less tame case is the graph $G$ of $\sin(1/x)$ for $0 < x \le 1$. It is a connected set by @ex:mcon-images, and so is its closure. @sec:mcon-paths shows that this closure has two points that no continuous curve joins.

The interior of a connected set can fall apart. Two closed discs of the plane that touch at one point have a connected union, but the interior of the union is two open discs with no common point (@exr:mcon-closure-interior).

::: check chk:mcon-images
1. Show that the set $\{ (x, y) \in \mathbb{R}^2 : y = x^2 \} \cup \{ (x, 0) : x \in \mathbb{R} \}$ has no separation.
2. Compare $(0, 1) \cup (1, 2)$ with $(0, 1) \cup [1, 2)$. Which is connected? Use @prop:mcon-closure or @prop:mcon-unions for the one that is.
3. Show that a continuous map from a connected space to $\mathbb{Z}$ is constant.
:::
