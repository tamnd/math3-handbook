---
title: Paradoxes of backward induction
---

In two games the answers of backward induction are hard to believe.

## The centipede game

In the centipede game of @ex:exgm-centipede, backward induction says that player 1 takes at once. McKelvey and Palfrey ran the six-move game with students who were paid in cash, with $281$ plays in three sessions [@mckelveypalfrey1992, Section 2]. The table gives, for each move, the number of plays that reached it and the share of these plays in which the player took [@mckelveypalfrey1992, Table IIB].

| Move | 1 | 2 | 3 | 4 | 5 | 6 |
|:--|--:|--:|--:|--:|--:|--:|
| Plays that reach the move | 281 | 279 | 261 | 205 | 97 | 26 |
| Share that take | 0.01 | 0.06 | 0.21 | 0.53 | 0.73 | 0.85 |

Only $1$ percent of the plays ended at move 1, and in $1.4$ percent both players passed at all six moves [@mckelveypalfrey1992, pp. 808 and 809]. McKelvey and Palfrey fit a model in which about $5$ percent of the players are altruists who always pass. In this model, a selfish player gains by passing for a while to look like an altruist [@mckelveypalfrey1992, pp. 804 and 805]. Games where players have private types are the subject of Chapter 6.

## The chain store

Selten's chain store game is a simple game in extensive form where game-theoretic reasoning conflicts with plausible human behavior [@selten1978]. We read only the abstract of his paper, so the following description of the game is not taken from it. The game plays the entry game of @sec:exgm-opening in each of $n$ towns in turn, each time with a new entrant, and the chain store gets the sum of its payoffs in the towns. In the last town a fight cannot change later payoffs, so the chain store accommodates and the entrant enters; by induction, in every subgame perfect equilibrium every entrant enters and the chain store never fights. Yet a chain store with many towns seems to have a good reason to fight early. This conflict is the chain store paradox of the title of Selten's paper. McKelvey and Palfrey base their approach on reputation effects and incomplete information [@mckelveypalfrey1992, p. 804]. In a footnote they name, among other work, the papers of 1982 of Kreps and Wilson and of Kreps, Milgrom, Roberts and Wilson [@mckelveypalfrey1992, p. 804, footnote 3]. This work explains the paradox as above: if the entrants think that the chain store may, with a small probability, always fight, then also a selfish chain store fights early. We did not open these papers; Chapter 7 returns to repeated games.

::: check chk:exgm-paradoxes
1. In the table, what share of all $281$ plays ended with a take at move 4?
2. In the chain store game with $n = 2$ towns, how many pure strategies does the chain store have?
:::
