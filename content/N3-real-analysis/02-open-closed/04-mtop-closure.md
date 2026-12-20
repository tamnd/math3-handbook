---
title: Interior, closure and boundary
---

Each set lies between an open set and a closed set. The largest open set inside it is its interior, and the smallest closed set around it is its closure. N2 defined these sets in $\mathbb{R}^n$ with balls, and the same definitions work in each metric space.

::: definition def:mtop-interior (Interior)
Let $A \subseteq X$. A point $x$ is an interior point of $A$ when some ball $B(x, r)$ lies inside $A$. The set of the interior points of $A$ is the **interior** of $A$, written $\operatorname{int} A$.
:::

::: lean def:mtop-interior
:::

::: definition def:mtop-closure (Closure)
Let $A \subseteq X$. The **closure** of $A$ is the set $\overline{A}$ of the points $x \in X$ with $d(x, A) = 0$. In other words, $x \in \overline{A}$ when each ball $B(x, r)$ contains a point of $A$.
:::

::: lean def:mtop-closure
:::

::: definition def:mtop-boundary (Boundary)
The **boundary** of $A \subseteq X$ is the set $\partial A = \overline{A} \setminus \operatorname{int} A$. A point $x$ lies in $\partial A$ when each ball about $x$ contains a point of $A$ and a point of $X \setminus A$.
:::

::: lean def:mtop-boundary
:::

The two forms of the closure agree, since $d(x, A) = \inf_{a \in A} d(x, a)$ is 0 exactly when there are points of $A$ as near to $x$ as we like (@def:ms-distance-to-set). The two forms of the boundary agree, since $x \notin \operatorname{int} A$ means that each ball about $x$ meets $X \setminus A$. For one set of the plane, @fig:mtop-interior-closure-boundary draws the three sets.

::: figure fig:mtop-interior-closure-boundary {fig=n3-mtop-interior-closure-boundary width=1}
One set $A$ of the plane and the three sets made from it. First, $A$: a region with its upper edge in $A$ (solid) and its lower edge outside $A$ (dashed), and a row of points of $A$ that tend to a point $p$ outside $A$. Second, the interior, the open region inside the edge. Third, the closure, the region with all of its edge, the row of points and $p$. Fourth, the boundary, the whole edge, the row of points and $p$.
:::

::: theorem thm:mtop-closure-limits (Closure, interior and limits)
Let $A \subseteq X$.

1. The closure $\overline{A}$ is the set of the limits of the convergent sequences of points of $A$. It is also the union of $A$ and its limit points.
2. The closure $\overline{A}$ is closed, and it lies inside each closed set that contains $A$. So $A$ is closed exactly when $A = \overline{A}$.
3. The interior $\operatorname{int} A$ is open, and it contains each open set that lies inside $A$. So $A$ is open exactly when $A = \operatorname{int} A$.
4. The complement of the closure is the interior of the complement: $X \setminus \overline{A} = \operatorname{int} (X \setminus A)$.
:::

::: proof
For part 1, if $x \in \overline{A}$, choose $a_n \in A$ with $d(a_n, x) < 1/n$; then $a_n \to x$. Conversely, if $a_n \in A$ and $a_n \to x$, each ball about $x$ contains some $a_n$, so $x \in \overline{A}$. A point of $\overline{A}$ either lies in $A$, or each ball about it contains a point of $A$ other than itself, and then it is a limit point.

Part 4 follows from the definitions. A point $x$ is not in $\overline{A}$ exactly when some ball about $x$ misses $A$, that is, lies in $X \setminus A$.

For part 3, let $x \in \operatorname{int} A$, with $B(x, r) \subseteq A$. Each point $y$ of $B(x, r)$ has a ball $B(y, s)$ inside $B(x, r)$ by @prop:mtop-ball-open, so $y$ is an interior point of $A$. Thus $B(x, r) \subseteq \operatorname{int} A$, and $\operatorname{int} A$ is open. If $U \subseteq A$ is open, each point of $U$ has a ball inside $U$, so inside $A$, and $U \subseteq \operatorname{int} A$.

