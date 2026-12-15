---
title: Solutions
---

## Check yourself

::: answer chk:mcon-connected
1. The set is $(-\infty, -1) \cup (1, \infty)$. The open sets $(-\infty, 0)$ and $(0, \infty)$ split it.
2. The open sets $(\tfrac34, 2)$ and $(-\infty, \tfrac34)$ split $\{ 1/n : n \ge 1 \}$: the first contains $1$ and the second contains the other points. The same two sets split the set with $0$ added, so it is not connected either.
3. No. Let $A = \{ 0, 2 \}$, $U = (-1, \tfrac32)$ and $V = (\tfrac12, 3)$. These open sets split $A$, and they meet in $(\tfrac12, \tfrac32)$, which contains no point of $A$.
:::

::: answer chk:mcon-intervals
1. The set $\{ 0 \}$ is an interval, so it is connected. The other three are not intervals, so they are not connected. For example, $(-\infty, 0)$ and $(0, \infty)$ split $\mathbb{R} \setminus \mathbb{Q}$.
2. The points $a$ and $b$ lie in the interval $I$, so $[a, b] \subseteq I$, and $a \le s \le b$.
3. The interval $[0, 1]$ is connected by @thm:mcon-intervals, and $0$ lies between $f(0) = -1$ and $f(1) = 1$.
:::

::: answer chk:mcon-images
1. The parabola is the image of $\mathbb{R}$ under $x \mapsto (x, x^2)$, and the axis is the image under $x \mapsto (x, 0)$. Both are connected by @thm:mcon-image, and they share the point $(0, 0)$. So the union is connected by @prop:mcon-unions.
2. The set $(0, 1) \cup (1, 2)$ is not connected: $(-\infty, 1)$ and $(1, \infty)$ split it. The set $(0, 1) \cup [1, 2)$ is connected. The set $(0, 1]$ is connected by @prop:mcon-closure, and it shares the point $1$ with $[1, 2)$.
3. The image is a connected subset of $\mathbb{R}$, so an interval. If it contained two integers $m < n$, it would contain $m + \tfrac12$, which is not an integer. So the image is one point.
:::

::: answer chk:mcon-components
1. The set is $\mathbb{R}$ without the points $k\pi$, $k \in \mathbb{Z}$. Its components are the open intervals $(k\pi, (k+1)\pi)$.
2. The components of $\mathbb{Z}$ are its points. The components of $\mathbb{R} \setminus \mathbb{Z}$ are the intervals $(k, k + 1)$.
3. The gaps between neighbours are $1$, $2$ and $4$, and on the line a chain may use neighbours. For $\varepsilon = 1.5$ the classes are $\{ 0, 1 \}$, $\{ 3 \}$ and $\{ 7 \}$. For $\varepsilon = 2.5$ they are $\{ 0, 1, 3 \}$ and $\{ 7 \}$. For $\varepsilon = 5$ there is one class.
:::

::: answer chk:mcon-paths
1. Join each point to $(-1, 0)$. A point $(x, y)$ with $y > 0$ is joined by a segment, all of whose points other than $(-1, 0)$ have a positive second coordinate. The case $y < 0$ is the same. A point $(x, 0)$ with $x < 0$ is joined by a segment of the negative axis.
2. The set $\mathbb{Q}^2$ is not path-connected. For a path $\gamma = (x, y)$ in it, the image of $x$ is an interval of $\mathbb{R}$ inside $\mathbb{Q}$, so it is a point, and the same holds for $y$. So each path is constant. The second set is path-connected. Each of its points lies on a line $\{ q \} \times \mathbb{R}$ or $\mathbb{R} \times \{ q \}$ with $q$ rational. Such a line meets one of the two axes, and the axes meet at $(0, 0)$.
3. The set $\gamma^{-1}(J)$ is closed and not empty, so it contains its supremum $t_0$.
:::

::: answer chk:mcon-uses
1. Each point of L other than its two ends is a cut point, the corner included. In E only the point where the middle stroke meets the upright stroke leaves three components.
2. The map that sends $t \in (-1, 0)$ to $(0, -t)$ and $t \in [0, 1)$ to $(t, 0)$ is a homeomorphism from $(-1, 1)$ onto $L$, and $(-1, 1)$ is homeomorphic to $(0, 1)$. So $L$ is homeomorphic to $(0, 1)$. Each point of $L$ is a cut point, while $0$ is not a cut point of $[0, 1)$. So $L$ is not homeomorphic to $[0, 1)$, by @prop:mcon-cut-points.
3. Neither does. The map $x \mapsto x/2$ of $(0, 1)$ has no fixed point, and neither has the map $x \mapsto x + 1$ of $\mathbb{R}$.
:::

