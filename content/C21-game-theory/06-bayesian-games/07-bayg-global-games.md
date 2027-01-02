---
title: Global games
---

Many coordination games have two strict equilibria, and the theory of Chapter 1 does not say which one the players reach. Carlsson and van Damme found that a small amount of private noise about the payoffs removes the multiplicity [@carlssonvandamme1993]. A game of this kind, in which each player sees the payoffs through private noise, is called a **global game**. This section proves their selection for one game, following the survey of Morris and Shin [@morrisshin2003, Section 2.1], and then states their general theorem.

## The investment game

Two players choose to invest ($I$) or not ($N$). Not investing gives $0$. Investing gives $\theta$ if the other player also invests, and $\theta - 1$ if she does not:
$$ \begin{array}{c|cc} & I & N \\ \hline I & \theta, \ \theta & \theta - 1, \ 0 \\ N & 0, \ \theta - 1 & 0, \ 0 \end{array} $$
Here $\theta$ is a real number, the state of the economy. If $\theta$ is known to both players, the game has three cases. For $\theta > 1$, investing is strictly dominant. For $\theta < 0$, not investing is strictly dominant. For $0 < \theta < 1$, both $(I, I)$ and $(N, N)$ are strict equilibria: each player invests if she expects the other to invest, and the rules of the game do not tell which expectation to hold.

Now the players see $\theta$ with noise. Player $i$ observes the signal $x_i = \theta + \sigma \varepsilon_i$, where $\sigma > 0$, and $\varepsilon_1$, $\varepsilon_2$ are independent standard normal variables, independent of $\theta$. Morris and Shin take the prior of $\theta$ to be uniform on the whole line. This is not a probability law, but it gives well-defined beliefs after a signal, and we take these beliefs as the model. A player with the signal $x$ believes that $\theta = x - \sigma \varepsilon_i$, so $\theta$ has the [[normal-distribution|normal law]] $N(x, \sigma^2)$ (@def:normal-law, @thm:normal-affine), and that the signal of the other player is
$$ x_j = \theta + \sigma \varepsilon_j = x - \sigma \varepsilon_i + \sigma \varepsilon_j , $$
with the normal law $N(x, 2\sigma^2)$, as a sum of independent normal variables (@ex:jd-normal-sum). So both players face the same kind of uncertainty, and the types are the signals. A strategy is a (Borel) measurable function $s_i : \mathbb{R} \to \{I, N\}$. A strategy is a *threshold strategy* with threshold $k$ if it plays $I$ for $x > k$ and $N$ for $x < k$.

## The gain from investing

For a signal $x$ and a strategy $s_j$ of the other player, the gain of investing over not investing is
$$ \mathbb{E}[\theta \mid x] - \mathbb{P}\bigl(s_j(x_j) = N \mid x\bigr) = x - \mathbb{P}\bigl(s_j(x_j) = N \mid x\bigr) , $$
since investing gives $\theta$ minus $1$ on the event that the other does not invest. When $s_j$ is the threshold strategy with threshold $k$, the event is $\{x_j \le k\}$ up to probability $0$, and with the standard normal distribution function $\Phi$ (@def:standard-normal-cdf) the gain is
$$ h(x, k) = x - \Phi\Bigl(\frac{k - x}{\sigma\sqrt{2}}\Bigr) . $$ {#eq:bayg-global-gain}

::: lemma lem:bayg-global-gain (The gain function) {lean="none: no Lean tie is planned"}
1. $h$ is continuous, strictly increasing in $x$ and strictly decreasing in $k$.
2. For each $k$ there is exactly one $b(k)$ with $h(b(k), k) = 0$, and $0 < b(k) < 1$. The function $b$ is strictly increasing.
3. $h(k, k) = k - \frac12$, so $b(k) = k$ holds exactly for $k = \frac12$.
4. If $s_j$ plays $I$ at every signal above $k$, then the gain at $x$ against $s_j$ is at least $h(x, k)$. If $s_j$ plays $N$ at every signal below $k$, then the gain is at most $h(x, k)$.
:::

::: proof
Part 1: $\Phi$ is continuous and strictly increasing, so $\Phi((k - x)/(\sigma\sqrt2))$ is strictly decreasing in $x$ and strictly increasing in $k$. Part 2: $h(0, k) = -\Phi(\cdot) < 0$ and $h(1, k) = 1 - \Phi(\cdot) > 0$, since $0 < \Phi < 1$. By the intermediate value theorem and part 1, $h(\cdot, k)$ has exactly one zero, and it lies in $(0, 1)$. If $k < k'$, then $h(b(k), k') < h(b(k), k) = 0$, so the zero $b(k')$ of the increasing function $h(\cdot, k')$ lies to the right of $b(k)$. Part 3: $\Phi(0) = \frac12$. Part 4: in the first case, the event $\{s_j(x_j) = N\}$ lies in $\{x_j \le k\}$, whose probability given $x$ is $\Phi((k - x)/(\sigma\sqrt2))$; in the second case it contains $\{x_j < k\}$, which has the same probability.
:::

