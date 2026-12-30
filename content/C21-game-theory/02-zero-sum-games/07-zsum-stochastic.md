---
title: Stochastic games
---

In a stochastic game the players meet again and again, and their actions change the matrix game that they play next. We study the discounted case, where a payoff $t$ stages from now counts with the weight $\delta^t$. The name is the title of a paper of Shapley of 1953 [@shapley1953a].

::: definition def:zsum-stochastic-game (Stochastic game) {lean="none: no Lean tie is planned"}
A **stochastic game** has a finite set $S$ of states and a discount factor $\delta \in (0, 1)$. Each state $s$ has finite sets $I_s$ and $J_s$ of actions, payoffs $r(s, i, j)$ and transition probabilities $p(s' \mid s, i, j) \ge 0$ with $\sum_{s'} p(s' \mid s, i, j) = 1$. Play starts at a state $s_0$. At stage $t = 0, 1, 2, \dots$, in the state $s_t$, the players choose $i_t \in I_{s_t}$ and $j_t \in J_{s_t}$ at the same time, player 2 pays $r_t = r(s_t, i_t, j_t)$, and the next state $s_{t + 1}$ is drawn with the law $p(\cdot \mid s_t, i_t, j_t)$. Player 1 gets $\sum_t \delta^t r_t$. A strategy gives a mixed action for each finite history of states and actions. It is a **stationary strategy** if the mixed action depends only on the current state.
:::

Some books multiply this sum by $1 - \delta$; we do not. For strategies $\sigma$ and $\tau$, the expected sum of the first $T$ payoffs is a finite sum over the histories of length $T$. These sums converge as $T \to \infty$, since with $R = \max |r|$ the terms after stage $T$ add to at most $R \delta^T / (1 - \delta)$. The limit is the payoff $\gamma_s(\sigma, \tau)$ of the zero-sum game that starts at $s$.

The tool is the dependence of $\mathrm{val}(A)$ on $A$. Write $\lVert A \rVert = \max_{i, j} |a_{ij}|$.

::: proposition prop:zsum-value-lipschitz (The value is 1-Lipschitz) {lean="none: no Lean tie is planned"}
For $m \times n$ matrices $A$ and $B$, $|\mathrm{val}(A) - \mathrm{val}(B)| \le \lVert A - B \rVert$. If $A \le B$ in each entry, then $\mathrm{val}(A) \le \mathrm{val}(B)$.
:::

::: proof
Let $c = \lVert A - B \rVert$. For $x \in \Delta_m$ and $y \in \Delta_n$, $x^{\mathsf T} A y \le x^{\mathsf T} B y + c$, since $x^{\mathsf T} (A - B) y$ is an average of entries of $A - B$. Take the maximum over $x$ and then the minimum over $y$: by @thm:zsum-minimax, $\mathrm{val}(A) \le \mathrm{val}(B) + c$. Exchange $A$ and $B$. If $A \le B$, the same argument works with $c = 0$.
:::

For $w \in \mathbb{R}^S$ and a state $s$, let $M_s(w)$ be the matrix game in which the payoff of the stage is followed by the discounted value $w$ of the next state:
$$ M_s(w)_{ij} = r(s, i, j) + \delta \sum_{s'} p(s' \mid s, i, j) \, w(s') . $$
The **Shapley operator** $\Psi \colon \mathbb{R}^S \to \mathbb{R}^S$ is $(\Psi w)(s) = \mathrm{val}(M_s(w))$.

::: theorem thm:zsum-shapley-stochastic (Discounted stochastic games) {lean="none: no Lean tie is planned"}
Give $\mathbb{R}^S$ the norm $\lVert w \rVert = \max_s |w(s)|$.

1. $\Psi$ is a [[contraction]] with the constant $\delta$. So it has exactly one fixed point $w^*$, and for each $w_0$ the iterates $w_k = \Psi^k w_0$ satisfy $\lVert w_k - w^* \rVert \le \delta^k \lVert w_0 - w^* \rVert$.
2. For each state $s$, the game that starts at $s$ has the value $w^*(s)$.
3. Let $x^*(s)$ and $y^*(s)$ be optimal strategies of the matrix game $M_s(w^*)$ for each $s$. The stationary strategies that play them are optimal from every state.
:::

::: proof
Part 1. The entries of $M_s(w) - M_s(w')$ are $\delta \sum_{s'} p(s' \mid s, i, j) (w(s') - w'(s'))$, so they are at most $\delta \lVert w - w' \rVert$ in absolute value. By @prop:zsum-value-lipschitz, $\lVert \Psi w - \Psi w' \rVert \le \delta \lVert w - w' \rVert$. The space $\mathbb{R}^S$ with this norm is complete, so @thm:cmap-banach gives $w^*$. The bound follows from $\lVert \Psi w - w^* \rVert = \lVert \Psi w - \Psi w^* \rVert \le \delta \lVert w - w^* \rVert$.

