---
title: $G_\delta$ sets
---

A subspace of a complete metric space is complete exactly when it is closed. With a new metric, more subspaces become complete. The answer is the class of the [[g-delta-set|$G_\delta$ sets]], the countable intersections of open sets (@def:baire-g-delta). Each closed set $F$ of a metric space is a $G_\delta$ set, the intersection of the open sets $\{ x : d(x, F) < 1/n \}$.

::: theorem thm:cplt-open-subset (Open subsets)
Let $(X, d)$ be a complete metric space, and let $U \ne X$ be an open set with complement $F$. Then
$$ \rho(x, y) = d(x, y) + \left| \frac{1}{d(x, F)} - \frac{1}{d(y, F)} \right| $$
is a complete metric on $U$ that gives the topology of $U$ as a subspace of $X$.
:::

::: proof
For $x \in U$ we have $d(x, F) > 0$, since $F$ is closed. So $g(x) = 1/d(x, F)$ is a continuous function on $U$, and $\rho(x, y) = d(x, y) + |g(x) - g(y)|$ is a metric. Since $d \le \rho$, each $d$-ball contains the $\rho$-ball of the same radius. Since $g$ is continuous, for $x \in U$ and $\varepsilon > 0$ there is a $\delta \le \varepsilon/2$ with $|g(x) - g(y)| < \varepsilon/2$ when $d(x, y) < \delta$, and then $\rho(x, y) < \varepsilon$. So the two metrics have the same open sets.

Let $(x_n)$ be a Cauchy sequence for $\rho$. It is a Cauchy sequence for $d$, so $x_n \to x$ for some $x \in X$. The numbers $g(x_n)$ form a Cauchy sequence in $\mathbb{R}$, so they are bounded by some $M$. Then $d(x_n, F) \ge 1/M$ for each $n$, and $d(x, F) \ge 1/M$, since $d(\cdot, F)$ is continuous. So $x \in U$, and $x_n \to x$ in $U$. The two metrics have the same convergent sequences, so $\rho(x_n, x) \to 0$.
:::

::: lean thm:cplt-open-subset
:::

The term $|g(x) - g(y)|$ is large for two points near $F$ at different distances from it. A sequence that runs to the boundary of $U$ is no longer a Cauchy sequence (@fig:cplt-open-subset).

::: figure fig:cplt-open-subset {fig=g1-cplt-open-subset width=0.9}
The metric of @thm:cplt-open-subset for an open disc $U$ in the plane. (a) The points $x_n$ run to the boundary circle $F$; they are close for $d$. (b) The graph of $g(x) = 1/d(x, F)$ along a radius: the values $g(x_n)$ grow without bound, so the points $x_n$ are far apart for $\rho$.
:::

::: theorem thm:cplt-alexandrov (Alexandroff and Hausdorff)
A $G_\delta$ subset of a completely metrizable space is completely metrizable.
:::

::: proof
Let $d$ be a complete compatible metric on $X$, and let $G = \bigcap_n U_n$ with each $U_n$ open. We may assume $U_n \ne X$; let $F_n = X \setminus U_n$ and $g_n(x) = 1/d(x, F_n)$ on $G$. Put
$$ \rho(x, y) = d(x, y) + \sum_{n \ge 1} 2^{-n} \min \bigl( |g_n(x) - g_n(y)|, 1 \bigr) . $$
As in @thm:metz-countable-product and @thm:cplt-open-subset, $\rho$ is a metric on $G$ with the topology of $G$, since each $g_n$ is continuous on $G$. Let $(x_k)$ be a Cauchy sequence for $\rho$. It is Cauchy for $d$, so $x_k \to x$ in $X$. For each $n$ the numbers $g_n(x_k)$ form a Cauchy sequence, so they are bounded, and as before $x \in U_n$. So $x \in G$, and $\rho(x_k, x) \to 0$.
:::

::: lean thm:cplt-alexandrov
:::

The converse holds in each metric space.

::: theorem thm:cplt-gdelta-converse (Completely metrizable subspaces are $G_\delta$ sets)
Let $Y$ be a subspace of a metric space $(X, d)$. If $Y$ is completely metrizable, then $Y$ is a $G_\delta$ set of $X$.
:::

::: proof
Let $\rho$ be a complete compatible metric on $Y$, and let $\overline{Y}$ be the closure of $Y$ in $X$. For $n \ge 1$, let $W_n$ be the union of the open sets $V$ of $X$ of $d$-diameter less than $1/n$ that meet $Y$ in a set of $\rho$-diameter less than $1/n$. Each $W_n$ is open. Each $y \in Y$ lies in $W_n$. The $\rho$-ball of radius $1/(3n)$ about $y$ is open in $Y$, so it equals $V \cap Y$ for some open $V$ of $X$, and we can shrink $V$ to $d$-diameter less than $1/n$.

So $Y \subseteq \overline{Y} \cap \bigcap_n W_n$. Let $x$ lie in the right side. Choose open sets $V_n \ni x$ as in the definition of $W_n$, and take $y_n \in V_1 \cap \dots \cap V_n \cap Y$, which is possible since $x \in \overline{Y}$. For $m \ge n$ both $y_m$ and $y_n$ lie in $V_n \cap Y$, so $\rho(y_m, y_n) < 1/n$. So $(y_n)$ is Cauchy for $\rho$ and converges to some $y \in Y$, also for $d$. But $d(y_n, x) < 1/n$, so $x = y \in Y$. So $Y = \overline{Y} \cap \bigcap_n W_n$. The closed set $\overline{Y}$ is a $G_\delta$ set, so $Y$ is one.
:::

::: theorem thm:cplt-irrationals (The irrational numbers)
The set $\mathbb{P} = \mathbb{R} \setminus \mathbb{Q}$ of the irrational numbers is completely metrizable.
:::

::: proof
The set $\mathbb{P}$ is the intersection of the countably many open sets $\mathbb{R} \setminus \{ q \}$ with $q \in \mathbb{Q}$. Apply @thm:cplt-alexandrov.
:::

::: lean thm:cplt-irrationals
:::

::: proposition prop:cplt-rationals (The rationals)
The space $\mathbb{Q}$ is not completely metrizable.
:::

::: proof
If it were, it would be a $G_\delta$ set of $\mathbb{R}$ by @thm:cplt-gdelta-converse. By @prop:baire-rationals it is not. A direct proof uses @cor:cplt-baire: the sets $\mathbb{Q} \setminus \{ q \}$ are countably many dense open sets of $\mathbb{Q}$ with an empty intersection.
:::

::: check chk:cplt-gdelta
1. Write $[0, 1)$ as a countable intersection of open sets of $\mathbb{R}$.
2. For $U = (0, \infty)$ in $\mathbb{R}$, what is the metric $\rho$ of @thm:cplt-open-subset?
3. Is the set of the irrational numbers in $[0, 1]$ completely metrizable? Is the set of the rational numbers in $[0, 1]$?
:::
