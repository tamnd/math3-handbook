---
title: Summary
---

- In the repeated game $G^\infty(\delta)$ the players play a stage game $G$ in every period, see the past actions, and value a stream of payoffs by the normalized sum $(1 - \delta) \sum_t \delta^t x_t$ (@def:rpgm-repeated-game). A public device lets them draw a common lottery in each period.
- Every equilibrium payoff is feasible, in the convex hull $V$ of the stage payoffs, and individually rational, at least the minmax payoff $w_i$ of each player (@def:rpgm-minmax, @def:rpgm-feasible, @prop:rpgm-minmax-bound).
- A stage equilibrium played after every history is subgame perfect (@lem:rpgm-stage-nash). If the stage game has only one equilibrium, a finite repetition has only this one (@prop:rpgm-finite-unique), so the prisoner's dilemma repeated $T$ times never sees cooperation.
- A profile is subgame perfect if and only if no one-shot deviation gains (@prop:rpgm-one-shot). For a profile given by an automaton this is one test at each reachable state (@cor:rpgm-automaton). Grim trigger in the prisoner's dilemma passes it exactly when $\delta \ge \frac12$ (@ex:rpgm-grim), and tit for tat passes it for no $\delta$ (@ex:rpgm-tft).
- Friedman's theorem: every feasible payoff above the payoff of a stage equilibrium is a subgame perfect equilibrium payoff for $\delta$ near $1$ when the players have a public device, with an explicit bound (@thm:rpgm-friedman).
- The folk theorem of Fudenberg and Maskin: for two players every feasible and strictly individually rational payoff is a subgame perfect equilibrium payoff for $\delta$ near $1$, with a public device. For more players this holds at the interior points of $V$ when $V$ has interior points (@thm:rpgm-fudenberg-maskin). The proof rewards the punishers. Without the dimension condition the theorem can fail (@exr:rpgm-fm-example).
- For a fixed $\delta$, the set $\mathcal{E}(\delta)$ of pure equilibrium payoffs is the largest bounded self-generating set: $\mathcal{E}(\delta) = B(\mathcal{E}(\delta))$, and $B(W) \subset \mathcal{E}(\delta)$ for each bounded $W \subset B(W)$ (@def:rpgm-enforceable, @thm:rpgm-self-generation).
- In a repeated zero-sum game in which only player 1 knows the matrix, let $u(p)$ be the value of the average game. The value $v_n$ of the game of $n$ periods lies between $\operatorname{cav} u$ and $\operatorname{cav} u + O(1/\sqrt{n})$ (@def:rpgm-incomplete, @def:rpgm-cav, @thm:rpgm-cav-u). The informed player splits the beliefs of the other player and then plays without revealing more (@ex:rpgm-cav-examples). The order $1/\sqrt{n}$ cannot be improved (@exr:rpgm-order-root-n).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\delta$ | the discount factor | @sec:rpgm-opening |
| $\overline{u}_i$ | the largest stage payoff of player $i$ | @sec:rpgm-model |
| $\underline{u}_i$ | the smallest stage payoff of player $i$ | @sec:rpgm-model |
| $(\Omega, \pi)$ | a public device | @sec:rpgm-model |
| $G^\infty(\delta)$ | the repeated game | @sec:rpgm-model |
| $H^t$, $\ell(h)$ | the histories of length $t$, and the length of $h$ | @sec:rpgm-model |
| $U_i(\sigma)$ | the normalized payoff of player $i$ | @sec:rpgm-model |
| $\sigma \vert_h$ | the continuation of $\sigma$ after $h$ | @sec:rpgm-model |
| $w_i$, $m^i$ | the minmax payoff of player $i$, and a minmax profile against $i$ | @sec:rpgm-model |
| $V$ | the feasible payoffs | @sec:rpgm-model |
| $V^{*}$ | the feasible and strictly individually rational payoffs | @sec:rpgm-model |
| $G^T$ | the game repeated $T$ times | @sec:rpgm-finite |
| $V_i(\sigma \mid h, \omega)$, $D_i(\sigma \mid h, \omega, a_i')$ | the value of following $\sigma$ at $(h, \omega)$, and of a one-shot deviation to $a_i'$ | @sec:rpgm-automata |
| $(Q, q^0, f, \phi)$ | an automaton | @sec:rpgm-automata |
| $V(q)$ | the payoffs of an automaton that starts in the state $q$ | @sec:rpgm-automata |
| $e$ | the payoff vector of a stage equilibrium | @sec:rpgm-friedman |
| $M_i$ | the spread $\overline{u}_i - \underline{u}_i$ of the stage payoffs of player $i$ | @sec:rpgm-fudenberg-maskin |
| $L$, $\rho$, $x^j$ | the length of a punishment, the radius of a cube in $V$, and the payoff after the punishment of $j$ | @sec:rpgm-fudenberg-maskin |
| $\mathcal{E}(\delta)$ | the payoffs of the pure subgame perfect equilibria | @sec:rpgm-self-generation |
| $B(W)$ | the payoffs enforceable with respect to $W$ | @sec:rpgm-self-generation |
| $\Gamma_n(p)$ | the game with incomplete information on one side, with $n$ periods | @sec:rpgm-cav-u |
| $v_n(p)$ | the value of $\Gamma_n(p)$ | @sec:rpgm-cav-u |
| $D(p)$ | the average game $\sum_k p^k G^k$ | @sec:rpgm-cav-u |
| $u(p)$ | the value of $D(p)$ | @sec:rpgm-cav-u |
| $\operatorname{cav} u$ | the concavification of $u$ | @sec:rpgm-cav-u |
