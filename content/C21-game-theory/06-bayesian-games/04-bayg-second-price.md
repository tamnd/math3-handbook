---
title: Second-price auctions
---

From now on until @sec:bayg-purification the types are values in an interval, so the sets $T_i$ are infinite. This section and the next treat the simplest such model, auctions of one object with independent private values.

## The model

There are $n \ge 2$ bidders. The value $v_i$ of bidder $i$ for the object is her type. The values are independent, each with the same distribution function $F$ on $[0, 1]$, and bidder $i$ knows $v_i$ and $F$ but not the other values. The values are *private*: the value of bidder $i$ does not depend on the information of the others. Each bidder submits a bid $b_i \ge 0$. The highest bid wins; if several bids tie for the highest, the winner is drawn uniformly among them. The winner pays a price, the others pay nothing, and the payoff of the winner is her value minus the price.

A strategy of bidder $i$ is a bid function $\beta_i : [0, 1] \to [0, \infty)$. For the auctions we use @prop:bayg-interim as the definition of equilibrium: a profile $(\beta_1, \dots, \beta_n)$ is a Bayes-Nash equilibrium if for every bidder $i$ and every value $v_i$, the bid $\beta_i(v_i)$ maximizes her expected payoff. The expectation is over the values of the other bidders, who follow their bid functions. All the bid functions in this chapter are monotone, so the expectations are well defined.

::: definition def:bayg-second-price (Second-price auction) {lean="none: no Lean tie is planned"}
In the **second-price auction** the highest bidder wins and pays the highest of the other bids.
:::

It is also called the Vickrey auction, after the paper of Vickrey of 1961 on auctions and competitive sealed tenders [@vickrey1961]. A bid $b_i$ *weakly dominates* a bid $b_i'$ for the value $v_i$ if it gives at least the same payoff against every profile $b_{-i}$ of the other bids, and a larger payoff against some profile. A bid is *weakly dominant* if it weakly dominates every other bid.

::: proposition prop:bayg-second-price (Truthful bidding) {lean="none: no Lean tie is planned"}
In the second-price auction, for every bidder and every value $v_i$, the bid $b_i = v_i$ is weakly dominant. So bidding the value is a Bayes-Nash equilibrium, for every distribution $F$.
:::

::: proof
Fix $v = v_i$ and the other bids, and let $c = \max_{j \ne i} b_j$. With the bid $b$, bidder $i$ loses if $b < c$ and gets $0$. If $b > c$, she wins and gets $v - c$. If $b = c$, she wins with a probability $\rho \in (0, 1]$ and gets $\rho(v - c)$. So her payoff depends on $b$ only through the position of $b$ relative to $c$.

Let $b \ne v$. If $c < \min(v, b)$, both bids win at the price $c$. If $c > \max(v, b)$, both lose. In these cases the payoffs are equal. It remains the case that $c$ lies between $v$ and $b$, ends included.

If $b < v$ and $b \le c \le v$: the bid $v$ gets $v - c \ge 0$ when $c < v$, and $\rho'(v - c) = 0$ when $c = v$. The bid $b$ gets $0$ or $\rho(v - c)$, which is at most $v - c$. So the bid $v$ gets at least as much, and it gets strictly more when $b < c < v$.

If $b > v$ and $v \le c \le b$: the bid $v$ gets $0$, since it loses or ties at the price $c = v$. The bid $b$ gets $v - c \le 0$ or $\rho(v - c) \le 0$. So again the bid $v$ gets at least as much, and it gets strictly more when $v < c < b$.

So the bid $v$ is never worse than $b$, and it is strictly better against the profile in which one other bidder bids a number strictly between $b$ and $v$ and the rest bid $0$. This holds for every profile of bids, so it holds in expectation against all bid functions of the others. In particular, when the others bid their values, the bid $v_i$ maximizes the expected payoff of every value $v_i$. The argument uses only $\rho > 0$, so it holds for every rule that breaks ties.
:::

The proof uses no probability at all: the bid $v_i$ is best against every profile of bids, not only in expectation. So the equilibrium does not depend on $F$, nor on what bidder $i$ believes about the others. This is a stronger property than a Bayes-Nash equilibrium. The second-price auction has other equilibria, with strategies that are weakly dominated; @exr:bayg-second-price-other finds one in which the seller gets $0$.

## The revenue

When all bidders bid their values, the winner is the bidder with the highest value, and she pays the second-highest value. Let $Y_i = \max_{j \ne i} v_j$ be the highest value of the others. If $F$ is continuous, ties have probability $0$, and $Y_i$ has the distribution function
$$ G(y) = \mathbb{P}(Y_i \le y) = F(y)^{n - 1} , $$
by independence. So the expected payment of bidder $i$ with the value $v$ is
$$ \mathbb{E}\bigl[Y_i \mathbf{1}_{\{Y_i < v\}}\bigr] = \int_0^v t \, dG(t) , $$ {#eq:bayg-second-price-payment}
an integral that @sec:bayg-first-price meets again. For the revenue of the seller we need the law of the second-highest value $V_{(2)}$. It is at most $y$ if all values are at most $y$, or if exactly one value is above $y$:
$$ \mathbb{P}(V_{(2)} \le y) = F(y)^n + n F(y)^{n - 1} \bigl(1 - F(y)\bigr) . $$ {#eq:bayg-second-highest}

::: example ex:bayg-second-price-uniform (Uniform values)
Let $F(y) = y$ on $[0, 1]$. By @eq:bayg-second-highest and the tail formula (@prop:tail-formula),
$$ \mathbb{E}[V_{(2)}] = \int_0^1 \bigl(1 - y^n - n y^{n - 1} + n y^n\bigr) \, dy = 1 - \frac{1}{n + 1} - 1 + \frac{n}{n + 1} = \frac{n - 1}{n + 1} . $$
So the expected revenue is $\frac13$, $\frac12$ and $\frac23$ for $n = 2$, $3$ and $5$, and it tends to $1$ as $n$ grows. By @eq:bayg-second-price-payment with $G(t) = t^{n - 1}$, a bidder with the value $v$ pays on average $\frac{n - 1}{n} v^n$, and she wins with the probability $v^{n - 1}$. The program of this chapter computes these revenues in exact arithmetic, and it checks them with a simulation of $10^5$ auctions for each $n$ with a fixed seed.
:::

The second-price auction is not the auction that gives the seller the most. A seller who sets a reserve price, a lowest acceptable bid, can gain; @exr:bayg-first-price-reserve computes the gain for the first-price auction. Which auction maximizes the revenue is a question of mechanism design, which C34 treats.

::: check chk:bayg-second-price
1. Three bidders bid $0.3$, $0.7$ and $0.5$ in a second-price auction. Who wins, and what is the price?
2. In @ex:bayg-second-price-uniform with $n = 2$, what is the expected payoff of a bidder with the value $v$?
3. A bidder with the value $0.6$ bids $0.8$ in a second-price auction. Against which highest other bids $c$ does she do worse than with the bid $0.6$?
:::
