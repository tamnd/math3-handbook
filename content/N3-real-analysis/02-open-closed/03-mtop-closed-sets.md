---
title: Closed sets, limit points and isolated points
---

::: definition def:mtop-closed-set (Closed set)
A set $F \subseteq X$ is a **closed set** of $X$ when its complement $X \setminus F$ is open. We then also say that $F$ is **closed** in $X$.
:::

::: lean def:mtop-closed-set
:::

The interval $[a, b]$ is a closed set of $\mathbb{R}$, since its complement is the union of the open sets $(-\infty, a)$ and $(b, \infty)$. Each closed ball $\overline{B}(x, r)$ is a closed set. If $d(x, y) > r$, then the ball about $y$ of radius $s = d(x, y) - r$ misses $\overline{B}(x, r)$: a point $z$ with $d(y, z) < s$ has $d(x, z) \ge d(x, y) - d(y, z) > r$. The same argument works for $r = 0$, so each set $\{x\}$ with one point is closed.

Open and closed are not opposites. The interval $[0, 1)$ is neither open nor closed in $\mathbb{R}$. The sets $\emptyset$ and $X$ are both open and closed, and in the discrete metric each set is both, since its complement is open. Taking complements in @thm:mtop-open-set-algebra, with the rules of De Morgan (@prop:sets-de-morgan-families), gives the rules for closed sets.

::: corollary cor:mtop-closed-set-algebra (Intersections and unions of closed sets)
The sets $\emptyset$ and $X$ are closed. The intersection of any family of closed sets is closed, and the union of finitely many closed sets is closed.
:::

::: lean cor:mtop-closed-set-algebra
:::

Again "finitely" matters: the closed intervals $[1/n, 1]$ have the union $(0, 1]$, which misses its limit point $0$. Each finite set is closed, as a finite union of sets with one point.

## Closed sets and limits

The closed interval $[0, 1]$ keeps the limits of its sequences, and this is the property that the definition by complements captures.

::: theorem thm:mtop-closed-sequential (Closed sets keep their limits)
A set $F \subseteq X$ is closed exactly when it has this property: if $x_n \in F$ for each $n$ and $x_n \to x$ in $X$, then $x \in F$.
:::

::: proof
Let $F$ be closed, and let $x_n \in F$ with $x_n \to x$. Suppose $x \notin F$. The complement of $F$ is open, so some ball $B(x, r)$ misses $F$. But $x_n \in B(x, r)$ for large $n$, and $x_n \in F$. This is a contradiction, so $x \in F$.

Conversely, let $F$ have the property, and let $x \notin F$. We show that some ball about $x$ misses $F$. If not, each ball $B(x, 1/n)$ contains a point $x_n$ of $F$. Then $d(x_n, x) < 1/n$, so $x_n \to x$, and the property gives $x \in F$, a contradiction. So the complement of $F$ is open, and $F$ is closed.
:::

::: lean thm:mtop-closed-sequential
:::

The theorem turns a question about all points of the complement into a question about sequences, and the second form is often easier to check (@fig:mtop-closed-limit). The answer to the question whether a set is closed can depend on the metric, as the next example shows.

::: figure fig:mtop-closed-limit {fig=n3-mtop-closed-limit width=0.55}
A closed set $F$ of the plane, with its edge drawn solid since it belongs to $F$. A sequence $x_n$ in $F$ converges to the point $x$ of the edge, and $x$ lies in $F$. A point $y$ outside $F$ has a ball about it that misses $F$.
:::

::: example ex:mtop-closed-depends (A set closed for one metric and not for another)
Let $F$ be the set of the continuous functions $f$ on $[0, 1]$ with $f(0) = 0$. With the uniform distance $d_\infty$, the set $F$ is a closed set. If $f_n \in F$ and $d_\infty(f_n, f) \to 0$, then $|f(0)| = |f(0) - f_n(0)| \le d_\infty(f_n, f) \to 0$, so $f(0) = 0$. With the $L^1$ distance $d_1$ of @prop:ms-l1-distance, the set $F$ is not closed. The functions $f_n(x) = \min(nx, 1)$ lie in $F$, and the constant $1$ does not. The area between their graphs is a triangle, so $d_1(f_n, 1) = \tfrac{1}{2n} \to 0$.
:::

