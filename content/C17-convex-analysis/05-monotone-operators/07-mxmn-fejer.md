---
title: Fejér sequences and averaged maps
---

Project a point onto a disk, then onto a half-plane, then onto the disk again, and go on. If the two sets meet, each projection moves the point no farther from any common point $z$. So the distance to $z$ never increases. Does the sequence converge? This section answers the question for a large class of maps, and @sec:mxmn-splitting uses the answer for each splitting method.

## Fejér monotone sequences

::: definition def:mxmn-fejer (Fejér monotone sequence) {lean="none: Mathlib has no Fejér monotone sequences"}
Let $S \subseteq H$ be nonempty. A sequence $(x_k)$ in $H$ is a **Fejér monotone sequence** with respect to $S$ when $\lVert x_{k + 1} - z \rVert \le \lVert x_k - z \rVert$ for all $z \in S$ and all $k \ge 0$.
:::

Such a sequence is bounded, and $\lVert x_k - z \rVert$ converges for each $z \in S$, since a nonincreasing sequence of nonnegative numbers converges. This is not enough for convergence. On the circle of radius $1$ about $0$ in $\mathbb{R}^2$, rotate a point by a fixed angle at each step. The sequence is Fejér monotone with respect to $\{ 0 \}$, and it does not converge. The missing condition concerns the cluster points.

