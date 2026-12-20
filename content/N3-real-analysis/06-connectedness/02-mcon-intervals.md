---
title: The connected subsets of the line
---

N1 called a set $S \subseteq \mathbb{R}$ convex when $x < z < y$ with $x, y \in S$ always gives $z \in S$. It showed, after @cor:int-image-interval, that the nonempty sets with this property are exactly the intervals of @def:reals-interval. Here we find that these are also the connected sets.

::: theorem thm:mcon-intervals (The connected sets of the line)
A nonempty subset of $\mathbb{R}$ is connected exactly when it is an interval.
:::

::: proof
*Connected sets are intervals.* Let $A \subseteq \mathbb{R}$ be connected. Take $x, y \in A$ and $z$ with $x < z < y$. If $z \notin A$, then the open sets $(-\infty, z)$ and $(z, \infty)$ split $A$: they are disjoint, they cover $A$, and they contain $x$ and $y$. So $z \in A$, and $A$ is an interval.

*Intervals are connected.* Let $I$ be an interval, and suppose that $(U, V)$ is a separation of the subspace $I$. Take $a \in U$ and $b \in V$. If $b < a$, exchange the names of $U$ and $V$, so that $a < b$. Then $[a, b] \subseteq I$. Let
$$ S = \{ t \in [a, b] : [a, t] \subseteq U \} . $$
The set $S$ contains $a$ and is bounded above by $b$, so it has a supremum $s$ by @def:reals-supremum, and $a \le s \le b$. So $s \in I$, and $s$ lies in $U$ or in $V$. Since $U$ and $V$ are open in $I$, there is an $\varepsilon > 0$ such that the points of $[a, b]$ in $(s - \varepsilon, s + \varepsilon)$ all lie in the same set as $s$. @fig:mcon-supremum-proof shows the two cases.

*The case $s \in U$.* Then $s < b$, since $b \in V$. By @prop:reals-sup-approx there is a $t \in S$ with $t > s - \varepsilon$, and so $[a, t] \subseteq U$. The points of $[t, s']$, with $s' = \min(s + \varepsilon/2, b)$, lie in $(s - \varepsilon, s + \varepsilon)$, and so in $U$. So $[a, s'] \subseteq U$ and $s' \in S$. But $s' > s$, and $s$ is an upper bound of $S$.

*The case $s \in V$.* Then $s > a$, since $a \in U$. By @prop:reals-sup-approx there is a $t \in S$ with $s - \varepsilon < t \le s$. Since $t \in S$, the point $t$ lies in $U$. Since $t \in [a, b] \cap (s - \varepsilon, s + \varepsilon)$, it lies in $V$. But $U$ and $V$ are disjoint.

Both cases are impossible, so $I$ has no separation.
:::

::: lean thm:mcon-intervals
:::

::: figure fig:mcon-supremum-proof {fig=n3-mcon-supremum-proof width=0.85}
The two cases of the proof. The thick segment from $a$ to $s$ is the set $S$, which lies in $U$. Top: if $s \in U$, an interval about $s$ lies in $U$, and $S$ goes past $s$. Bottom: if $s \in V$, an interval about $s$ lies in $V$ and meets $S$.
:::

The proof used the completeness of $\mathbb{R}$ through the supremum. The same set $S$ in $\mathbb{Q}$ need not have a supremum in $\mathbb{Q}$, and @ex:mcon-not-connected found a separation of $\mathbb{Q}$ at $\sqrt 2$.

In particular $\mathbb{R}$ is connected. So the only subsets of $\mathbb{R}$ that are open and closed are $\emptyset$ and $\mathbb{R}$, by @prop:mcon-two-values. A single point is an interval $[a, a]$, and it is connected.

The intermediate value theorem now holds on each connected space. The proof uses only the definition, and no supremum.

::: corollary cor:mcon-ivt (Intermediate value theorem)
Let $X$ be a connected metric space and let $f \colon X \to \mathbb{R}$ be continuous. If $x, y \in X$ and $c$ lies between $f(x)$ and $f(y)$, then $f(z) = c$ for some $z \in X$.
:::

::: proof
Suppose that $f$ does not take the value $c$. The sets
$$ U = f^{-1}\big( (-\infty, c) \big) , \qquad V = f^{-1}\big( (c, \infty) \big) $$
are open by @thm:mcont-open-preimage, they are disjoint, and they cover $X$. One of them contains $x$ and the other contains $y$, unless $c = f(x)$ or $c = f(y)$, and then $c$ is a value of $f$. So $(U, V)$ is a separation of $X$, which is impossible.
:::

::: lean cor:mcon-ivt
:::

With $X = [a, b]$, which is connected by @thm:mcon-intervals, this is @thm:intermediate-value of N1. The work of the N1 proof is now in the theorem on intervals, and the corollary itself is a short argument with preimages.

The corollary fails without connectedness. On $X = \{ x \in \mathbb{Q} : 0 \le x \le 2 \}$ the continuous function $f(x) = x^2$ takes the values $0$ and $4$, but not the value $2$.

::: check chk:mcon-intervals
1. Which of these sets are connected: $\{ 0 \}$, $\mathbb{Q} \cap [0, 1]$, $[0, 1] \setminus \{ \tfrac12 \}$, $\mathbb{R} \setminus \mathbb{Q}$?
2. In the proof of @thm:mcon-intervals, why is $s$ a point of $I$?
3. Let $f \colon [0, 1] \to \mathbb{R}$ be continuous with $f(0) = -1$ and $f(1) = 1$. Use @cor:mcon-ivt to show that $f(x) = 0$ for some $x$.
:::
