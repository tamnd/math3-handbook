---
title: A threat that nobody believes
---

In the games of Chapters 1 to 3 the players choose at the same time, once. Many games are not like that. In chess, in a sale with an offer and a counteroffer, or when a firm decides whether to enter a market, the players move in turn, and each move can depend on what the others did before. This chapter studies such games. Its first lesson is that the Nash equilibria of Chapter 1 are too many for them: some equilibria rest on threats that the player who makes them would not carry out.

## The entry game

A firm, the *entrant*, can stay out of a market or come in. If it stays out, it gets $0$ and the firm that is already in the market, the *incumbent*, keeps its profit $2$. If the entrant comes in, the incumbent chooses next. It can fight with low prices, and then both firms lose $1$, or it can accommodate and share the market, and then both firms get $1$. @fig:exgm-opening shows the game as a tree. Each node where a player moves has the name of that player, each edge has the name of a move, and each leaf has the payoffs, the entrant's first.

The entrant has two strategies, $\mathrm{Out}$ and $\mathrm{In}$. The incumbent has two strategies too: $F$ (fight if the entrant comes in) and $A$ (accommodate if it comes in). A strategy is a complete plan. The incumbent must say what it will do at its node, also when it is not sure that the node will be reached. The pair of strategies fixes the leaf, so the game has a strategic form in the sense of @def:sgam-strategic-game:
$$ \begin{array}{c|cc} & F & A \\ \hline \mathrm{Out} & (0, 2) & (0, 2) \\ \mathrm{In} & (-1, -1) & (1, 1) \end{array} $$ {#eq:exgm-entry-form}

The table has two pure Nash equilibria. At $(\mathrm{In}, A)$ the entrant gets $1 > 0$ and the incumbent gets $1 > -1$, so no player gains by a change of only its own strategy. At $(\mathrm{Out}, F)$ the entrant gets $0 > -1$, and the incumbent gets $2$ with each strategy, so it cannot gain either. There are also mixed equilibria. If the entrant stays out and the incumbent plays $F$ with the probability $q$, then $\mathrm{In}$ gives the entrant $-q + (1 - q) = 1 - 2 q$, so the profile is an equilibrium for every $q \ge \frac12$.

## The threat

The equilibrium $(\mathrm{Out}, F)$ asks us to believe a threat. The incumbent says: "If you come in, I will fight." The threat keeps the entrant out, and since the entrant stays out, the incumbent never has to act on it. That is why the strategic form cannot see a problem: off the path of play, the incumbent's choice does not change its payoff.

But suppose that the entrant comes in all the same. Now the incumbent stands at its node, and the past is fixed. Fighting gives it $-1$, accommodating gives $1$. A rational incumbent accommodates. The entrant can see this before it moves, so the threat is not credible, and the entrant comes in. Only $(\mathrm{In}, A)$ survives this test.

The test has a simple form. Start at the nodes directly above the leaves, let the player there choose its best move, replace the node by the leaf it chooses, and go up. This method is backward induction. It gives the thick edges of @fig:exgm-opening. A strategy profile that passes the test at every node, also at the nodes that are not reached, is a subgame perfect equilibrium.

## The plan of the chapter

@sec:exgm-trees makes the trees exact, also for chance moves and for games that can go on forever. @sec:exgm-backward proves Zermelo's theorem: every finite game with perfect information has a subgame perfect equilibrium in pure strategies, found by backward induction. It also proves the one-shot deviation principle, which reduces the test of a strategy to single moves. It shows two games, the centipede game and the ultimatum game, where backward induction gives a sharp answer that people often do not follow.

@sec:exgm-information lets players forget or not see: an information set collects the nodes that a player cannot tell apart. Kuhn's theorem says that, if the players do not forget their own moves, a mixed strategy can be replaced by random choices made one at a time at each information set. @sec:exgm-sequence-form uses this to solve zero-sum games in a tree by one linear program of the size of the tree, and it computes the value of Kuhn's poker.

@sec:exgm-bargaining proves Rubinstein's theorem: two players who make offers in turn to divide a dollar, and who are impatient, have exactly one subgame perfect equilibrium, and they agree at once. @sec:exgm-perfect introduces two refinements for games with information sets, perfect equilibria and sequential equilibria. @sec:exgm-paradoxes looks at games where the clean predictions of backward induction meet the data, and @sec:exgm-next says where the ideas go next.

::: check chk:exgm-opening
1. In the entry game, for which probabilities $q$ of $F$ is $(\mathrm{Out}, q)$ a Nash equilibrium? Why does the incumbent not care about $q$?
2. Change the payoff of the incumbent after $(\mathrm{In}, F)$ from $-1$ to $3$. Which equilibria does backward induction give now?
:::
