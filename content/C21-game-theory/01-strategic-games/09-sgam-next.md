---
title: What comes next
---

The chapter left three questions open, and the rest of Part I answers them.

First, zero-sum games. When $B = -A$, an equilibrium is a pair of minimax strategies, and all equilibria give the same payoff, the value of the game. C4 proved this with linear programming duality, and @thm:sgam-never-best-response used it. Chapter 2 proves the minimax theorem again by separation, extends it to infinite strategy sets with Sion's theorem, and studies games on the square and stochastic games.

Second, existence. Nash's theorem (@thm:sgam-nash) says that every finite game has an equilibrium, and we only stated it. Chapter 3 proves it in two ways: with Brouwer's fixed point theorem, which it derives from Sperner's lemma, and with Kakutani's theorem for correspondences. The same tools give equilibria for the concave games of @sec:sgam-continuous, and in Chapter 12 for markets.

Third, computation. Support enumeration (@sec:sgam-nash) takes exponential time. Chapter 4 gives the Lemke-Howson algorithm for bimatrix games, which also proves that a nondegenerate game has an odd number of equilibria, as @prop:sgam-two-by-two-odd showed for $2 \times 2$ games. It then explains why no fast algorithm is known: finding an equilibrium is complete for the class PPAD.

Part II adds time and information to the strategic form: moves in sequence (Chapter 5), private information (Chapter 6) and repetition (Chapter 7). Chapter 8 returns to the strategic form with correlated equilibria and learning.

::: check chk:sgam-next
1. Which result of this chapter used the minimax theorem of C4?
2. Which result of this chapter was stated without proof and is proved in Chapter 3?
:::
