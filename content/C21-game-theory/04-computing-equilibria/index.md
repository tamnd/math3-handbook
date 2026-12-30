---
title: "Computing equilibria: Lemke-Howson and PPAD"
---

Nash's theorem says that every finite game has an equilibrium, but its proof does not say how to find one. For a game of two players the search is a finite problem: guess the supports, solve linear equations, and check the answer. This chapter asks how fast the search can be. The answer has two sides. The algorithm of Lemke and Howson follows a path through the corners of two polytopes and always ends at an equilibrium, and the path also proves that a nondegenerate game has an odd number of equilibria. But the path can be exponentially long, and the class PPAD explains why no fast method is known: finding an equilibrium of a bimatrix game is as hard as every search for the end of an implicit path. @fig:lmkh-opening shows the first method on a small game.

::: figure fig:lmkh-opening {fig=c21-lmkh-opening width=0.85}
The pairs of supports of equal size of the $3 \times 3$ game of @sec:lmkh-opening: nine pairs of size $1$, nine of size $2$ and one of size $3$. In each panel the supports $I$ of the row player run down the side and the supports $J$ of the column player run across the top. A filled cell carries an equilibrium. Three of the $19$ cells are filled.
:::

The chapter has three parts. Sections 4.1 to 4.4 give the exact methods: support enumeration, the polytopes of best responses, and the Lemke-Howson algorithm with its proof. Sections 4.5 and 4.6 give the limits: games with long paths, the problem END-OF-LINE and the class PPAD. Sections 4.7 and 4.8 give the ways around the limits: approximate equilibria, and classes of games that are easy or hard for other reasons.

## Goals

After this chapter you can:

- find all equilibria of a small nondegenerate bimatrix game by support enumeration, and say what this costs;
- write down the best-response polytopes of a game with positive payoffs, and read the equilibria from their labels;
- run the Lemke-Howson algorithm by hand and as pivots in two tableaux, and prove that it ends at an equilibrium;
- prove that a nondegenerate game has an odd number of equilibria;
- state the problem END-OF-LINE, prove that it always has a solution, and say what PPAD-completeness of bimatrix games means;
- compute a $\frac12$-equilibrium in linear time, and prove that $\varepsilon$-equilibria with small supports exist.

## Prerequisites

From Chapter 1 you need bimatrix games, mixed strategies, best responses and the support condition (@def:sgam-bimatrix-game, @def:sgam-best-response, @prop:sgam-support). From C4 you need polytopes and their vertices (@def:lpsx-basic-solution, @prop:lpsx-bfs-extreme) and the pivots of the simplex method in a tableau (@def:lpsx-tableau, @prop:lpsx-pivot), with the ratio test (@prop:lpsx-ratio-test). From P1 you need Hoeffding's inequality (@thm:hoeffding). @sec:lmkh-ppad uses the doors of Sperner's lemma from Chapter 3 (@lem:nfix-doors) and the idea of a polynomial-time reduction. D14 treats such reductions and the class TFNP in detail, but this chapter states what it uses.

We write $x \in \Delta_m$ for a mixed strategy of the row player and $y \in \Delta_n$ for one of the column player, as in Chapter 1. The payoffs are $x^{\mathsf T} A y$ and $x^{\mathsf T} B y$, and both players maximize. The vector of ones is $\mathbf 1$, and $e_i$ is the $i$-th unit vector. A statement about the cost of an algorithm names its model: what the input is, what one step costs, and what counts as an answer.
