---
title: "Bayesian games"
---

In the games of Chapters 1 to 4 each player knows the payoff functions of all players. In many games this is false. A bidder knows what a painting is worth to her, but not what it is worth to the other bidders. A firm knows its own cost, but not the cost of its rival. A worker knows her own ability, and the employer does not. Harsanyi's idea handles all these cases with one device. Each player has a type, which holds what she knows privately. The types are drawn from a probability law that all players know, the common prior. A strategy is a plan that gives an action for each type. An equilibrium is a profile of such plans in which each type of each player best-responds to the plans of the others, with the beliefs that her type gives by conditional probability. @fig:bayg-opening shows the first example of the chapter, two auctions with two bidders.

::: figure fig:bayg-opening {fig=c21-bayg-opening width=0.9}
Two bidders with values drawn uniformly from $[0, 1]$. Left: the equilibrium bids against the value, the bid $v$ in the second-price auction and the bid $v/2$ in the first-price auction. Right: the expected payoff $(v - b)\min(2b, 1)$ of a bidder with the value $v$ in the first-price auction, when the other bidder bids half her value, for $v = 0.5$ and $v = 0.8$. For $b \le \frac12$ it is @eq:bayg-opening-payoff. The dots mark the maxima at $b = v/2$.
:::

The chapter has three parts. Sections 6.1 to 6.3 give the model: Bayesian games, their equilibria and the theorem that they exist, and the language of knowledge in which a fact is common knowledge. Aumann's theorem says that two players with a common prior cannot agree to disagree. Sections 6.4 and 6.5 treat auctions with private values. In the second-price auction it is a dominant strategy to bid the value; in the first-price auction the symmetric equilibrium has an exact formula, and the two auctions give the seller the same expected revenue. Sections 6.6 to 6.8 give three uses of private information. In the first, mixed equilibria are limits of pure equilibria of games with small private shocks. In the second, small noise selects a unique equilibrium of a coordination game. In the third, the signaling games, an informed player acts first and the other player learns from the action.

## Goals

After this chapter you can:

- write a game with private information as a Bayesian game, and find its equilibria through the best responses of each type;
- prove that a finite Bayesian game has an equilibrium;
- compute the knowledge operators and the meet of two partitions, decide whether an event is common knowledge, and prove the agreement theorem;
- prove that bidding the value is weakly dominant in the second-price auction, and derive the symmetric equilibrium of the first-price auction with its revenue;
- find the pure equilibrium of a game with small private payoff shocks, and see the mixed equilibrium of the game without shocks as its limit;
- run the iterated elimination in a global game and prove that it leaves a single threshold strategy;
- list the separating and pooling equilibria of a signaling game, with the beliefs off the path of play.

## Prerequisites

From Chapter 1 you need games in strategic form, mixed strategies and their payoffs, best responses and Nash equilibria, and iterated elimination of dominated strategies (@def:sgam-strategic-game, @def:sgam-mixed-extension, @prop:sgam-multilinear, @def:sgam-best-response, @def:sgam-nash-equilibrium, @def:sgam-dominated). From Chapter 3 you need Nash's theorem (@thm:nfix-nash). From P1 you need conditional probability, the law of total probability and Bayes's rule (@def:conditional-probability, @thm:total-probability, @thm:bayes), expectations and the normal distribution. From F1 you need partitions of a set. Sections 6.4 and 6.5 use integration by parts and Fubini's theorem for continuous functions on a square.

The players maximize their payoffs, and "equilibrium" means Nash equilibrium unless another kind is named. Chapter 5 treats games in extensive form, subgame perfection and sequential equilibrium. This chapter does not use them: @sec:bayg-signaling defines what it needs for signaling games in full.
