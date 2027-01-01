---
title: Exercises
---

::: exercise exr:bayg-two-types-exercise {level=1}
Player $1$ chooses $T$ or $B$, and player $2$ chooses $L$ or $R$. Player $1$ gets $2$ at $(T, L)$, $1$ at $(B, R)$ and $0$ otherwise. Player $2$ has the type $t_1$ with the probability $p$ and the type $t_2$ with the probability $1 - p$. The type $t_1$ gets $1$ from $L$ and $0$ from $R$, and the type $t_2$ gets $0$ from $L$ and $1$ from $R$, whatever player $1$ does. Find all Bayes-Nash equilibria for every $p \in [0, 1]$.
:::

::: exercise exr:bayg-knowledge-six {level=1}
Let $\Omega = \{1, \dots, 6\}$ with the partitions $\Pi_1 : \{1, 2\}, \{3, 4\}, \{5, 6\}$ and $\Pi_2 : \{1\}, \{2, 3\}, \{4, 5\}, \{6\}$, and let $E = \{1, 2, 3, 4\}$. Find the meet. Compute $K(E)$, $K^2(E)$, $K^3(E)$ and $K^4(E)$. At the state $1$, how many levels of "everybody knows" hold for $E$, and is $E$ common knowledge there?
:::

::: exercise exr:bayg-second-price-three {level=1}
In a second-price auction, three bidders with values uniform on $[0, 1]$ bid their values. For a bidder with the value $v$, find the probability of winning, the expected payment and the expected payoff. Find the expected revenue, and check it against @ex:bayg-second-price-uniform.
:::

::: exercise exr:bayg-first-price-four {level=1}
In a first-price auction with four bidders and uniform values, find the equilibrium bid of @thm:bayg-first-price, the bid of the value $0.6$, the expected payment of the value $v$ and the expected revenue. Compare the payment with that of the second-price auction.
:::

::: exercise exr:bayg-purified-symmetric {level=2}
In the matching pennies game with shocks of @sec:bayg-purification, let the types $\theta_i$ be uniform on $[-1, 1]$ instead of $[0, 1]$. Show that for every $\varepsilon > 0$ the game has exactly one Bayes-Nash equilibrium up to types of probability $0$, and that in it both players play $H$ with the probability $\frac12$.
:::

::: exercise exr:bayg-muddy-children {level=2}
Three children play in the mud, and $k \ge 1$ of them get mud on the forehead. Each child sees the foreheads of the others, not her own. The father says in front of all: "At least one of you has mud on the forehead." Then he asks, again and again: "Do you know whether you have mud on your forehead?", and all children answer at the same time. Model the states as the vectors in $\{0, 1\}^3$ with the partitions of the children, and let each public answer remove the states in which some child would have answered differently. Prove that the children with mud answer "no" in the first $k - 1$ rounds and "yes" in round $k$. What changes if the father says nothing, although every child already sees mud when $k \ge 2$?
:::

::: exercise exr:bayg-no-common-prior {level=2}
(a) Two players have no private information about a state $\omega \in \{a, b\}$, but player $1$ believes that $\omega = a$ with the probability $\frac13$ and player $2$ believes it with the probability $\frac23$. Show that their posteriors of $\{a\}$ are common knowledge and differ, and find a bet that both expect to win. Which assumption of @thm:bayg-aumann-agreement and @prop:bayg-no-trade fails?

(b) Player $1$ has the types $x_1, x_2$ and player $2$ the types $y_1, y_2$. Both types of player $1$ believe that player $2$ has the type $y_1$ with the probability $\frac12$. The type $y_1$ believes that player $1$ has the type $x_1$ with the probability $\frac12$, and the type $y_2$ believes it with the probability $\frac13$. Show that no probability vector $p$ on $\{x_1, x_2\} \times \{y_1, y_2\}$ with positive marginals gives these beliefs by @eq:bayg-belief.
:::

::: exercise exr:bayg-all-pay {level=2}
In the all-pay auction the highest bid wins, and every bidder pays her bid, whether she wins or not. Let $n = 2$ with uniform values. Show that bidding $\beta(v) = v^2/2$ is a symmetric Bayes-Nash equilibrium. Compute the expected payment of the value $v$ and the expected revenue, and compare them with the two auctions of this chapter.
:::

::: exercise exr:bayg-first-price-reserve {level=2}
A seller runs a first-price auction with two bidders with uniform values and a reserve price $r \in (0, 1)$: bids below $r$ are rejected, and if no bid reaches $r$, the object is not sold. Show that it is an equilibrium that a bidder with $v < r$ does not bid and a bidder with $v \ge r$ bids
$$ \beta(v) = \frac{v^2 + r^2}{2v} . $$
Show that the expected revenue is $\frac13 + r^2 - \frac43 r^3$, and find the reserve price that maximizes it.
:::

