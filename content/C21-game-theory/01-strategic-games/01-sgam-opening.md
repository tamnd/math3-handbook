---
title: Three small games
---

Each game of this section has two players, and each player has two strategies. The row player chooses a row and the column player chooses a column, at the same time. In each cell the first number is the payoff of the row player and the second number the payoff of the column player. A payoff measures how much a player likes the outcome, and each player wants a large payoff.

## The prisoner's dilemma

Two suspects sit in separate rooms. Each can keep silent, which we call $C$ (cooperate with the other suspect), or confess, which we call $D$ (defect).

|  | $C$ | $D$ |
| --- | --- | --- |
| $C$ | $(3, 3)$ | $(0, 5)$ |
| $D$ | $(5, 0)$ | $(1, 1)$ |

Look at the row player. If the column player plays $C$, then $D$ gives $5$ and $C$ gives $3$. If the column player plays $D$, then $D$ gives $1$ and $C$ gives $0$. So $D$ is better for the row player against each strategy of the other player. The game is symmetric, so $D$ is also better for the column player. Two players who think in this way play $(D, D)$ and get $1$ each, but $(C, C)$ gives $3$ to each.

This is the **prisoner's dilemma**: each player has a strategy that is better than the other strategy against everything, and when both play it, both are worse off than at $(C, C)$. The game is a model of many situations: two firms that can keep a high price or cut it, two countries that can disarm or arm, two people who share a cost.

## The battle of the sexes

Two friends want to meet in the evening, at the opera $O$ or at a football match $F$. The row player prefers the opera, the column player prefers the match, and both prefer a meeting to an evening without the other.

|  | $O$ | $F$ |
| --- | --- | --- |
| $O$ | $(2, 1)$ | $(0, 0)$ |
| $F$ | $(0, 0)$ | $(1, 2)$ |

Here no strategy is better against everything: $O$ is the better answer to $O$, and $F$ is the better answer to $F$. The profiles $(O, O)$ and $(F, F)$ are stable: at each of them, a player who changes her strategy while the other keeps his loses. But the game does not tell the players which of the two profiles to choose.

## Matching pennies

Each player shows a coin, with heads $H$ or tails $T$ up. The row player wins one unit when the coins match, and the column player wins one unit when they differ.

|  | $H$ | $T$ |
| --- | --- | --- |
| $H$ | $(1, -1)$ | $(-1, 1)$ |
| $T$ | $(-1, 1)$ | $(1, -1)$ |

No profile is stable. At $(H, H)$ the column player gains when she changes to $T$, at $(H, T)$ the row player gains when he changes to $T$, and so on around the four cells. @fig:sgam-opening shows the three games with the best answers marked.

Suppose that the row player believes that the column player shows heads with probability $q$. Then $H$ gives him the expected payoff $q - (1 - q) = 2q - 1$, and $T$ gives $1 - 2q$. If $q > \frac12$ he prefers $H$, and if $q < \frac12$ he prefers $T$. Only $q = \frac12$ leaves him with no strict preference. The same computation holds for the column player. So if each player tosses the coin fairly, neither player has a reason to change. This pair of random strategies is the first equilibrium in mixed strategies of the book.

## The question

What should a rational player do in a game, and which profiles of strategies can last? The chapter gives two answers. The first answer removes strategies that are worse than another strategy against everything; in the prisoner's dilemma it leaves only $(D, D)$. The second answer is Nash equilibrium, a profile at which no player gains by a change of her own strategy. It gives $(D, D)$ in the prisoner's dilemma, three equilibria in the battle of the sexes, and the fair coins in matching pennies. @sec:sgam-dominance and @sec:sgam-nash show how the two answers fit together.

::: check chk:sgam-opening
1. In the prisoner's dilemma, change the payoffs at $(C, D)$ to $(2, 5)$ and at $(D, C)$ to $(5, 2)$. Is $D$ still better for the row player against each strategy of the column player?
2. In matching pennies the row player shows heads with probability $p$ and the column player with probability $q$, independently. Find the expected payoff of the row player.
3. In the battle of the sexes the column player goes to the match with probability $\frac34$. Which place gives the row player the larger expected payoff?
:::
