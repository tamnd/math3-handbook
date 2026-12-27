---
title: The shortest vector
---

The theorem of the last section asks for a point of $B(f)$ whose negative entries have the largest sum. There can be many. For the workshop $(-2, -1, 1)$ is one, and $(-\tfrac32, -\tfrac32, 1)$ is another one. The second point is special: no point of $B(f)$ is nearer to the origin. It answers the question for all smallest sets at once.

The set $B(f)$ is nonempty, closed and convex. So it has exactly one point $x^*$ with the smallest length $\lVert x^* \rVert$ (@thm:cvxs-projection). We call $x^*$ the **minimum norm point** of $B(f)$. To prove that a point $x^*$ is the one, we need $x^* z \ge \lVert x^* \rVert^2$ for all $z \in B(f)$, by part 2 of that theorem with $y = 0$. It is enough to check the corners. For the workshop $\lVert x^* \rVert^2 = \tfrac94 + \tfrac94 + 1 = \tfrac{11}{2}$, and the four corners give $\tfrac{11}{2}$, $\tfrac{11}{2}$, $\tfrac{31}{2}$ and $\tfrac{31}{2}$. @fig:subm-norm shows the point.

::: figure fig:subm-norm {fig=c7-subm-norm width=0.85}
The base polytope of the workshop in its own plane. The point $O$ is the foot of the origin in this plane, and the dashed circle around it touches the polytope at $x^* = (-\tfrac32, -\tfrac32, 1)$. The points 1 to 4 are $x_1, \dots, x_4$ of the method below. The dotted lines join them in this order.
:::

::: theorem thm:subm-minimum-norm (Fujishige: the shortest vector knows the smallest sets) {lean="none: Mathlib has no base polytopes; checked by the Go tests"}
Let $f$ be a submodular function on the subsets of a finite set $E$ with $f(\emptyset) = 0$, and let $x^*$ be the minimum norm point of $B(f)$. Put
$$ S^- = \{e : x^*_e < 0\}, \qquad S^0 = \{e : x^*_e \le 0\} . $$
Both sets have the smallest value of $f$. Each set $S$ with the smallest value satisfies $S^- \subseteq S \subseteq S^0$.
:::

::: proof
*Level sets are tight.* For a real number $t$ let $A = \{e : x^*_e \le t\}$. We claim that $A$ is tight for $x^*$. Let $e \in A$ and $a \notin A$, so $x^*_e < x^*_a$. If no tight set contained $e$ and not $a$, then $x' = x^* + \delta (\chi^{\{e\}} - \chi^{\{a\}})$ would be in $B(f)$ for each small $\delta > 0$ (@lem:subm-tight). But
$$ \lVert x' \rVert^2 = \lVert x^* \rVert^2 - 2 \delta (x^*_a - x^*_e) + 2 \delta^2 < \lVert x^* \rVert^2 \qquad \text{for } 0 < \delta < x^*_a - x^*_e , $$
and $x^*$ is the shortest vector. So there is such a tight set for all $e \in A$ and $a \notin A$, and $A$ is tight by part 2 of the lemma.

*Two smallest sets.* For $t = 0$ we get that $S^0$ is tight. If $S^- \neq \emptyset$, let $t$ be the largest negative entry. Then $A = S^-$, so $S^-$ is tight too, and $\emptyset$ is always tight. Both sets contain all negative entries and no positive one. So $f(S^-) = f(S^0) = x^{*-}(E)$, and this is a lower bound for all values by @eq:subm-easy-half.

*All smallest sets.* Let $f(S) = x^{*-}(E)$. Then there is equality in all parts of @eq:subm-easy-half for $x = x^*$. The first equality says that $S$ contains all negative entries. The second one says that $S$ contains no positive entry.
:::

In the workshop $S^- = S^0 = \{1, 2\}$, so this best choice is the only one. The proof shows more: for *each* number $t$, the set of the entries up to $t$ is tight. Suppose that the owner must pay a tax $t$ for each project, so that $f$ becomes $f(S) + t \lvert S \rvert$. The base polytope moves by the vector $(t, \dots, t)$. The sum $x(E)$ is constant on it, so the shortest vector moves in the same way. Hence $\{e : x^*_e \le -t\}$ is the largest best choice with the tax $t$. One vector answers the question for all taxes.

## Coming near the point

How do we find $x^*$? We minimize $\tfrac12 \lVert x \rVert^2$ over $B(f)$. This polytope can have $n!$ corners, but the greedy algorithm minimizes each linear function over it. The method of Frank and Wolfe from C4 needs nothing else (@eq:gdes-frank-wolfe). At the point $x_k$ the gradient of $\tfrac12 \lVert x \rVert^2$ is $x_k$ itself. So a step is:

- sort the elements such that the entries of $x_k$ rise, and let $s_k$ be the greedy vector of this order;
- put $x_{k+1} = (1 - \gamma_k) x_k + \gamma_k s_k$ with $\gamma_k = 2/(k + 2)$.

The entries that are too large come late in the order, so they get a small extra value. The method starts at some $x_0 \in B(f)$. Since $\gamma_0 = 1$, the first step gives $x_1 = s_0$. For the workshop take $x_0 = (-4, 1, 1)$, with $x_1 = (2, -5, 1)$. The rising order of its entries is 2, 3, 1, with the corner $(-8, 1, 5)$, and $x_2 = \tfrac13 x_1 + \tfrac23 (-8, 1, 5) = (-\tfrac{14}{3}, -1, \tfrac{11}{3})$. The next points are $(-\tfrac43, -3, \tfrac73)$ and $(-\tfrac{12}{5}, -\tfrac75, \tfrac95)$.

