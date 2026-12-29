---
title: Sion's minimax theorem
---

You choose $x \in [0, 1]$, an opponent chooses $y \in [0, 1]$, and you pay $(x - y)^2$. If you move first, the opponent picks the farther end, and your best choice $x = \frac12$ costs $\frac14$. If the opponent moves first, you copy $y$ and pay $0$. So $\min_x \max_y > \max_y \min_x$. Now let the opponent mix: $y = 1$ with probability $s$ and $y = 0$ otherwise. The expected payment $(1 - s) x^2 + s (1 - x)^2$ is convex in $x$ and linear in $s$. Its minimum over $x$ is $s (1 - s)$, at $x = s$, and the largest of these is $\frac14$, at $s = \frac12$. Against this mixture every $x$ pays at least $\frac14$, and $x = \frac12$ pays $\frac14$ against every $s$. So both orders give $\frac14$ in the mixed game.

The pure game fails because $(x - y)^2$ is not concave in $y$. The minimax theorem of C4 (@thm:ldual-von-neumann) covers bilinear payments on simplices. This section proves a much more general theorem, by compactness and connectedness.

## Quasiconvex functions and the theorem

A function $h$ on a convex set is [[quasiconvex-function|quasiconvex]] if each sublevel set $\{ h \le \beta \}$ is convex, and quasiconcave if $-h$ is quasiconvex. Convex functions and monotone functions on an interval are quasiconvex. In this section $X$ and $Y$ are nonempty convex subsets of real topological vector spaces, and $f \colon X \times Y \to \mathbb{R}$. For $y \in Y$ and $\beta \in \mathbb{R}$ write $L_\beta(y) = \{ x \in X : f(x, y) \le \beta \}$. We use two facts: a lower semicontinuous function on a compact space attains its minimum, and a convex set is connected, since segments are continuous paths.

The proof follows Komiya [@komiya1988]. @lem:frdl-sion-two treats two points of $Y$: if the sublevel sets of $f(\cdot, z)$ along a segment were never empty, they would jump between two disjoint closed sets, which connectedness forbids. Induction gives finitely many points, and compactness reduces the theorem to finitely many points.

In the two lemmas $f$ and $X$ satisfy the hypotheses of @thm:frdl-sion below.

::: lemma lem:frdl-sion-two (Two points) {lean="none: a step of the proof, which Mathlib does not state in this form"}
Let $y_1, y_2 \in Y$ and $\alpha < \min_x \max \big( f(x, y_1), f(x, y_2) \big)$. Then $\alpha < \min_x f(x, y_0)$ for some $y_0 \in Y$.
:::

::: proof
Suppose not: $\min_x f(x, z) \le \alpha$ for every $z \in Y$, so $L_\alpha(z) \ne \emptyset$. Choose $\beta$ with $\alpha < \beta < \min_x \max \big( f(x, y_1), f(x, y_2) \big)$. Let $A = L_\beta(y_1)$ and $B = L_\beta(y_2)$. They are closed, since $f(\cdot, y_i)$ is lower semicontinuous. They are disjoint, since a common point $x$ would have $\max_i f(x, y_i) \le \beta$.

Let $z_t = (1 - t) y_1 + t y_2$ for $t \in [0, 1]$. Quasiconcavity gives $f(x, z_t) \ge \min \big( f(x, y_1), f(x, y_2) \big)$, so $L_\beta(z_t) \subseteq A \cup B$. The set $L_\beta(z_t)$ is convex, hence connected, and it is not empty, since it contains $L_\alpha(z_t)$. So it lies in $A$ or in $B$, and not in both. Let $I = \{ t : L_\beta(z_t) \subseteq A \}$ and $J = \{ t : L_\beta(z_t) \subseteq B \}$. Then $I$ and $J$ are disjoint, $I \cup J = [0, 1]$, $0 \in I$ and $1 \in J$.

$I$ is closed. Let $t_n \in I$ with $t_n \to t$, and take $x \in L_\alpha(z_t)$. The map $t \mapsto z_t$ is continuous and $f(x, \cdot)$ is upper semicontinuous, so $\limsup_n f(x, z_{t_n}) \le f(x, z_t) \le \alpha < \beta$. So $x \in L_\beta(z_{t_n}) \subseteq A$ for large $n$. Then $L_\beta(z_t)$ meets $A$, so $t \in I$. In the same way $J$ is closed. This contradicts the connectedness of $[0, 1]$.
:::

::: lemma lem:frdl-sion-finite (Finitely many points) {lean="none: a step of the proof, which Mathlib does not state in this form"}
Let $y_1, \dots, y_n \in Y$ and $\alpha < \min_x \max_i f(x, y_i)$. Then $\alpha < \min_x f(x, y_0)$ for some $y_0 \in Y$.
:::

