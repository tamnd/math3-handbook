---
title: Cooperation by threats
---

Take the prisoner's dilemma of @sec:sgam-opening, with the actions $C$ (cooperate) and $D$ (defect).

|  | $C$ | $D$ |
| --- | --- | --- |
| $C$ | $(3, 3)$ | $(0, 5)$ |
| $D$ | $(5, 0)$ | $(1, 1)$ |

Played once, the game has one Nash equilibrium, $(D, D)$, since $D$ is better than $C$ against each action of the other player. Now let the two players play it in the periods $t = 0, 1, 2, \dots$, and let each player see both actions at the end of each period. A player values a stream of payoffs $x_0, x_1, x_2, \dots$ by
$$ (1 - \delta) \sum_{t = 0}^{\infty} \delta^t x_t , $$ {#eq:rpgm-normalized-payoff}
with a discount factor $\delta \in (0, 1)$. The factor $1 - \delta$ makes the weights $(1 - \delta) \delta^t$ add up to $1$, so a constant stream $x_t = c$ has the value $c$. This is the *normalized payoff*, and it is on the same scale as the payoffs of the game. One can read $\delta$ as $1/(1 + r)$ for an interest rate $r$ per period. One can also read it as the probability that the play goes on for one more period. In both readings, short periods give a $\delta$ near $1$ [@kandori2008, pp. 4 and 7].

## Grim trigger

Consider this strategy for each player: play $C$ in period $0$, and play $C$ in period $t$ if both players played $C$ in all periods before $t$; otherwise play $D$. If both players use it, both play $C$ in every period, and each gets $3$.

Can a player gain by a change of plan? Suppose that player 1 plays $D$ first in period $k$. In period $k$ he gets $5$ instead of $3$. From period $k + 1$ on, player 2 plays $D$, so player 1 gets at most $1$ in each period. The periods before $k$ are the same in both plays. So the deviation pays at most
$$ (1 - \delta) \Bigl( \sum_{t < k} 3 \delta^t + 5 \delta^k + \sum_{t > k} \delta^t \Bigr) , $$
and the plan gives $(1 - \delta) \sum_t 3 \delta^t$. The difference is $\delta^k$ times $(1 - \delta) 5 + \delta - 3 = 2 - 4 \delta$. So no deviation pays if and only if $\delta \ge \frac12$. In the units of the sum $\sum_t \delta^t x_t$ without the factor $1 - \delta$, the condition reads
$$ \frac{3}{1 - \delta} \ge 5 + \frac{\delta}{1 - \delta} . $$ {#eq:rpgm-grim-condition}

So for $\delta \ge \frac12$ the pair of strategies is a Nash equilibrium of the repeated game, and cooperation lasts forever. The threat is also credible. After a defection, both players play $D$ in every later period. A stage equilibrium played in every period is an equilibrium of what remains (@lem:rpgm-stage-nash). @ex:rpgm-grim proves that the pair is a subgame perfect equilibrium exactly when $\delta \ge \frac12$.

## The question

Threats can do more than this. If the players alternate between $(C, C)$ and $(D, D)$, each gets $(3 + \delta)/(1 + \delta)$, a number between $1$ and $3$, and grim trigger after a deviation supports this too when $\delta$ is large. So the repeated game has many equilibria, with many payoffs. Which payoff vectors can a subgame perfect equilibrium give? Two limits are clear. A payoff vector must be an average of the payoff vectors $u(a)$ of the game, so it lies in their convex hull, the quadrilateral of @fig:rpgm-opening. And each player can get at least $1$ in each period by playing $D$, so no equilibrium gives him less than $1$. The folk theorem of @sec:rpgm-fudenberg-maskin says that these are the only limits for patient players. Each point of the quadrilateral with both coordinates above $1$ is an equilibrium payoff for all $\delta$ near enough to $1$, if the players can also draw a common lottery in each period (@sec:rpgm-model).

The name "folk theorem" says that game theorists expected a result of this kind long before it was stated and proved [@kandori2008, p. 7]. @sec:rpgm-model gives the model, @sec:rpgm-finite shows that a finite horizon can destroy all cooperation, and @sec:rpgm-automata gives the main tool, a test of strategies one period at a time.

::: check chk:rpgm-opening
1. With $\delta = 0.4$, what does player 1 get if he plays $D$ in every period against grim trigger? Compare it with $3$.
2. Check that the stream $3, 1, 3, 1, \dots$ has the normalized payoff $(3 + \delta)/(1 + \delta)$.
:::