## Limit points and isolated points

::: definition def:mtop-limit-point (Limit point)
Let $A \subseteq X$. A point $x \in X$ is a **limit point** of $A$ when each ball $B(x, r)$ contains a point of $A$ other than $x$.
:::

::: lean def:mtop-limit-point
:::

::: definition def:mtop-isolated-point (Isolated point)
A point $a \in A$ is an **isolated point** of $A$ when some ball $B(a, r)$ contains no point of $A$ other than $a$.
:::

::: lean def:mtop-isolated-point
:::

A limit point of $A$ need not lie in $A$, and a point of $A$ is either a limit point of $A$ or an isolated point of $A$. In $\mathbb{R}$, each point of $[0, 1]$ is a limit point of $(0, 1)$. Each point of $\mathbb{Z}$ is an isolated point of $\mathbb{Z}$, and $\mathbb{Z}$ has no limit points. Each real number is a limit point of $\mathbb{Q}$. In the discrete metric no set has a limit point.

::: example ex:mtop-limit-isolated (Limit points and isolated points of one set)
Let $A = [0, 1) \cup \{2\} \cup \{ 4 - \tfrac1n : n \ge 1 \}$ in $\mathbb{R}$. The limit points of $A$ are the points of $[0, 1]$ and the point $4$. The isolated points of $A$ are $2$ and the points $3, 3\tfrac12, 3\tfrac23, \dots$ (@fig:mtop-limit-isolated). The point $1$ and the point $4$ are limit points that do not lie in $A$.
:::

::: figure fig:mtop-limit-isolated {fig=n3-mtop-limit-isolated width=0.85}
The set $A = [0, 1) \cup \{2\} \cup \{ 4 - 1/n : n \ge 1 \}$ on the line. Its limit points are the points of $[0, 1]$ and the point $4$, drawn below the line. Its isolated points, drawn as filled dots, are $2$ and the points $4 - 1/n$, which crowd towards $4$.
:::

::: proposition prop:mtop-limit-point-sequence (Limit points by sequences)
For $A \subseteq X$ and $x \in X$ these are equivalent:

1. $x$ is a limit point of $A$;
2. there is a sequence of points of $A \setminus \{x\}$ that converges to $x$;
3. each ball about $x$ contains infinitely many points of $A$.
:::

::: proof
From 1 to 2: choose $a_n \in A \cap B(x, 1/n)$ with $a_n \ne x$; then $a_n \to x$. From 2 to 3: let $a_n \to x$ with $a_n \in A \setminus \{x\}$, and let $r > 0$. If $B(x, r)$ contained only finitely many points of $A$, the positive numbers $d(a_n, x)$ would take only finitely many values, and they could not tend to 0. From 3 to 1: a ball with infinitely many points of $A$ has one other than $x$.
:::

::: lean prop:mtop-limit-point-sequence
:::

By @thm:mtop-closed-sequential and part 2, a closed set contains all its limit points. Conversely, a set $F$ that contains its limit points is closed: if $x_n \in F$ and $x_n \to x$, then either $x_n = x$ for some $n$, or $x$ is a limit point of $F$ by part 2. In both cases $x \in F$. So a set is closed exactly when it contains all its limit points. This was the first definition of a closed set, by Cantor in 1884, for sets of numbers.

::: check chk:mtop-closed-sets
1. Which of the sets $\mathbb{Z}$, $\{1/n : n \ge 1\}$ and $\{0\} \cup \{1/n : n \ge 1\}$ are closed in $\mathbb{R}$? Find the limit points of each.
2. Show that the unit circle $\{ x \in \mathbb{R}^2 : x_1^2 + x_2^2 = 1 \}$ is closed in the plane, with sequences.
3. In $\ell^\infty$, show that the set of the sequences with $x_k \ge 0$ for each $k$ is closed.
:::
