---
title: The metric case
---

Let $A$ and $B$ be disjoint nonempty closed sets of a metric space $X$. By @prop:mcont-urysohn the function
$$ g(x) = \frac{d(x, A)}{d(x, A) + d(x, B)} $$
is continuous, with $g = 0$ on $A$ and $g = 1$ on $B$. In a normal space there is no distance, so we need another route to such a function. The route goes through the sets where $g$ is small.

## Level sets

For $0 < r \le 1$ put $U_r = \{ x : g(x) < r \}$. Each $U_r$ is open, since $g$ is continuous. Each contains $A$, and $U_1 = X \setminus B$. For $r < s$ the closed set $\{ x : g(x) \le r \}$ contains $U_r$, so it contains $\overline{U_r}$, and it lies in $U_s$. So
$$ A \subseteq U_r, \qquad \overline{U_r} \subseteq U_s \quad \text{for } r < s, \qquad U_1 = X \setminus B . $$ {#eq:ury-nested}
The function $g$ can be read off from these sets: $g(x)$ is the infimum of the $r$ with $x \in U_r$. The plan of the general proof is to build open sets with the properties @eq:ury-nested from normality only, and then to define the function by this infimum. The second step needs only countably many sets, and it works in any topological space.

## A function from nested open sets

A set $D \subseteq [0, 1]$ is dense in $[0, 1]$ when each open interval of $\mathbb{R}$ that meets $[0, 1]$ in more than one point contains a point of $D$. The dyadic rationals $k/2^n$ with $0 \le k \le 2^n$ form such a set.

::: lemma lem:ury-family (A function from nested open sets)
Let $X$ be a topological space, let $D$ be a dense subset of $[0, 1]$ with $1 \in D$, and let $(U_r)_{r \in D}$ be open sets of $X$ with $\overline{U_r} \subseteq U_s$ whenever $r < s$. Put
$$ f(x) = \inf \big( \{ r \in D : x \in U_r \} \cup \{ 1 \} \big) . $$
Then $f \colon X \to [0, 1]$ is continuous. Moreover $f \le r$ on $\overline{U_r}$, and $f \ge r$ off $U_r$.
:::

::: proof
First the two inequalities. Let $x \in \overline{U_r}$. For each $s \in D$ with $s > r$ we have $x \in \overline{U_r} \subseteq U_s$, so $f(x) \le s$. Such $s$ come as close to $r$ as we like when $r < 1$, so $f(x) \le r$; when $r = 1$ the bound is clear. Next let $x \notin U_r$. For $s < r$ in $D$ we have $U_s \subseteq \overline{U_s} \subseteq U_r$, so $x \notin U_s$. So each $s$ with $x \in U_s$ is greater than $r$, and $f(x) \ge r$.

By @prop:tmap-subbasis-test it is enough to show that the sets $f^{-1}([0, a))$ and $f^{-1}((b, 1])$ are open, since the sets $[0, a)$ and $(b, 1]$ form a subbasis of $[0, 1]$. Take $0 < a \le 1$; for $a > 1$ the first set is $X$. If $f(x) < a$, then some $r \in D$ with $r < a$ has $x \in U_r$, by the definition of an infimum. Conversely, $x \in U_r$ with $r < a$ gives $f(x) \le r < a$. So
$$ f^{-1}([0, a)) = \bigcup_{r \in D, \, r < a} U_r , $$
a union of open sets. Now take $0 \le b < 1$. If $f(x) > b$, choose $r < s$ in $D$ with $b < r < s < f(x)$. Then $x \notin U_s$, since otherwise $f(x) \le s$, and so $x \notin \overline{U_r}$. Conversely, $x \notin \overline{U_r}$ with $r > b$ gives $x \notin U_r$ and so $f(x) \ge r > b$. So
$$ f^{-1}((b, 1]) = \bigcup_{r \in D, \, r > b} \big( X \setminus \overline{U_r} \big) , $$
again a union of open sets.
:::

For the level sets of the metric function $g$, with $D = (0, 1]$, the lemma gives back $f = g$. In the general case we will take for $D$ the dyadic rationals, since a set for each of them can be chosen one at a time. The lemma does not ask that $A \subseteq U_r$ or that $U_1 = X \setminus B$. These conditions only fix the values of $f$: if $A \subseteq U_0$, then $f = 0$ on $A$, and if $U_1 = X \setminus B$, then $f = 1$ on $B$.

::: check chk:ury-metric
1. Let $X = \mathbb{R}$, $A = \{ 0 \}$ and $B = \{ 1 \}$. Find the sets $U_r = \{ g < r \}$ for $0 < r \le 1$.
2. In @lem:ury-family take $X = \mathbb{R}$ and $U_r = (-\infty, r)$ for $r$ in the dyadic rationals of $[0, 1]$. What is $f$?
3. Why does the proof of @lem:ury-family choose two points $r < s$ between $b$ and $f(x)$, and not one?
:::