Part 2 follows from parts 3 and 4 by complements. The set $\overline{A}$ is the complement of the open set $\operatorname{int}(X \setminus A)$, so it is closed. If $F \supseteq A$ is closed, then $X \setminus F$ is an open set inside $X \setminus A$, so it lies in $\operatorname{int}(X \setminus A) = X \setminus \overline{A}$, and $\overline{A} \subseteq F$.
:::

::: lean thm:mtop-closure-limits
:::

By part 2 the closure of $A$ is the intersection of all the closed sets that contain $A$, and by part 3 the interior is the union of all the open sets inside $A$. The boundary $\partial A = \overline{A} \cap \overline{X \setminus A}$ is closed, as an intersection of two closed sets.

::: example ex:mtop-closure-examples (Interiors, closures and boundaries)
1. In $\mathbb{R}$, the set $A = [0, 1)$ has interior $(0, 1)$, closure $[0, 1]$ and boundary $\{0, 1\}$.
2. In $\mathbb{R}$, the set $\mathbb{Q}$ has empty interior, since each interval contains irrational numbers, and closure $\mathbb{R}$, since each interval contains rational numbers. Its boundary is all of $\mathbb{R}$.
3. In $\mathbb{R}^2$, the set $A = \{ (x, y) : y > 0 \} \cup \{ (0, -1) \}$ has interior the open upper half plane, closure the closed upper half plane together with $(0, -1)$, and boundary the $x$ axis together with $(0, -1)$.
4. In $C[0, 1]$ with $d_\infty$, the set $F$ of @ex:mtop-closed-depends is closed and has empty interior. Each ball about $f \in F$ contains $f + \tfrac{r}{2}$, which is not in $F$.
:::

## The closure of a ball

In $\mathbb{R}^n$ the closure of the open ball $B(x, r)$ is the closed ball $\overline{B}(x, r)$. This explains the notation, but in a general metric space it can fail. The closure of an open ball always lies inside the closed ball of the same radius, since the closed ball is a closed set that contains the open ball (part 2). The two sets can differ.

::: example ex:mtop-discrete-closure (A ball whose closure is not the closed ball)
Let $X$ have the discrete metric and at least two points. The open ball $B(x, 1)$ is $\{x\}$, and it is closed, so its closure is $\{x\}$. The closed ball $\overline{B}(x, 1)$ is all of $X$ (@ex:ms-ball-gallery). For a second example, let $X = [0, 1] \cup \{2\}$ with the distance of $\mathbb{R}$. The ball $B(1, 1)$ is $(0, 1]$, its closure is $[0, 1]$, and the closed ball $\overline{B}(1, 1)$ is $[0, 1] \cup \{2\}$ (@fig:mtop-discrete-closure).
:::

::: figure fig:mtop-discrete-closure {fig=n3-mtop-discrete-closure width=0.85}
Left: a set $X$ of five points with the discrete metric. The open ball of radius 1 about $x$ is $\{x\}$, and so is its closure, while the closed ball of radius 1 is all of $X$. Right: the space $X = [0, 1] \cup \{2\}$. The closure of $B(1, 1)$ is $[0, 1]$, and the closed ball $\overline{B}(1, 1)$ also contains the point $2$.
:::

So we write $\overline{B(x, r)}$ for the closure of an open ball and $\overline{B}(x, r)$ for the closed ball, and the two can differ. In a normed space, such as $\mathbb{R}^n$, $\ell^\infty$ or $C[a, b]$, they agree. If $d(x, y) = r$, the points $y_t = x + t(y - x)$ with $0 < t < 1$ lie in $B(x, r)$ and tend to $y$ as $t \to 1$.

::: check chk:mtop-closure
1. Find the interior, the closure and the boundary of $\{1/n : n \ge 1\}$ in $\mathbb{R}$.
2. Find the interior, the closure and the boundary of the set $\{ (x, y) : 0 < x^2 + y^2 \le 1 \}$ in the plane.
3. Show that $\overline{A \cup B} = \overline{A} \cup \overline{B}$ for subsets $A$ and $B$ of $X$.
:::
