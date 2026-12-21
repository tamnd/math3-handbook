---
title: Exercises
---

::: exercise exr:ury-metric-formula {level=1}
In $\mathbb{R}$, let $A = (-\infty, 0]$ and $B = [2, 3]$. Write the function $g(x) = d(x, A)/(d(x, A) + d(x, B))$ of @sec:ury-metric as a formula on each interval, and sketch its graph. Find the sets $\{ g < r \}$ for $r = \tfrac14, \tfrac12, \tfrac34$.
:::

::: exercise exr:ury-partition-03 {level=1}
Let $X = [0, 3]$ with the open cover $U_1 = [0, 2)$ and $U_2 = (1, 3]$. Give a partition of unity $\varphi_1, \varphi_2$ dominated by this cover, with each $\varphi_i$ linear on each of the intervals $[0, \tfrac54]$, $[\tfrac54, \tfrac74]$ and $[\tfrac74, 3]$.
:::

::: exercise exr:ury-supports {level=1}
Find the support of each function $\mathbb{R} \to \mathbb{R}$.

1. $f(x) = \max(0, 1 - |x|)$.
2. $f(x) = x \sin(1/x)$ for $x \ne 0$, and $f(0) = 0$.
3. $f(x) = 0$ for $x \le 0$, and $f(x) = x^2$ for $x > 0$.
:::

::: exercise exr:ury-converse-proof {level=2}
Prove @prop:ury-converse. Use the sets $\{ f < \tfrac12 \}$ and $\{ f > \tfrac12 \}$.
:::

::: exercise exr:ury-cr-regular {level=2}
Prove part 2 of @prop:ury-hierarchy: a completely regular space is regular.
:::

::: exercise exr:ury-extend-gap {level=2}
Let $A = \{ 0, 1 \} \cup [2, 3]$ and let $f \colon A \to [-1, 1]$ be given by $f(0) = 1$, $f(1) = -1$ and $f(x) = 2x - 5$ on $[2, 3]$. Give a continuous extension $F \colon \mathbb{R} \to [-1, 1]$ by the method of @ex:ury-line, and a second one that is not linear on the gap $(0, 1)$.
:::

::: exercise exr:ury-tietze-normal {level=2}
Let $X$ be a $T_1$ space in which each continuous function from a closed set to $[0, 1]$ extends to a continuous function on $X$. Show that $X$ is normal. (Use the closed set $A \cup B$.)
:::

::: exercise exr:ury-sorgenfrey-cr {level=2}
Show that the Sorgenfrey line is completely regular, with the function equal to $0$ on a basic set $[a, b)$ and to $1$ elsewhere. Why is this function not continuous on $\mathbb{R}$?
:::

::: exercise exr:ury-dyadic-compute {level=2 compute=true}
Use the program of @alg:ury-dyadic on the grid of width $120$ and height $60$, with the strips $A = \{ x \le 5 \}$ and $B = \{ x \ge 114 \}$.

1. Run it at depth $3$ and depth $6$. Show that the function depends only on $x$.
2. Show that it must fail at depth $7$. Each set $U_{k+1}$ holds the closure of $U_k$, so it has at least one more column.
3. Compare the function at depth $6$ with $(x - 5)/109$, the metric function of @sec:ury-metric for the distance in steps.
:::

::: exercise exr:ury-lean {level=2 lean=true}
In Lean with Mathlib, prove that two disjoint closed sets of a normal space lie in disjoint open sets, with the Urysohn lemma `exists_continuous_zero_one_of_isClosed`. It gives a function `f : C(X, ℝ)` that is $0$ on the first set, $1$ on the second, and takes values in $[0, 1]$.
:::

::: lean exr:ury-lean
:::

::: exercise exr:ury-manifold-proof {level=3}
Prove @thm:ury-manifold-embedding with the map $F$ of @sec:ury-partitions.

1. Show that $\varphi_i h_i$, set to $0$ outside $U_i$, is continuous on $X$. Use the open sets $U_i$ and $X \setminus \operatorname{supp} \varphi_i$ and @thm:tmap-pasting.
2. Show that $F$ is injective. If $F(x) = F(y)$, take $i$ with $\varphi_i(x) > 0$.
3. Conclude with @thm:tcpt-homeomorphism.
:::

::: exercise exr:ury-cube-proof {level=3}
Prove @thm:ury-cube-embedding.

1. Show that $[0, 1]^J$ is completely regular, and deduce the easy direction.
2. Let $X$ be completely regular, and let $e$ be the map of @sec:ury-completely-regular. Show that $e$ is injective.
3. Let $U$ be open in $X$ and $x \in U$. Choose $f$ with $f(x) = 0$ and $f = 1$ off $U$. Show that $e(U)$ contains the set of points $e(y)$ with $p_f(e(y)) < 1$. Deduce that $e$ is an embedding.
:::

::: exercise exr:ury-moore-cr {level=3}
Show that the Moore plane is completely regular. For a point $p = (a, 0)$ of the axis and the basic set $\{ p \} \cup D$, where $D$ is the open disc of radius $\varepsilon$ about $(a, \varepsilon)$, put $f(p) = 0$ and
$$ f(u, v) = \min \Big( 1, \frac{(u - a)^2 + v^2}{2 \varepsilon v} \Big) $$
at the other points of the plane above the axis, and $f = 1$ at the other points of the axis. Show that $f$ is continuous, that $f < 1$ exactly on $\{ p \} \cup D$, and treat the points above the axis.
:::

::: exercise exr:ury-urysohn-paper {level=4 source=urysohn1925}
Urysohn's lemma appears in his memoir on the power of connected sets, which appeared in 1925, after his death in August 1924. He used it to count the points of a connected space.

1. Let $X$ be a connected normal space with two points $x \ne y$. Show that $X$ has at least $\mathfrak{c}$ points. Use a Urysohn function for $\{ x \}$ and $\{ y \}$, and show that it is onto $[0, 1]$.
2. Deduce that a countable connected regular space has at most one point. Use @thm:sax-lindelof-normal.
3. Urysohn also gave a countable connected Hausdorff space. Why does this not contradict part 2?
:::

::: exercise exr:ury-tietze-paper {level=4 source=tietze1915}
Tietze's paper of 1915 proved the extension theorem for a closed set of a metric space $X$. The metric gives a short proof with a formula. Let $A$ be a nonempty closed set of $X$ and let $f \colon A \to [1, 2]$ be continuous. Put $F = f$ on $A$ and
$$ F(x) = \inf_{a \in A} \frac{f(a)\, d(x, a)}{d(x, A)} \qquad \text{for } x \notin A . $$

1. Show that $1 \le F \le 2$.
2. Show that $F$ is continuous on the open set $X \setminus A$.
3. Let $a_0 \in A$ and $\varepsilon > 0$. Show that $|F(x) - f(a_0)| < \varepsilon$ for $x$ near $a_0$. Split the infimum into the points $a$ near $a_0$ and the points far from it.
:::
