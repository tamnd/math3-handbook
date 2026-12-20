---
title: Exercises
---

::: exercise exr:mcon-which-connected {level=1}
Which of these subsets of $\mathbb{R}^2$ are connected? Give a separation for each set that is not, and a reason for each set that is.

1. The hyperbola $\{ (x, y) : x^2 - y^2 = 1 \}$.
2. The closed unit disc together with the segment $\{ (x, 0) : 1 \le x \le 2 \}$.
3. The set $\{ (x, y) : y = 0 \text{ or } x \in \mathbb{Q} \}$.
4. The set $\{ (x, y) : xy \ge 0 \}$.
5. The plane without the $x$-axis.
:::

::: exercise exr:mcon-components-practice {level=1}
Find the components of these sets, and say which of the components are open in the set.

1. The set $\{ (x, y) \in \mathbb{R}^2 : xy \ne 0 \}$.
2. The set $\mathbb{Z} \times \mathbb{R}$ in $\mathbb{R}^2$.
3. The set $\{ 0 \} \cup \{ 1/n : n \ge 1 \}$ in $\mathbb{R}$.
4. The set $\{ x \in \mathbb{R} : \sin(1/x) > 0 \}$.
:::

::: exercise exr:mcon-annulus-path {level=1}
Let $A = \{ x \in \mathbb{R}^2 : 1 < \lVert x \rVert < 2 \}$.

1. Write down a path in $A$ from $(-\tfrac32, 0)$ to $(\tfrac32, 0)$.
2. Show that $A$ is path-connected: go along a ray to the circle of radius $\tfrac32$, then along the circle, then along a ray.
3. Show that $A$ without the segment $\{ (x, 0) : 1 < x < 2 \}$ is still connected, and that $A$ without this segment and the segment $\{ (x, 0) : -2 < x < -1 \}$ is not.
:::

::: exercise exr:mcon-closure-interior {level=2}
1. Prove @prop:mcon-closure again, with separations. Let $U$ and $V$ be open sets that split $B$. Show that $A$ lies in one of them, say $U$, and that $V$ then contains no point of $\overline{A}$.
2. Two closed discs of radius $1$ in $\mathbb{R}^2$ have the centres $(-1, 0)$ and $(1, 0)$. Show that their union is connected and that its interior is not.
3. Show that the boundary of a connected set need not be connected.
4. Show that the interior of a connected subset of $\mathbb{R}$ is connected.
:::

::: exercise exr:mcon-countable {level=2}
Let $X$ be a connected metric space with two points $p \ne q$.

1. Show that the function $f(x) = d(x, p)$ takes each value in $[0, d(p, q)]$.
2. Deduce that $X$ is uncountable.
3. Deduce that each countable metric space is totally disconnected.
:::

::: exercise exr:mcon-sphere {level=2}
Let $n \ge 2$ and let $S = \{ x \in \mathbb{R}^n : \lVert x \rVert = 1 \}$ be the unit sphere.

1. Show that $x \mapsto x / \lVert x \rVert$ maps $\mathbb{R}^n \setminus \{ 0 \}$ onto $S$, and deduce from @ex:mcon-line-plane and its last sentence that $S$ is connected.
2. Let $N = (0, \dots, 0, 1)$. Show that the map $\sigma(x) = (x_1, \dots, x_{n-1}) / (1 - x_n)$ is a homeomorphism from $S \setminus \{ N \}$ onto $\mathbb{R}^{n-1}$. Its inverse sends $u$ to $\big( 2u, \lVert u \rVert^2 - 1 \big) / (\lVert u \rVert^2 + 1)$.
3. Deduce that $S$ has no cut point, and that $S \setminus \{ p \}$ is not homeomorphic to $\mathbb{R}$ when $n \ge 3$.
:::

::: exercise exr:mcon-product {level=2}
Let $X$ and $Y$ be connected, and give $X \times Y$ the product metric $d_1$ of @def:ms-product-metric.

1. Show that $X \times \{ y \}$ and $\{ x \} \times Y$ are connected for each $x \in X$ and $y \in Y$.
2. Fix $y_0 \in Y$. Show that the set $T_x = (X \times \{ y_0 \}) \cup (\{ x \} \times Y)$ is connected, and that the union of the sets $T_x$ is $X \times Y$. Deduce that $X \times Y$ is connected.
3. Show that if $X \times Y$ is connected and not empty, then $X$ and $Y$ are connected.
4. Give a second proof that $\mathbb{R}^n$ is connected.
:::

::: exercise exr:mcon-discrete-values {level=2}
Let $X$ be a connected metric space.

1. Call $f \colon X \to \mathbb{R}$ locally constant when each point has a ball on which $f$ is constant. Show that a locally constant function on $X$ is constant.
2. Let $f, g \colon X \to \mathbb{R}$ be continuous with $f^2 = g^2$, and let $g$ have no zero. Show that $f = g$ or $f = -g$.
3. Find continuous $f, g \colon \mathbb{R} \to \mathbb{R}$ with $f^2 = g^2$ for which neither $f = g$ nor $f = -g$.
:::

::: exercise exr:mcon-lean {level=2 lean=true}
State these facts in Lean 4 with Mathlib, and prove each with a lemma of the library. Mathlib calls a set preconnected when it has no separation, and connected when it is also not empty.

1. The image of $[a, b]$ under a continuous $f \colon \mathbb{R} \to \mathbb{R}$ is preconnected (`IsPreconnected`).
2. The intermediate value theorem of @cor:mcon-ivt on a preconnected space.
3. A path-connected set is connected (@thm:mcon-path-connected).
:::

::: lean exr:mcon-lean
:::