::: proof
Induction on $n$, for all compact convex $X$ at once. For $n = 1$ take $y_0 = y_1$. Let $n \ge 2$, and let $X' = L_\alpha(y_n)$. If $X' = \emptyset$, then $y_0 = y_n$ works, since the minimum of $f(\cdot, y_n)$ is attained. Otherwise $X'$ is compact, convex and nonempty, and the restriction of $f$ to $X' \times Y$ satisfies the hypotheses. On $X'$ we have $f(x, y_n) \le \alpha < \max_i f(x, y_i)$, so $\max_{i < n} f(x, y_i) > \alpha$ at every $x \in X'$, and the minimum over $X'$ is attained. The induction hypothesis gives $y' \in Y$ with $f(x, y') > \alpha$ for all $x \in X'$. Off $X'$ we have $f(x, y_n) > \alpha$. So $\max \big( f(x, y'), f(x, y_n) \big) > \alpha$ on $X$, and its minimum is attained, so it is $> \alpha$. @lem:frdl-sion-two gives $y_0$.
:::

::: theorem thm:frdl-sion (Sion's minimax theorem) {lean="none: Mathlib proves the equality as Sion.minimax', with infima and suprema in a complete linear order"}
Let $X$ be compact. Suppose that $f(\cdot, y)$ is lower semicontinuous and quasiconvex on $X$ for each $y \in Y$, and that $f(x, \cdot)$ is upper semicontinuous and quasiconcave on $Y$ for each $x \in X$. Then
$$ \min_{x \in X} \sup_{y \in Y} f(x, y) = \sup_{y \in Y} \min_{x \in X} f(x, y) . $$ {#eq:frdl-sion}
:::

::: proof
The function $\sup_y f(\cdot, y)$ is lower semicontinuous, as a supremum of such functions, so it attains its minimum on $X$, possibly $+\infty$. For every $x'$ and $y$, $\min_x f(x, y) \le f(x', y) \le \sup_{y} f(x', y)$. So the right side of @eq:frdl-sion is at most the left side.

Let $\alpha < \min_x \sup_y f(x, y)$. The sets $\{ x : f(x, y) > \alpha \}$ with $y \in Y$ are open and cover $X$. By compactness finitely many of them cover $X$, say for $y_1, \dots, y_n$. Then $\max_i f(x, y_i) > \alpha$ for all $x$, and the minimum over $X$ is attained, so $\alpha < \min_x \max_i f(x, y_i)$. By @lem:frdl-sion-finite, $\alpha < \min_x f(x, y_0) \le \sup_y \min_x f(x, y)$. Since $\alpha$ was arbitrary, the left side is at most the right side.
:::

The equality @eq:frdl-sion is **Sion's minimax theorem** [@sion1958]. The proof uses no Hausdorff property and no local convexity. Mathlib proves it by the same route, as `Sion.minimax'`. Let $Y$ be compact too. Then the supremum over $y$ on the right is attained, at some $\bar y$, and the minimum over $x$ on the left at some $\bar x$. This pair is a saddle point: $f(\bar x, y) \le f(\bar x, \bar y) \le f(x, \bar y)$ for all $x \in X$ and $y \in Y$. Mathlib has it as `Sion.exists_isSaddlePointOn`. The semicontinuity in $x$ makes $A$ and $B$ closed, and that in $y$ makes $I$ and $J$ closed. In @fig:frdl-sion the sublevel sets do not jump from $A$ to $B$: they become empty in between, where $\min_x f(x, z_t) > \beta$.

::: figure fig:frdl-sion {fig=c17-frdl-sion width=0.95}
The game $f(x, y) = (1 - y)(x - 0.2)^2 + y (x - 0.8)^2$ on $[0, 1]^2$, with the value $0.09$. (a) The functions $f(\cdot, 0)$ and $f(\cdot, 1)$, and the level $\beta = 0.06$. The sets $A$ and $B$ of @lem:frdl-sion-two are the parts below $\beta$. (b) The sets $L_\beta(z_t)$ for $t \in [0, 1]$. Each lies in $A$ or in $B$, and they are empty for $0.21 < t < 0.79$.
:::

For the mixed opening game take $X = Y = [0, 1]$, with $s \in Y$ the probability of $y = 1$. The payment $(1 - s) x^2 + s (1 - x)^2$ is continuous, convex in $x$ and linear in $s$, so the theorem applies.

## When compactness fails

Let $f(x, y) = y / (x + y)$ on $X = Y = [1, \infty)$. It is continuous and monotone in each variable, hence quasiconvex and quasiconcave in each. Here $\sup_y f(x, y) = 1$ and $\inf_x f(x, y) = 0$, so $\inf_x \sup_y f = 1 > 0 = \sup_y \inf_x f$. Only the compactness of $X$ fails. @exr:frdl-sion-semicontinuity shows that the semicontinuity cannot be dropped either.

::: check chk:frdl-minimax
Let $f(x, y) = \lvert x - y \rvert$ on $[0, 1]^2$. (a) Compute $\min_x \max_y f$ and $\max_y \min_x f$. (b) Let the second player choose $y = 1$ with probability $s$ and $y = 0$ otherwise. Find the value of the mixed game and a saddle point.
:::
