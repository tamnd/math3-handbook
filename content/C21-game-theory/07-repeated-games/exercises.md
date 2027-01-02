---
title: Exercises
---

::: exercise exr:rpgm-grim-general {level=1}
A prisoner's dilemma has the payoffs $u(C, C) = (R, R)$, $u(C, D) = (S, T)$, $u(D, C) = (T, S)$ and $u(D, D) = (P, P)$, with $T > R > P > S$. Show that grim trigger is a subgame perfect equilibrium of $G^\infty(\delta)$ if and only if $\delta \ge (T - R)/(T - P)$. Find this bound for the payoffs $(4, 4)$, $(0, 10)$, $(10, 0)$ and $(2, 2)$.
:::

::: exercise exr:rpgm-minmax-examples {level=1}
Find the minmax payoffs $w_1$ and $w_2$ and the pure minmax payoffs in these two games.

1. Matching pennies, with the payoffs $(1, -1)$ on the diagonal and $(-1, 1)$ off it.
2. Chicken, with the actions $C$ and $D$ and the payoffs $u(C, C) = (6, 6)$, $u(C, D) = (2, 7)$, $u(D, C) = (7, 2)$ and $u(D, D) = (0, 0)$.
:::

::: exercise exr:rpgm-chicken-feasible {level=1}
For the game of chicken of @exr:rpgm-minmax-examples, draw the feasible set $V$ and find its corners. Show that the feasible and individually rational payoffs form the quadrilateral with the corners $(2, 2)$, $(7, 2)$, $(6, 6)$ and $(2, 7)$. The stage game has a mixed equilibrium with the payoff vector $e = (\frac{14}{3}, \frac{14}{3})$. Which part of $V^{*}$ does @thm:rpgm-friedman give with this $e$?
:::

::: exercise exr:rpgm-finite-pd {level=1}
Show that every Nash equilibrium of the finitely repeated prisoner's dilemma $G^T$ plays $(D, D)$ at each history that it reaches with positive probability. Hint: take the last period in which some reached history has a positive probability of $C$, and let the player who may play $C$ there play $D$ at that history and at all later ones.
:::

::: exercise exr:rpgm-tft-never {level=2}
Take the prisoner's dilemma with the payoffs $(4, 4)$, $(0, 10)$, $(10, 0)$ and $(2, 2)$ of @exr:rpgm-grim-general.

1. Let player 2 use tit for tat. Player 1 plays $D$ in the even periods and $C$ in the odd periods. Show that player 1 gets $10/(1 + \delta)$.
2. Conclude that tit for tat against tit for tat is a Nash equilibrium for no $\delta$, although grim trigger is a subgame perfect equilibrium for $\delta \ge \frac34$.
3. In the notation of @exr:rpgm-grim-general, show that the same holds whenever $T + S > 2 R$.
:::

::: exercise exr:rpgm-correlated-punishers {level=2}
Three players play a game in which players 1 and 2 each choose $a$ or $b$ and always get $0$. Player 3 chooses $L$ or $R$. She gets $1$ with $L$ unless players 1 and 2 both choose $b$, and $1$ with $R$ unless both choose $a$; otherwise she gets $0$.

1. Show that $w_3 = \frac34$.
2. Suppose that players 1 and 2 toss a coin in secret and both play $a$ on heads and both play $b$ on tails. Show that player 3 gets at most $\frac12$.
3. Which step of the proof of @prop:rpgm-minmax-bound fails if players 1 and 2 can see a random event that player 3 cannot see?
:::

::: exercise exr:rpgm-two-equilibria {level=2}
In the stage game below each player chooses $C$, $D$ or $R$. The payoffs are $u(C, C) = (3, 3)$, $u(C, D) = (0, 4)$, $u(D, C) = (4, 0)$ and $u(D, D) = (2, 2)$. If exactly one player chooses $R$, both get $-1$, and $u(R, R) = (0, 0)$.

