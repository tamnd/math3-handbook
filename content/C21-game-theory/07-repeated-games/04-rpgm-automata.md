---
title: Strategies as automata
---

A strategy of the repeated game is a rule for infinitely many histories. To test a profile we need a test that looks at one period at a time. Chapter 5 gave such a test, @prop:exgm-one-shot. But it is for games with perfect information and pure strategies, and it allows chance moves only in finite games. A repeated game has simultaneous moves, and the public device is a chance move in an infinite game. So we state and prove the test again for repeated games. The proof follows the proof of @prop:exgm-one-shot.

## The one-shot deviation principle

Fix a profile $\sigma$ of $G^\infty(\delta)$, a history $h$ and a point $\omega \in \Omega$. After $(h, \omega)$, if the players follow $\sigma$, player $i$ expects
$$ V_i(\sigma \mid h, \omega) = \sum_{a \in A} \sigma(h, \omega)(a) \Bigl[ (1 - \delta) u_i(a) + \delta \, U_i\bigl( \sigma|_{h(\omega, a)} \bigr) \Bigr] . $$
By @eq:rpgm-recursion for $\sigma|_h$, $U_i(\sigma|_h) = \sum_\omega \pi(\omega) V_i(\sigma \mid h, \omega)$. A *one-shot deviation* of player $i$ at $(h, \omega)$ is a strategy that differs from $\sigma_i$ only at the one point $(h, \omega)$. If it plays the action $a_i' \in A_i$ there, player $i$ expects after $(h, \omega)$
$$ D_i(\sigma \mid h, \omega, a_i') = \sum_{a_{-i}} \sigma_{-i}(h, \omega)(a_{-i}) \Bigl[ (1 - \delta) u_i(a_i', a_{-i}) + \delta \, U_i\bigl( \sigma|_{h(\omega, (a_i', a_{-i}))} \bigr) \Bigr] , $$
since from the next period on, all players follow $\sigma$ again. If the deviation plays a mixed action $\alpha_i'$ at $(h, \omega)$, its value is $\sum_{a_i'} \alpha_i'(a_i') D_i(\sigma \mid h, \omega, a_i')$. This is linear in $\alpha_i'$, so a mixed one-shot deviation gains only if some pure one gains.

::: proposition prop:rpgm-one-shot (One-shot deviation principle for repeated games) {lean="none: no Lean tie is planned"}
A profile $\sigma$ of $G^\infty(\delta)$, with or without public randomization, is a subgame perfect equilibrium if and only if
$$ V_i(\sigma \mid h, \omega) \ge D_i(\sigma \mid h, \omega, a_i') $$ {#eq:rpgm-one-shot}
for every player $i$, every history $h \in H$, every $\omega \in \Omega$ and every action $a_i' \in A_i$.
:::

::: proof
The plan is as for @prop:exgm-one-shot. The payoffs change little after a long time, so a profitable deviation can be cut to finitely many periods. Then its periods can be removed one at a time, from the last one.

Suppose that $\sigma$ is subgame perfect, and that @eq:rpgm-one-shot fails at $(h, \omega, a_i')$. Let $\sigma_i'$ be the one-shot deviation that plays $a_i'$ at $(h, \omega)$. No history after $h(\omega, a)$ is equal to $h$, so $(\sigma_i', \sigma_{-i})$ and $\sigma$ have the same continuation at $h(\omega, a)$ for each $a$. So @eq:rpgm-recursion gives
$$ U_i\bigl( (\sigma_i', \sigma_{-i})|_h \bigr) - U_i(\sigma|_h) = \pi(\omega) \bigl( D_i(\sigma \mid h, \omega, a_i') - V_i(\sigma \mid h, \omega) \bigr) > 0 , $$
since $\pi(\omega) > 0$. So $\sigma|_h$ is not a Nash equilibrium, a contradiction.

Conversely, suppose that @eq:rpgm-one-shot holds everywhere, and that $\sigma|_h$ is not a Nash equilibrium for some $h$. The conditions for $\sigma|_h$ are among the conditions for $\sigma$, at the histories $hh'$. So we can replace $\sigma$ by $\sigma|_h$ and assume that $h = \varnothing$. Then some player $i$, some strategy $\tau_i$ and some $\varepsilon > 0$ have $U_i(\tau_i, \sigma_{-i}) > U_i(\sigma) + \varepsilon$.

*Cutting.* Let $M = \max_a \lvert u_i(a) \rvert$, and choose $T$ with $2 M \delta^T < \varepsilon$. For $0 \le k \le T$ let $\tau^k$ agree with $\tau_i$ at the histories of length less than $k$ and with $\sigma_i$ at the others. So $\tau^0 = \sigma_i$. The profiles $(\tau_i, \sigma_{-i})$ and $(\tau^T, \sigma_{-i})$ give the same law to the histories of length at most $T$. In @eq:rpgm-split with $k = T$, their first terms are equal, and their last terms differ by at most $2 M \delta^T$, since payoffs lie in $[-M, M]$. So $U_i(\tau^T, \sigma_{-i}) > U_i(\tau_i, \sigma_{-i}) - \varepsilon > U_i(\sigma)$.

*Removing the last period.* We show that $U_i(\tau^k, \sigma_{-i}) \le U_i(\tau^{k - 1}, \sigma_{-i})$ for $1 \le k \le T$. Since $\tau^0 = \sigma_i$, this gives $U_i(\tau^T, \sigma_{-i}) \le U_i(\sigma)$, a contradiction. The strategies $\tau^k$ and $\tau^{k - 1}$ differ only at the histories of length $k - 1$. So the two profiles give the same law to the histories of length at most $k - 1$, and the same first term in @eq:rpgm-split with $k - 1$ periods. For a history $h$ of length $k - 1$, the continuation of $(\tau^{k - 1}, \sigma_{-i})$ at $h$ is $\sigma|_h$. The continuation of $(\tau^k, \sigma_{-i})$ plays $\tau_i(h, \cdot)$ in its first period and then follows $\sigma$. So by @eq:rpgm-recursion and @eq:rpgm-one-shot,
$$ U_i\bigl( (\tau^k, \sigma_{-i})|_h \bigr) = \sum_\omega \pi(\omega) \sum_{a_i'} \tau_i(h, \omega)(a_i') \, D_i(\sigma \mid h, \omega, a_i') \le \sum_\omega \pi(\omega) V_i(\sigma \mid h, \omega) = U_i(\sigma|_h) . $$
Average over $h$ with the common law, and use @eq:rpgm-split with $k - 1$ periods.
:::

The bound $2 M \delta^T$ is the continuity at infinity of @eq:exgm-continuity-infinity. The test must hold at every history, also at histories that $\sigma$ never reaches: these are where the threats live.

## Automata

Many strategies need to remember only a little of the past. An automaton records this little.

::: definition def:rpgm-automaton (Automaton) {lean="none: no Lean tie is planned"}
An *automaton* for a profile of $G^\infty(\delta)$ is a tuple $(Q, q^0, f, \phi)$ of a set $Q$ of *states*, an *initial state* $q^0 \in Q$, an *output* $f \colon Q \times \Omega \to \prod_i \Delta(A_i)$ and a *transition* $\phi \colon Q \times \Omega \times A \to Q$. It defines the state $q(h)$ of each history by $q(\varnothing) = q^0$ and $q(h(\omega, a)) = \phi(q(h), \omega, a)$, and the profile $\sigma(h, \omega) = f(q(h), \omega)$.
:::

Every profile has an automaton: take $Q = H$, $q^0 = \varnothing$, $f(h, \omega) = \sigma(h, \omega)$ and $\phi(h, \omega, a) = h(\omega, a)$. The set $Q$ may be infinite. A state $q$ is *reachable* if $q = q(h)$ for some history $h$, of positive probability or not.

The continuation $\sigma|_h$ is the profile of the same automaton started in the state $q(h)$. So the continuation payoffs depend only on the state. Let $V_i(q)$ be the payoff of the automaton started in $q$. By @eq:rpgm-recursion,
$$ V_i(q) = \sum_\omega \pi(\omega) \sum_a f(q, \omega)(a) \Bigl[ (1 - \delta) u_i(a) + \delta \, V_i\bigl( \phi(q, \omega, a) \bigr) \Bigr] . $$ {#eq:rpgm-state-values}
The right side, as a map of bounded functions $V_i$ on $Q$, changes the largest difference of two functions by the factor $\delta < 1$. So @eq:rpgm-state-values has exactly one bounded solution, and it is the vector of payoffs. For finite $Q$ it is a linear system.

::: corollary cor:rpgm-automaton (The test for automata) {lean="none: no Lean tie is planned"}
The profile of an automaton is a subgame perfect equilibrium if and only if, for every reachable state $q$, every player $i$, every $\omega \in \Omega$ and every $a_i' \in A_i$,
$$ \begin{aligned} & \sum_a f(q, \omega)(a) \bigl[ (1 - \delta) u_i(a) + \delta V_i(\phi(q, \omega, a)) \bigr] \\ & \quad \ge \sum_{a_{-i}} f_{-i}(q, \omega)(a_{-i}) \bigl[ (1 - \delta) u_i(a_i', a_{-i}) + \delta V_i(\phi(q, \omega, (a_i', a_{-i}))) \bigr] . \end{aligned} $$
:::

::: proof
At a history $h$ with $q(h) = q$ the two sides are $V_i(\sigma \mid h, \omega)$ and $D_i(\sigma \mid h, \omega, a_i')$. Apply @prop:rpgm-one-shot.
:::

In the rest of this section there is no device, and $\omega$ is dropped.

::: example ex:rpgm-grim (Grim trigger)
The strategy of @sec:rpgm-opening for both players is **grim trigger**. Its automaton has the states $R$ and $P$, with $q^0 = R$, $f(R) = (C, C)$ and $f(P) = (D, D)$. The transition is $\phi(R, (C, C)) = R$, and every other pair goes to $P$. The system @eq:rpgm-state-values gives $V_i(R) = 3$ and $V_i(P) = 1$. Both states are reachable. By symmetry we test player 1 only.

- In $R$: playing $C$ gives $3$, and $D$ gives $(1 - \delta) 5 + \delta \cdot 1$. The test is $3 \ge 5 - 4 \delta$, that is $\delta \ge \frac12$.
- In $P$: playing $D$ gives $1$, and $C$ gives $(1 - \delta) \cdot 0 + \delta \cdot 1 = \delta$. The test $1 \ge \delta$ always holds.

So grim trigger is a subgame perfect equilibrium if and only if $\delta \ge \frac12$, by @cor:rpgm-automaton. The automata of grim trigger and tit for tat are drawn in @fig:rpgm-automata.
:::

::: figure fig:rpgm-automata {fig=c21-rpgm-automata width=0.85}
The automaton of one player for grim trigger (left) and for tit for tat (right). Each circle is a state, with the action of the player inside, and the arrow without a source marks the initial state. An arrow is a transition. For grim trigger it is labeled by the profile of the period, and "else" means all other profiles. An arrow without a label is taken after every profile. For tit for tat it is labeled by the action of the other player. The automata of the text are pairs of these, one for each player.
:::

::: example ex:rpgm-tft (Tit for tat)
The strategy **tit for tat** plays $C$ in period $0$ and then copies the last action of the other player. Let both players use it. The automaton has the last profile as its state: $Q = \{ CC, CD, DC, DD \}$, with $q^0 = CC$ and $\phi(q, a) = a$. In the state $xy$ player 1 plays $y$ and player 2 plays $x$. From $CD$ the play is $(D, C)$, which leads to $DC$, and from $DC$ it is $(C, D)$, which leads back to $CD$. So for player 1
$$ V_1(CC) = 3 , \quad V_1(DD) = 1 , \quad V_1(CD) = (1 - \delta) 5 + \delta V_1(DC) , \quad V_1(DC) = \delta V_1(CD) , $$
which gives $V_1(CD) = 5/(1 + \delta)$ and $V_1(DC) = 5 \delta/(1 + \delta)$. Each state is reachable from $CC$ in one period. The tests of @cor:rpgm-automaton for player 1 are these.

- In $CC$: $C$ gives $3$; $D$ leads to $DC$ and gives $(1 - \delta) 5 + \delta \cdot 5\delta/(1 + \delta) = 5/(1 + \delta)$. The test $3 \ge 5/(1 + \delta)$ means $\delta \ge \frac23$.
- In $CD$: $D$ gives $5/(1 + \delta)$; $C$ leads to $CC$ and gives $3$. The test means $\delta \le \frac23$.
- In $DC$: $C$ gives $5 \delta/(1 + \delta)$; $D$ leads to $DD$ and gives $1$. The test means $\delta \ge \frac14$.
- In $DD$: $D$ gives $1$; $C$ leads to $CD$ and gives $\delta \cdot 5/(1 + \delta)$. The test means $\delta \le \frac14$.

The tests in $CC$ and in $DD$ need $\delta \ge \frac23$ and $\delta \le \frac14$. So tit for tat is a subgame perfect equilibrium for no $\delta$. After one defection by player 1, tit for tat makes the players alternate between $(C, D)$ and $(D, C)$ forever. After a period of $(D, D)$ it makes them defect forever. For a patient player, both punishments are too hard on the punisher himself.
:::

Tit for tat is still a Nash equilibrium for $\delta \ge \frac23$. Against tit for tat, player 1 faces a problem with one decision maker. The state $s_t$ is the action of player 2 in period $t$, which is the action of player 1 in period $t - 1$, with $s_0 = C$. Player 1 gets $u_1(a_t, s_t)$, and then $s_{t + 1} = a_t$. Let $\delta \ge \frac23$, and put $W(C) = 3$ and $W(D) = 3 \delta$. Then for each state $s$ and action $a$
$$ W(s) \ge (1 - \delta) u_1(a, s) + \delta W(a) . $$ {#eq:rpgm-tft-bound}
Indeed, the four cases read $3 \ge 3$, $3 \ge 5(1 - \delta) + 3 \delta^2$, $3 \delta \ge 3 \delta$ and $3 \delta \ge 1 - \delta + 3 \delta^2$. The second is $(3 \delta - 2)(\delta - 1) \le 0$, and the fourth is $(3 \delta - 1)(\delta - 1) \le 0$; both hold for $\delta \ge \frac23$. Let player 1 use any strategy. Take the expectation of @eq:rpgm-tft-bound at $(s_t, a_t)$, multiply by $\delta^t$, and add over $t < k$. The terms $\delta^{t + 1} \, \mathbb{E} \, W(s_{t + 1})$ cancel, and
$$ W(C) - \delta^k \, \mathbb{E} \, W(s_k) \ge (1 - \delta) \sum_{t < k} \delta^t \, \mathbb{E} \, u_1(a_t, s_t) . $$
As $k \to \infty$, the payoff of player 1 is at most $W(C) = 3$, which tit for tat gives. By symmetry tit for tat is a Nash equilibrium. For $\delta < \frac23$ it is not: the stream $D, C, D, C, \dots$ against tit for tat gives $(1 - \delta)(5 + 5 \delta^2 + 5 \delta^4 + \dots) = 5/(1 + \delta) > 3$.

::: check chk:rpgm-automata
1. Write the automaton of the profile in which both players always play $D$, and show with @cor:rpgm-automaton that it is a subgame perfect equilibrium for every $\delta$.
2. In grim trigger with $\delta = 0.4$, which one-shot deviation gains, and by how much?
:::
