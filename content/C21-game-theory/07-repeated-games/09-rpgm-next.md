---
title: What comes next
---

The theorems of this chapter assume that the players see all past actions. In many applications they do not. Firms see prices and sales, but not the secret discounts of their rivals. Then a low sale may come from a deviation or from bad luck, and a punishment must sometimes fall on players who did not deviate. Abreu, Pearce and Stacchetti built their theory of self-generation for this case of public signals [@abreu1990], and Fudenberg, Levine and Maskin gave conditions on the signals under which the folk theorem still holds [@fudenberg1994]. Kandori surveys this theory, and also the harder case of private signals, where each player sees his own signal only [@kandori2008].

A repeated game is a stochastic game with one state, as in @def:zsum-stochastic-game but with a payoff function for each player. In a general stochastic game the actions also move a state, so that the players can build up or use up a stock. @sec:zsum-stochastic treated the zero-sum case with discounting. The recursion @eq:rpgm-recursion and the contraction behind @eq:rpgm-state-values are the same tools.

The cav u theorem is the first result of a large theory of repeated games with incomplete information. Zamir's survey treats games in which player 2 sees only signals of the actions, games with incomplete information on both sides, and the speed of convergence of $v_n$ [@zamir1992]. Renault's notes connect these games with stochastic games and with dynamic programming [@renault2015].

Chapter 8 keeps the repetition but drops the assumption that the players compute an equilibrium. There the players learn from the past by simple rules, such as the regret of not having played another action. The long-run frequencies of play then form correlated equilibria, a wider class than the Nash equilibria of this chapter.

::: check chk:rpgm-next
1. In a repeated game with imperfect public monitoring, why can an equilibrium that supports cooperation not avoid punishments on its path?
2. Write the prisoner's dilemma as a stochastic game with one state. What are its transition probabilities?
:::
