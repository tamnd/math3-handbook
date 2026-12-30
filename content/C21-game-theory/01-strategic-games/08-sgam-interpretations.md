---
title: What an equilibrium means
---

Dominance and equilibrium rest on different assumptions about what the players know. This section makes the assumption behind iterated dominance exact, and it lists the ways to read a Nash equilibrium. Here $G$ is a finite game.

## Rationalizability

A player is rational if she plays a best response to her belief. Suppose that all players are rational, that each knows this, that each knows that each knows it, and so on. Then each player plays a strategy that she can justify by a chain of beliefs about rational players.

::: definition def:sgam-rationalizable (Rationalizable strategy) {lean="none: no Lean tie is planned"}
A strategy $s_i \in S_i$ is a **rationalizable strategy** if there are sets $Z_j \subseteq S_j$ for all players $j$, with $s_i \in Z_i$, such that each $z_j \in Z_j$ is a best response, among all strategies in $S_j$, to some belief $\mu \in \Delta(Z_{-j})$.
:::

The sets $Z_j$ are the justification: each strategy in them is a best response to a belief that puts weight only on strategies in them. Here the beliefs may be correlated, as in @sec:sgam-dominance.

::: proposition prop:sgam-rationalizable (Rationalizable strategies survive) {lean="none: no Lean tie is planned"}
A strategy is rationalizable if and only if it lies in the set $X^\infty$ of @thm:sgam-iterated-elimination.
:::

::: proof
By the second claim of @thm:sgam-iterated-elimination, the sets $Z_j = X^\infty_j$ have the property of the definition, so each strategy in $X^\infty$ is rationalizable. Conversely let the sets $Z_j$ have the property, and let $X^0 \supsetneq \dots \supsetneq X^K = X^\infty$ be a maximal elimination sequence. We show $Z \subseteq X^k$ by induction on $k$, as in step 3 of the proof of @thm:sgam-iterated-elimination. If $Z \subseteq X^k$, each $z_j \in Z_j$ is a best response in $S_j$ to a belief on $Z_{-j} \subseteq X^k_{-j}$, so it is not strictly dominated in $G_{X^k}$, and it lies in $X^{k+1}_j$.
:::

So iterated strict dominance computes exactly what common knowledge of rationality allows. This is [@osborne1994, Proposition 61.2]. Rationalizability was defined by [@bernheim1984] and [@pearce1984]; Osborne and Rubinstein note that both used beliefs under which the other players choose independently. With independent beliefs the two sets agree for two players and can differ for three (@exr:sgam-three-player-belief).

Every strategy in the support of an equilibrium is rationalizable, by @prop:sgam-survive. The converse fails: in the battle of the sexes every strategy is rationalizable, and the pair $(O, F)$ is rationalizable for both players but is no equilibrium. Each player can believe that the other comes to her own favorite place. Rationalizability asks for a correct chain of reasons; equilibrium asks moreover that the beliefs are right.

## Four readings of an equilibrium

Why should the beliefs be right? Four answers are common, and later chapters study each of them.

1. A self-enforcing agreement. Players who talk before the game and agree on a profile keep the agreement only if no player gains by a change of her own strategy. So an agreement that lasts without a contract is an equilibrium.
2. A steady state of a population. Large populations meet in pairs and play the game again and again, and the share of a strategy grows when it does well. A rest point of such a dynamic that attracts nearby states is an equilibrium; Chapter 11 studies the replicator equation.
3. The limit of learning. Players who play repeatedly and adapt to what they see can reach an equilibrium, or a weaker notion. Chapter 8 shows that simple learning rules lead to correlated equilibria and, in zero-sum games, to the minimax strategies of Chapter 2.
4. Mixed strategies as beliefs. In matching pennies a player need not toss a coin: the equilibrium says what each player believes about the other, and each pure strategy in the support is a best response to this belief. Section 6.6 shows another reading, by purification: a mixed equilibrium is the limit of pure equilibria of games in which each player has a small private shock to her payoffs.

None of the four readings fits every game. A one-shot game between strangers fits the first reading badly, and a game with a single long-lived player fits the second badly. The definitions of the chapter stay the same under all four readings.

::: check chk:sgam-interpretations
1. In the game of @eq:sgam-elimination-game, which strategies are rationalizable?
2. Find sets $Z_1$ and $Z_2$ that justify the strategy $O$ of the row player in the battle of the sexes.
3. In the prisoner's dilemma, which strategies are rationalizable?
:::