## Exercises

::: solution exr:mcon-which-connected
1. Not connected. On the hyperbola $x^2 = 1 + y^2 \ge 1$, so $x \ne 0$, and the half planes $x > 0$ and $x < 0$ split it.
2. Connected. The disc and the segment are connected by @sec:mcon-images, and they share the point $(1, 0)$.
3. Connected. The $x$-axis is connected, and each line $\{ q \} \times \mathbb{R}$ with $q \in \mathbb{Q}$ is connected and meets it. Part 2 of @prop:mcon-unions applies.
4. Connected. The set is the union of the closed quadrants $[0, \infty)^2$ and $(-\infty, 0]^2$. Each contains the segment between any two of its points, so it is path-connected and connected. They share the point $(0, 0)$.
5. Not connected. The half planes $y > 0$ and $y < 0$ split it.
:::

::: solution exr:mcon-components-practice
1. The four open quadrants. Each quadrant $Q$ is connected, since it contains the segment between any two of its points. Each $Q$ is open, and so is the union of the other three, so $Q$ is open and closed in the set. A connected set that meets $Q$ lies in $Q$. So the components are the quadrants, and they are open.
2. The lines $\{ k \} \times \mathbb{R}$. Each is connected, and each is the intersection of the set with the open strip $(k - \tfrac12, k + \tfrac12) \times \mathbb{R}$, so it is open and closed in the set. The components are the lines, and they are open.
3. The single points, since the set is countable (@exr:mcon-countable), or since a connected subset of it is an interval. The points $1/n$ are isolated, so their components are open. The component $\{ 0 \}$ is not open.
4. The set is open in $\mathbb{R}$, so by @ex:mcon-open-line its components are open intervals. For $x > 0$ the condition says $1/x \in (2k\pi, (2k+1)\pi)$ for some $k \ge 0$. This gives $(1/\pi, \infty)$ and the intervals $\big( 1/((2k+1)\pi), 1/(2k\pi) \big)$ for $k \ge 1$. For $x < 0$ it gives the intervals $\big( -1/((2j-1)\pi), -1/(2j\pi) \big)$ for $j \ge 1$.
:::

::: solution exr:mcon-annulus-path
1. The path $\gamma(t) = \tfrac32 \big( \cos(\pi(1 - t)), \sin(\pi(1 - t)) \big)$ runs along the upper half of the circle of radius $\tfrac32$.
2. For $x \in A$, the segment from $x$ to $\tfrac32 x / \lVert x \rVert$ lies on a ray, and its points have norms between $\lVert x \rVert$ and $\tfrac32$, so it lies in $A$. Two points of the circle of radius $\tfrac32$ are joined by an arc of it. Three paths one after the other join any two points of $A$.
3. Without the first segment, $A$ is the image of the set $(1, 2) \times (0, 2\pi)$ under $(r, \theta) \mapsto (r \cos \theta, r \sin \theta)$. That set contains the segment between any two of its points, so it is connected, and so is its image. Without both segments, the half planes $y > 0$ and $y < 0$ split the set, since all points of $A$ on the $x$-axis are removed.
:::

::: solution exr:mcon-closure-interior
1. The sets $U$ and $V$ do not split $A$, so $A$ lies in one of them, say $U$. Then $A \cap V = \emptyset$, since $A \subseteq B$ and no point of $B$ is in both sets. Take $b \in B \cap V$. Since $V$ is open, a ball about $b$ lies in $V$, and since $b \in \overline{A}$, this ball meets $A$. This contradicts $A \cap V = \emptyset$.
2. The discs are connected and share the point $(0, 0)$, so their union is connected. The point $(0, 0)$ is not interior: the points $(0, y)$ with $y \ne 0$ are at distance $\sqrt{1 + y^2} > 1$ from both centres. So the interior is the union of the two open discs, which are disjoint and open, and they split it.
3. The interval $[0, 1]$ is connected, and its boundary $\{ 0, 1 \}$ is not.
4. A connected subset of $\mathbb{R}$ is an interval. The interior of an interval with ends $a < b$ is $(a, b)$, with the convention for infinite ends, and the interior of a point is empty. Both are connected.
:::

