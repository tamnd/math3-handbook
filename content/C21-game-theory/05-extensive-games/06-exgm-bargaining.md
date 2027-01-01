---
title: Bargaining by alternating offers
---

Two players must divide a dollar. If they cannot agree, neither gets anything, so each division of the dollar is a Nash equilibrium outcome, as in the ultimatum game. Rubinstein's model adds time. The players make offers in turn, a rejected offer costs a period, and both prefer a dollar today to a dollar tomorrow. Then subgame perfection picks exactly one outcome.

## The game

Player 1 proposes in the periods $t = 0, 2, 4, \dots$ and player 2 in the periods $t = 1, 3, 5, \dots$. A proposal is a division $(x, 1 - x)$ with $x \in [0, 1]$, where $x$ is the share of player 1. The other player accepts, and the game ends, or rejects, and the next period begins with a proposal of the player who rejected. A division $(x_1, x_2)$ agreed in period $t$ gives player $i$ the payoff $\delta_i^t x_i$, where $0 < \delta_i < 1$ is the *discount factor* of player $i$. If the players never agree, both get $0$. This game of **bargaining by alternating offers** is a game with perfect information without chance moves. Its histories are the lists of proposals and answers so far, and each proposal can be any number in $[0, 1]$.

Let $G_i$ be the game in which player $i$ proposes first, and let $j$ be the other player. A subgame in which player $i$ proposes in period $t$ is a copy of $G_i$, with the payoffs of each player $k$ multiplied by $\delta_k^t$. Multiplying the payoffs of a player by a positive number does not change her best responses, so the subgame perfect equilibria of that subgame are those of $G_i$. Below, we measure the payoffs in a subgame that starts in period $t$ in the units of period $t$, that is, divided by $\delta_k^t$. Two plays that agree on their first $2 T$ moves either end with the same agreement or pay player $i$ at most $\delta_i^T$, so the game is continuous at infinity (@sec:exgm-backward). Let
$$ x_1^* = \frac{1 - \delta_2}{1 - \delta_1 \delta_2} , \qquad x_2^* = \frac{1 - \delta_1}{1 - \delta_1 \delta_2} . $$ {#eq:exgm-rubinstein-shares}
A short computation gives $1 - x_i^* = \delta_j x_j^*$ for $\{ i, j \} = \{ 1, 2 \}$.

::: theorem thm:exgm-rubinstein (Rubinstein's theorem) {lean="none: no Lean tie is planned"}
Let $0 < \delta_1, \delta_2 < 1$. The game of bargaining by alternating offers has exactly one subgame perfect equilibrium in pure strategies. In it, each player $i$, when she proposes, offers the other player $j$ the share $\delta_j x_j^* = 1 - x_i^*$, and each player $j$, when she responds, accepts a proposal exactly when it gives her at least $\delta_j x_j^*$. Player 1 proposes $(x_1^*, 1 - x_1^*)$ in period $0$, and player 2 accepts.
:::

::: proof
The plan is: check the stated profile $s$ by @prop:exgm-one-shot; then bound the equilibrium payoffs from above and below until the bounds meet; then read off the strategies.

Existence. We check the one-shot deviations of $s$ in the units of the current period. Let player $j$ respond to a proposal that gives her $y$. If she accepts, she gets $y$. If she rejects and then follows $s$, she proposes in the next period, her proposal $(x_j^*, 1 - x_j^*)$ for herself is accepted, and she gets $\delta_j x_j^*$. So accepting exactly when $y \ge \delta_j x_j^*$ is optimal. Let player $i$ propose. A proposal that gives $j$ at least $\delta_j x_j^*$ is accepted and gives $i$ at most $1 - \delta_j x_j^* = x_i^*$, with equality for the share $\delta_j x_j^*$. A proposal that gives $j$ less is rejected; then $j$ offers $i$ the share $\delta_i x_i^*$, which $i$ accepts, and $i$ gets $\delta_i^2 x_i^* < x_i^*$. So no one-shot deviation is profitable, and $s$ is subgame perfect by @prop:exgm-one-shot.

Bounds. Let $M_i$ and $m_i$ be the supremum and the infimum of the payoffs of player $i$ over all subgame perfect equilibria of $G_i$, in the units of the first period of $G_i$. By the first part, applied to both games, these sets are not empty, and $0 \le m_i \le M_i \le 1$. A subgame perfect equilibrium gives a subgame perfect equilibrium of each subgame. After a rejection in $G_i$, the subgame is a copy of $G_j$ that starts one period later. So, in the units of the first period of $G_i$, player $j$ gets at least $\delta_j m_j$ and at most $\delta_j M_j$ after a rejection.

Claim A: $m_i \ge 1 - \delta_j M_j$. Fix an equilibrium of $G_i$ and $\varepsilon > 0$. If $i$ proposes a division that gives $j$ the share $\delta_j M_j + \varepsilon \le 1$, then $j$ must accept, since rejecting gives her at most $\delta_j M_j$ and the equilibrium is a Nash equilibrium of the subgame after the proposal. So $i$ can secure $1 - \delta_j M_j - \varepsilon$, and her payoff in the equilibrium is at least that; if $\delta_j M_j + \varepsilon > 1$, this bound is negative, and every payoff in $[0, 1]$ satisfies it. Let $\varepsilon \to 0$.

Claim B: $M_i \le 1 - \delta_j m_j$. Fix an equilibrium of $G_i$, and let $i$ propose a division that gives $j$ the share $y$ in period $0$. If $j$ accepts, accepting is optimal for her, so $y \ge \delta_j m_j$, and $i$ gets $1 - y \le 1 - \delta_j m_j$. If $j$ rejects, the play goes on in a copy of $G_j$ that starts one period later. Measured in the units of that period, $j$ gets at least $m_j$ there, and the payoffs of the two players add up to at most $1$. An agreement in period $t' \ge 0$ of the copy gives $\delta_i^{t'} x_i + \delta_j^{t'} x_j \le x_i + x_j = 1$, and perpetual disagreement gives $0$. So $i$ gets at most $1 - m_j$ in the units of period $1$, and in the units of period $0$
$$ \delta_i (1 - m_j) \le 1 - m_j \le 1 - \delta_j m_j . $$
In both cases $i$ gets at most $1 - \delta_j m_j$.

Combining the claims for both players,
$$ m_1 \ge 1 - \delta_2 M_2 \ge 1 - \delta_2 (1 - \delta_1 m_1) , \qquad M_1 \le 1 - \delta_2 m_2 \le 1 - \delta_2 (1 - \delta_1 M_1) , $$
so $m_1 (1 - \delta_1 \delta_2) \ge 1 - \delta_2 \ge M_1 (1 - \delta_1 \delta_2)$. Hence $m_1 = M_1 = x_1^*$, and in the same way $m_2 = M_2 = x_2^*$.

Strategies. Let $s'$ be any subgame perfect equilibrium. Consider a subgame in which $j$ responds to a share $y$. If she rejects, she gets exactly $\delta_j x_j^*$, since $m_j = M_j = x_j^*$. So she accepts every $y > \delta_j x_j^*$ and rejects every $y < \delta_j x_j^*$. Suppose that she rejects $y = \delta_j x_j^*$ in some subgame, and look at the proposer $i$ in the period before it. Every share $y > \delta_j x_j^*$ is accepted and gives $i$ the amount $1 - y < x_i^*$. Every share $y \le \delta_j x_j^*$ is rejected, and after it $j$ gets $x_j^*$ in a copy of $G_j$, so $i$ gets at most $\delta_i (1 - x_j^*) = \delta_i^2 x_i^* < x_i^*$. So $i$ gets less than $x_i^*$ with every proposal, against $m_i = x_i^*$. Hence $j$ accepts exactly the shares $y \ge \delta_j x_j^*$, as in $s$. Then the proposer gets $x_i^*$ only with the share $\delta_j x_j^*$: a larger share gives her less, and a smaller one is rejected and gives her at most $\delta_i^2 x_i^*$. So $s' = s$.
:::

## Numbers

For $\delta_1 = \delta_2 = \delta$ the share of player 1 is $1 / (1 + \delta)$, more than $\frac12$: proposing first is an advantage, which disappears as $\delta \to 1$. For $\delta = 0.9$ it is $\frac{10}{19} \approx 0.526316$.

::: example ex:exgm-rubinstein-numbers (A more patient player)
Let $\delta_1 = 0.9$ and $\delta_2 = 0.8$. Then $1 - \delta_1 \delta_2 = 0.28$, and
$$ x_1^* = \frac{0.2}{0.28} = \frac57 \approx 0.714286 , \qquad x_2^* = \frac{0.1}{0.28} = \frac{5}{14} \approx 0.357143 . $$
Player 1 proposes $(\frac57, \frac27)$ in period $0$, and player 2 accepts, since rejecting gives her $\delta_2 x_2^* = \frac27$. If player 2 rejected all the same, she would propose $(\frac{9}{14}, \frac{5}{14})$ in period $1$, and player 1 would accept, since $\frac{9}{14} = \delta_1 x_1^*$. The more patient player gets the larger share. With the roles changed, $\delta_1 = 0.8$ and $\delta_2 = 0.9$, player 1 gets only $\frac{5}{14}$ although she proposes first. @fig:exgm-rubinstein shows the offers.
:::

::: figure fig:exgm-rubinstein {fig=c21-exgm-rubinstein width=0.75}
Offers in Rubinstein's game for $\delta_1 = 0.9$ and $\delta_2 = 0.8$. The bars show the proposal in each period on the equilibrium strategies, if every earlier proposal had been rejected. They are in the units of period $0$: the dollar shrinks for player 1 by $0.9$ and for player 2 by $0.8$ per period. In the equilibrium player 2 accepts the first proposal.
:::

## Short periods

Let a period last $\Delta > 0$ units of time, and let $\delta_i = e^{-r_i \Delta}$ with rates $r_i > 0$. As $\Delta \to 0$,
$$ x_1^* = \frac{1 - e^{-r_2 \Delta}}{1 - e^{-(r_1 + r_2) \Delta}} \to \frac{r_2}{r_1 + r_2} , $$
since $(1 - e^{-c \Delta}) / \Delta \to c$ for each $c > 0$. The limit is the point $x \in [0, 1]$ where $x^{1/r_1} (1 - x)^{1/r_2}$ is largest, as the derivative of its logarithm, $\frac{1}{r_1 x} - \frac{1}{r_2 (1 - x)}$, shows. For equal rates the limit is $\frac12$, and the advantage of the first proposer disappears. Binmore, Rubinstein and Wolinsky proved a general form of this fact. Chapter 9 defines the Nash bargaining solution.

::: proposition prop:exgm-brw (Binmore, Rubinstein and Wolinsky) {lean="none: no Lean tie is planned"}
Take a model of bargaining by alternating offers, where offers are made at the times $0, \Delta, 2 \Delta, \dots$. Suppose that the preferences of the players over agreements and times satisfy the assumptions of Binmore, Rubinstein and Wolinsky. Then the outcome of the unique perfect equilibrium tends to a Nash bargaining solution of the problem of dividing the dollar as $\Delta \to 0$ [@binmorerubinsteinwolinsky1986, pp. 176, 179 and 180].
:::

We do not prove @prop:exgm-brw. The limit above is the case of exponential discounting.

::: check chk:exgm-bargaining
1. Check that $1 - x_1^* = \delta_2 x_2^*$ in @eq:exgm-rubinstein-shares.
2. For $\delta_1 = \delta_2 = 0.5$, what does player 1 propose, and what would player 2 propose in period $1$?
:::
