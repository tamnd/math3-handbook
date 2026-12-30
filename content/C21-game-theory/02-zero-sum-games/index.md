---
title: "Zero-sum games and the minimax theorem"
---

A robber hides in one of three boxes, and a guard searches one box. The guard finds the robber only if she searches the right box, and even then a hard box hides him well. Where should each of them go? @fig:zsum-opening shows the game and its answer. In a zero-sum game the gain of one player is the loss of the other, so neither player can trust the other, and each must plan for the worst case.

::: figure fig:zsum-opening {fig=c21-zsum-opening width=0.9}
Hide and seek with three boxes. A search of box $i$ finds a robber in it with the probability $d_i$. The accent bars show the optimal strategy $y$, which is the same for both players: box $i$ gets a probability proportional to $1/d_i$. The gray bars show $d_i y_i$, the probability that a search of box $i$ finds the robber. It is $\frac16$ for every box, so every choice of the other player gives the same probability $\frac16$ of a find.
:::

The main result is the minimax theorem. When the players may use random choices, that is [[matrix-game|mixed strategies]], the guard and the robber can guarantee the same best result, and both players have strategies that attain it. We prove the theorem by separation and solve small games by hand. Then we extend it in three directions: to concave-convex functions on convex sets (Sion's theorem), to continuous games on the square, and to games that move among states (stochastic games).

## Goals

After this chapter you can:

- compute the lower and upper values of a game, and find its saddle points;
- prove the minimax theorem for matrix games with a separating hyperplane;
- solve small games with equalizing strategies, symmetry, dominance and the lower envelope of a $2 \times n$ game;
- state and prove Sion's minimax theorem, and say why each hypothesis is necessary;
- find the value of a continuous game on the square with mixed strategies that are laws on $[0, 1]$;
- compute the value of a discounted stochastic game with the Shapley operator.

## Prerequisites

From C4 you need matrix games and the minimax theorem by linear programming (@def:lpsx-matrix-game, @thm:lpsx-minimax), the separation of a point from a closed convex set (@thm:cvxs-separation), and quasiconvex functions (@def:cvxf-quasiconvex). From N2 and N3 you need compact sets (@thm:heine-borel, @prop:cpt-fip), the connected sets of the line (@thm:mcon-intervals) and Banach's fixed point theorem (@thm:cmap-banach). From P3 you need weak convergence and tightness (@def:wconv-weak, @prop:wconv-tight-real). Chapter 1 is not needed, but its letters stay: $x \in \Delta_m$ for the row player and $y \in \Delta_n$ for the column player.
