---
title: First-price auctions
---

In the **first-price auction** the highest bidder wins and pays her own bid. A bid equal to the value now gives the payoff $0$, so every bidder shades her bid below her value, and the size of the shade depends on what the others do. There is no dominant strategy, and we look for a symmetric Bayes-Nash equilibrium: one bid function $\beta$ that all bidders use. The model is that of @sec:bayg-second-price: $n \ge 2$ bidders, independent private values with the distribution function $F$ on $[0, 1]$, and ties broken uniformly.

## A guess from the first-order condition

Suppose that the others bid $\beta(v_j)$, where $\beta$ is strictly increasing and differentiable, and let $G = F^{n - 1}$ be the distribution function of the highest other value $Y_i$, as in @sec:bayg-second-price. A bidder with the value $v$ who bids $\beta(w)$ beats exactly the others with values below $w$, so she wins with the probability $G(w)$ and gets
$$ \pi(w, v) = \bigl(v - \beta(w)\bigr) G(w) . $$ {#eq:bayg-first-price-payoff}
If $\beta$ is an equilibrium, the value $v$ does best with $w = v$, so the derivative in $w$ vanishes at $w = v$:
$$ v g(v) - \beta'(v) G(v) - \beta(v) g(v) = 0, \qquad \text{that is,} \qquad \bigl(G \beta\bigr)'(v) = v g(v) , $$
where $g = G'$. Integrate from $0$, where $G(0)\beta(0) = 0$. This gives $G(v) \beta(v) = \int_0^v t g(t) \, dt$, the integral @eq:bayg-second-price-payment. The next theorem proves that this guess is an equilibrium, and the only one of its kind.

::: theorem thm:bayg-first-price (Symmetric equilibrium of the first-price auction) {lean="none: no Lean tie is planned"}
Let $n \ge 2$, and let $F(y) = \int_0^y f(t) \, dt$, where $f$ is a continuous density on $[0, 1]$ with $f > 0$ on $(0, 1)$. Let $G = F^{n - 1}$ and $g = G'$. Define $\beta(0) = 0$ and
$$ \beta(v) = v - \frac{1}{G(v)} \int_0^v G(t) \, dt \qquad (0 < v \le 1) . $$ {#eq:bayg-first-price-bid}

1. $\beta(v) = \mathbb{E}[Y_i \mid Y_i < v]$ for $v > 0$, and $\beta$ is continuous and strictly increasing on $[0, 1]$, with $0 < \beta(v) < v$ for $0 < v \le 1$.
2. The profile in which every bidder bids $\beta(v_i)$ is a Bayes-Nash equilibrium of the first-price auction.
3. In this equilibrium each value $v$ pays on average the same amount as in the second-price auction with truthful bids, and the seller gets the same expected revenue $\mathbb{E}[V_{(2)}]$ in both auctions.
4. If $s$ is a bid function that is continuous on $[0, 1]$, differentiable on $(0, 1)$ and strictly increasing, and all bidders bidding $s(v_i)$ is a Bayes-Nash equilibrium, then $s = \beta$.
:::

::: proof
Part 1. The function $G$ is continuously differentiable with $g = (n - 1) F^{n - 2} f$, which is positive on $(0, 1)$; so $G(v) > 0$ for $v > 0$. Integration by parts (@thm:integration-by-parts) gives
$$ \int_0^v t g(t) \, dt = v G(v) - \int_0^v G(t) \, dt , $$
so $G(v) \beta(v) = \int_0^v t g(t) \, dt$. Dividing by $G(v) = \mathbb{P}(Y_i < v)$ gives the [[conditional-expectation|conditional mean]] of $Y_i$ given the event $\{Y_i < v\}$. Since $0 < t < v$ on $(0, v)$ and $g > 0$ there, the integral lies strictly between $0$ and $v G(v)$, so $0 < \beta(v) < v$. In particular $\beta(v) \to 0$ as $v \to 0$, and $\beta$ is continuous on $[0, 1]$. On $(0, 1)$ the quotient rule gives
$$ \beta'(v) = \frac{v g(v) G(v) - g(v) \int_0^v t g(t) \, dt}{G(v)^2} = \frac{g(v)}{G(v)} \bigl(v - \beta(v)\bigr) > 0 , $$
so $\beta$ is strictly increasing on $[0, 1]$.

Part 2. Let the others bid $\beta(v_j)$, and let bidder $i$ have the value $v$. Since $F$ is continuous and $\beta$ is strictly increasing, two bidders tie with probability $0$, and a bid $b$ equals $\beta(v_j)$ with probability $0$. A bid $b \ge \beta(1)$ wins with probability $1$ and gives $v - b \le v - \beta(1)$, which is the payoff of the bid $\beta(1)$. Each bid $b \in [0, \beta(1)]$ equals $\beta(w)$ for some $w \in [0, 1]$, by the intermediate value theorem, and it gives @eq:bayg-first-price-payoff. So it suffices to compare the bids $\beta(w)$. By part 1,
$$ \pi(w, v) = v G(w) - \int_0^w t g(t) \, dt , $$
so
$$ \pi(v, v) - \pi(w, v) = v \bigl(G(v) - G(w)\bigr) - \int_w^v t g(t) \, dt = \int_w^v (v - t) g(t) \, dt . $$
If $w < v$, the integrand is nonnegative on $[w, v]$. If $w > v$, the integral equals $\int_v^w (t - v) g(t) \, dt$, with a nonnegative integrand. In both cases $\pi(v, v) \ge \pi(w, v)$, so the bid $\beta(v)$ is a best bid for the value $v$, and by the interim form of the definition the profile is an equilibrium.

Part 3. A bidder with the value $v$ wins with the probability $G(v)$ and then pays $\beta(v)$, so she pays on average $\beta(v) G(v) = \int_0^v t \, dG(t)$. This is @eq:bayg-second-price-payment, the mean payment of the value $v$ in the second-price auction with truthful bids. The expected revenue is the sum over the bidders of the means of these payments over $v_i$, so it is the same in both auctions, and in the second-price auction it is $\mathbb{E}[V_{(2)}]$.

Part 4. Let $s$ be such an equilibrium. As in part 2, a bidder with the value $v$ who bids $s(w)$ wins with the probability $G(w)$ and gets $(v - s(w)) G(w)$. For $v \in (0, 1)$ the function $w \mapsto (v - s(w)) G(w)$ is differentiable on $(0, 1)$ and has its maximum over $(0, 1)$ at $w = v$, so its derivative vanishes there:
$$ \bigl(G s\bigr)'(v) = v g(v) \qquad (0 < v < 1) . $$
For $0 < \delta < v < 1$, integrating from $\delta$ to $v$ gives $G(v) s(v) - G(\delta) s(\delta) = \int_\delta^v t g(t) \, dt$. As $\delta \to 0$, $G(\delta) \to 0$ and $s(\delta)$ stays bounded, since $s$ is continuous on $[0, 1]$. So $G(v) s(v) = \int_0^v t g(t) \, dt$, and $s(v) = \beta(v)$ for $0 < v < 1$. By continuity $s = \beta$ on $[0, 1]$.
:::

Part 1 gives the bid a meaning. A bidder with the value $v$ bids what she expects to pay in the second-price auction if she wins there: the mean of the highest other value, given that it is below $v$. Part 3 is a case of the revenue equivalence theorem: many auction rules give the seller the same expected revenue when the values are independent and private. C34 proves it in general, in the language of mechanism design; Chapter 2 of [@krishna2010] treats the two auctions of this chapter.

::: example ex:bayg-first-price-uniform (Uniform values)
Let $F(y) = y$. Then $G(t) = t^{n - 1}$, $\int_0^v G(t) \, dt = v^n / n$, and @eq:bayg-first-price-bid gives
$$ \beta(v) = v - \frac{v^n / n}{v^{n - 1}} = \frac{n - 1}{n} \, v . $$
For $n = 2$ this is the bid $v/2$ of @sec:bayg-opening. As $n$ grows, the bid approaches the value: with more rivals, a bidder shades less, because a low bid loses more often. @fig:bayg-first-price draws the bid functions. The winner pays $\frac{n - 1}{n} V_{(1)}$, where $V_{(1)}$ is the highest value, and by the tail formula $\mathbb{E}[V_{(1)}] = \int_0^1 (1 - y^n) \, dy = \frac{n}{n + 1}$. So the expected revenue is $\frac{n - 1}{n} \cdot \frac{n}{n + 1} = \frac{n - 1}{n + 1}$, the revenue of @ex:bayg-second-price-uniform, as part 3 says.
:::

::: figure fig:bayg-first-price {fig=c21-bayg-first-price width=0.75}
The equilibrium bid $\beta(v) = (n - 1) v / n$ of the first-price auction with uniform values, for $n = 2$, $3$ and $5$ bidders, below the diagonal $b = v$ on which the bidders of the second-price auction bid.
:::

::: example ex:bayg-first-price-nonuniform (A bid that is not linear)
Let $n = 2$ and $F(y) = (y + y^2)/2$, with the density $f(y) = \frac12 + y$, so high values are more likely than low ones. Here $G = F$ and $\int_0^v G(t) \, dt = \frac{v^2}{4} + \frac{v^3}{6}$, so
$$ \beta(v) = v - \frac{v^2/4 + v^3/6}{(v + v^2)/2} = v - \frac{3v + 2v^2}{6(1 + v)} = \frac{v(3 + 4v)}{6(1 + v)} . $$
For example $\beta(\frac12) = \frac{5}{18}$ and $\beta(1) = \frac{7}{12}$, compared with the bids $\frac14$ and $\frac12$ for uniform values: a rival with high values is likely, so a bidder bids more. For the revenue, by @eq:bayg-second-highest with $n = 2$, $\mathbb{P}(V_{(2)} > y) = (1 - F(y))^2$, and the tail formula gives
$$ \mathbb{E}[V_{(2)}] = \int_0^1 \Bigl(1 - \frac{y + y^2}{2}\Bigr)^2 dy = \int_0^1 \Bigl(1 - y - \frac34 y^2 + \frac12 y^3 + \frac14 y^4\Bigr) dy = \frac{17}{40} . $$
So both auctions give the seller $\frac{17}{40}$, more than the $\frac13$ of uniform values. The program of this chapter computes the revenue of the first-price auction as $\mathbb{E}[\beta(V_{(1)})]$ with exact rational polynomials, and finds the same $\frac{17}{40}$.
:::

The theorem needs bidders whose values have the same distribution, and it finds a symmetric equilibrium. Models in which the distributions differ leave this chapter. @exr:bayg-first-price-four computes the bid for four bidders, @exr:bayg-first-price-reserve adds a reserve price, and @exr:bayg-all-pay treats the auction in which every bidder pays her bid.

::: check chk:bayg-first-price
1. In a first-price auction with three bidders and uniform values, what does a bidder with the value $0.9$ bid?
2. In @ex:bayg-first-price-nonuniform, what is the probability that a bidder with the value $\frac12$ wins?
3. Why is $\beta(v) < v$ for every $v > 0$ in @thm:bayg-first-price, without any computation?
:::