Part 4 is the reason the game is tractable: investing is more attractive when the other player invests more often, so the gain against any strategy is squeezed between gains against thresholds.

## Iterated elimination

With a continuum of types, iterated elimination acts signal by signal. Let $S$ be a set of strategies of the other player. An action is *strictly dominated at the signal $x$* relative to $S$ if the other action gives a strictly larger expected payoff at $x$ against every strategy in $S$. Let $S^0$ be the set of all strategies. Let $S^{m + 1}$ be the set of the strategies in $S^m$ that at no signal play an action that is strictly dominated there relative to $S^m$. The game is symmetric, so the same sets serve both players. This is the iterated elimination of @def:sgam-elimination, done for each type at once.

Define two sequences by $\bar k_1 = 1$, $\underline k_1 = 0$, and
$$ \bar k_{m + 1} = b(\bar k_m), \qquad \underline k_{m + 1} = b(\underline k_m) . $$

::: theorem thm:bayg-global-games (A unique threshold) {lean="none: no Lean tie is planned"}
In the investment game with normal noise and every $\sigma > 0$:

1. For every $m \ge 1$, every strategy in $S^m$ plays $I$ at all signals $x > \bar k_m$ and $N$ at all signals $x < \underline k_m$.
2. The sequence $(\bar k_m)$ decreases and $(\underline k_m)$ increases, and both converge to $\frac12$.
3. A strategy survives every round, that is, lies in $\bigcap_m S^m$, if and only if it plays $I$ at every $x > \frac12$ and $N$ at every $x < \frac12$.
4. The threshold strategies with threshold $\frac12$ form a Bayes-Nash equilibrium, and every Bayes-Nash equilibrium in which every type best-responds consists of such strategies. Only the action at the signal $\frac12$, which has probability $0$, is free.
:::

::: proof
Part 1, by induction on $m$. For $m = 1$: the gain at $x$ against any strategy lies between $x - 1$ and $x$. So for $x > 1$ the action $N$ is strictly dominated at $x$, and for $x < 0$ the action $I$ is. Hence every strategy in $S^1$ plays $I$ above $1 = \bar k_1$ and $N$ below $0 = \underline k_1$. Suppose part 1 holds for $m$. Every strategy in $S^m$ plays $I$ above $\bar k_m$, so by part 4 of @lem:bayg-global-gain the gain at $x$ against it is at least $h(x, \bar k_m)$, which is positive for $x > b(\bar k_m) = \bar k_{m + 1}$. So at such $x$ the action $N$ is strictly dominated relative to $S^m$, and every strategy in $S^{m + 1}$ plays $I$ there. In the same way the gain against every strategy in $S^m$ is at most $h(x, \underline k_m) < 0$ for $x < \underline k_{m + 1}$, and every strategy in $S^{m + 1}$ plays $N$ there.

Part 2. By part 2 of the lemma, $\bar k_2 = b(1) < 1 = \bar k_1$; if $\bar k_{m + 1} < \bar k_m$, then $\bar k_{m + 2} = b(\bar k_{m + 1}) < b(\bar k_m) = \bar k_{m + 1}$, since $b$ is increasing. In the same way $\underline k_2 = b(0) > 0$ and $(\underline k_m)$ increases. All terms lie in $[0, 1]$, so both sequences converge, to limits $\bar k$ and $\underline k$. From $h(\bar k_{m + 1}, \bar k_m) = 0$ and the continuity of $h$ we get $h(\bar k, \bar k) = 0$, so $\bar k = \frac12$ by part 3 of the lemma; in the same way $\underline k = \frac12$.

Part 3. If a strategy lies in every $S^m$, parts 1 and 2 show that it plays $I$ at every $x > \frac12$, since such an $x$ exceeds $\bar k_m$ for large $m$, and $N$ at every $x < \frac12$. Conversely, let $S^*$ be the set of strategies with this property; we prove $S^* \subseteq S^m$ by induction. It holds for $m = 0$. Suppose $S^* \subseteq S^m$, and let $s^*$ be the threshold strategy with threshold $\frac12$ that plays $I$ at $\frac12$; it lies in $S^* \subseteq S^m$. Against $s^*$ the gain at $x$ is $h(x, \frac12)$, which is positive for $x > \frac12$, zero at $x = \frac12$, and negative for $x < \frac12$. So at $x > \frac12$ the action $I$ is not strictly dominated relative to $S^m$, since it does better against $s^*$; at $x < \frac12$ the action $N$ is not; and at $x = \frac12$ neither action is. So no strategy of $S^*$ plays a strictly dominated action, and $S^* \subseteq S^{m + 1}$.

