---
title: The sum rule and the chain rule
---

Let $A = \{ (s, t) : t \ge s^2 \}$ and $B = \{ (s, t) : t \le 0 \}$ in $\mathbb{R}^2$. The two sets meet only at $0$. Is the normal cone of $A \cap B$ at $0$ the sum of the two normal cones? This section shows that the answer is yes as soon as one function is continuous at a common point, and that here the answer is no.

## The sum rule

The inclusion $\partial f(x) + \partial g(x) \subseteq \partial (f + g)(x)$ always holds: add the two inequalities @eq:cvsd-subgradient. The reverse inclusion needs a hypothesis. Its proof is the one place in this section where a separation theorem enters.

::: theorem thm:cvsd-sum-rule (Moreau-Rockafellar sum rule) {lean="none: Mathlib has no subdifferential of an extended real valued function on a locally convex space"}
Let $X$ be a locally convex space, and let $f, g \colon X \to (-\infty, +\infty]$ be convex. Suppose that some $\bar x \in \operatorname{dom} f \cap \operatorname{dom} g$ has $f$ finite and continuous at $\bar x$. Then $\partial (f + g)(x) = \partial f(x) + \partial g(x)$ for every $x \in X$.
:::

::: proof
Let $y \in \partial (f + g)(x)$. Then $x \in \operatorname{dom} f \cap \operatorname{dom} g$. Put
$$ f_1(u) = f(x + u) - f(x) - \langle u, y \rangle , \qquad g_1(u) = g(x + u) - g(x) . $$
These are convex, $f_1(0) = g_1(0) = 0$, and $f_1 + g_1 \ge 0$ by the choice of $y$. Let $\bar u = \bar x - x$. Then $f_1$ is continuous at $\bar u$, and $g_1(\bar u)$ is finite.

Let $C_1$ be the interior of $\operatorname{epi} f_1$ in $X \times \mathbb{R}$. Some neighbourhood $V$ of $\bar u$ has $f_1 < f_1(\bar u) + 1$ on $V$, so $V \times (f_1(\bar u) + 1, \infty) \subseteq C_1$, and $C_1$ is not empty. It is open, and convex as the interior of a convex set. Let $C_2 = \{ (u, s) : u \in \operatorname{dom} g_1 , \ s \le -g_1(u) \}$, a convex set. A point $(u, s) \in C_1$ has $(u, s - \eta) \in \operatorname{epi} f_1$ for a small $\eta > 0$, so $s > f_1(u) \ge -g_1(u)$. Hence $C_1 \cap C_2 = \emptyset$.

Part 1 of @thm:csep-separation, in the locally convex space $X \times \mathbb{R}$, gives $w \in X^*$, $\beta \in \mathbb{R}$ and $\alpha$ with
$$ \langle u, w \rangle - \beta s < \alpha \ \text{ on } C_1 , \qquad \langle u, w \rangle - \beta s \ge \alpha \ \text{ on } C_2 . $$
Each point of $\operatorname{epi} f_1$ is a limit of points of $C_1$. Let $U \subseteq \operatorname{epi} f_1$ be open with $(a, r) \in U$, and let $(c, q) \in \operatorname{epi} f_1$. For $0 < \lambda \le 1$ the open set $(1 - \lambda)(c, q) + \lambda U$ lies in $\operatorname{epi} f_1$, so $(1 - \lambda)(c, q) + \lambda (a, r) \in C_1$, and this tends to $(c, q)$ as $\lambda \to 0$. So the first inequality holds with $\le$ on $\operatorname{epi} f_1$. The point $(0, 0)$ lies in $\operatorname{epi} f_1$ and in $C_2$, so $\alpha = 0$. The points $(0, s)$ with $s > 0$ lie in $\operatorname{epi} f_1$, so $\beta \ge 0$.

Suppose $\beta = 0$. The point $(\bar u, f_1(\bar u) + 2)$ of $C_1$ gives $\langle \bar u, w \rangle < 0$, and the point $(\bar u, -g_1(\bar u))$ of $C_2$ gives $\langle \bar u, w \rangle \ge 0$. This is a contradiction, so $\beta > 0$, and we can scale to $\beta = 1$. On $\operatorname{epi} f_1$ this says $f_1(u) \ge \langle u, w \rangle$, so $w \in \partial f_1(0)$ and $y + w \in \partial f(x)$. On $C_2$ with $s = -g_1(u)$ it says $g_1(u) \ge -\langle u, w \rangle$, so $-w \in \partial g(x)$. Hence $y = (y + w) + (-w) \in \partial f(x) + \partial g(x)$.
:::

## The chain rule

For a bounded linear $A \colon X \to Y$ between normed spaces, the adjoint $A^* \colon Y^* \to X^*$ has $\langle x, A^* b \rangle = \langle A x, b \rangle$.

::: corollary cor:cvsd-chain-rule (Chain rule) {lean="none: Mathlib has no subdifferential of an extended real valued function on a normed space"}
Let $X$ and $Y$ be normed spaces, let $A \colon X \to Y$ be bounded and linear, and let $f \colon Y \to (-\infty, +\infty]$ be convex. Suppose that $f$ is finite and continuous at some point $A \bar x$ of the range of $A$. Then $\partial (f \circ A)(x) = A^* \partial f(A x)$ for every $x \in X$.
:::

