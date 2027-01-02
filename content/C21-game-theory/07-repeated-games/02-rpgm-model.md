---
title: Repeated games
---

Let $G = (N, (A_i)_{i \in N}, (u_i)_{i \in N})$ be a finite strategic game (@def:sgam-strategic-game) with $N = \{ 1, \dots, n \}$. In this chapter $G$ is the *stage game*, and we call its strategies *actions*, so that the word "strategy" is free for the repeated game. We write $A = A_1 \times \dots \times A_n$ and $u = (u_1, \dots, u_n) \colon A \to \mathbb{R}^n$. A mixed action of player $i$ is a point $\alpha_i \in \Delta(A_i)$, and $u_i(\alpha)$ is the expected payoff of a mixed profile $\alpha$ (@def:sgam-mixed-extension, @prop:sgam-multilinear). We write $\overline{u}_i = \max_{a \in A} u_i(a)$ and $\underline{u}_i = \min_{a \in A} u_i(a)$.

## The model

Sometimes the players can see a common random event before they act, such as the toss of a coin in public. A *public device* is a finite set $\Omega$ with a probability vector $\pi$ on it, with $\pi(\omega) > 0$ for each $\omega \in \Omega$.

::: definition def:rpgm-repeated-game (Repeated game) {lean="none: no Lean tie is planned"}
Let $G$ be a finite stage game, let $\delta \in (0, 1)$, and let $(\Omega, \pi)$ be a public device. The **repeated game** $G^\infty(\delta)$ is played in the periods $t = 0, 1, 2, \dots$. At the start of period $t$ a point $\omega_t \in \Omega$ is drawn with the law $\pi$, independently of everything before, and all players see it. Then the players choose actions $a_i^t \in A_i$ at the same time, and at the end of the period all players see the profile $a^t$.

- A *history of length* $t$ is $h = (\omega_0, a^0, \dots, \omega_{t - 1}, a^{t - 1})$. $H^t$ is the set of these, with $H^0 = \{ \varnothing \}$, and $H = \bigcup_{t \ge 0} H^t$. We write $\ell(h)$ for the length of $h$.
- A *strategy* of player $i$ is a map $\sigma_i \colon H \times \Omega \to \Delta(A_i)$. A profile is $\sigma = (\sigma_1, \dots, \sigma_n)$, and $\sigma(h, \omega)$ is the product of the mixed actions $\sigma_i(h, \omega)$.
- The *payoff* of player $i$ is the normalized payoff @eq:rpgm-normalized-payoff of the expected stage payoffs:
$$ U_i(\sigma) = (1 - \delta) \sum_{t = 0}^{\infty} \delta^t \, x_{t, i}(\sigma) , \qquad x_t(\sigma) = \mathbb{E}_\sigma \, u(a^t) . $$
:::

If the players use the device, we say that the game has **public randomization**. Without it, $\Omega$ has one point, and we drop $\omega$ from the notation.

