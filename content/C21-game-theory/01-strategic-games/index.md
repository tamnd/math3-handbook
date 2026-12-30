---
title: "Games in strategic form"
---

Two players choose at the same time, and the payoff of each depends on both choices. In the prisoner's dilemma each player has one choice that is better against everything, and the result is bad for both. In the battle of the sexes two outcomes are stable, and in matching pennies no outcome is stable. @fig:sgam-opening shows the three games. What should a rational player do, and which outcomes can last?

::: figure fig:sgam-opening {fig=c21-sgam-opening width=0.95}
The three games of @sec:sgam-opening. In each cell the first number is the payoff of the row player and the second the payoff of the column player. A payoff in accent is a best response to the strategy of the other player, and a shaded cell is a pure equilibrium. Matching pennies has no shaded cell.
:::

This chapter gives two answers. Dominance removes the strategies that a rational player never uses, and Nash equilibrium asks for a profile in which no player gains by a change of her own strategy. We prove that the two answers fit together, solve the games of two strategies for each player, find pure equilibria in potential games, and look at games in which a strategy is a number.

## Goals

After this chapter you can:

- write a finite game in strategic form, and compute the payoffs of its mixed extension;
- test a strategy for strict dominance by a mixed strategy with a linear program, and run iterated elimination;
- find all equilibria of a game with two strategies for each player;
- find a pure equilibrium of a congestion game with Rosenthal's potential, and explain Braess's paradox;
- compute the Cournot equilibrium with linear demand;
- explain rationalizability and the readings of an equilibrium.

## Prerequisites

From C4 you need the simplex $\Delta_m$ (@eq:cvxs-simplex), matrix games and the minimax theorem (@def:lpsx-matrix-game, @thm:lpsx-minimax), and linear programming duality (@thm:lpsx-duality). From P1 you need expectation, and from N2 compact sets and the extreme value theorem (@thm:extreme-value-rn).

The players are $N = \{1, \dots, n\}$. Player $i$ has the set $S_i$ of pure strategies, with elements $s_i$, and $S = S_1 \times \dots \times S_n$. A profile without the strategy of player $i$ is $s_{-i} \in S_{-i}$, and $(t_i, s_{-i})$ is the profile with $t_i$ in place of $s_i$. We write $\Delta(X)$ for the probability vectors on a finite set $X$, and $\mathbf 1$ for a vector of ones. In a game of two players we use the letters $x \in \Delta_m$ for the row player and $y \in \Delta_n$ for the column player. C4 uses $y$ for the row player and $x$ for the column player; we keep the C4 letters only when we apply @thm:lpsx-minimax.
