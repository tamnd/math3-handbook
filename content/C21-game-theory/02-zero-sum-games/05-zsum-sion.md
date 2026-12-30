---
title: Sion's minimax theorem
---

In the mixed game of a matrix, $u(x, y) = x^{\mathsf T} A y$ is linear in each variable, and the sets of strategies are simplices. The proof of @sec:zsum-minimax used both facts. Sion's theorem keeps only what the proof needs. Player 1 has a compact convex set and player 2 a convex set, and the payoff is quasiconcave and semicontinuous in $x$ and quasiconvex and semicontinuous in $y$. We follow the short proof of Komiya [@komiya1988], with the roles of the two players exchanged. It uses only compactness and the connectedness of a segment.

::: definition def:zsum-semicontinuous (Semicontinuous and quasiconcave functions) {lean="none: no Lean tie is planned"}
Let $S \subseteq \mathbb{R}^d$ and $f \colon S \to \mathbb{R}$. The function $f$ is *upper semicontinuous* if $\limsup_k f(s_k) \le f(s)$ for every sequence $s_k \to s$ in $S$, and *lower semicontinuous* if $-f$ is upper semicontinuous. If $S$ is convex, $f$ is *quasiconvex* if each set $\{ s \in S : f(s) \le \alpha \}$ is convex, as in @def:cvxf-quasiconvex with $f = +\infty$ off $S$, and *quasiconcave* if $-f$ is quasiconvex, that is, if each set $\{ f \ge \alpha \}$ is convex.
:::

A continuous function is semicontinuous in both senses, and a concave function is quasiconcave. A quasiconvex $f$ satisfies $f(z) \le \max(f(a), f(b))$ for each $z$ on the segment $[a, b]$, since the convex set $\{ f \le \max(f(a), f(b)) \}$ contains $a$ and $b$.

::: proposition prop:zsum-usc (Upper semicontinuous functions) {lean="none: no Lean tie is planned"}
Let $K \subseteq \mathbb{R}^d$ be nonempty and compact, and let $f, g \colon K \to \mathbb{R}$ be upper semicontinuous.

1. Each set $\{ s \in K : f(s) \ge c \}$ is closed.
2. The function $\min(f, g)$ is upper semicontinuous.
3. The function $f$ attains its maximum on $K$.
:::

::: proof
1. If $f(s_k) \ge c$ and $s_k \to s$, then $f(s) \ge \limsup_k f(s_k) \ge c$.
2. $\limsup_k \min(f(s_k), g(s_k)) \le \min(\limsup_k f(s_k), \limsup_k g(s_k)) \le \min(f(s), g(s))$.
3. Let $M = \sup_K f$, possibly $+\infty$, and choose $s_k \in K$ with $f(s_k) \to M$. By @thm:heine-borel and @thm:bolzano-weierstrass-rn a subsequence converges to some $s \in K$. Along it $f(s) \ge \limsup f(s_k) = M$. So $M$ is finite and $f(s) = M$.
:::

::: theorem thm:zsum-sion (Sion's minimax theorem) {lean="none: no Lean tie is planned"}
Let $X \subseteq \mathbb{R}^m$ be nonempty, compact and convex, let $Y \subseteq \mathbb{R}^n$ be nonempty and convex, and let $u \colon X \times Y \to \mathbb{R}$. Suppose that $u(\cdot, y)$ is upper semicontinuous and quasiconcave on $X$ for each $y \in Y$, and $u(x, \cdot)$ is lower semicontinuous and quasiconvex on $Y$ for each $x \in X$. Then
$$ \max_{x \in X} \inf_{y \in Y} u(x, y) = \inf_{y \in Y} \max_{x \in X} u(x, y) , $$ {#eq:zsum-sion}
and some $x^* \in X$ attains the maximum on the left.
:::

The proof has three steps. For $y \in Y$ and $c \in \mathbb{R}$, write $L_c(y) = \{ x \in X : u(x, y) \ge c \}$; it is closed and convex.

- Two points: if no $x$ gets $\alpha$ against both $y_1$ and $y_2$, then one point of the segment $[y_1, y_2]$ holds every $x$ below $\alpha$. This uses that a segment is connected.
- Finitely many points: the same holds for $y_1, \dots, y_k$, by induction on $k$ with a smaller set $X$.
- All points: the sets $L_c(y)$ for $c = \overline{v}$ have the finite intersection property, and compactness gives a point in all of them.

::: proof
By @prop:zsum-usc each $L_c(y)$ is closed, and each maximum below exists. Each $L_c(y)$ is convex since $u(\cdot, y)$ is quasiconcave.

*Two points.* Let $y_1, y_2 \in Y$ and $\alpha \in \mathbb{R}$ with $\max_x \min(u(x, y_1), u(x, y_2)) < \alpha$. We show that some $z \in [y_1, y_2]$ has $\max_x u(x, z) < \alpha$. Suppose not, so that $L_\alpha(z) \neq \emptyset$ for each $z$ in the segment. Choose $\beta$ with $\max_x \min(u(x, y_1), u(x, y_2)) < \beta < \alpha$. Then the closed sets $A = L_\beta(y_1)$ and $B = L_\beta(y_2)$ are disjoint. For $z \in [y_1, y_2]$ and each $x$, $u(x, z) \le \max(u(x, y_1), u(x, y_2))$, so $L_\beta(z) \subseteq A \cup B$. The convex set $L_\beta(z)$ lies in $A$ or in $B$. Indeed, if it had points $a \in A$ and $b \in B$, the segment from $a$ to $b$ would lie in $A \cup B$. Then the parameters $t \in [0, 1]$ of its points in $A$ and in $B$ would split $[0, 1]$ into two disjoint nonempty closed sets, against @thm:mcon-intervals.

Write $z_t = (1 - t) y_1 + t y_2$, and let $I$ and $J$ be the sets of $t \in [0, 1]$ with $L_\alpha(z_t) \subseteq A$ and with $L_\alpha(z_t) \subseteq B$. Since $L_\alpha(z_t)$ is a nonempty part of $L_\beta(z_t)$, the sets $I$ and $J$ are disjoint and cover $[0, 1]$, with $0 \in I$ and $1 \in J$. We show that $I$ is closed. Let $t_k \in I$ and $t_k \to t$, and suppose that $t \in J$. Take $x \in L_\alpha(z_t) \subseteq B$. Since $u(x, \cdot)$ is lower semicontinuous, $\liminf_k u(x, z_{t_k}) \ge u(x, z_t) \ge \alpha > \beta$, so $x \in L_\beta(z_{t_k})$ for large $k$. But $L_\beta(z_{t_k})$ contains the nonempty set $L_\alpha(z_{t_k}) \subseteq A$, so it lies in $A$, and $x \in A \cap B$, which is false. In the same way $J$ is closed, and $[0, 1]$ is split again, against @thm:mcon-intervals.

*Finitely many points.* We show by induction on $k$: if $y_1, \dots, y_k \in Y$ and $\max_x \min_i u(x, y_i) < \alpha$, then some $z \in Y$ has $\max_x u(x, z) < \alpha$. We prove this for all nonempty compact convex sets $X$ at once. For $k = 1$ take $z = y_1$. Let $k \ge 2$, and let $X' = L_\alpha(y_k)$. If $X'$ is empty, then $u(x, y_k) < \alpha$ for all $x$, and $z = y_k$ works. Otherwise $X'$ is nonempty, compact and convex, and $\min_{i < k} u(x, y_i) < \alpha$ for each $x \in X'$, so the maximum of this function on $X'$ is below $\alpha$. By the induction hypothesis for $X'$, some $y' \in Y$ has $u(x, y') < \alpha$ for all $x \in X'$. Then $\min(u(x, y'), u(x, y_k)) < \alpha$ for every $x \in X$, and the two-point step gives $z$.

