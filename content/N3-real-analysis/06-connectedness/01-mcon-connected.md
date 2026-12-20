---
title: Separations and connected sets
---

A set splits into two pieces when we can put each piece in an open set of its own, with no point in both. This section turns that picture into a definition.

::: definition def:mcon-separation (Separation)
A **separation** of a metric space $X$ is a pair $(U, V)$ of open sets of $X$ that are disjoint and nonempty, with $U \cup V = X$.
:::

::: lean def:mcon-separation
:::

The two sets of a separation are complements of each other, so each of them is closed as well as open. So a separation is the same as a set $U$ that is open and closed, with $U \ne \emptyset$ and $U \ne X$, together with its complement $V = X \setminus U$.

::: definition def:mcon-connected (Connected set)
A metric space $X$ is **connected** when it has no separation. A subset $A$ of a metric space is a **connected set** when $A$ with the subspace metric is a connected space.
:::

::: lean def:mcon-connected
:::

The empty space is connected, and so is each space with one point. By @prop:mtop-relatively-open, the open sets of the subspace $A$ are the sets $A \cap U$ with $U$ open in $X$. So $A$ is not connected exactly when there are open sets $U$ and $V$ of $X$ with
$$ A \subseteq U \cup V , \qquad A \cap U \cap V = \emptyset , \qquad A \cap U \ne \emptyset , \qquad A \cap V \ne \emptyset . $$
The sets $U$ and $V$ may meet outside $A$. In @fig:mcon-opening they do not meet at all.

::: example ex:mcon-not-connected (Spaces that are not connected)
1. The set $A = [0, 1] \cup [2, 3]$ of $\mathbb{R}$ is not connected. The open sets $U = (-\infty, \tfrac32)$ and $V = (\tfrac32, \infty)$ split it.
2. The space $\mathbb{Q}$ is not connected. The sets $\{ x \in \mathbb{Q} : x < \sqrt 2 \}$ and $\{ x \in \mathbb{Q} : x > \sqrt 2 \}$ are open in $\mathbb{Q}$, disjoint and nonempty, and their union is $\mathbb{Q}$, since $\sqrt 2$ is irrational.
3. A space with the discrete metric and at least two points is not connected. Each set $U$ is open, since it contains the ball $B(x, 1) = \{ x \}$ about each of its points. So any point $x$ gives the separation $(\{ x \}, X \setminus \{ x \})$.
4. The hyperbola $H = \{ (x, y) \in \mathbb{R}^2 : xy = 1 \}$ is not connected. The open half planes $x > 0$ and $x < 0$ split it.
:::

In each example the space falls into two pieces with some room between them. The room can be as small as one missing point, as in $\mathbb{Q}$. In a space with an ultrametric, every ball is open and closed. So, as for $\mathbb{Q}$, no such space with two or more points is connected. @sec:mcon-components returns to this.

The next proposition gives two other forms of the definition. The second form, with maps to $\{ 0, 1 \}$, makes many proofs of this chapter short.

::: proposition prop:mcon-two-values (Connectedness by sets and by functions)
For a metric space $X$, the following are equivalent.

1. The space $X$ is connected.
2. The only subsets of $X$ that are both open and closed are $\emptyset$ and $X$.
3. Each continuous map $f \colon X \to \{ 0, 1 \}$ is constant. Here $\{ 0, 1 \}$ has the metric of $\mathbb{R}$.
:::

::: proof
*(1) and (2) agree.* A set $U \ne \emptyset, X$ that is open and closed gives the separation $(U, X \setminus U)$. Each separation $(U, V)$ gives such a set $U$.

*(2) implies (3).* The sets $\{ 0 \}$ and $\{ 1 \}$ are open in $\{ 0, 1 \}$, since the balls of radius $\tfrac12$ about the two points are the points themselves. So $f^{-1}(\{ 0 \})$ and $f^{-1}(\{ 1 \})$ are open by @thm:mcont-open-preimage, and they are complements of each other. So $f^{-1}(\{ 0 \})$ is open and closed. By (2) it is $X$ or $\emptyset$, and $f$ is constant.

*(3) implies (1).* Let $(U, V)$ be a separation. The map that is $0$ on $U$ and $1$ on $V$ is continuous, since the preimage of each subset of $\{ 0, 1 \}$ is one of the open sets $\emptyset$, $U$, $V$ and $X$. It is not constant, against (3).
:::

::: lean prop:mcon-two-values
:::

Part 3 holds for maps to any space with the discrete metric. A continuous map from a connected space to such a space is constant: if $f$ took two values, the preimage of one of them would be open and closed.

::: check chk:mcon-connected
1. Find a separation of the set $\{ x \in \mathbb{R} : x^2 > 1 \}$.
2. Show that the set $\{ 1/n : n \ge 1 \}$ of $\mathbb{R}$ is not connected. Is the set $\{ 0 \} \cup \{ 1/n : n \ge 1 \}$ connected?
3. Let $U$ and $V$ be open sets of $X$ that split a subset $A$. Must $U$ and $V$ be disjoint?
:::