::: proof
If $b \in \partial f(A x)$, then $f(A u) \ge f(A x) + \langle A u - A x, b \rangle = f(Ax) + \langle u - x, A^* b \rangle$, so $A^* b \in \partial (f \circ A)(x)$. For the converse, work on $X \times Y$, whose dual is $X^* \times Y^*$. Let $F(u, v) = f(v)$, and let $G$ be the indicator of the graph $\Gamma = \{ (u, A u) \}$, a closed subspace. Then $F$ is continuous at $(\bar x, A \bar x) \in \Gamma$, and $(F + G)(u, v) = f(A u)$ on $\Gamma$. So $y \in \partial (f \circ A)(x)$ gives $(y, 0) \in \partial (F + G)(x, A x)$. By @thm:cvsd-sum-rule, $(y, 0) = (0, b) + (a, c)$ with $b \in \partial f(A x)$ and $(a, c)$ in the normal cone of $\Gamma$. As $\Gamma$ is a subspace, $(a, c)$ vanishes on $\Gamma$: $\langle u, a \rangle + \langle A u, c \rangle = 0$ for all $u$, so $a = -A^* c$. From $c = -b$ we get $y = a = A^* b$.
:::

## The max rule

::: proposition prop:cvsd-max-rule (Subdifferential of a maximum) {lean="none: Mathlib has no subdifferential of a convex function on a normed space"}
Let $X$ be a normed space, let $f_1, \dots, f_m \colon X \to (-\infty, +\infty]$ be convex and finite and continuous at $x$, and let $f = \max_i f_i$. Let $I = \{ i : f_i(x) = f(x) \}$. Then
$$ \partial f(x) = \operatorname{conv} \bigcup_{i \in I} \partial f_i(x) . $$
:::

::: proof
For $i \notin I$ continuity keeps $f_i(x + t d) < f(x + t d)$ for small $t > 0$. So for small $t$ the quotient of $f$ is the largest quotient of the $f_i$ with $i \in I$, and $f'(x; d) = \max_{i \in I} f_i'(x; d)$. The sets $\partial f_i(x)$ are weak-star compact and convex by @thm:cvsd-max-formula. The convex hull $K$ of their union is the image of a compact set, the product of a simplex and these sets, under a continuous map, so it is weak-star compact and closed. Its support function is $\max_{i \in I} f_i'(x; d)$. The function $f$ is continuous at $x$, so @thm:cvsd-max-formula gives $\partial f(x)$ the support function $f'(x; d)$. Part 3 of @prop:csep-support-function, for the pair $(X^*, X)$, gives $\partial f(x) = K$.
:::

For $f(x) = \max(x_1, x_2, -x_1 - x_2)$ on $\mathbb{R}^2$ all three pieces are active at $0$, and $\partial f(0)$ is the triangle with the corners $(1, 0)$, $(0, 1)$ and $(-1, -1)$. It contains $0$, so $0$ minimizes $f$. At $(1, 1)$ only the first two pieces are active, and $\partial f(1, 1)$ is the segment from $(1, 0)$ to $(0, 1)$.

## The sum rule can fail

::: example ex:cvsd-sum-fails (Two sets that touch)
Let $A = \{ (s, t) : t \ge s^2 \}$ and $B = \{ (s, t) : t \le 0 \}$, as in @fig:cvsd-sum-fails. A pair $(a, b)$ lies in $N_A(0)$ when $a s + b t \le 0$ for all $t \ge s^2$. Large $t$ give $b \le 0$, and $t = s^2$ gives $a s + b s^2 \le 0$ for all $s$, so $a = 0$. Thus $N_A(0) = \{ 0 \} \times (-\infty, 0]$. In the same way $N_B(0) = \{ 0 \} \times [0, \infty)$. But $A \cap B = \{ 0 \}$, so $\partial (\iota_A + \iota_B)(0) = N_{\{0\}}(0) = \mathbb{R}^2$, and
$$ \partial \iota_A(0) + \partial \iota_B(0) = \{ 0 \} \times \mathbb{R} \ne \mathbb{R}^2 = \partial (\iota_A + \iota_B)(0) . $$
The hypothesis of @thm:cvsd-sum-rule fails: $\iota_A$ is finite and continuous only on $\operatorname{int} A$, which misses $B$, and $\iota_B$ is finite and continuous only on $\operatorname{int} B$, which misses $A$.
:::

::: figure fig:cvsd-sum-fails {fig=c17-cvsd-sum-fails width=0.8}
The set $A$ above the parabola $t = s^2$ and the half-plane $B$ below the axis $t = 0$ meet only at $0$. Both normal cones at $0$ lie on the vertical axis (arrows), so their sum misses the vector $(1, 0)$, which is normal to $A \cap B = \{ 0 \}$.
:::

@sec:cvsd-epsilon repairs this example with approximate subgradients.

::: check chk:cvsd-calculus
1. Find $\partial f(0)$ for $f(x) = \lvert x_1 \rvert + \lvert x_2 \rvert$ on $\mathbb{R}^2$ with the sum rule.
2. Let $A(x_1, x_2) = x_1 - x_2$ and $f(t) = \lvert t \rvert$. Find $\partial (f \circ A)(1, 1)$ with the chain rule.
3. Find $\partial f(1)$ for $f(t) = \max(t, t^2)$ on $\mathbb{R}$.
:::