::: solution exr:mcon-countable
1. The function $f$ is continuous, so $f(X)$ is connected by @thm:mcon-image, and it is an interval by @thm:mcon-intervals. It contains $f(p) = 0$ and $f(q) = d(p, q)$, so it contains $[0, d(p, q)]$.
2. A countable set has a countable image, and $[0, d(p, q)]$ is uncountable.
3. A component with two points would be a countable connected space with two points.
:::

::: solution exr:mcon-sphere
1. The map is continuous, and it fixes each point of $S$, so it maps $\mathbb{R}^n \setminus \{ 0 \}$ onto $S$. For $n \ge 2$ the space $\mathbb{R}^n \setminus \{ 0 \}$ is connected by @ex:mcon-line-plane, so $S$ is connected by @thm:mcon-image.
2. On $S \setminus \{ N \}$ we have $x_n < 1$, so $\sigma$ is continuous. Let $\tau(u)$ be the given map. A short computation gives $\lVert \tau(u) \rVert = 1$, and the last coordinate of $\tau(u)$ is less than $1$. Then $\sigma(\tau(u)) = u$, since $1 - (\lVert u \rVert^2 - 1)/(\lVert u \rVert^2 + 1) = 2/(\lVert u \rVert^2 + 1)$. Conversely, for $x \in S \setminus \{ N \}$ and $u = \sigma(x)$, the relation $\sum_{i < n} x_i^2 = 1 - x_n^2$ gives $\lVert u \rVert^2 + 1 = 2/(1 - x_n)$. From this $\tau(u) = x$. Both maps are continuous.
3. An orthogonal map of $\mathbb{R}^n$ that sends $p$ to $N$ maps $S$ onto $S$ and is an isometry. So $S \setminus \{ p \}$ is homeomorphic to $S \setminus \{ N \}$ and to $\mathbb{R}^{n-1}$, which is connected. So $S$ has no cut point. For $n \ge 3$, the space $\mathbb{R}^{n-1}$ has no cut point by @ex:mcon-line-plane, while each point of $\mathbb{R}$ is a cut point.
:::