1. Show that $(D, D)$ and $(R, R)$ are Nash equilibria of the stage game and that $(C, C)$ is not.
2. In $G^T$ with $T \ge 2$, let both players play $C$ in the periods $t < T - 1$ and $D$ in the period $T - 1$, as long as only $(C, C)$ has been played. After any other profile, both play $R$ forever. Show that this is a subgame perfect equilibrium of $G^T$ if and only if $\delta \ge \frac12$.
:::

::: exercise exr:rpgm-friedman-pure {level=2}
Let the public device have one point, so that there is no public randomization. Let $\alpha$ be a Nash equilibrium of the mixed extension of $G$ with $e = u(\alpha)$, and let $a$ be a pure profile with $u_i(a) > e_i$ for each $i$. Let $d_i = \max_{a_i'} u_i(a_i', a_{-i})$. The profile plays $a$ until some profile other than $a$ occurs, and $\alpha$ after that. Show that it is a subgame perfect equilibrium if and only if
$$ \delta \ge \max_{i \in N} \frac{d_i - u_i(a)}{d_i - e_i} . $$
:::

::: exercise exr:rpgm-limit-pd {level=2}
In the prisoner's dilemma let $E(\delta)$ be the set of payoff vectors of the subgame perfect equilibria of $G^\infty(\delta)$, over all public devices. Let $Q$ be the quadrilateral with the corners $(1, 1)$, $(\frac{13}{3}, 1)$, $(3, 3)$ and $(1, \frac{13}{3})$.

1. Show that $Q$ is the set of feasible and individually rational payoffs, and that $E(\delta) \subset Q$ for each $\delta$.
2. Show that $v \in E(\delta)$ if $v \in V^{*}$ and $\delta \ge 5/(4 + \min(v_1, v_2))$.
3. Conclude that each point of $Q$ is a limit of points $v(\delta) \in E(\delta)$ as $\delta \to 1$.
:::

::: exercise exr:rpgm-l-period {level=2}
In the prisoner's dilemma the players play $(C, C)$ until some profile other than $(C, C)$ occurs. Then they play $(D, D)$ for $L \ge 1$ periods and go back to $(C, C)$. A profile other than $(D, D)$ in a period of punishment starts the $L$ periods again.

1. Write the automaton, with the states $R, P_1, \dots, P_L$, and compute the values of the states.
2. Show that the profile is a subgame perfect equilibrium if and only if $\delta^{L + 1} - 2 \delta + 1 \le 0$.
3. Show that $L = 1$ works for no $\delta$, that $L = 2$ works if and only if $\delta \ge (\sqrt5 - 1)/2$, and that the bound tends to $\frac12$ as $L \to \infty$.
:::

::: exercise exr:rpgm-cav-compute {level=2 compute=true}
The package `examples/C21/repeated` writes the game $\Gamma_n(p)$ of @def:rpgm-incomplete as an extensive game and solves it with the sequence form of the package `examples/C21/extensive`. Use it to compute $v_n(p)$ for $n = 1, 2, 3, 4$ and $p = 0, \frac18, \dots, 1$ in the examples *Hide* and *Reveal in part* of @ex:rpgm-cav-examples. Compare the numbers with $u$ and $\operatorname{cav} u$, and check the bounds of @thm:rpgm-cav-u.
:::

::: exercise exr:rpgm-lean-grim {level=2 lean=true}
In the prisoner's dilemma, grim trigger gives a player the sum $3/(1 - \delta)$ without the factor $1 - \delta$. A deviation in period $0$ gives $5 + \delta/(1 - \delta)$. Prove in Lean 4 with Mathlib that for $0 \le \delta < 1$ the first is at least the second if and only if $\delta \ge \frac12$.
:::

::: exercise exr:rpgm-fm-example {level=3 source=fudenberg1986}
Three players each choose $1$ or $2$. If all three choose the same action, each gets $1$; otherwise each gets $0$.

1. Show that $w = (0, 0, 0)$ and that $V$ is the segment from $(0, 0, 0)$ to $(1, 1, 1)$.
2. Let each player $i$ use the mixed action that plays $1$ with the probability $p_i$. Show that some player has an action that gives him at least $\frac14$.
3. Fix $\delta$ and a public device, and let $\beta$ be the infimum of the payoffs of player 1 over the subgame perfect equilibria of $G^\infty(\delta)$. Show that $\beta \ge (1 - \delta) \frac14 + \delta \beta$, so that $\beta \ge \frac14$. So no subgame perfect equilibrium gives less than $\frac14$, and the conclusion of part 2 of @thm:rpgm-fudenberg-maskin fails for this game, whose $V$ has no interior points.
:::

