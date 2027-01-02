---
title: "Repeated games and the folk theorem"
---

Two firms that meet once have a reason to cheat each other. Two firms that meet every day must think about tomorrow. A player who cheats today can be punished in all later periods, and this threat can keep cooperation alive. This chapter studies a strategic game that is played again and again, and asks which payoffs such threats can support. @fig:rpgm-opening shows the answer for the prisoner's dilemma.

::: figure fig:rpgm-opening {fig=c21-rpgm-opening width=0.6}
The payoff vectors of the prisoner's dilemma of Section 1.1 and their convex hull, the feasible payoffs. The point $(1, 1)$ is the minmax point. The shaded part gives each player more than $1$. For a discount factor near $1$, every point of it is the payoff of a subgame perfect equilibrium of the repeated game with a public device.
:::

The first answer is simple: with enough patience, a threat to defect forever supports cooperation. The folk theorem says much more. Every feasible payoff vector that gives each player more than the least payoff that the others can force on him is an equilibrium payoff when the players are patient. The threats must also be credible, so the punishers must want to punish; the proofs build the strategies for this with care. We prove the theorems of Friedman and of Fudenberg and Maskin, and describe all equilibrium payoffs by self-generation. The last section turns to a zero-sum game in which one player knows more than the other. There the informed player must choose how much of his knowledge his actions show, and the value of the long game is the concavification of the value of the one-shot game.

## Goals

After this chapter you can:

- define a repeated game with discounting, its strategies and its payoffs, and compute the payoff of a strategy that is given by an automaton;
- compute the minmax payoffs and the feasible and individually rational payoffs of a small game, and prove that no Nash equilibrium gives less;
- prove that a stage game with exactly one equilibrium has exactly one subgame perfect equilibrium when it is repeated finitely often;
- test a strategy profile for subgame perfection by one-shot deviations, as for grim trigger and tit for tat;
- prove the folk theorems of Friedman and of Fudenberg and Maskin, and find the discount factors that a given construction needs;
- decompose payoffs by self-generation, and use it to find equilibrium payoffs;
- prove the bounds $\operatorname{cav} u(p) \le v_n(p) \le \operatorname{cav} u(p) + O(1/\sqrt{n})$ for a repeated game with incomplete information on one side, and compute $u$ and $\operatorname{cav} u$ in examples.

## Prerequisites

From Chapter 1 you need strategic games, mixed extensions and Nash equilibria (@def:sgam-strategic-game, @def:sgam-mixed-extension, @prop:sgam-multilinear, @def:sgam-nash-equilibrium). From Chapter 5 you need extensive games, behavior strategies and subgame perfection (@def:exgm-extensive-game, @def:exgm-behavior-strategy, @def:exgm-subgame-perfect), the one-shot deviation principle (@prop:exgm-one-shot) and Kuhn's theorem (@thm:exgm-kuhn). @sec:rpgm-cav-u uses the minimax theorem (@thm:zsum-minimax) and the Lipschitz bound for the value (@prop:zsum-value-lipschitz) of Chapter 2. It also uses martingales from P3 (@def:mart-martingale, @eq:mconv-orthogonal). Convex hulls and Carathéodory's theorem come from C4 (@def:cvxs-convex-hull, @thm:cvxs-caratheodory).