The expectation is a finite sum. A profile $\sigma$ gives the history $h \in H^t$ the probability
$$ \mathbb{P}_\sigma(h) = \prod_{s < t} \pi(\omega_s) \, \sigma(h_s, \omega_s)(a^s) , $$ {#eq:rpgm-history-probability}
where $h_s$ is the part of $h$ of length $s$. Then $x_t(\sigma) = \sum_{h \in H^t} \sum_{\omega} \sum_{a} \mathbb{P}_\sigma(h) \, \pi(\omega) \, \sigma(h, \omega)(a) \, u(a)$, and $\lvert x_{t, i}(\sigma) \rvert \le \max_a \lvert u_i(a) \rvert$, so the series for $U_i(\sigma)$ converges. The law of the histories of length $t$ depends only on what $\sigma$ does at histories of length less than $t$.

The repeated game is an extensive game (@def:exgm-extensive-game) that never ends. It has a chance move at the start of each period, and the moves of one period are simultaneous: a player who moves does not see the moves of the others in the same period. At the start of period $t$ all players know $h$ and then $\omega_t$, so the information of each player is public, and each player remembers all that he knew before. So every player has perfect recall, and the strategies above are the behavior strategies of @def:exgm-behavior-strategy. This is what *perfect monitoring* means: the actions of all players are seen, and only the mixed actions that produced them are hidden.

## Continuations and subgame perfection

For histories $h$ and $h'$, let $hh'$ be $h$ followed by $h'$. The *continuation* of $\sigma$ at $h$ is the profile $\sigma|_h$ with $\sigma|_h(h', \omega) = \sigma(hh', \omega)$. It is what $\sigma$ plays in the game that starts after $h$, and this game is again $G^\infty(\delta)$.

::: definition def:rpgm-subgame-perfect (Subgame perfect equilibrium of a repeated game) {lean="none: no Lean tie is planned"}
A profile $\sigma$ is a *Nash equilibrium* of $G^\infty(\delta)$ if $U_i(\sigma_i', \sigma_{-i}) \le U_i(\sigma)$ for each player $i$ and each strategy $\sigma_i'$. It is a *subgame perfect equilibrium* if $\sigma|_h$ is a Nash equilibrium for each $h \in H$.
:::

This is @def:exgm-subgame-perfect for the subgames that start at the histories $h$. A subgame also starts after $(h, \omega)$. Since $\pi(\omega) > 0$, a gain there would be a gain at $h$, so these subgames add no new condition (see @prop:rpgm-one-shot).

The payoff splits into the first period and the rest. The histories of length $t + 1$ are the sequences $(\omega, a) h'$ with $h' \in H^t$, and $\mathbb{P}_\sigma((\omega, a) h') = \pi(\omega) \, \sigma(\varnothing, \omega)(a) \, \mathbb{P}_{\sigma|_{(\omega, a)}}(h')$. Put this into the sum for $t \ge 1$, and take out one factor $\delta$. This gives
$$ U_i(\sigma) = \sum_{\omega} \pi(\omega) \sum_{a} \sigma(\varnothing, \omega)(a) \Bigl[ (1 - \delta) u_i(a) + \delta \, U_i\bigl( \sigma|_{(\omega, a)} \bigr) \Bigr] . $$ {#eq:rpgm-recursion}
The same step $k$ times gives, for each $k \ge 0$,
$$ U_i(\sigma) = (1 - \delta) \sum_{t < k} \delta^t x_{t, i}(\sigma) + \delta^k \sum_{h \in H^k} \mathbb{P}_\sigma(h) \, U_i(\sigma|_h) . $$ {#eq:rpgm-split}

## Minmax payoffs and feasible payoffs

::: definition def:rpgm-minmax (Minmax payoff) {lean="none: no Lean tie is planned"}
The **minmax payoff** of player $i$ is
$$ w_i = \min_{\alpha_{-i}} \ \max_{a_i \in A_i} u_i(a_i, \alpha_{-i}) , $$
where $\alpha_{-i}$ runs over the profiles $(\alpha_j)_{j \ne i}$ of *independent* mixed actions of the others. The vector $w = (w_1, \dots, w_n)$ is the *minmax point*. A profile $m^i$ is a *minmax profile against* $i$ if $m^i_{-i}$ attains the minimum and $m^i_i$ is a best response to it, so that $u_i(m^i) = w_i$.
:::

The minimum exists. The map $\alpha_{-i} \mapsto \max_{a_i} u_i(a_i, \alpha_{-i})$ is the largest of finitely many polynomials, so it is continuous. The product of the simplices $\Delta(A_j)$ is [[compact-set|compact]]. Since $u_i(\alpha_i, \alpha_{-i})$ is linear in $\alpha_i$, the maximum over mixed actions $\alpha_i$ is the same as over pure actions. So $w_i$ is the least payoff that the others can hold player $i$ to, if each of them draws his action on his own. For two players, $w_1$ is the value of the matrix game whose matrix has the entries $u_1(a_1, a_2)$, by @thm:zsum-minimax, and $w_2$ is the same with $u_2$. With three or more players the others could hold player $i$ lower if they could draw their actions together in secret (@exr:rpgm-correlated-punishers). The *pure minmax payoff* $\min_{a_{-i}} \max_{a_i} u_i(a_i, a_{-i})$ is at least $w_i$.

::: definition def:rpgm-feasible (Feasible and individually rational payoffs) {lean="none: no Lean tie is planned"}
The set of **feasible payoffs** is the convex hull $V = \operatorname{conv} \{ u(a) : a \in A \}$ (@def:cvxs-convex-hull). A vector $v \in \mathbb{R}^n$ is an **individually rational payoff** if $v_i \ge w_i$ for each $i$, and *strictly* individually rational if $v_i > w_i$ for each $i$. We write $V^{*} = \{ v \in V : v_i > w_i \text{ for all } i \}$.
:::

The payoff $u(\alpha)$ of a mixed profile is in $V$: it is the convex combination of the $u(a)$ with the weights $\prod_j \alpha_j(a_j)$. But $V$ is often larger. A public device adds the rest: a lottery that draws the pure profile $a_k$ with the probability $\lambda_k$, seen by all, lets the players play $a_k$ together. Its expected payoff is $\sum_k \lambda_k u(a_k)$, and every point of $V$ is of this form.

::: example ex:rpgm-bos (The battle of the sexes)
Take the battle of the sexes of @sec:sgam-opening, with the payoffs $(2, 1)$ at $(O, O)$, $(1, 2)$ at $(F, F)$ and $(0, 0)$ otherwise. If the column player plays $O$ with probability $q$, the row player gets $2q$ from $O$ and $1 - q$ from $F$. The larger of the two is least when $2q = 1 - q$, at $q = \frac13$, so $w_1 = \frac23$. In the same way, if the row player plays $O$ with probability $p$, the column player gets $p$ from $O$ and $2(1 - p)$ from $F$, and $w_2 = \frac23$ at $p = \frac23$. The pure minmax payoffs are $1$: against a pure action, a player can always meet the other.

The mixed equilibrium $(p, q) = (\frac23, \frac13)$ gives the row player $2 \cdot \frac29 + \frac13 \cdot \frac23 = \frac23$, and the column player also $\frac23$. So at this equilibrium each player gets exactly his minmax payoff.

$V$ is the triangle with the corners $(0, 0)$, $(2, 1)$ and $(1, 2)$, with the sides on the lines $y = x/2$, $y = 2x$ and $x + y = 3$. The individually rational part is the pentagon with the corners $(\frac23, \frac23)$, $(\frac43, \frac23)$, $(2, 1)$, $(1, 2)$ and $(\frac23, \frac43)$ (@fig:rpgm-feasible). The point $(\frac32, \frac32)$ is in it. It is the payoff of a fair public coin that chooses $(O, O)$ or $(F, F)$. It is not the payoff $u(\alpha)$ of any mixed profile: $u_1(\alpha) = u_2(\alpha)$ forces $\alpha_1(O) + \alpha_2(O) = 1$, and then $u_1(\alpha) + u_2(\alpha) = 6 \alpha_1(O) (1 - \alpha_1(O)) \le \frac32$.
:::

::: figure fig:rpgm-feasible {fig=c21-rpgm-feasible width=0.55}
The battle of the sexes. The feasible payoffs form the triangle with the corners $(0, 0)$, $(2, 1)$ and $(1, 2)$. The dashed lines are at the minmax payoffs $w_1 = w_2 = \frac23$, and the shaded pentagon holds the individually rational payoffs. The point $(\frac23, \frac23)$ is the mixed equilibrium.
:::

::: example ex:rpgm-pd-sets (The prisoner's dilemma)
In the prisoner's dilemma, $D$ gives at least $1$ against each action, and $D$ by the other holds a player to $1$, so $w = (1, 1)$. $V$ is the quadrilateral with the corners $(1, 1)$, $(5, 0)$, $(3, 3)$ and $(0, 5)$. Its sides lie on the lines $x + 4y = 5$, $3x + 2y = 15$, $2x + 3y = 15$ and $4x + y = 5$. The individually rational part is the quadrilateral with the corners $(1, 1)$, $(\frac{13}{3}, 1)$, $(3, 3)$ and $(1, \frac{13}{3})$ of @fig:rpgm-opening.
:::

## The two limits

::: proposition prop:rpgm-minmax-bound (Minmax bound) {lean="none: no Lean tie is planned"}
Let $\sigma$ be a profile of $G^\infty(\delta)$, with or without public randomization.

1. The payoff vector $U(\sigma)$ lies in $V$.
2. If $\sigma$ is a Nash equilibrium, then $U_i(\sigma) \ge w_i$ for each player $i$.
:::

::: proof
The plan is to write $U(\sigma)$ as a limit of convex combinations of points of $V$, and to give player $i$ a strategy that earns at least $w_i$ in each period.

Part 1. The vector $x_t(\sigma) = \sum_{a} \mathbb{P}_\sigma(a^t = a) \, u(a)$ is a convex combination of the $u(a)$, so it is in $V$. The set $V$ is convex. It is also compact, since it is the image of the simplex $\Delta(A)$ under the continuous map $\lambda \mapsto \sum_a \lambda_a u(a)$. For $T \ge 1$ the point
$$ y_T = \frac{1 - \delta}{1 - \delta^T} \sum_{t < T} \delta^t x_t(\sigma) $$
is a convex combination of $x_0(\sigma), \dots, x_{T - 1}(\sigma)$, so $y_T \in V$. As $T \to \infty$, $1 - \delta^T \to 1$ and the partial sums converge, so $y_T \to U(\sigma)$. Since $V$ is closed, $U(\sigma) \in V$.

Part 2. Let $\tau_i$ be the strategy that, at each $(h, \omega)$, plays a pure best response to the profile $\sigma_{-i}(h, \omega) = (\sigma_j(h, \omega))_{j \ne i}$. Under $(\tau_i, \sigma_{-i})$, given that $(h, \omega)$ is reached, the others draw their actions independently with the laws $\sigma_j(h, \omega)$. They depend only on $(h, \omega)$, which all players see. So, given $(h, \omega)$, player $i$ expects
$$ \max_{a_i \in A_i} u_i\bigl( a_i, \sigma_{-i}(h, \omega) \bigr) \ge w_i , $$
by @def:rpgm-minmax. Average over the histories of length $t$: $x_{t, i}(\tau_i, \sigma_{-i}) \ge w_i$ for every $t$. So $U_i(\tau_i, \sigma_{-i}) \ge (1 - \delta) \sum_t \delta^t w_i = w_i$. Since $\sigma$ is a Nash equilibrium, $U_i(\sigma) \ge U_i(\tau_i, \sigma_{-i}) \ge w_i$.
:::

The proof of part 2 used that the others draw their actions independently, given what all players see. This is why the minmax of @def:rpgm-minmax is over independent mixed actions. So the payoffs of the Nash equilibria, and of the subgame perfect equilibria, lie in the set of feasible and individually rational payoffs. The rest of the chapter asks how much of this set they fill.

::: check chk:rpgm-model
1. Compute the payoff of the profile that plays $(C, C)$ in the even periods and $(D, D)$ in the odd periods of the prisoner's dilemma, and check that it lies in $V$.
2. In the battle of the sexes, is $(1, 1)$ individually rational? Is it the payoff of some mixed profile?
:::