*All points.* Let $\overline{v}$ be the right side of @eq:zsum-sion. It is below $+\infty$. If $\overline{v} = -\infty$, then by @eq:zsum-lower-upper $\inf_y u(x, y) = -\infty$ for every $x$, and both sides are $-\infty$. Let $\overline{v}$ be finite. For $y_1, \dots, y_k \in Y$, $\max_x \min_i u(x, y_i) \ge \overline{v}$, since otherwise the previous step gives $z$ with $\max_x u(x, z) < \overline{v}$. A maximizer of $\min_i u(\cdot, y_i)$ lies in $L_{\overline{v}}(y_1) \cap \dots \cap L_{\overline{v}}(y_k)$. So the closed sets $L_{\overline{v}}(y)$, $y \in Y$, have the [[finite-intersection-property|finite intersection property]] in the compact set $X$, and by @prop:cpt-fip some $x^*$ lies in all of them. Then $\overline{v} \le \inf_y u(x^*, y) \le \underline{v} \le \overline{v}$.
:::

For a matrix $A$, the function $x^{\mathsf T} A y$ on $\Delta_m \times \Delta_n$ satisfies all the hypotheses, so @thm:zsum-sion proves @thm:zsum-minimax again. It also gives saddle points in pure strategies. Let $X$ and $Y$ be compact and convex, and let $u$ be continuous, concave in $x$ and convex in $y$. Then by the theorem and its form for player 2 both players have optimal strategies, and @prop:zsum-saddle gives a saddle point (@exr:zsum-concave-convex).

Compactness, semicontinuity and quasiconcavity cannot be dropped. On $X = Y = [0, \infty)$ the function $u(x, y) = x - y$ is linear, but $\underline{v} = -\infty$ and $\overline{v} = +\infty$: compactness fails. Sion gives an example on $[0, 1]^2$ where only one semicontinuity fails [@sion1958, Remark 3.6]: let $u(x, y) = 0$ if $y = 0$ and $x < \frac12$, or $y = 1$ and $x \ge \frac12$, and $u(x, y) = 1$ otherwise. Every $x$ gets $0$ against $y = 0$ or $y = 1$, so $\underline{v} = 0$, and every $y$ allows $1$, so $\overline{v} = 1$. The quasiconcavity and quasiconvexity hold, and $u(x, \cdot)$ is lower semicontinuous, but $u(\cdot, 1)$ is not upper semicontinuous at $x = \frac12$. Last, $u(x, y) = (x - y)^2$ on $[0, 1]^2$ is continuous and convex in $y$, but not quasiconcave in $x$, and $\underline{v} = 0 < \frac14 = \overline{v}$.

::: remark rem:zsum-sion-mathlib (Sion's theorem in Mathlib)
Mathlib has the theorem as `Sion.exists_isSaddlePointOn`, in topological vector spaces, with the proof of Komiya. In it the first variable is the minimizer, both sets are compact, and the conclusion is a saddle point in the sense of `IsSaddlePointOn`. The minimax inequality of @eq:zsum-lower-upper is `iSup₂_iInf₂_le_iInf₂_iSup₂`, for values in a complete linear order such as `EReal`.
:::

::: check chk:zsum-sion
1. Is the function $\lceil x \rceil$ on $[0, 2]$ upper or lower semicontinuous? Is it quasiconcave?
2. Where does the proof use that $X$ is compact?
:::
