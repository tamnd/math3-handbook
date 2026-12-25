---
title: "Link: games between two persons"
---

## Games between two persons {#sec:dcsn-link-games link=C4}

C4 treats a [[matrix-game|matrix game]]. One player chooses a row, the other one a column, and the entry of the matrix is the amount that the second player pays. Both may choose at random. The [[minimax-theorem|minimax theorem]] says that the game has a value (@thm:lpsx-minimax). A decision problem with finitely many parameters and finitely many rules is such a game. The rows are the parameters, the columns are the rules, and the entries are the risks. A mixed strategy of the first player is a prior, and a mixed strategy of the second player is a randomized rule. An optimal strategy of the first player is a least favorable prior.

The two books prove the theorem in different ways. C4 uses the duality of linear programs, which also gives an exact method to compute the strategies. Here a convex set and a cube are separated, which also works for infinitely many rules.

There is one difference in the meaning. In a game the first player wants to win. The parameter of a decision problem has no aim. A minimax rule protects against an opponent, and if the least favorable prior is far from what we expect, the protection costs more than it gives.
