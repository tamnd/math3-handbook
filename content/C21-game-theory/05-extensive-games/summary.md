---
title: Summary
---

- An extensive game is a tree of histories with a player or chance at each node and payoffs at the terminal histories (@def:exgm-extensive-game). A pure strategy is a complete plan, and the number of pure strategies of a player is the product of the numbers of moves at the histories where she moves (@prop:exgm-strategic-form).
- A profile is subgame perfect if it is a Nash equilibrium in every subgame (@def:exgm-subgame-perfect). Some Nash equilibria rest on threats that the player would not carry out, as in the entry game (@sec:exgm-opening).
- Every finite game with perfect information has a subgame perfect equilibrium in pure strategies, and the subgame perfect equilibria are the backward induction profiles; without chance and with one-to-one payoffs it is unique (@thm:exgm-zermelo).
- Take a finite game, or a game without chance that is continuous at infinity. In it, a profile is subgame perfect exactly when no player gains by a change of her move at one history only (@prop:exgm-one-shot). The condition at infinity is needed (@exr:exgm-never-stop).
- In the centipede game and the ultimatum game backward induction gives sharp answers (@ex:exgm-centipede, @ex:exgm-ultimatum). In the centipede game it ends the play at the first move, but in experiments almost no one takes at once (@sec:exgm-paradoxes).
- Information sets collect the histories that a player cannot tell apart (@def:exgm-information-set). Under perfect recall, mixed strategies and behavior strategies are equivalent (@def:exgm-perfect-recall, @def:exgm-behavior-strategy, @thm:exgm-kuhn). The absent-minded driver shows what fails without it (@ex:exgm-absent-minded).
- Realization plans describe behavior strategies by linear constraints of the size of the tree (@def:exgm-realization-plan). A zero-sum game with perfect recall is solved by one linear program in sequence form (@prop:exgm-sequence-form); Kuhn's poker has the value $-\frac{1}{18}$ (@ex:exgm-kuhn-poker).
- In bargaining by alternating offers with discount factors $\delta_1$ and $\delta_2$ there is exactly one subgame perfect equilibrium, and player 1 gets $(1 - \delta_2)/(1 - \delta_1 \delta_2)$ at once (@thm:exgm-rubinstein). As the periods get short, the division tends to a Nash bargaining solution (@prop:exgm-brw).
- Perfect equilibria are best responses to small trembles of the others. They exist, they are Nash equilibria, and they do not use weakly dominated strategies (@def:exgm-perfect-equilibrium, @thm:exgm-perfect-exists). In extensive games one applies them to the agent form (@ex:exgm-agent-form).
- A sequential equilibrium is an assessment of strategies and beliefs that is sequentially rational and consistent (@def:exgm-sequential-equilibrium). It tests the moves at information sets that are not reached.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $H$, $Z$ | the histories and the terminal histories of an extensive game | @sec:exgm-trees |
| $A(h)$ | the set of moves after the history $h$ | @sec:exgm-trees |
| $P(h)$ | the player who moves after $h$, or chance $c$ | @sec:exgm-trees |
| $H_i$ | the histories after which player $i$ moves | @sec:exgm-trees |
| $p_c(a \mid h)$, $p_c(z)$ | the probability of a chance move, and the product of these along $z$ | @sec:exgm-trees |
| $\mathbb{P}_s(z)$ | the probability that the profile $s$ reaches $z$ | @sec:exgm-trees |
| $G(\Gamma)$ | the strategic form of the extensive game $\Gamma$ | @sec:exgm-trees |
| $\Gamma(h)$ | the subgame that starts at the history $h$ | @sec:exgm-backward |
| $s \vert_h$ | the profile that $s$ gives in $\Gamma(h)$ | @sec:exgm-backward |
| $v^s(h)$ | the vector of expected payoffs of $s \vert_h$ in $\Gamma(h)$ | @sec:exgm-backward |
| $w_i(T)$ | the largest change of $u_i$ between plays that agree for $T$ moves | @sec:exgm-backward |
| $\mathcal{I}_i$ | the information sets of player $i$ | @sec:exgm-information |
| $A(I)$ | the set of moves at the information set $I$ | @sec:exgm-information |
| $X_i(h)$, $X_i(I)$ | the experience of player $i$ at a history or an information set | @sec:exgm-information |
| $\beta_i$ | a behavior strategy of player $i$ | @sec:exgm-information |
| $\rho_i(\tau_i, z)$ | the realization probability of $z$ for the strategy $\tau_i$ | @sec:exgm-information |
| $Q_i$ | the sequences of player $i$ | @sec:exgm-sequence-form |
| $E$, $e$ | the constraint matrix and the right-hand side for the realization plans of player 1 | @sec:exgm-sequence-form |
| $F$, $f$ | the constraint matrix and the right-hand side for the realization plans of player 2 | @sec:exgm-sequence-form |
| $A$ | the payoff matrix of the sequence form, with the entries $A(\sigma, \tau)$ | @sec:exgm-sequence-form |
| $\delta_i$ | the discount factor of player $i$ | @sec:exgm-bargaining |
| $x_i^*$ | the equilibrium share of player $i$ when she proposes first | @sec:exgm-bargaining |
| $M_i$, $m_i$ | the supremum and the infimum of the equilibrium payoffs of player $i$ | @sec:exgm-bargaining |
| $(\beta, \mu)$ | an assessment: a profile of behavior strategies and beliefs | @sec:exgm-perfect |
| $\mathbb{P}_\beta(z \mid h)$ | the probability of reaching $z$ from $h$ under $\beta$ | @sec:exgm-perfect |
