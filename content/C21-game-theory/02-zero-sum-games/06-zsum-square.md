---
title: Games on the square
---

Now each player chooses a number in $[0, 1]$. A mixed strategy is then a law on $[0, 1]$, and the set of laws is not a simplex in some $\mathbb{R}^d$. So neither @thm:zsum-minimax nor @thm:zsum-sion applies directly. We approximate the game by matrix games on finer and finer grids.

::: definition def:zsum-game-on-the-square (Game on the square) {lean="none: no Lean tie is planned"}
A **game on the square** is a zero-sum game $([0, 1], [0, 1], u)$ with a bounded Borel function $u$. Its mixed game has as strategies the laws $\mu$ and $\nu$ on $[0, 1]$, and the payoff
$$ U(\mu, \nu) = \int \!\! \int u(x, y) \, d\mu(x) \, d\nu(y) . $$
:::

By Fubini's theorem (@thm:fub-fubini), the order of the two integrals does not matter. Write $G_\mu(y) = \int u(x, y) \, d\mu(x)$ for what $\mu$ gets against the pure strategy $y$. Since $U(\mu, \nu) = \int G_\mu \, d\nu$ is an average of the values of $G_\mu$, and the point mass at $y$ is a law, we get
$$ \inf_\nu U(\mu, \nu) = \inf_{y \in [0, 1]} G_\mu(y) , $$ {#eq:zsum-square-reply}
as in @eq:zsum-pure-reply. The same holds for player 2 with $H_\nu(x) = \int u(x, y) \, d\nu(y)$ and $\sup_x H_\nu(x)$.

For a continuous $u$ let $\omega(h)$ be the largest change $|u(x, y) - u(x', y')|$ with $|x - x'| \le h$ and $|y - y'| \le h$. By @thm:uniform-continuity-rn, $\omega(h) \to 0$ as $h \to 0$. The grid game $A_k$ is the $(k + 1) \times (k + 1)$ matrix of the values $u(i/k, j/k)$, with $i, j = 0, \dots, k$.

::: theorem thm:zsum-square-minimax (Minimax theorem on the square) {lean="none: no Lean tie is planned"}
Let $u \colon [0, 1]^2 \to \mathbb{R}$ be continuous. Then the mixed game has a value $v$, both players have optimal laws, and $|\mathrm{val}(A_k) - v| \le \omega(1/k)$ for each $k$.
:::

The proof has four steps.

- An optimal strategy of the grid game $A_k$ is a law on $k + 1$ points.
- In the game on the square it guarantees $\mathrm{val}(A_k)$ up to $\omega(1/k)$, since each $y$ is near a grid point.
- So the lower and upper values differ by at most $2 \omega(1/k)$, which tends to $0$.
- A weak limit of the grid laws is an optimal law.

::: proof
Let $v_k = \mathrm{val}(A_k)$, let $p \in \Delta_{k + 1}$ be optimal for player 1 in $A_k$, and let $\mu_k$ put the mass $p_i$ at $i/k$. For $y \in [0, 1]$ choose $j$ with $|y - j/k| \le 1/k$. Then $|u(i/k, y) - u(i/k, j/k)| \le \omega(1/k)$, so
$$ G_{\mu_k}(y) = \sum_i p_i \, u(i/k, y) \ge \sum_i p_i \, u(i/k, j/k) - \omega(1/k) \ge v_k - \omega(1/k) . $$
By @eq:zsum-square-reply, $\underline{v} \ge v_k - \omega(1/k)$. In the same way an optimal strategy of player 2 in $A_k$ gives $\overline{v} \le v_k + \omega(1/k)$. With @eq:zsum-lower-upper,
$$ v_k - \omega(1/k) \le \underline{v} \le \overline{v} \le v_k + \omega(1/k) . $$
As $k \to \infty$ the gap tends to $0$, so $\underline{v} = \overline{v} = v$, and $|v_k - v| \le \omega(1/k)$.

The laws $\mu_k$ all live on $[0, 1]$, so they are a [[tight-family|tight family]] of laws on $\mathbb{R}$. By @prop:wconv-tight-real a subsequence $\mu_{k_l}$ converges weakly to a law $\mu$ on $\mathbb{R}$. The function $\min(1, \operatorname{dist}(x, [0, 1]))$ is bounded and continuous, with integral $0$ for each $\mu_k$, so its integral for $\mu$ is $0$ by @def:wconv-weak, and $\mu$ lives on $[0, 1]$. For a fixed $y$, the function $x \mapsto u(\min(1, \max(0, x)), y)$ is bounded and continuous on $\mathbb{R}$, so
$$ G_\mu(y) = \lim_l G_{\mu_{k_l}}(y) \ge \lim_l \big( v_{k_l} - \omega(1/k_l) \big) = v . $$
So $\mu$ is optimal for player 1 by @eq:zsum-square-reply. The argument for player 2 is the same.
:::

::: example ex:zsum-square-distance (The squared distance)
Let $u(x, y) = (x - y)^2$: player 2 wants to be near player 1, and player 1 wants to be far away. If player 2 plays $y = \frac12$, then $u(x, \frac12) \le \frac14$ for all $x$. If player 1 plays $0$ and $1$ with the probability $\frac12$ each, then
$$ G_\mu(y) = \tfrac12 y^2 + \tfrac12 (1 - y)^2 = \tfrac14 + \left( y - \tfrac12 \right)^2 \ge \tfrac14 . $$
So $v = \frac14$, as @fig:zsum-square shows. In pure strategies player 2 still gets $\frac14$, but player 1 gets only $\max_x \min_y (x - y)^2 = 0$, since $y = x$ is a reply to each $x$. So player 2 has a pure optimal strategy and player 1 must mix. For even $k$ the grid game $A_k$ contains the three points $0, \frac12, 1$, and its value is exactly $\frac14$.
:::

::: figure fig:zsum-square {fig=c21-zsum-square width=0.7}
The game $(x - y)^2$ against a pure strategy $y$ of player 2. The accent curve is $G_\mu(y) = \frac14 + (y - \frac12)^2$, which the mixture of $0$ and $1$ gets. The ink curve is $\max_x (x - y)^2$, the best that player 1 can get against $y$. Both curves touch the dashed line $\frac14$ at $y = \frac12$, so $\frac14$ is the value.
:::

Without compactness the theorem can fail, even when the strategy sets are countable.

::: proposition prop:zsum-wald (A game without a value) {lean="none: no Lean tie is planned"}
Let both players choose a positive integer, and let $u(i, j) = 1$ if $i > j$, $0$ if $i = j$, and $-1$ if $i < j$. In the mixed game, where the strategies are probability vectors $p$ and $q$ on $\{ 1, 2, \dots \}$ and $U(p, q) = \sum_{i, j} p_i q_j u(i, j)$, the lower value is $-1$ and the upper value is $1$.
:::

::: proof
Let $p$ be a strategy of player 1 and $\varepsilon > 0$. Choose $n$ with $\sum_{i \ge n} p_i < \varepsilon$. Against the pure strategy $n$, player 1 wins only with $i > n$ and loses with each $i < n$, so
$$ U(p, e_n) \le \varepsilon - (1 - \varepsilon) = -1 + 2 \varepsilon . $$
So $\inf_q U(p, q) = -1$ for each $p$, and $\underline{v} = -1$. Since $u(j, i) = -u(i, j)$, the same argument with the roles exchanged gives $\sup_p U(p, q) = 1$ for each $q$, and $\overline{v} = 1$.
:::

Whoever names the larger integer wins, and against a known mixture the other player names a number so large that it almost surely wins. Karlin and Peres give a similar game on $[0, 1]$ with a discontinuous payoff and the two values $-1$ and $1$ [@karlinperes2017, Exercise 2.e].

::: check chk:zsum-square
1. In @ex:zsum-square-distance, is the pure strategy $x = 0$ optimal for player 1?
2. In the proof of @prop:zsum-wald, where is it used that player 1 has infinitely many strategies?
:::
