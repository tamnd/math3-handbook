---
title: "Extensive games and backward induction"
---

In many games the players move in turn and see some or all of the earlier moves. Such a game is a tree. This chapter describes trees with chance moves and with information that some players lack, and it asks which Nash equilibria remain reasonable when every threat must be one that the player would carry out. @fig:exgm-opening shows the first example: a firm that threatens to fight an entrant, and would not.

::: figure fig:exgm-opening {fig=c21-exgm-opening width=0.6}
The entry game. The entrant moves first. After $\mathrm{In}$ the incumbent chooses $F$ or $A$. The payoffs are (entrant, incumbent). The thick edges show the moves that each player would choose at its own node, found from the leaves upward.
:::

The answer for games with perfect information is backward induction, and Zermelo's theorem says that it always works in finite trees. For infinite trees the one-shot deviation principle does the same job, and it gives Rubinstein's theorem: two impatient players who make offers in turn agree at once on one division. When players do not see everything, Kuhn's theorem lets them draw their moves one at a time, and the sequence form turns a zero-sum tree into a linear program of the size of the tree. Two refinements, perfect and sequential equilibria, test strategies against small mistakes. The last sections compare the sharp predictions of backward induction with the behavior of people in experiments.

## Goals

After this chapter you can:

- describe a game by its histories, write its strategic form, and count its pure strategies;
- find subgame perfect equilibria by backward induction, and prove Zermelo's theorem and the one-shot deviation principle;
- prove Kuhn's theorem on mixed and behavior strategies, and say what fails without perfect recall;
- solve a zero-sum game with perfect recall by the sequence form, as for Kuhn's poker;
- derive the unique subgame perfect equilibrium of bargaining by alternating offers;
- prove that perfect equilibria exist, and test an assessment for sequential equilibrium.

## Prerequisites

From Chapter 1 you need strategic games, mixed strategies, dominance and Nash equilibria (@def:sgam-strategic-game, @def:sgam-mixed-extension, @def:sgam-dominated, @def:sgam-nash-equilibrium, @prop:sgam-support), and from Chapter 2 zero-sum games and the minimax theorem (@thm:zsum-minimax). @sec:exgm-perfect uses the existence theorem for concave games of Chapter 3 (@thm:nfix-concave-games) and @thm:bolzano-weierstrass-rn from N2. @sec:exgm-sequence-form uses linear programs and their duality from C4 (@thm:lpsx-duality), and @sec:exgm-perfect uses Bayes' rule from P1 (@thm:bayes). Rooted trees from D1 give the pictures.