The gradient of $\tfrac12 \lVert x \rVert^2$ has the Lipschitz constant 1. Let $D$ be the largest distance of two points of $B(f)$. For a start $x_0 \in B(f)$, @prop:gdes-frank-wolfe says
$$ \tfrac12 \lVert x_k \rVert^2 - \tfrac12 \lVert x^* \rVert^2 \le \frac{2 D^2}{k + 2} \qquad (k \ge 1) . $$ {#eq:subm-fw-rate}

## From a near point to a set

A point near $x^*$ is not $x^*$. Its small entries can have the wrong sign, so we cannot read $S^-$ from it. But we can sort the entries and ask for the values of the $n$ sets that they give. How good is the best one? We measure how good $x$ is by the gap that @eq:gdes-fw-gap uses.

::: proposition prop:subm-rounding (From the gap to a set) {lean="none: Mathlib has no base polytopes; checked by the Go tests"}
Let $f$ be submodular with $f(\emptyset) = 0$ and $\lvert E \rvert = n \ge 1$. For $x \in B(f)$ let
$$ \varepsilon = \max \{x (x - s) : s \in B(f)\} $$ {#eq:subm-gap}
be the duality gap of $\tfrac12 \lVert x \rVert^2$ at $x$. Order the elements such that $x_{e_1} \le \dots \le x_{e_n}$. Then one of the sets $E_0 = \emptyset, E_1, \dots, E_n$ satisfies
$$ f(E_i) \le x^-(E) + \sqrt{n \varepsilon / 2} \le \min f + \sqrt{n \varepsilon / 2} . $$ {#eq:subm-rounding}
If $f$ has integer values and $\varepsilon < 2/n$, then this set has the smallest value of $f$.
:::

::: proof
*The gap as an area.* The maximum in @eq:subm-gap is attained by the greedy vector $s$ of this order, with $s(E_i) = f(E_i)$. Put $d_i = f(E_i) - x(E_i) \ge 0$. Then $d_0 = d_n = 0$, and $x_{e_i} - s_{e_i} = d_{i-1} - d_i$. So
$$ \varepsilon = \sum_{i=1}^{n} x_{e_i} (d_{i-1} - d_i) = \sum_{i=1}^{n-1} (x_{e_{i+1}} - x_{e_i}) d_i . $$
For a real number $t$ let $A_t = \{e : x_e \le t\}$ and $d(t) = f(A_t) - x(A_t)$. For $x_{e_i} \le t < x_{e_{i+1}}$ we have $A_t = E_i$, so $\varepsilon = \int_{-\infty}^{\infty} d(t) \, dt$.

*The area is large.* Let $\delta$ be the smallest number $f(E_i) - x^-(E)$. It is not negative by @eq:subm-easy-half. Let $m$ be the number of negative entries and $p$ the number of positive ones. If $m = 0$, the set $E_0$ shows $\delta = 0$. If $p = 0$, the set $E_n$ shows $\delta = 0$, since $f(E) = x(E) = x^-(E)$. Now let $m, p \ge 1$. All sets $A_t$ are among the $E_i$, so
$$ d(t) \ge \delta - \bigl( x(A_t) - x^-(E) \bigr) . $$
For $t \ge 0$ the bracket is the sum of the positive entries up to $t$, at most $pt$. For $t < 0$ it is the sum of $\lvert x_e \rvert$ over the entries between $t$ and 0, at most $m \lvert t \rvert$. So $d(t) \ge \delta - pt$ on the right and $d(t) \ge \delta - m \lvert t \rvert$ on the left, and always $d(t) \ge 0$. The area under $d$ is at least the area of two triangles with the height $\delta$ and the widths $\delta / p$ and $\delta / m$:
$$ \varepsilon \ge \frac{\delta^2}{2} \Bigl( \frac1p + \frac1m \Bigr) \ge \frac{\delta^2}{2} \cdot \frac{4}{p + m} \ge \frac{2 \delta^2}{n} . $$
Here $(p + m)^2 \ge 4pm$ gives the second step. So $\delta \le \sqrt{n \varepsilon / 2}$. Since $x^-(E) \le \min f$, this proves @eq:subm-rounding.

*Integers.* If $\varepsilon < 2/n$, then $f(E_i) < \min f + 1$, so $f(E_i) = \min f$.
:::

For the point $x_4$ of the workshop the rising order is 1, 2, 3, and the set $E_2 = \{1, 2\}$ has the value $-3$. The certificate is $x_4^-(E) = -\tfrac{12}{5} - \tfrac75 = -3.8$. All values are integers, so no value is below $-3$. Four rounds with $3$ questions each prove it, although $x_4$ is not $x^*$.

Wolfe gave a different method for the nearest point of a polytope in 1976 [@wolfe1976]. Bach's book describes it and compares several methods of this kind [@bach2013]. We stay with the method of Frank and Wolfe, because its rounds are short and @eq:subm-fw-rate is a bound for their number.

::: check chk:subm-minimum-norm
1. What is the minimum norm point of the hexagon in @ex:subm-hexagon, and which smallest sets does it give?
2. Compute the gap $\varepsilon$ at the corner $(2, -5, 1)$ of the workshop. Compare $\delta$ from the proof with $\sqrt{n \varepsilon / 2}$.
3. The entries of $x^*$ are all different from 0. What do you know about the smallest sets?
4. The minimum norm point of the workshop is $(-\tfrac32, -\tfrac32, 1)$. For which taxes $t$ is it best to take no project?
:::