::: solution exr:mcon-product
1. The map $x \mapsto (x, y)$ is an isometry from $X$ onto $X \times \{ y \}$, since $d_1((x, y), (x', y)) = d(x, x')$. So $X \times \{ y \}$ is connected by @thm:mcon-image, and the same holds for $\{ x \} \times Y$.
2. The two parts of $T_x$ are connected and share the point $(x, y_0)$, so $T_x$ is connected. If $X$ or $Y$ is empty, there is nothing to prove. Otherwise fix $x_0 \in X$. Each $T_x$ contains $(x_0, y_0)$, and $(x, y) \in T_x$. So $X \times Y$ is a union of connected sets with a common point.
3. The map $(x, y) \mapsto x$ is a Lipschitz map with the constant $1$, and it maps $X \times Y$ onto $X$ when $Y$ is not empty. So $X$ is connected, and in the same way $Y$ is.
4. By part 2 and induction, $\mathbb{R}^n = \mathbb{R}^{n-1} \times \mathbb{R}$ is connected for the product metric $d_1$. Since $d_2 \le d_1 \le \sqrt{n}\, d_2$, the identity is a homeomorphism between the two metrics, and connectedness is a topological property.
:::

::: solution exr:mcon-discrete-values
1. For each value $c$, the set $f^{-1}(\{ c \})$ contains a ball about each of its points, so it is open. Its complement is the union of the sets $f^{-1}(\{ c' \})$ with $c' \ne c$, so it is open too. For $c = f(x_0)$ the set is not empty, so it is $X$ by @prop:mcon-two-values.
2. The function $h = f/g$ is continuous and $h^2 = 1$, so it takes values in $\{ -1, 1 \}$. A continuous map from $X$ to a set of two points is constant, by @prop:mcon-two-values. So $h = 1$ or $h = -1$.
3. Take $f(x) = x$ and $g(x) = \lvert x \rvert$.
:::

::: solution exr:mcon-lean
In the second statement $a$ and $b$ are points of the space, and the claim says that each value between $f(a)$ and $f(b)$ is a value of $f$.

```lean
example (a b : ℝ) (f : ℝ → ℝ) (hf : Continuous f) :
    IsPreconnected (f '' Set.Icc a b) :=
  isPreconnected_Icc.image f hf.continuousOn

example {X : Type*} [TopologicalSpace X] [PreconnectedSpace X] (a b : X) {f : X → ℝ}
    (hf : Continuous f) : Set.Icc (f a) (f b) ⊆ Set.range f :=
  intermediate_value_univ a b hf

example {X : Type*} [TopologicalSpace X] {s : Set X} (h : IsPathConnected s) :
    IsConnected s :=
  h.isConnected
```
:::

::: solution exr:mcon-comb
1. The base and each tooth are segments, so they are path-connected. A point of a tooth is joined to the base along the tooth, so any two points of $K$ are joined by a path down one tooth, along the base and up another tooth. The point $(0, 1)$ is the limit of the points $(1/n, 1)$ of $K$, so $K \subseteq C \subseteq \overline{K}$, and $C$ is connected by @prop:mcon-closure.
2. The set $T$ is the preimage of the closed set $\{ (0, 1) \}$ under the continuous map $\gamma$.
3. The points of $C$ in the ball $B$ of radius $\tfrac12$ about $(0, 1)$ are $(0, 1)$ and points $(1/n, y)$ with $y > \tfrac12$, since the base is at distance at least $1$. So on the interval $(t_0 - \delta, t_0 + \delta) \cap [0, 1]$ the first coordinate of $\gamma$ takes values in $\{ 0 \} \cup \{ 1/n : n \ge 1 \}$. This set is countable, so it is totally disconnected by @exr:mcon-countable. By @prop:mcon-constant the first coordinate is constant there, and equal to $0$. The only point of $C \cap B$ with first coordinate $0$ is $(0, 1)$. So $\gamma(t) = (0, 1)$ near $t_0$, and $T$ is open in $[0, 1]$.
4. The set $T$ contains $0$, and it is open and closed in the connected space $[0, 1]$. So $T = [0, 1]$, and $\gamma$ is constant. No path joins $(0, 1)$ to another point of $C$.
:::

::: solution exr:mcon-injections
1. Let $f \colon S \to \mathbb{R}$ be a continuous injection. The circle is compact, so $f$ is a homeomorphism onto $f(S)$ by @thm:mcont-compact-bijection. The set $f(S)$ is compact and connected, so it is an interval $[m, M]$, and $m < M$ since $f$ is injective. This contradicts @ex:mcon-intervals-circle.
2. A continuous injection from $\mathbb{R}^2$ into $\mathbb{R}$ would restrict to one from the circle.
3. The points $x(t)$ and $y(t)$ lie in $I$, and $x(t) < y(t)$ for all $t \in [0, 1]$, since $p < q$ and $r < s$. The function $h(t) = f(y(t)) - f(x(t))$ is continuous, with $h(0) = f(q) - f(p) < 0$ and $h(1) = f(s) - f(r) > 0$. By @cor:mcon-ivt there is a $t$ with $h(t) = 0$, so $f$ takes the same value at the two different points $x(t)$ and $y(t)$. This contradicts injectivity.
:::

::: solution exr:mcon-letters
1. Each of these letters is drawn by one stroke of the pen that does not meet itself. So it is the image of $[0, 1]$ by a continuous injection, made of segments and arcs put one after the other with @exr:mcont-pasting. By @thm:mcont-compact-bijection it is homeomorphic to $[0, 1]$.
2. Each of E, F, T and Y is the union of three arcs that meet only at one common end, the point where the middle stroke or the arms meet. In E the arcs are the middle stroke, the upper half of the upright stroke with the top stroke, and the lower half with the bottom stroke. Send each arc of one letter onto an arc of the other by a homeomorphism that keeps the common end. The pasted map is a continuous bijection between compact sets, so it is a homeomorphism. Removing the common end of T leaves three components, and no point of $[0, 1]$ does this, so T is not homeomorphic to the letters of part 1.
3. Both letters are the union of four arcs that meet only at one common end, and the argument of part 2 applies.
4. Both D and O are closed curves without crossings, so each is the image of the circle by a continuous injection, and both are homeomorphic to the circle. The letter H has two points whose removal leaves three components. The letters of part 2 have one such point, those of parts 1, 3 and 4 have none, so @prop:mcon-cut-points rules out each of them.
:::

::: solution exr:mcon-countable-complement
1. If $a$ lies on the segment from $x$ to $z$, then $a \ne x$, and $z$ lies on the line through $x$ and $a$. This line is not $L$, since $x \notin L$, so it meets $L$ in at most one point. The same holds for the segment from $z$ to $y$. So at most two points $z$ are bad for $a$.
2. The line $L$ is uncountable, and only countably many of its points are bad for some $a \in A$. For any other $z$ the path $P_z$ misses $A$ and joins $x$ to $y$ in $\mathbb{R}^2 \setminus A$.
3. The set $\mathbb{Q}^2$ is countable, so part 2 applies, and @thm:mcon-path-connected gives connectedness. A connected subset of $\mathbb{R} \setminus \mathbb{Q}$ with two points would be an interval of positive length, and it would contain rational numbers.
:::

::: solution exr:mcon-epsilon-chains
1. The sets $U$ and $V$ are closed in $K$, as complements of each other, so they are compact by @prop:cpt-closed-subset. By part 3 of @cor:mcont-nearest-point there is an $r > 0$ with $d(u, v) \ge r$ for $u \in U$ and $v \in V$. Take an $r$-chain from a point of $U$ to a point of $V$. Some step goes from a point of $U$ to a point of $V$, and its length is less than $r$, which is impossible.
2. One direction is part 1, and the other is @prop:mcon-epsilon-chain.
3. For rational $x < y$ and an integer $m > (y - x)/\varepsilon$, the points $x + k(y - x)/m$, $k = 0, \dots, m$, are rational and form an ε-chain. But $\mathbb{Q} \cap [0, 1]$ is not connected.
4. The Cantor set lies in $[0, \tfrac13] \cup [\tfrac23, 1]$. A chain from $0$ to $1$ has a step from a point at most $\tfrac13$ to a point at least $\tfrac23$. Its length is at least $\tfrac13$, so it is not a $\tfrac13$-chain.
:::

::: solution exr:mcon-sierpinski
1. Suppose that only $F_1, \dots, F_m$ are not empty, with $m \ge 2$. Then $F_1$ is closed, and its complement $F_2 \cup \dots \cup F_m$ is closed. So $F_1$ is open and closed in $[0, 1]$, it is not empty, and it is not all of $[0, 1]$. This contradicts @thm:mcon-intervals.
2. If $F_k$ does not meet $[a, b]$, take $a' = a$ and $b' = b$. Otherwise $a$ or $b$ is not in $F_k$, since they lie in different sets; by symmetry let $a \notin F_k$. The set $F_k \cap [a, b]$ is closed, bounded and not empty, so it has a least point $c$, and $c > a$. Let $a \in F_i$, with $i \ne k$. The set $F_i \cap [a, c]$ has a largest point $a'$, and $a' < c$ since $c \in F_k$. Take any $b' \in (a', c)$, and let $b' \in F_m$. Then $m \ne i$, since $a'$ is the largest point of $F_i$ in $[a, c]$. The interval $[a', b']$ lies in $[a, c)$, so it misses $F_k$.
3. Take $a_0 < b_0$ in two different sets, and let $J_0 = [a_0, b_0]$. Part 2 with $k = 1, 2, \dots$ gives nested closed intervals $J_k$ with $J_k \cap F_k = \emptyset$. By @prop:reals-nested-intervals some point $x$ lies in each $J_k$. Then $x$ is in no $F_k$, but $x \in [0, 1]$.
4. Parts 2 and 3 used only an interval $[a, b]$ with ends in different sets, so the same proof works for $\mathbb{R}$. The space $\mathbb{Q}$ is the union of the countably many closed sets $\{ q \}$, $q \in \mathbb{Q}$, so the result fails there. In the proof, the common point of the nested intervals need not be rational.
:::

::: solution exr:mcon-epsilon-components-compute
1. The package `examples/N3/components` does this. Its tests check the counts $2^j$ for $j = 0, \dots, 9$, with $\varepsilon$ slightly below $3^{-j}$ and slightly above $3^{-(j+1)}$. They also check that the union-find program agrees with the count of large gaps on $300$ random points of the line.
2. Neighbours on a circle are $2 \sin(\pi/100) \approx 0.063$ apart, and the two circles are $1$ apart, at the points $(1, 0)$ and $(2, 0)$. For $\varepsilon = 0.5$ each circle is one ε-component, and no step joins the circles, so there are $2$. For $\varepsilon = 1.5$ the step from $(1, 0)$ to $(2, 0)$ joins them, and there is $1$. The tests check both counts.
3. The least $\varepsilon$ is the length of the longest edge of a shortest tree through all the points. To find it, sort the pairs by distance and join classes in this order until one class remains. For three random samples of each size, the program found values from $0.13$ to $0.21$ for $n = 100$, from $0.050$ to $0.061$ for $n = 1000$, and from $0.018$ to $0.023$ for $n = 10000$. The typical spacing of $n$ points in the unit square is $1/\sqrt{n}$, and the largest gap shrinks a little more slowly. The values come close to $\sqrt{\log n / (\pi n)}$, which is $0.12$, $0.047$ and $0.017$.
:::