::: lemma lem:mxmn-opial (Opial's lemma) {lean="none: Mathlib has no Fejér monotone sequences"}
Let $S \subseteq H$ be nonempty, and let $(x_k)$ satisfy two conditions.

1. For each $z \in S$, the sequence $\lVert x_k - z \rVert$ converges.
2. Every weak cluster point of $(x_k)$ lies in $S$.

Then $(x_k)$ converges weakly to a point of $S$.
:::

::: proof
By (1) with one $z \in S$, the sequence is bounded. By @thm:wtop-reflexive-ball, every subsequence has a weakly convergent subsequence, so weak cluster points exist. Let $y$ and $y'$ be two weak cluster points, with $x_{k_j} \rightharpoonup y$ and $x_{m_j} \rightharpoonup y'$. Both lie in $S$ by (2). Now
$$ \lVert x_k - y \rVert^2 - \lVert x_k - y' \rVert^2 = 2 \langle x_k, y' - y \rangle + \lVert y \rVert^2 - \lVert y' \rVert^2 . $$
By (1) the left side converges, so $\langle x_k, y' - y \rangle$ converges to some $\ell$. Along the two subsequences, $\langle y, y' - y \rangle = \ell = \langle y', y' - y \rangle$. Subtract: $\lVert y' - y \rVert^2 = 0$. So there is one weak cluster point $y$.

Suppose $x_k \not\rightharpoonup y$. Then there are $v \in H$, $\varepsilon > 0$ and a subsequence with $\lvert \langle x_{k_j} - y, v \rangle \rvert \ge \varepsilon$. This subsequence is bounded, so it has a weakly convergent subsequence, whose limit is a weak cluster point different from $y$. This is a contradiction.
:::

The proof uses two facts about $H$. Bounded sequences have weakly convergent subsequences. The difference $\lVert x - y \rVert^2 - \lVert x - y' \rVert^2$ is a continuous affine function of $x$, so it converges along weakly convergent sequences. Condition (2) cannot be dropped. In $\mathbb{R}^2$ let $S = \{ (1, 0), (-1, 0) \}$ and let $x_k$ be $(0, 1)$ for even $k$ and $(0, -1)$ for odd $k$. All distances to points of $S$ equal $\sqrt 2$, and the sequence does not converge.

## Averaged maps

A map $N \colon H \to H$ is [[nonexpansive-map|nonexpansive]] when it is $1$-Lipschitz. Its [[fixed-point|fixed points]] form $\operatorname{Fix} N = \{ x : N x = x \}$.

::: definition def:mxmn-averaged (Averaged operator) {lean="none: Mathlib has no averaged operators"}
Let $\alpha \in (0, 1)$. A map $T \colon H \to H$ is an **averaged operator**, more precisely $\alpha$-averaged, when $T = (1 - \alpha) I + \alpha N$ for some nonexpansive $N \colon H \to H$.
:::

By @eq:mxmn-firm, $T$ is firmly nonexpansive exactly when $2T - I$ is nonexpansive, that is when $T$ is $\frac12$-averaged. So every resolvent $J_{\lambda A}$ of a maximally monotone $A$ is $\frac12$-averaged, and so is every projection $P_C = J_{N_C}$.

::: lemma lem:mxmn-averaged (A test for averaged maps) {lean="none: Mathlib has no averaged operators"}
Let $\alpha \in (0, 1)$. A map $T \colon H \to H$ is $\alpha$-averaged if and only if, for all $x, y \in H$,
$$ \lVert T x - T y \rVert^2 + \frac{1 - \alpha}{\alpha} \lVert (I - T) x - (I - T) y \rVert^2 \le \lVert x - y \rVert^2 . $$ {#eq:mxmn-averaged}
:::

::: proof
Put $N = I - (I - T)/\alpha$, so that $T = (1 - \alpha) I + \alpha N$. Let $d = x - y$ and $e = (I - T) x - (I - T) y$. Then $T x - T y = d - e$ and $N x - N y = d - e/\alpha$. Expanding both sides,
$$ \lVert d - e \rVert^2 + \frac{1 - \alpha}{\alpha} \lVert e \rVert^2 - \lVert d \rVert^2 = - 2 \langle d, e \rangle + \frac{\lVert e \rVert^2}{\alpha} = \alpha \bigl( \lVert N x - N y \rVert^2 - \lVert d \rVert^2 \bigr) . $$
So @eq:mxmn-averaged holds for all $x, y$ exactly when $N$ is nonexpansive.
:::

::: proposition prop:mxmn-composition (Compositions of averaged maps) {lean="none: Mathlib has no averaged operators"}
Let $T_1$ be $\alpha_1$-averaged and $T_2$ be $\alpha_2$-averaged. Then $T_1 T_2$ is $\alpha$-averaged with
$$ \alpha = \frac{\alpha_1 + \alpha_2 - 2 \alpha_1 \alpha_2}{1 - \alpha_1 \alpha_2} . $$
In particular the composition of two projections onto closed convex sets is $\frac23$-averaged.
:::

::: proof
Put $\kappa_i = \alpha_i/(1 - \alpha_i)$ and $\kappa = \alpha/(1 - \alpha)$. A computation gives $1 - \alpha = (1 - \alpha_1)(1 - \alpha_2)/(1 - \alpha_1 \alpha_2)$, and then $\kappa = \kappa_1 + \kappa_2$. Fix $x, y$, put $u = T_2 x$ and $v = T_2 y$, and let $e_2 = (I - T_2) x - (I - T_2) y$ and $e_1 = (I - T_1) u - (I - T_1) v$. By @lem:mxmn-averaged for $T_2$ and for $T_1$,
$$ \lVert x - y \rVert^2 - \lVert T_1 u - T_1 v \rVert^2 \ge \frac{\lVert e_2 \rVert^2}{\kappa_2} + \frac{\lVert e_1 \rVert^2}{\kappa_1} . $$
Also $(I - T_1 T_2) x - (I - T_1 T_2) y = e_1 + e_2$. By the Cauchy-Schwarz inequality in $\mathbb{R}^2$,
$$ \lVert e_1 + e_2 \rVert^2 \le \bigl( \lVert e_1 \rVert + \lVert e_2 \rVert \bigr)^2 \le (\kappa_1 + \kappa_2) \Bigl( \frac{\lVert e_1 \rVert^2}{\kappa_1} + \frac{\lVert e_2 \rVert^2}{\kappa_2} \Bigr) . $$
So $\lVert T_1 T_2 x - T_1 T_2 y \rVert^2 + \lVert e_1 + e_2 \rVert^2 / \kappa \le \lVert x - y \rVert^2$. Since $1/\kappa = (1 - \alpha)/\alpha$, @lem:mxmn-averaged finishes the proof. For $\alpha_1 = \alpha_2 = \frac12$ the formula gives $\frac12 / \frac34 = \frac23$.
:::

::: lemma lem:mxmn-demiclosed (Fixed points of a nonexpansive map) {lean="none: Mathlib has no demiclosedness principle"}
Let $N \colon H \to H$ be nonexpansive.

1. $\operatorname{Fix} N$ is closed and convex.
2. If $x_k \rightharpoonup x$ and $x_k - N x_k \to 0$, then $x \in \operatorname{Fix} N$.
:::

::: proof
(1) For $x \in \operatorname{Fix} N$ and $y \in H$, $\lVert x - N y \rVert \le \lVert x - y \rVert$. Expand both squares: $2 \langle x, y - N y \rangle \le \lVert y \rVert^2 - \lVert N y \rVert^2$. Conversely, if $x$ satisfies this inequality for $y = x$, then $\lVert x - N x \rVert^2 \le 0$. So $\operatorname{Fix} N$ is the intersection over $y$ of the closed convex sets $\{ x : 2 \langle x, y - N y \rangle \le \lVert y \rVert^2 - \lVert N y \rVert^2 \}$.

(2) Put $r_k = \lVert x_k - N x_k \rVert$ and $s_k = \lVert x_k - x \rVert$, which is bounded by @prop:wtop-bounded. Then $\lVert x_k - N x \rVert \le r_k + \lVert N x_k - N x \rVert \le r_k + s_k$. Also $\lVert x_k - N x \rVert^2 = s_k^2 + 2 \langle x_k - x, x - N x \rangle + \lVert x - N x \rVert^2$. So
$$ \lVert x - N x \rVert^2 \le r_k^2 + 2 r_k s_k - 2 \langle x_k - x, x - N x \rangle , $$
and the right side tends to $0$.
:::

## The Krasnosel'skiĭ-Mann iteration

For an $\alpha$-averaged $T = (1 - \alpha) I + \alpha N$, the **Krasnosel'skiĭ-Mann iteration** is $x_{k + 1} = T x_k = x_k + \alpha (N x_k - x_k)$. Note that $\operatorname{Fix} T = \operatorname{Fix} N$.

::: theorem thm:mxmn-krasnoselskii-mann (Krasnosel'skiĭ-Mann theorem) {lean="none: Mathlib has no averaged operators"}
Let $T \colon H \to H$ be $\alpha$-averaged with $\operatorname{Fix} T \ne \emptyset$, let $x_0 \in H$, and let $x_{k + 1} = T x_k$. Put $d = \operatorname{dist}(x_0, \operatorname{Fix} T)$.

1. $(x_k)$ is Fejér monotone with respect to $\operatorname{Fix} T$.
2. $\sum_{k \ge 0} \lVert x_k - T x_k \rVert^2 \le \frac{\alpha}{1 - \alpha} d^2$.
3. $\lVert x_k - T x_k \rVert$ does not increase, so $(k + 1) \lVert x_k - T x_k \rVert^2 \le \frac{\alpha}{1 - \alpha} d^2$.
4. $(x_k)$ converges weakly to a point of $\operatorname{Fix} T$.
:::

::: proof
(1, 2) Let $z \in \operatorname{Fix} T$. @eq:mxmn-averaged with $x = x_k$ and $y = z$ gives
$$ \lVert x_{k + 1} - z \rVert^2 + \frac{1 - \alpha}{\alpha} \lVert x_k - T x_k \rVert^2 \le \lVert x_k - z \rVert^2 . $$
So the sequence is Fejér monotone. Adding over $k = 0, \dots, n$ gives $\frac{1 - \alpha}{\alpha} \sum_{k \le n} \lVert x_k - T x_k \rVert^2 \le \lVert x_0 - z \rVert^2$. Take the infimum over $z$ and let $n \to \infty$.

(3) $\lVert x_{k + 1} - T x_{k + 1} \rVert = \lVert T x_k - T x_{k + 1} \rVert \le \lVert x_k - x_{k + 1} \rVert = \lVert x_k - T x_k \rVert$. So the terms of the sum in (2) do not increase, and the first $k + 1$ terms are each at least $\lVert x_k - T x_k \rVert^2$.

(4) By (2), $x_k - N x_k = (x_k - T x_k)/\alpha \to 0$. Let $x$ be a weak cluster point. @lem:mxmn-demiclosed gives $x \in \operatorname{Fix} N = \operatorname{Fix} T$. With (1), @lem:mxmn-opial applies.
:::

The condition $\alpha < 1$ cannot be dropped. The rotation $N$ by $90°$ in $\mathbb{R}^2$ is nonexpansive with $\operatorname{Fix} N = \{ 0 \}$, and $x_{k + 1} = N x_k$ returns to $x_0$ after four steps. With $\alpha = \frac12$ the map $T = \frac12 (I + N)$ multiplies lengths by $\lvert (1 + i)/2 \rvert = 1/\sqrt 2$. So $x_k \to 0$, with $\lVert x_k - T x_k \rVert = 2^{-(k + 1)/2} \lVert x_0 \rVert$. The bound in (3) is $(k + 1)^{-1/2} \lVert x_0 \rVert$, which is larger, as it must be.

::: example ex:mxmn-alternating (Alternating projections)
Let $D$ be the closed unit disk about $0$ in $\mathbb{R}^2$, and let $E = \{ x : x_1 + x_2 \ge 1.2 \}$. The point $(0.6, 0.6)$ has norm $0.849 < 1$, so $D \cap E \ne \emptyset$. By @prop:mxmn-composition, $T = P_D P_E$ is $\frac23$-averaged. Its fixed points are the points of $D \cap E$. Indeed, let $T x = x$, $y = P_E x$ and $z \in D \cap E$. @eq:mxmn-averaged for the two $\frac12$-averaged projections gives $\lVert y - z \rVert^2 + \lVert x - y \rVert^2 \le \lVert x - z \rVert^2$ and $\lVert x - z \rVert^2 + \lVert y - x \rVert^2 \le \lVert y - z \rVert^2$. Adding gives $x = y$, so $x \in E$, and $x = P_D x \in D$. @thm:mxmn-krasnoselskii-mann shows that the iterates converge to a point of $D \cap E$, here in norm because the dimension is finite. @fig:mxmn-fejer shows the first iterates.
:::

::: figure fig:mxmn-fejer {fig=c17-mxmn-fejer width=0.7}
Alternating projections between the unit disk $D$ and the half-plane $E = \{ x_1 + x_2 \ge 1.2 \}$, with $x_{k + 1} = P_D P_E x_k$ and $x_0 = (1.6, -1.2)$. The dashed circles about the point $z = (0.6, 0.6)$ of $D \cap E$ pass through the iterates $x_0, x_1, x_2$, and their radii decrease.
:::

::: check chk:mxmn-fejer
1. Is the identity map $\alpha$-averaged? For which $\alpha$ is $T = -I$ averaged?
2. Compute $\alpha$ in @prop:mxmn-composition for $\alpha_1 = \alpha_2 = \frac23$.
3. Let $T x = \frac12 x$ on $\mathbb{R}$. Check @eq:mxmn-averaged with $\alpha = \frac14$.
:::
