---
title: Recovery and the descent cone
---

Let $f$ be a norm on $\mathbb{R}^n$, and let $x$ be a fixed vector. When is $x$ the only point with the least $f(z)$ on $x + \ker A$? This depends only on the directions in which $f$ does not increase at $x$.

::: definition def:aps-descent-cone (Descent cone) {lean="none: not in Mathlib"}
The **descent cone** of the norm $f$ at $x$ is
$$ D_x = \{ h \in \mathbb{R}^n : f(x + \tau h) \le f(x) \text{ for some } \tau > 0 \} . $$ {#eq:aps-descent-cone}
:::

If $\tau$ is good for $h$, then each smaller positive number is good too, because $f$ is convex. So $D_x$ is a convex cone, and it contains $0$. For $x = 0$ it is $\{0\}$. For $x \ne 0$ it contains $-x$. The cone is not always closed. For the Euclidean norm and $x \ne 0$ it is the open half-space $\langle h, x \rangle < 0$ together with $0$.

For $f = \lVert \cdot \rVert_1$ let $J$ be the support of $x$. For small $\tau > 0$ we have $\lvert x_j + \tau h_j \rvert = \lvert x_j \rvert + \tau h_j \operatorname{sgn} x_j$ for $j \in J$. So
$$ D_x = \Big\{ h : \sum_{j \in J} h_j \operatorname{sgn} x_j + \sum_{j \notin J} \lvert h_j \rvert \le 0 \Big\} . $$ {#eq:aps-cone-l1}
This cone is closed, and it depends only on the signs of $x$. For $x = (1, 0)$ it is the quarter plane $\lvert h_2 \rvert \le -h_1$ of @fig:aps-cone.

::: proposition prop:aps-kernel (Recovery and the kernel) {lean="none: Mathlib has no recovery by a convex program"}
Let $A$ be an $m \times n$ matrix. The program "minimize $f(z)$ subject to $Az = Ax$" has a solution. The vector $x$ is its only solution if and only if $\ker A \cap D_x = \{0\}$.
:::

The proof is @exr:aps-kernel. In @fig:aps-cone the two kinds of $x$ have the angles $90$ and $180$ degrees at $x$. A line in a random direction misses the first cone with the probability $\frac12$, and it never misses the second one.

::: figure fig:aps-cone {fig=p8-aps-cone width=0.85 panels=2}
The ball $\lVert z \rVert_1 \le 1$, a point $x$ on its boundary, the set $x + D_x$, shaded, and the line $x + \ker A$. Only a part of each unbounded set is drawn. The thin lines are the axes. (a) For $x = (1, 0)$ the line meets $x + D_x$ only in $x$. (b) For $x = (\frac12, \frac12)$ the cone is a half-plane. The line goes through the interior of the ball, and $x$ is not recovered.
:::

A larger cone is harder to miss. For a Gaussian matrix the width of the cone on the sphere counts the measurements.

::: theorem thm:aps-escape-recovery (Exact recovery from Gaussian measurements) {lean="none: rests on thm:gcp-escape"}
Let $x \ne 0$, let $T$ be the set of the unit vectors in the closure of $D_x$, and let $t \ge 0$. Let $A$ be an $m \times n$ matrix with independent $N(0, 1)$ entries. If
$$ m \ge ( w(T) + t )^2 + 1 , $$ {#eq:aps-measurements}
then $x$ is the only solution of the program of @prop:aps-kernel with a probability of at least $1 - e^{-t^2/2}$.
:::

::: proof
For $t = 0$ there is nothing to prove. Let $t > 0$. The set $T$ is closed, and it contains $-x/\lvert x \rvert$. Since $a_m \ge \sqrt{m - 1} \ge w(T) + t$, @thm:gcp-escape gives $\mathbb{P}(\ker A \cap T \ne \emptyset) \le e^{-(a_m - w(T))^2/2} \le e^{-t^2/2}$. If $\ker A \cap T = \emptyset$, then $\ker A \cap D_x = \{0\}$, because both are closed under positive multiples. Now use @prop:aps-kernel.
:::

Here $x$ is fixed before $A$ is drawn. The matrix that is good for one $x$ can fail for another one. @sec:aps-isometry treats all sparse vectors at once.

::: lemma lem:aps-descent-width (Width for sparse vectors) {lean="none: not in Mathlib"}
Let $x \in \mathbb{R}^n$ have exactly $s \ge 1$ nonzero coordinates, and let $T$ be the set of the unit vectors in the cone @eq:aps-cone-l1. Then for every $\tau \ge 0$
$$ w(T)^2 \le s (1 + \tau^2) + (n - s) \, \mathbb{E} ( \lvert g_1 \rvert - \tau )_+^2 , $$ {#eq:aps-width-tau}
where $u_+ = \max(u, 0)$. In particular
$$ w(T)^2 \le 2s \log \frac ns + \frac54 s . $$ {#eq:aps-descent-width}
:::

::: proof
Let $h \in T$, and let $z$ be a vector with $z_j = \tau \operatorname{sgn} x_j$ for $j \in J$ and $\lvert z_j \rvert \le \tau$ for $j \notin J$. By @eq:aps-cone-l1 $\langle z, h \rangle \le 0$, so $\langle g, h \rangle \le \langle g - z, h \rangle \le \lvert g - z \rvert$. For $j \notin J$ take the point $z_j$ of $[-\tau, \tau]$ that is nearest to $g_j$. Then
$$ w(T)^2 \le \mathbb{E} \lvert g - z \rvert^2 = \sum_{j \in J} \mathbb{E} ( g_j - \tau \operatorname{sgn} x_j )^2 + \sum_{j \notin J} \mathbb{E} ( \lvert g_j \rvert - \tau )_+^2 , $$
which is @eq:aps-width-tau. The choice $\tau^2 = 2\log(n/s)$ gives @eq:aps-descent-width, see @exr:aps-width.
:::

::: example ex:aps-count (Ten nonzero coordinates among 1,000)
For $n = 1{,}000$ and $s = 10$ the bound @eq:aps-descent-width is $20 \log 100 + 12.5 = 104.6$. With $t = 3$ the condition @eq:aps-measurements holds for $m \ge 176$, and the probability is at least $1 - e^{-9/2} > 0.988$. The best $\tau$ in @eq:aps-width-tau, found by the program, gives $w(T)^2 \le 61.3$, and then $m = 119$ is enough. The sparse vector has only $20$ free parameters, ten places and ten values. The price for the unknown places is the factor $2 \log(n/s)$.
:::

@fig:aps-success shows how the recovery starts when $m$ grows. The change from failure to success is near the best bound @eq:aps-width-tau for $w(T)^2$, and @sec:aps-low-rank says why.

::: figure fig:aps-success {fig=p8-aps-success width=0.8}
The share of $50$ random vectors in $\mathbb{R}^{200}$ that are recovered from $m$ Gaussian measurements, for $s = 5$ (solid), $s = 10$ (dashed) and $s = 20$ (dotted), with at most $1{,}000$ steps of @alg:aps-l1. The vertical segments are at the least values of the bound @eq:aps-width-tau, $24.6$, $40.8$ and $65.8$. After three shares of $1$ in a row the share $1$ is drawn without a run. The horizontal axis starts at $10$.
:::

::: check chk:aps-recovery
1. Find $D_x$ for the norm $\lVert \cdot \rVert_1$ on $\mathbb{R}$ and $x = 1$. How many measurements does @prop:aps-kernel need?
2. Why does the theorem use the closure of $D_x$?
3. What does @eq:aps-descent-width say for $s = n$, and why is this no surprise?
:::
