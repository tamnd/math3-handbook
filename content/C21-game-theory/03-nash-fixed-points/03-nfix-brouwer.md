---
title: Brouwer's theorem
---

Sperner's lemma is a statement about finite grids. A limit turns it into a statement about [[continuous-function|continuous maps]]: the fixed point theorem of Brouwer.

::: theorem thm:nfix-brouwer (Brouwer's fixed point theorem) {lean="none: Mathlib has no Brouwer fixed point theorem"}
Let $K \subseteq \mathbb{R}^d$ be a nonempty [[compact-set|compact]] [[convex-set|convex set]], and let $f \colon K \to K$ be continuous. Then $f$ has a [[fixed-point|fixed point]]: there is an $x \in K$ with $f(x) = x$.
:::

The plan of the proof:

- first let $K = \Delta_{n + 1}$, and label each $v \in V_k$ by an index $i$ with $v_i > 0$ and $f_i(v / k) \le v_i / k$;
- Sperner's lemma gives a fully labeled cell for each $k$, and its points lie within $1 / k$ of each other;
- a subsequence of these cells converges to a point $x$ with $f_i(x) \le x_i$ for all $i$, and the sums force $f(x) = x$;
- for a general $K$, put $K$ in a large simplex $S$, and apply the first case to $f \circ P_K$ on $S$.

::: proof
Step 1: $K = \Delta_{n + 1} \subseteq \mathbb{R}^{n + 1}$. Write $f = (f_0, \dots, f_n)$. Let $x \in \Delta_{n + 1}$. If $f_i(x) > x_i$ for every $i$ with $x_i > 0$, then
$$ 1 = \sum_{i} f_i(x) \ge \sum_{x_i > 0} f_i(x) > \sum_{x_i > 0} x_i = 1 , $$
which is false. So for every $x \in \Delta_{n + 1}$ there is an $i$ with $x_i > 0$ and $f_i(x) \le x_i$. For $k \ge 1$ and $v \in V_k$ let $\lambda_k(v)$ be the smallest such $i$ for $x = v / k$. Then $\lambda_k(v) \in \operatorname{supp} v$, so $\lambda_k$ is a Sperner labeling.

By @thm:nfix-sperner there is a fully labeled cell for $\lambda_k$. Call its points $u^{k, 0}, \dots, u^{k, n}$, with $\lambda_k(u^{k, i}) = i$, and put $x^{k, i} = u^{k, i} / k$. Then
$$ f_i(x^{k, i}) \le x^{k, i}_i \quad (i = 0, \dots, n) , \qquad | x^{k, i}_j - x^{k, 0}_j | \le \frac{1}{k} \quad (i, j = 0, \dots, n) , $$
where the second fact is @eq:nfix-near divided by $k$. The set $\Delta_{n + 1}$ is closed and bounded. By @thm:bolzano-weierstrass-rn there are $k_1 < k_2 < \dots$ with $x^{k_m, 0} \to x$, and $x \in \Delta_{n + 1}$ since the set is closed. By the second fact $x^{k_m, i} \to x$ for each $i$. Since $f_i$ is continuous, the first fact gives $f_i(x) \le x_i$ for each $i$. Both $f(x)$ and $x$ lie in $\Delta_{n + 1}$, so $\sum_i (x_i - f_i(x)) = 1 - 1 = 0$. A sum of numbers $\ge 0$ is $0$ only if each number is $0$. So $f(x) = x$.

Step 2: a simplex of any position. Let $S \subseteq \mathbb{R}^d$, and let $h \colon \Delta_{d + 1} \to S$ be a bijection such that $h$ and $h^{-1}$ are continuous. If $g \colon S \to S$ is continuous, then $h^{-1} \circ g \circ h$ maps $\Delta_{d + 1}$ continuously into itself. Step 1 gives a fixed point $x$, and then $g(h(x)) = h(x)$. We use this for $a > 0$, $M = d a$ and
$$ S = \{ y \in \mathbb{R}^d : y_j \ge -M \text{ for } j = 1, \dots, d , \ y_1 + \dots + y_d \le M \} , \qquad h(x)_j = -M + (d + 1) M x_j . $$
Here $x = (x_0, \dots, x_d)$. Then $h(x)_j \ge -M$, and $\sum_j h(x)_j = -d M + (d + 1) M (1 - x_0) \le M$. The inverse map is $x_j = (y_j + M) / ((d + 1) M)$ for $j \ge 1$ and $x_0 = (M - \sum_j y_j) / ((d + 1) M) \ge 0$. Both maps are affine, so they are continuous.

Step 3: the general case. The set $K$ is bounded, so $K \subseteq [-a, a]^d$ for some $a > 0$. Then each $y \in K$ has $y_j \ge -a \ge -M$ and $\sum_j y_j \le d a = M$, so $K \subseteq S$. The set $K$ is closed, convex and nonempty. So the projection $P_K$ of @def:cvxs-projection exists, and it is continuous by @prop:cvxs-nonexpansive. The map $g = f \circ P_K$ is continuous from $S$ into $K \subseteq S$. By Step 2 it has a fixed point $y$. Then $y = f(P_K y) \in K$, so $P_K y = y$ and $f(y) = g(y) = y$. @fig:nfix-projection shows this step.
:::

::: figure fig:nfix-projection {fig=c21-nfix-projection width=0.6}
Step 3 of the proof for $d = 2$. The set $K$ lies in the triangle $S$. A point $y$ of $S$ goes first to its nearest point $P_K y$ of $K$ and then to $f(P_K y)$ in $K$. A fixed point of $f \circ P_K$ lies in $K$, where $P_K$ changes nothing.
:::

::: remark rem:nfix-ball (The ball)
The closed unit ball is compact and convex. So @thm:nfix-brouwer proves @thm:cmap-brouwer, which that chapter states for the ball. Both hypotheses on $K$ are needed: the open disc and the circle have continuous self-maps without fixed points (@exr:nfix-disc-circle).
:::

## A labeling that we can compute

Take $n = 2$ and the map $f(x_0, x_1, x_2) = (x_1, x_2, x_0)$ of $\Delta_3$, which turns the triangle by a third of a full turn. Its only fixed point is the center $(1/3, 1/3, 1/3)$. The rule of Step 1 reads: $\lambda(v)$ is the smallest $i$ with $v_i > 0$ and $v_{i + 1} \le v_i$, where $v_3$ means $v_0$. On $V_3$ this gives

| $v$ | $(3,0,0)$ | $(2,1,0)$ | $(1,2,0)$ | $(0,3,0)$ | $(2,0,1)$ | $(1,1,1)$ | $(0,2,1)$ | $(1,0,2)$ | $(0,1,2)$ | $(0,0,3)$ |
|---|---|---|---|---|---|---|---|---|---|---|
| $\lambda(v)$ | $0$ | $0$ | $1$ | $1$ | $0$ | $0$ | $1$ | $0$ | $2$ | $2$ |

For instance $v = (1, 2, 0)$: the index $0$ fails, since $v_1 = 2 > 1$, and the index $1$ works, since $v_2 = 0 \le 2$. Of the nine Kuhn cells, one is fully labeled. It is the cell $\{ (0, 1, 2), (0, 2, 1), (1, 1, 1) \}$, with the labels $2$, $1$ and $0$, and it contains the center. On the side $v_2 = 0$ the labels are $0, 0, 1, 1$, so this side has exactly one door, between $(2, 1, 0)$ and $(1, 2, 0)$. The door walk of @sec:nfix-sperner starts there. It goes through the cell with the third point $(1, 1, 1)$, then through the cell with the third point $(0, 2, 1)$, and arrives at the fully labeled cell. For larger $k$ the fully labeled cells come closer to the center, as Step 1 says they must.

::: check chk:nfix-brouwer
1. Find a continuous map of $[0, 1)$ into itself without a fixed point. Which hypothesis of @thm:nfix-brouwer fails?
2. In Step 1, why does $f_i(x) \le x_i$ for all $i$ not give $f(x) = x$ when $f$ maps into a larger set than $\Delta_{n + 1}$?
:::
