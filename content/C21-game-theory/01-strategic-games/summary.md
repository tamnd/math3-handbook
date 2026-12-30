---
title: Summary
---

- A game in strategic form has players, strategy sets and payoff functions (@def:sgam-strategic-game). The mixed extension gives the expected payoffs, which are affine in the strategy of each player (@prop:sgam-multilinear).
- A strategy of a finite game is strictly dominated by a mixed strategy if and only if it is a best response to no correlated belief (@thm:sgam-never-best-response). The proof uses the minimax theorem of C4, and it gives a linear program that tests dominance.
- All maximal sequences of removals of strictly dominated strategies end at the same set, and each strategy in it is a best response to a belief on it (@thm:sgam-iterated-elimination). For weak dominance the order matters (@sec:sgam-dominance). The strategies that survive are the rationalizable ones (@prop:sgam-rationalizable).
- A Nash equilibrium is a profile of mutual best responses (@def:sgam-nash-equilibrium). In it each pure strategy that a player uses is a best response, so the player is indifferent among them (@prop:sgam-support). Equilibria survive the elimination of strictly dominated strategies (@prop:sgam-survive). Every finite game has an equilibrium (@thm:sgam-nash, proved in Chapter 3).
- A $2 \times 2$ game in general position has one or three equilibria (@prop:sgam-two-by-two-odd).
- In a finite game with an exact potential, each maximizer of the potential is a pure equilibrium and each improvement path is finite (@prop:sgam-potential-pure). Congestion games have the potential of Rosenthal (@thm:sgam-rosenthal). Equilibria need not make the total cost small, as Braess's network shows (@sec:sgam-potential).
- Cournot competition has a unique equilibrium, and its price falls to the cost as the number of firms grows (@prop:sgam-cournot). With infinite strategy sets an equilibrium can fail to exist (@sec:sgam-continuous).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $N$, $S_i$, $S$ | the players, the pure strategies of player $i$, the pure profiles | @sec:sgam-games |
| $u_i$ | the payoff function of player $i$ | @sec:sgam-games |
| $s_{-i}$, $S_{-i}$ | a profile of the players other than $i$, and the set of these profiles | @sec:sgam-games |
| $(A, B)$ | the bimatrix game with the payoff matrices $A$ and $B$ | @sec:sgam-games |
| $\Delta(S_i)$ | the mixed strategies of player $i$ | @sec:sgam-games |
| $\sigma$, $\sigma_i$ | a mixed profile and a mixed strategy | @sec:sgam-games |
| $\mathrm{BR}_i$ | the best responses of player $i$ | @sec:sgam-dominance |
| $G_X$ | the game restricted to the product $X$ | @sec:sgam-dominance |
| $X^\infty$ | the strategies that survive iterated strict dominance | @sec:sgam-dominance |
| $e_i$, $f_i$ | the payoff differences of player $i$ against the first and the second strategy of the other player in a $2 \times 2$ game | @sec:sgam-two-by-two |
| $\Phi$ | an exact potential | @sec:sgam-potential |
| $n_r(s)$, $c_r$, $C_i$ | the load and the cost of a resource, and the cost of a player | @sec:sgam-potential |
| $P$ | Rosenthal's potential of a congestion game | @sec:sgam-potential |
