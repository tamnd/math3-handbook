---
title: "Nash equilibrium by fixed points: Brouwer, Kakutani and Sperner"
---

Every finite game has a Nash equilibrium. This chapter proves that fact from the start, with no topology beyond compact sets in $\mathbb{R}^d$. The players' search for better replies becomes a continuous map of the mixed profiles to themselves, and an equilibrium is a fixed point of this map. A fixed point exists by Brouwer's fixed point theorem, and Brouwer's theorem follows from a lemma about labels on a grid. @fig:nfix-opening shows the map for matching pennies, with its only fixed point at the equilibrium.

::: figure fig:nfix-opening {fig=c21-nfix-opening width=0.6}
The Nash map of matching pennies. The point $(p, q)$ gives the probabilities of heads of the two players. Each arrow goes from $(p, q)$ toward its image, at half its length. The arrows turn clockwise around the only fixed point $(\frac12, \frac12)$.
:::

The chain of proofs is short. Sperner's lemma says that a labeling of a fine grid in a simplex has a small cell with all labels, and a walk through doors from cell to cell finds it. A limit gives Brouwer's theorem for every compact convex set, and the Nash map then gives Nash's theorem. For games with infinitely many strategies the best replies form a set-valued map, and Kakutani's fixed point theorem gives the equilibria of concave games, such as Cournot competition with capacities. The door walk is also an algorithm, and the last sections say what it costs and how the game of Hex hides the same theorem.

## Goals

After this chapter you can:

- prove Sperner's lemma on the grid of Kuhn cells, and follow its door walk by hand;
- prove Brouwer's fixed point theorem for compact convex sets in $\mathbb{R}^d$;
- write down the Nash map of a game, and prove that its fixed points are the Nash equilibria;
- test a set-valued map for a closed graph and for upper and lower hemicontinuity, and apply the maximum theorem;
- prove Kakutani's fixed point theorem, and apply it to concave games;
- compute an approximate fixed point by the door walk, and say why no method does much better in the worst case.

## Prerequisites

From C4 you need convex sets, Carathéodory's theorem (@thm:cvxs-caratheodory), the simplex $\Delta_n$ of @eq:cvxs-simplex and the projection onto a closed convex set with its Lipschitz bound (@thm:cvxs-projection, @prop:cvxs-nonexpansive). From N2 you need compact sets in $\mathbb{R}^d$ (@thm:heine-borel, @thm:bolzano-weierstrass-rn) and the extreme value theorem and uniform continuity on them (@thm:extreme-value-rn, @thm:uniform-continuity-rn). From Chapter 1 you need finite games, mixed strategies and Nash equilibria (@def:sgam-nash-equilibrium, @prop:sgam-multilinear), and from Chapter 2 quasiconcave functions (@def:zsum-semicontinuous). In @sec:nfix-sperner a few facts about permutations and graphs from D1 help.