::: exercise exr:bayg-cournot-linear {level=2}
Two firms face the price $P = a - q_1 - q_2$. Firm $1$ has the known unit cost $c_1$. Firm $2$ has the unit cost $c_L$ or $c_H$, each with the probability $\frac12$, and only firm $2$ knows it; let $\bar c = \frac12(c_L + c_H)$. Assume that the quantities below are positive and keep the price positive. Show that the Bayes-Nash equilibrium is
$$ q_1 = \frac{a - 2c_1 + \bar c}{3}, \qquad q_2(c) = \frac{2a + 2c_1 - 3c - \bar c}{6} \quad (c = c_L, c_H) . $$
Show that $q_1$ is the mean of the quantities of firm $1$ in the two games with complete information, and check the numbers of @ex:bayg-cournot.
:::

::: exercise exr:bayg-global-cost {level=2}
Change the investment game of @sec:bayg-global-games so that a player who invests while the other does not gets $\theta - c$ for a fixed $c > 0$, and investing together still gives $\theta$. Keep the normal noise. Show that for every $\sigma > 0$ only the threshold $c/2$ survives the iterated elimination, and that $(I, I)$ is risk dominant in the game with known $\theta \in (0, c)$ exactly when $\theta > c/2$.
:::

::: exercise exr:bayg-global-compute {level=2 compute=true}
Run the program of this chapter, which iterates the map $b$ of @lem:bayg-global-gain from $1$ and from $0$. Check the counts $14$, $66$ and $571$ of @sec:bayg-global-games, and find the counts for $\sigma = 0.5$ and $\sigma = 0.05$. Compare each count with the estimate $\ln(2 \cdot 10^{-9}) / \ln b'(\frac12)$ from the slope at the fixed point.
:::

::: exercise exr:bayg-second-price-other {level=2}
In a second-price auction with $n \ge 2$ bidders and values in $[0, 1]$, let bidder $1$ bid $1$ whatever her value, and let the other bidders bid $0$. Show that this is a Bayes-Nash equilibrium, that the seller gets $0$, and that the strategies of bidders $2, \dots, n$ are weakly dominated.
:::

::: exercise exr:bayg-dialogue {level=3}
Let $(\Omega, p, \Pi_1, \Pi_2)$ be a finite model with a common prior, with $p(\omega) > 0$ for every state, and let $E$ be an event. In a dialogue the players announce their posteriors of $E$ in turn, starting with player $1$. After each announcement the listener refines her partition: two states stay in one cell only if they were in one cell before and the speaker would have announced the same posterior at both. Prove that after finitely many announcements the partitions stop changing, and that from then on the two posteriors are equal at every state.
:::

::: exercise exr:bayg-intuitive-pooling {level=3}
Show that no pooling equilibrium of @prop:bayg-spence passes the intuitive criterion of @sec:bayg-signaling.
:::

::: exercise exr:bayg-email-game {level=4 source=rubinstein1989}
Two players each choose $A$ or $B$. With the probability $1 - p$ the game is $G_a$ and with the probability $p < \frac12$ it is $G_b$, where $L > M > 0$:
$$ G_a : \begin{array}{c|cc} & A & B \\ \hline A & M, M & 0, -L \\ B & -L, 0 & 0, 0 \end{array} \qquad G_b : \begin{array}{c|cc} & A & B \\ \hline A & 0, 0 & 0, -L \\ B & -L, 0 & M, M \end{array} $$
Only player $1$ learns which game is played. In $G_b$ her computer sends a message to the computer of player $2$, and each computer that receives a message sends a confirmation back, automatically. Each message is lost with the probability $\varepsilon \in (0, 1)$, and the exchange stops at the first loss. Player $i$ sees only the number $T_i$ of messages that her computer sent. So $(T_1, T_2) = (0, 0)$ with the probability $1 - p$, $(n + 1, n)$ with the probability $p \varepsilon (1 - \varepsilon)^{2n}$ and $(n + 1, n + 1)$ with the probability $p \varepsilon (1 - \varepsilon)^{2n + 1}$, for $n \ge 0$. Prove that in every Bayes-Nash equilibrium in which player $1$ plays $A$ in $G_a$, both players play $A$ for every number of messages. Explain why this is surprising when $\varepsilon$ is small and many messages have arrived.
:::

::: exercise exr:bayg-lean-averaging {level=2 lean=true}
Prove @lem:bayg-averaging in Lean for a finite set of states. Let $p$ be a nonnegative function on a finite type $\Omega$, let a map $\mathrm{cell} : \Omega \to \iota$ into a finite type give the partition, and let $E$ be a finite set of states. Show that if $p(E \cap C) = q \, p(C)$ for every cell $C$ with $p(C) > 0$, and $p(\Omega) > 0$, then $p(E) / p(\Omega) = q$.
:::

## Talk about it

1. The common prior says that all differences of belief come from differences of information. Is this a fact about people, or a convenient assumption? What would a model without it predict about trade and betting?
2. In the purified game each player acts on small private incentives. Does this make mixed equilibria more believable as predictions of what people do, or only as descriptions of what an observer sees?
3. Global games select one equilibrium from tiny noise. If the selection does not depend on the size of the noise, what does it depend on, and would you trust it in a real coordination problem?
4. In the job market model education raises no productivity. What does the model say about the value of a degree, and what does it leave out?
