---
title: The start, and the milestone
---

@thm:pfol-short-step needs a start: a pair $(x_0, t_0)$ with $\lambda_{t_0}(x_0) \le 1/9$. In practice we know only some point $y_0 \in \operatorname{int} Q$. This section finds a start from $y_0$ and counts all the Newton steps. The count is the milestone of the theory.

The quality of $y_0$ enters through its position relative to the analytic centre $x_F$. Put
$$ \pi = \inf \{ s > 0 : x_F + (y_0 - x_F)/s \in Q \} . $$
This is the gauge of $Q - x_F$ at $y_0 - x_F$. Since $y_0$ is an interior point, $\pi < 1$, and $1 - \pi$ is small when $y_0$ is near the boundary. We also put $V = \max_Q \langle c, \cdot \rangle - \min_Q \langle c, \cdot \rangle$, which is positive since $c \ne 0$.

::: theorem thm:pfol-milestone (Path-following from a known interior point) {lean="none: self-concordant barriers are not in Mathlib"}
Let $Q$, $\varphi$ and $c$ be as in @sec:pfol-path, let $y_0 \in \operatorname{int} Q$, and let $0 < \varepsilon \le 1$. There is a method that uses at most
$$ 3 + 9 \sqrt{\nu} \Big( \log \frac{108 \, \nu^2}{1 - \pi} + \log \frac{16 \, \nu^2}{\varepsilon} \Big) $$ {#eq:pfol-milestone}
Newton steps and stops at a point $x \in \operatorname{int} Q$ with $\langle c, x \rangle - c^* \le \varepsilon V$.
:::

The proof has four parts. (1) Two estimates compare dual norms at different points. (2) An auxiliary path leads from $y_0$ towards $x_F$. (3) One Newton step switches to the central path. (4) The short steps of @thm:pfol-short-step finish, and we count.

::: proof
(1) Two estimates. By @thm:scbr-dikin, $x + h \in \operatorname{int} Q$ whenever $\lVert h \rVert_x < 1$, and by @thm:scbr-centre, $Q$ lies in the ellipsoid $\{ y : \lVert y - x_F \rVert_{x_F} \le \nu + 2 \sqrt{\nu} \}$.

(F1) $\lVert \varphi'(y_0) \rVert_{x_F}^* \le \nu / (1 - \pi)$. Take $\pi < \pi' < 1$. Then $w = x_F + (y_0 - x_F)/\pi'$ lies in $Q$, because the set of admissible $s$ in the definition of $\pi$ is closed upwards by convexity. For $\lVert h \rVert_{x_F} < 1$ we have
$$ y_0 + (1 - \pi') h = \pi' w + (1 - \pi')(x_F + h) , $$
and this point lies in $\operatorname{int} Q$ by @lem:cvxs-segment, since $x_F + h$ is an interior point. By @prop:scbr-semiboundedness at $y_0$, $(1 - \pi') \langle \varphi'(y_0), h \rangle \le \nu$. The same holds for $-h$. So $\lVert \varphi'(y_0) \rVert_{x_F}^* \le \nu / (1 - \pi')$ for every such $\pi'$.

(F2) $\lVert s \rVert_x^* \le (\nu + 2 \sqrt{\nu}) \lVert s \rVert_{x_F}^*$ for every $x \in \operatorname{int} Q$. If $\lVert h \rVert_x < 1$, then $x + h$ and $x - h$ lie in $Q$, so in the ellipsoid. The triangle inequality gives $\lVert h \rVert_{x_F} \le \nu + 2 \sqrt{\nu}$, and $\langle s, h \rangle \le \lVert s \rVert_{x_F}^* \lVert h \rVert_{x_F}$.

In the same way, $x_F \pm h \in Q$ for $\lVert h \rVert_{x_F} < 1$, so $2 \langle c, h \rangle \le V$ and $\lVert c \rVert_{x_F}^* \le V/2$.

(2) The auxiliary path. Put $d = - \varphi'(y_0)$ and $g_\tau(x) = \tau \langle d, x \rangle + \varphi(x)$. For $\tau = 1$ the point $y_0$ minimizes $g_1$. Put $u = \gamma / (\beta + \sqrt{\nu})$ as in @thm:pfol-short-step. We make $\tau$ smaller by the factor $1 + u$ and then make one full Newton step for $g_\tau$. If the decrement $\lVert \tau d + \varphi'(x) \rVert_x^*$ was at most $\beta$, then for $\tau^+ = \tau/(1 + u)$
$$ \lVert \tau^+ d + \varphi'(x) \rVert_x^* \le \beta + \frac{u}{1 + u} \lVert \tau d \rVert_x^* \le \beta + u (\beta + \sqrt{\nu}) = \frac14 , $$
since $\lVert \tau d \rVert_x^* \le \beta + \sqrt{\nu}$ as in the proof of @prop:pfol-gap. The rest of the proof of @thm:pfol-short-step goes through word for word. After $k_1$ steps, $\tau = (1 + u)^{-k_1}$, and by (F2) and (F1)
$$ \lVert \varphi'(x) \rVert_x^* \le \beta + \tau \lVert d \rVert_x^* \le \frac19 + \tau \, \frac{\nu (\nu + 2 \sqrt{\nu})}{1 - \pi} . $$
Since $\nu + 2 \sqrt{\nu} \le 3 \nu$, the last term is at most $1/36$ once $(1 + u)^{k_1} \ge 108 \nu^2 / (1 - \pi)$. Then $\lVert \varphi'(x) \rVert_x^* \le 5/36$.

(3) The switch. Put $t_0 = 1 / (9 \lVert c \rVert_x^*)$. Then $\lambda_{t_0}(x) \le 1/9 + 5/36 = 1/4$, and one full Newton step for $f_{t_0}$ gives a point $x_0$ with $\lambda_{t_0}(x_0) \le 1/9$, by @thm:scbr-newton. By (F2), $1/t_0 \le 9 (\nu + 2 \sqrt{\nu}) V / 2$.

(4) The count. After $k_2$ short steps from $(x_0, t_0)$, @thm:pfol-short-step gives
$$ \langle c, x_{k_2} \rangle - c^* \le \frac{41 \nu}{36 \, t_0 (1 + u)^{k_2}} \le \frac{41 \nu (\nu + 2 \sqrt{\nu})}{8 \, (1 + u)^{k_2}} \, V \le \frac{16 \nu^2}{(1 + u)^{k_2}} \, V . $$
So $(1 + u)^{k_2} \ge 16 \nu^2 / \varepsilon$ suffices. In the proof of @thm:pfol-short-step we saw $\log(1 + u) \ge 1 / (9 \sqrt{\nu})$. So we may take $k_1$ and $k_2$ as the smallest integers at least $9 \sqrt{\nu} \log(108 \nu^2 / (1 - \pi))$ and $9 \sqrt{\nu} \log(16 \nu^2 / \varepsilon)$. With the step of the switch, $k_1 + 1 + k_2$ is at most @eq:pfol-milestone.
:::

The method never computes $x_F$ or $\pi$. Phase one stops when $\lVert \varphi'(x) \rVert_x^* \le 5/36$, which it can test, and the theorem only bounds when that happens. @fig:pfol-phase-one shows both paths on the program of the volume.

::: figure fig:pfol-phase-one {fig=c17-pfol-phase-one width=0.85}
The two phases on the program of the volume. The dashed curve is the auxiliary path $\tau \mapsto \operatorname{argmin} g_\tau$ from $y_0 = (0.3, 1.75)$, where $\tau = 1$, to the analytic centre $x_F$, where $\tau = 0$. Phase one leaves it near $x_F$. The solid curve is the central path from $x_F$ to the solution $(3, 1)$. Here $\pi \approx 0.851$.
:::

For a fixed $\varepsilon$ the count is $O(\sqrt{\nu} \log(\nu / (1 - \pi)))$. Two things decide the cost of a method: the parameter $\nu$, which enters the number of steps, and the cost of one Newton step. @tbl:pfol-costs lists both for the main programs. Here $n$ is the number of variables.

| Set $Q$ | barrier | $\nu$ | cost of $\varphi''(x)$ |
|---|---|---|---|
| $m$ rows $\langle a_i, x \rangle \le b_i$ | $- \sum_i \log (b_i - \langle a_i, x \rangle)$ | $m$ | $O(m n^2)$ |
| $\lVert F x + g \rVert \le \langle f, x \rangle + e$, $F$ with $\ell$ rows | $- \log \big( (\langle f, x \rangle + e)^2 - \lVert F x + g \rVert^2 \big)$ | $2$ | $O(\ell n^2)$ |
| $B - \sum_i x_i A_i \succeq 0$ in $\mathbb{S}^k$ | $- \log \det (B - \sum_i x_i A_i)$ | $k$ | $O(n k^3 + n^2 k^2)$ |
| hyperbolic program of degree $m$ | $- \log p$ (@thm:hpbl-barrier) | $m$ | depends on $p$ |
| any $Q$ without a line | the barrier of @cor:scbr-all-domains | at most $n + 1$ | no explicit formula |

: The parameter and the cost of the Hessian for the main barriers. Each Newton step also solves an $n \times n$ system, in $O(n^3)$ operations. {#tbl:pfol-costs}

For the semidefinite row, the entries of the Hessian are $\operatorname{tr}(S^{-1} A_i S^{-1} A_j)$ with $S = B - \sum_i x_i A_i$. The products $S^{-1} A_i$ cost $O(n k^3)$ and the traces $O(n^2 k^2)$. In the Lorentz row the parameter is $2$ whatever the size of $F$, so a program with $r$ such constraints has $\nu = 2r$. The barrier of the last row is the logarithm of an integral in high dimension (@sec:scbr-entropic). In general a method can only estimate it, so this row matters mainly for the theory.

::: check chk:pfol-milestone
(a) For the program of the volume, with $\nu = 5$, $\pi = 0.851$ and $\varepsilon = 10^{-6}$, evaluate @eq:pfol-milestone. (b) What is $\pi$ when $y_0 = x_F$? (c) Why does the proof use the auxiliary path, instead of short steps on $f_t$ that start at $y_0$ with a small $t$?
:::