::: exercise exr:rpgm-self-generating-pd {level=2}
In the prisoner's dilemma with $\delta = \frac34$, let $L$ and $L'$ be the segments of @ex:rpgm-self-generation-pd, and let $W = L \cup L' \cup \{ (1, 1) \}$.

1. Let $(x, y) \in L$. If $y \le \frac94$, use $(D, C)$ and the promise $(\frac{4x - 5}{3}, \frac{4y}{3})$. If $y > \frac94$, use $(C, C)$ and the promise $(\frac{4x}{3} - 1, \frac{4y}{3} - 1)$. After every other profile promise $(1, 1)$. Show that these pairs are admissible with respect to $W$ and that $W$ is self-generating.
2. Conclude that $W \subset \mathcal{E}(\frac34)$.
3. Let $Q$ be the quadrilateral of @exr:rpgm-limit-pd. Show that for each $v \in Q$ there is a public device for which $G^\infty(\frac34)$ has a subgame perfect equilibrium with the payoff $v$. So, over all public devices, the subgame perfect equilibria of $G^\infty(\frac34)$ give exactly the points of $Q$.
:::

::: exercise exr:rpgm-concave-u {level=2}
In the setting of @sec:rpgm-cav-u, suppose that $u$ is concave.

1. Show that the nonrevealing strategy that plays an optimal strategy $x(p)$ of $D(p)$ in every period guarantees $u(p)$, and that no strategy of player 1 guarantees more than $u(p) + (C/\sqrt{n}) \sum_k \sqrt{p^k (1 - p^k)}$.
2. In the example *Hide* of @ex:rpgm-cav-examples, show that $v_1(p) = \min(p, 1 - p)$.
3. In the same example, player 1 plays the top row in state 1 and the bottom row in state 2 in every period. Show that player 2 can hold him to $\min(p, 1 - p)/n$. For which $n$ and $p$ is this less than $u(p)$?
:::

::: exercise exr:rpgm-order-root-n {level=4 source=zamir1992}
Let $K = \{ 1, 2 \}$, $p = \frac12$ and
$$ G^1 = \begin{pmatrix} 3 & -1 \\ -3 & 1 \end{pmatrix} , \qquad G^2 = \begin{pmatrix} 2 & -2 \\ -2 & 2 \end{pmatrix} . $$

1. Show that $u(p) = 0$ for every $p$, so that $\operatorname{cav} u = 0$.
2. Fix $n$ and let $\varepsilon = 1/(20 \sqrt{n})$. In every period, player 1 plays the top row with the probability $\frac12 + \varepsilon$ in state 1 and $\frac12 - \varepsilon$ in state 2, independently of the past. Let $q_t$ be the belief of player 2 in state 1 before period $t$. Show that, given the history, the expected payment in period $t$ is at least $\varepsilon (1 - 10 \lvert q_t - \frac12 \rvert)$.
3. Show that $\lvert q_{t + 1} - q_t \rvert \le \varepsilon/(1 - 2 \varepsilon)$, and deduce $\mathbb{E} \lvert q_t - \frac12 \rvert \le \sqrt{n} \, \varepsilon/(1 - 2 \varepsilon)$.
4. Conclude that $v_n(\frac12) \ge 1/(45 \sqrt{n})$. So the order $1/\sqrt{n}$ in @thm:rpgm-cav-u cannot be improved.
:::

## Talk about it

1. Grim trigger never forgives, and tit for tat forgives at once. Which rule would you use with a colleague, and why does the discount factor matter?
2. The folk theorem says that almost any outcome can be an equilibrium. Is this good news or bad news for a theory that should predict what people do?
3. In the example *Hide*, the informed player does best in a long game by acting as if he knew nothing. Where do people hide what they know in this way?
