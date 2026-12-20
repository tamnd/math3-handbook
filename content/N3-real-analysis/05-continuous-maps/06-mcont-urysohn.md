---
title: Functions that separate closed sets
---

On a metric space there are many continuous real functions. The distance functions of @ex:mcont-distance are continuous, and they can be combined into functions with given values on given sets. This section builds a continuous function that is $0$ on one closed set and $1$ on another.

The starting point is the distance to a set. By the definition of the closure (@def:mtop-closure), $d(x, A) = 0$ exactly when $x \in \overline{A}$. So for a closed set $A$,
$$ d(x, A) = 0 \quad \text{exactly when} \quad x \in A . $$ {#eq:mcont-zero-set}

::: proposition prop:mcont-urysohn (A function that separates two closed sets)
Let $A$ and $B$ be disjoint nonempty closed sets of a metric space $X$, and put
$$ g(x) = \frac{d(x, A)}{d(x, A) + d(x, B)} , \qquad x \in X . $$
Then $g$ is a continuous map from $X$ to $[0, 1]$, with $g(x) = 0$ exactly when $x \in A$ and $g(x) = 1$ exactly when $x \in B$.
:::

::: proof
The denominator is positive at each point: if $d(x, A) + d(x, B) = 0$, then both distances are $0$, and by @eq:mcont-zero-set the point $x$ lies in $A \cap B$, which is empty. The numerator and the denominator are continuous by @ex:mcont-distance, so $g$ is continuous by @prop:mcont-composition. The values lie in $[0, 1]$ since the numerator is at most the denominator. Finally $g(x) = 0$ exactly when $d(x, A) = 0$, and $g(x) = 1$ exactly when $d(x, B) = 0$. By @eq:mcont-zero-set these are the points of $A$ and of $B$.
:::

::: lean prop:mcont-urysohn
:::

@fig:mcont-urysohn shows the level curves of $g$ for a square $A$ and a disc $B$ of the plane. The function $a + (b - a) g$ is continuous, equal to $a$ on $A$ and to $b$ on $B$, for any two numbers $a$ and $b$.

::: figure fig:mcont-urysohn {fig=n3-mcont-urysohn width=0.95}
The level curves of $g(x) = d(x, A)/(d(x, A) + d(x, B))$ for a closed square $A$ and a closed disc $B$ of the plane, at the values $0.1$, $0.2$, $0.5$, $0.8$ and $0.9$. The function is $0$ on $A$ and $1$ on $B$. Far from both sets it is close to $\tfrac12$, since the two distances are then nearly equal.
:::

Functions of this kind are named after Pavel Urysohn, who proved that they exist on a wider class of spaces, where no metric is at hand. Then the proof is much harder. In a metric space the distance makes it a formula.

## Consequences

The proposition and @eq:mcont-zero-set give three properties of the closed sets of a metric space.

::: corollary cor:mcont-closed-sets (Closed sets of a metric space)
Let $X$ be a metric space.

1. Each closed set $A$ of $X$ is the zero set $\{ x : f(x) = 0 \}$ of a continuous function $f \colon X \to [0, \infty)$.
2. Each closed set $A$ is the intersection of the countably many open sets $U_n = \{ x : d(x, A) < 1/n \}$.
3. Two disjoint closed sets $A$ and $B$ lie in disjoint open sets $U \supseteq A$ and $V \supseteq B$.
:::

::: proof
1. Take $f(x) = d(x, A)$ when $A$ is not empty, and $f = 1$ when $A$ is empty.
2. Each $U_n$ is open by @thm:mcont-open-preimage and contains $A$. A point in all the $U_n$ has $d(x, A) = 0$, so it lies in $A$ by @eq:mcont-zero-set.
3. When $A$ or $B$ is empty, take $U = A$ and $V = X$, or the other way round. Otherwise take $U = \{ g < \tfrac12 \}$ and $V = \{ g > \tfrac12 \}$, with $g$ from @prop:mcont-urysohn. Both are open by @thm:mcont-open-preimage, and they are disjoint.
:::

::: lean cor:mcont-closed-sets
:::

Part 2 says that each closed set is a countable intersection of open sets. Taking complements, each open set is a countable union of closed sets. Chapter 9 and Chapter 13 return to sets of these kinds.

A continuous function on a set $A \subseteq X$ need not extend to a continuous function on $X$ when $A$ is not closed. For example, the function $\sin(1/x)$ on $(0, 1]$ has no continuous extension to $[0, 1]$. On a closed set, each bounded continuous real function extends to the whole space with the same bounds. This is the theorem of Tietze, and @exr:mcont-tietze proves it from @prop:mcont-urysohn.

::: check chk:mcont-urysohn
1. For $A = \{ 0 \}$ and $B = \{ 1 \}$ in $\mathbb{R}$, write $g$ of @prop:mcont-urysohn as a formula on each of the intervals $(-\infty, 0]$, $[0, 1]$ and $[1, \infty)$.
2. Let $A$ be the set of the integers. Find a continuous function on $\mathbb{R}$ whose zero set is $A$, without distances.
3. Find a continuous function $f \colon \mathbb{R}^2 \to [0, 1]$ with $f = 0$ on the $x$-axis and $f = 1$ on the hyperbola $xy = 1$. Can such an $f$ be uniformly continuous?
:::
