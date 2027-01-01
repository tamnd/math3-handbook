---
title: Bidders who do not know
---

Two bidders want one painting. Each bidder knows what the painting is worth to her, her value, but she does not know the value of the other bidder. We model this in the simplest way. The values $v_1$ and $v_2$ are independent random variables, each with the uniform law on $[0, 1]$, and both bidders know this. Each bidder learns her own value, writes a bid $b_i \ge 0$ in a sealed envelope, and the higher bid wins the painting. We compare two rules for the price. In the first-price auction the winner pays her own bid. In the second-price auction the winner pays the bid of the other bidder. A bidder who wins gets her value minus the price, and a bidder who loses gets $0$.

Start with the second-price auction. Suppose that bidder $1$ has the value $v$, and the other bid is $c$. If bidder $1$ bids $v$, she wins exactly when $c < v$, and then she gets $v - c > 0$. Every other bid changes the outcome only when $c$ lies between the bid and $v$. A higher bid then wins at a price $c > v$, which is a loss, and a lower bid loses a gain $v - c > 0$. So the bid $v$ is never worse than another bid, whatever the other bidder does. @sec:bayg-second-price proves this with ties. If both bidders bid their values, the seller gets the lower value, and its mean is
$$ \mathbb{E}[\min(v_1, v_2)] = \int_0^1 \mathbb{P}(\min(v_1, v_2) > t) \, dt = \int_0^1 (1 - t)^2 \, dt = \frac13 , $$
by the tail formula (@prop:tail-formula) and the independence of the values.

In the first-price auction a bid equal to the value gives the payoff $0$, so a bidder must bid less than her value. How much less depends on what the other bidder does. Suppose that bidder $2$ bids half her value, $b_2 = v_2/2$. Bidder $1$ with the value $v$ and the bid $b \in [0, \frac12]$ wins when $v_2/2 < b$, which has the probability $2b$. So her expected payoff is
$$ \pi(b) = (v - b) \cdot 2b . $$ {#eq:bayg-opening-payoff}
This parabola has its maximum at $b = v/2$. A bid $b > \frac12$ wins for sure and gives $v - b < v - \frac12 = \pi(\frac12)$, so it is worse than the bid $\frac12$. So the bid $v/2$ is the best answer of every value $v$ to the rule "bid half your value". By symmetry the same holds for bidder $2$, and the pair of rules is an equilibrium. The seller gets the higher bid, half the higher value, and
$$ \mathbb{E}\Bigl[\tfrac12 \max(v_1, v_2)\Bigr] = \frac12 \int_0^1 \bigl(1 - t^2\bigr) \, dt = \frac12 \cdot \frac23 = \frac13 . $$
The two auctions give the seller the same expected revenue. The left panel of @fig:bayg-opening draws the two bidding rules, and the right panel draws the expected payoff of the bid $b$ for two values.

Is the equality of revenues an accident? @sec:bayg-first-price shows that it is not. For $n$ bidders whose values have a common continuous distribution, the symmetric equilibrium of the first-price auction has an exact formula, and its expected revenue equals that of the second-price auction. For uniform values the revenue is $(n - 1)/(n + 1)$: $\frac13$, $\frac12$ and $\frac23$ for $n = 2$, $3$ and $5$.

The argument above has a shape that this chapter makes precise. The object that bidder $1$ answers is not a bid, since she does not know the bid of bidder $2$. It is a rule that gives a bid for each value of bidder $2$: a strategy in a game where each player's private information is part of the model. The values are the types of the players, and the uniform law is their common prior. Each type of bidder $1$ maximizes her expected payoff, where the expectation is over the types of bidder $2$. @sec:bayg-games turns this into a definition, the Bayes-Nash equilibrium, and proves that finite games of this kind have one. The question of the chapter is what such equilibria look like, and what private information does to the play.

::: check chk:bayg-opening
1. In the first-price auction, bidder $2$ bids half her value. Which bid is best for bidder $1$ with the value $0.6$, and what is her expected payoff?
2. In the second-price auction both bidders bid their values. What does bidder $1$ with the value $v$ pay on average, counting the payment $0$ when she loses?
3. With three bidders in the first-price auction, the two others bid half their values. Is the bid $v/2$ still best for the value $v$?
:::