::: exercise exr:mcon-comb {level=3}
Let $K = ([0, 1] \times \{ 0 \}) \cup \bigcup_{n \ge 1} (\{ 1/n \} \times [0, 1])$, a comb with a base and teeth, and let $C = K \cup \{ (0, 1) \}$.

1. Show that $K$ is path-connected, and that $C$ is connected.
2. Let $\gamma$ be a path in $C$ with $\gamma(0) = (0, 1)$, and let $T = \{ t : \gamma(t) = (0, 1) \}$. Show that $T$ is closed.
3. Let $t_0 \in T$. Take $\delta > 0$ such that $\gamma(t)$ lies in the ball of radius $\tfrac12$ about $(0, 1)$ when $\lvert t - t_0 \rvert < \delta$. Show that the first coordinate of $\gamma$ is constant near $t_0$, with @prop:mcon-constant. Deduce that $T$ is open in $[0, 1]$.
4. Deduce that $C$ is not path-connected.
:::

::: exercise exr:mcon-injections {level=3}
1. Show that there is no continuous injection from the circle $S$ into $\mathbb{R}$. Use @thm:mcont-compact-bijection and @ex:mcon-intervals-circle.
2. Show that there is no continuous injection from $\mathbb{R}^2$ into $\mathbb{R}$.
3. Let $I$ be an interval and $f \colon I \to \mathbb{R}$ a continuous injection. Show that $f$ is strictly monotone. If it is not, there are $p < q$ in $I$ with $f(p) > f(q)$ and $r < s$ in $I$ with $f(r) < f(s)$. Apply @cor:mcon-ivt to $f(y(t)) - f(x(t))$ on $[0, 1]$, with $x(t) = (1 - t) p + t r$ and $y(t) = (1 - t) q + t s$.
:::

::: exercise exr:mcon-letters {level=3}
Draw the capital letters with straight strokes and round arcs and without serifs, as in @fig:mcon-letters. In K the two slanted strokes meet the upright stroke at one point.

1. Show that C, I, L, M, N, S, U, V, W and Z are homeomorphic to $[0, 1]$.
2. Show that E, F, T and Y are homeomorphic to each other, and not to the letters of part 1.
3. Show that K and X are homeomorphic.
4. Show that D and O are homeomorphic, and that H is not homeomorphic to any letter named above.
:::

::: exercise exr:mcon-countable-complement {level=3}
Let $A \subseteq \mathbb{R}^2$ be countable.

1. Let $x, y \notin A$ with $x \ne y$, and let $L$ be the line of points at equal distance from $x$ and $y$. For $z \in L$, let $P_z$ be the polygonal path from $x$ to $z$ to $y$. Show that each $a \in A$ lies on $P_z$ for at most two points $z$.
2. Deduce that $\mathbb{R}^2 \setminus A$ is path-connected.
3. Deduce that $\mathbb{R}^2 \setminus \mathbb{Q}^2$ is connected, while $\mathbb{R} \setminus \mathbb{Q}$ is totally disconnected.
:::

::: exercise exr:mcon-epsilon-chains {level=3}
Let $K$ be a compact metric space.

1. Suppose that for each $\varepsilon > 0$ any two points of $K$ are joined by an ε-chain. Show that $K$ is connected. If $(U, V)$ is a separation, show that $U$ and $V$ are compact, and use part 3 of @cor:mcont-nearest-point.
2. With @prop:mcon-epsilon-chain, deduce that $K$ is connected exactly when any two of its points are joined by an ε-chain for each $\varepsilon > 0$.
3. Show by $\mathbb{Q} \cap [0, 1]$ that part 1 fails without compactness.
4. Show that the Cantor set has two points that no ε-chain joins for $\varepsilon = \tfrac13$.
:::

::: exercise exr:mcon-sierpinski {level=4 source=sierpinski1918}
Sierpiński proved in 1918 that a compact connected metric space is not a union of countably many disjoint nonempty closed sets, when there are at least two of them. This exercise proves it for $[0, 1]$. Suppose that $[0, 1] = \bigcup_{k \ge 1} F_k$, with closed sets $F_k$ that are disjoint, and that at least two of them are not empty.

1. Show that there is nothing more to prove when only finitely many $F_k$ are not empty.
2. Let $a < b$ lie in different sets of the family, and let $k \ge 1$. Show that there are $a' < b'$ in $[a, b]$, in different sets of the family, with $[a', b'] \cap F_k = \emptyset$. If $a \notin F_k$ and $F_k$ meets $[a, b]$, let $c$ be the least point of $F_k \cap [a, b]$, let $a \in F_i$, and let $a'$ be the largest point of $F_i \cap [a, c]$. Take $b'$ in $(a', c)$.
3. Apply part 2 with $k = 1, 2, 3, \dots$ in turn, and use @prop:reals-nested-intervals to find a point of $[0, 1]$ in no $F_k$.
4. Show that the result holds for $\mathbb{R}$ and fails for $\mathbb{Q}$.
:::

::: exercise exr:mcon-epsilon-components-compute {level=2 compute=true}
1. Write a program for @alg:mcon-epsilon-chains. Check it on the $2^{11}$ ends of the intervals of step $10$ of the Cantor construction, where the count is $2^j$ for $3^{-(j+1)} < \varepsilon \le 3^{-j}$ and $j < 10$.
2. Take two circles of radius $1$ with the centres $(0, 0)$ and $(3, 0)$, and $100$ equally spaced points on each, starting at the angle $0$. Find the counts of ε-components for $\varepsilon = 0.5$ and $\varepsilon = 1.5$, and explain them.
3. Take $n$ random points of the unit square, for $n = 100, 1000$ and $10000$. Find the least $\varepsilon$ for which there is one ε-component. How does it change with $n$?
:::