Part 4. If both players use threshold strategies with threshold $\frac12$, the gain at $x$ is $h(x, \frac12)$, which has the sign of $x - \frac12$, so every type best-responds. Conversely, let $(s_1, s_2)$ be an equilibrium in which every type best-responds. By induction both strategies lie in every $S^m$. Indeed, if they lie in $S^m$, then the action of $s_i$ at each $x$ is a best response to $s_j \in S^m$, so it is not strictly dominated relative to $S^m$, and $s_i \in S^{m + 1}$. By part 3 both strategies play $I$ above $\frac12$ and $N$ below.
:::

The threshold $\frac12$ does not depend on $\sigma$. As $\sigma \to 0$, the signals become exact, and the theorem still says: invest if and only if $\theta$ is above $\frac12$, up to a small error. So among the two strict equilibria of the game with $0 < \theta < 1$, the noise selects $(I, I)$ for $\theta > \frac12$ and $(N, N)$ for $\theta < \frac12$. The selection comes from the uncertainty about what the other player sees, not from the size of the noise. A player with the signal $\frac12$ believes, whatever $\sigma$ is, that the other player has a higher signal with probability exactly $\frac12$, and this belief pins down the threshold.

@fig:bayg-global-games draws the function $h$ and the iteration. The number of rounds needed depends on $\sigma$. The slope of $b$ at $\frac12$ is $a/(1 + a)$ with $a = 1/(2\sigma\sqrt{\pi})$, by implicit differentiation of $h(b(k), k) = 0$. It is close to $1$ for small $\sigma$, so the rounds make slow progress. The program of this chapter computes the sequences in floating point. For $\sigma = 0.1$ the upper sequence starts $1$, $0.8521$, $0.7547$, $0.6861$, $0.6367$, $0.6006$, and the lower sequence is its mirror image $1 - \bar k_m$. Both come within $10^{-9}$ of $\frac12$ after $14$ applications of $b$ for $\sigma = 1$, after $66$ for $\sigma = 0.1$, and after $571$ for $\sigma = 0.01$. @exr:bayg-global-compute asks you to reproduce these counts.

::: figure fig:bayg-global-games {fig=c21-bayg-global-games width=0.97}
The investment game with $\sigma = 0.1$. Left: the gain $h(x, k)$ of investing against the threshold $k$, for $k = 0$, $\frac12$ and $1$; each curve crosses $0$ at $b(k)$. Right: the map $b$ and the diagonal, with the steps of the sequences $\bar k_m$ from $1$ and $\underline k_m$ from $0$, which meet at the fixed point $\frac12$.
:::

## Risk dominance and the general theorem

The selected equilibrium has a description in terms of the game with known $\theta$. For $0 < \theta < 1$, compare the losses from a deviation. At $(I, I)$ a player who switches to $N$ loses $\theta$; at $(N, N)$ a player who switches to $I$ loses $0 - (\theta - 1) = 1 - \theta$. The equilibrium $(I, I)$ is called *risk dominant* if the product of the two losses of the players at $(I, I)$ is larger than at $(N, N)$, here $\theta^2 > (1 - \theta)^2$, which holds exactly for $\theta > \frac12$. So the noise selects the risk dominant equilibrium. Carlsson and van Damme proved that this is general for games with two players and two actions. We state their theorem as Morris and Shin state it [@morrisshin2003, Section 4.1]; we did not open the paper of Carlsson and van Damme.

::: proposition prop:bayg-carlsson-van-damme (Carlsson and van Damme, stated) {lean="none: stated only"}
Let the payoffs of a game with two players and two actions form a vector $\theta \in \mathbb{R}^8$. Let $\theta$ be drawn with a strictly positive, continuously differentiable and bounded density on $\mathbb{R}^8$. Let each player $i$ observe $\theta + \sigma \varepsilon_i$, where $\varepsilon_1$ and $\varepsilon_2$ are independent of $\theta$ and have a continuous joint density with bounded support. Then, as $\sigma \to 0$, every sequence of strategy profiles that survive the iterated elimination of strictly dominated strategies converges to one limit. The limit does not depend on the law of the noise. At a payoff vector whose game has a unique Nash equilibrium, the limit plays it; at a payoff vector whose game has two strict Nash equilibria, it plays the risk dominant one [@carlssonvandamme1993].
:::

Morris and Shin add that these conditions are sufficient and that the setting of the original paper is a little more general. Their survey also treats games with many players and many actions, and applications such as currency crises and bank runs. @exr:bayg-global-cost moves the threshold by changing the cost of investing without the other player. @exr:bayg-email-game shows that the opposite can also happen: a game in which the players are almost sure of the state, yet only the cautious equilibrium survives.

::: check chk:bayg-global-games
1. In the game with known $\theta = 0.7$, which equilibrium is risk dominant?
2. A player with the signal $x = 0.6$ expects the other player to use the threshold $\frac12$. What is the probability, given $x$, that the other player invests, for $\sigma = 0.1$? Give it through $\Phi$.
3. Why does part 1 of the theorem need part 4 of the lemma, and not only the function $h$?
:::