Parts 2 and 3. Let $\sigma^*$ be the stationary strategy of $x^*$, and let $\tau$ be any strategy of player 2. Fix a history $h_t$ of length $t$ that ends in the state $s_t$, and let $y_t$ be the mixed action of $\tau$ after it. Given $h_t$, the expected value of $r_t + \delta w^*(s_{t + 1})$ is
$$ x^*(s_t)^{\mathsf T} M_{s_t}(w^*) \, y_t \ge \mathrm{val}(M_{s_t}(w^*)) = w^*(s_t) . $$
Average over the finitely many histories of length $t$: $\mathbb{E}[r_t] \ge \mathbb{E}[w^*(s_t)] - \delta \, \mathbb{E}[w^*(s_{t + 1})]$. Multiply by $\delta^t$ and add over $t < T$. The right side telescopes:
$$ \mathbb{E} \Big[ \sum_{t < T} \delta^t r_t \Big] \ge w^*(s_0) - \delta^T \, \mathbb{E}[w^*(s_T)] \ge w^*(s_0) - \delta^T \lVert w^* \rVert . $$
As $T \to \infty$, $\gamma_{s_0}(\sigma^*, \tau) \ge w^*(s_0)$. In the same way the stationary strategy of $y^*$ gives $\gamma_{s_0}(\sigma, \tau^*) \le w^*(s_0)$ for every $\sigma$. So the lower value of the game from $s_0$ is at least $w^*(s_0)$ and the upper value is at most $w^*(s_0)$, and with @eq:zsum-lower-upper the value is $w^*(s_0)$ and both stationary strategies are optimal.
:::

So a discounted stochastic game is solved by its matrix games at the fixed point, and the computation is value iteration: start with $w_0 = 0$ and apply $\Psi$, which solves one matrix game for each state. The function `ValueIteration` does this in exact arithmetic.

::: example ex:zsum-quitting (A quitting game)
@fig:zsum-stochastic shows three states. In the state *play*, player 1 chooses Quit or Stay, and player 2 chooses Left or Right. Stay with Left pays $0$ and Stay with Right pays $1$, and play stays in *play*. Quit with Left pays $1$ and moves to the state *win*, which pays $1$ at each later stage; Quit with Right pays $0$ and moves to *lose*, which pays $0$ forever. So $w^*(\textit{win}) = 1/(1 - \delta)$ and $w^*(\textit{lose}) = 0$. With $w = w^*(\textit{play})$,
$$ M_{\textit{play}}(w^*) = \begin{pmatrix} 1/(1 - \delta) & 0 \\ \delta w & 1 + \delta w \end{pmatrix} . $$
Try $w = 1/(2 (1 - \delta))$. Then $(1 - \delta) M_{\textit{play}} = \frac12 \begin{pmatrix} 2 & 0 \\ \delta & 2 - \delta \end{pmatrix}$, and $y = (\frac12, \frac12)$ and $x = \left( \frac{1 - \delta}{2 - \delta}, \frac{1}{2 - \delta} \right)$ are equalizing with the entry $\frac12$. By @prop:zsum-equalizer, $\mathrm{val}(M_{\textit{play}}) = w$. So $w$ is the fixed point, and the value of the game from *play* is $1 / (2 (1 - \delta))$, half of the most that any play can pay. Player 1 quits at each stage with the probability $(1 - \delta)/(2 - \delta)$, which tends to $0$ as $\delta \to 1$. But the strategy that never quits guarantees only $0$, since then player 2 plays Left forever.
:::

::: figure fig:zsum-stochastic {fig=c21-zsum-stochastic width=0.8}
The quitting game of @ex:zsum-quitting. From *play*, the pair (Quit, Left) pays $1$ and leads to *win*, and (Quit, Right) pays $0$ and leads to *lose*. The two pairs with Stay pay $0$ or $1$ and stay in *play*. The states *win* and *lose* never end.
:::

Without discounting the question is harder, as the last sentence of the example suggests. One asks for a number that each player can guarantee in all long games at once. The abstract of the paper of Mertens and Neyman says only "Stochastic Games have a value" [@mertensneyman1981]. We have not opened the paper, so we do not state the sense of this value here.

::: check chk:zsum-stochastic
1. In a stochastic game with one state and $p = 1$, what is $w^*$?
2. Why does part 1 of the theorem need $\delta < 1$?
:::
