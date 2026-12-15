---
title: Convergence to the stationary law
---

The laws in @fig:n-step approach the stationary law, and in @fig:periodic-chain they do not. This section proves that the law of a finite irreducible aperiodic chain converges to its stationary law from each start. The proof does not use matrices or eigenvalues. It runs two copies of the chain until they meet, an idea of Wolfgang Doeblin from 1938 [@doeblin1938].

## Distance between laws

::: definition def:total-variation (Total variation distance)
The **total variation distance** between two laws $\mu$ and $\nu$ on $S$ is
$$ d_{TV}(\mu, \nu) = \max_{B \subseteq S} |\mu(B) - \nu(B)| . $$
:::

The distance is the largest difference between the probabilities that the two laws give to one event. It is between 0 and 1. It is 0 only when $\mu = \nu$, and it is 1 when the two laws live on disjoint sets. For $S$ infinite the maximum is a supremum, but the next proposition shows that it is attained.

::: proposition prop:markov-tv-formula (A formula for the distance)
Let $B^* = \{i : \mu(i) > \nu(i)\}$. Then
$$ d_{TV}(\mu, \nu) = \mu(B^*) - \nu(B^*) = \frac12 \sum_{i \in S} |\mu(i) - \nu(i)| . $$ {#eq:markov-tv}
:::

::: proof
Let $B$ be an event. The points of $B$ outside $B^*$ have $\mu(i) - \nu(i) \le 0$, and the points of $B^*$ outside $B$ have $\mu(i) - \nu(i) > 0$. So
$$ \mu(B) - \nu(B) \le \sum_{i \in B \cap B^*} (\mu(i) - \nu(i)) \le \sum_{i \in B^*} (\mu(i) - \nu(i)) = \mu(B^*) - \nu(B^*) . $$
The same argument with the roles of $\mu$ and $\nu$ exchanged gives $\nu(B) - \mu(B) \le \nu(C) - \mu(C)$ for the complement $C$ of $B^*$. Both laws have the total mass 1, so $\nu(C) - \mu(C) = \mu(B^*) - \nu(B^*)$. This proves the first equality, and the event $B^*$ attains the maximum. For the second, $\sum_i |\mu(i) - \nu(i)|$ is the sum over $B^*$ of $\mu(i) - \nu(i)$ plus the sum over $C$ of $\nu(i) - \mu(i)$, and these two sums are equal.
:::

The function `TV` of the Go package computes @eq:markov-tv. In the weather chain, the laws after one step from sunny and from rainy are $(0.7, 0.2, 0.1)$ and $(0.2, 0.3, 0.5)$. Their distance is $\frac12 (0.5 + 0.1 + 0.4) = 0.5$, attained by the event "sunny".

## Coupling

::: definition def:coupling (Coupling)
A **coupling** of two laws $\mu$ and $\nu$ on $S$ is a pair $(X, Y)$ of random variables on one probability space, with $X \sim \mu$ and $Y \sim \nu$.
:::

Each pair of laws has a coupling: take $X$ and $Y$ independent. Other couplings make $X$ and $Y$ equal as often as possible.

::: lemma lem:coupling-inequality (Coupling inequality)
If $(X, Y)$ is a coupling of $\mu$ and $\nu$, then $d_{TV}(\mu, \nu) \le \mathbb{P}(X \ne Y)$.
:::

::: proof
For each event $B$,
$$ \mu(B) - \nu(B) = \mathbb{P}(X \in B) - \mathbb{P}(Y \in B) \le \mathbb{P}(X \in B, Y \notin B) \le \mathbb{P}(X \ne Y) , $$
because $\{X \in B\}$ is contained in the union of $\{X \in B, Y \notin B\}$ and $\{Y \in B\}$. Exchange $X$ and $Y$ for the other sign.
:::

To bound the distance between two laws, build two variables with these laws that are equal with high probability. For Markov chains the variables are two copies of the chain.

## The convergence theorem

::: theorem thm:markov-convergence (Convergence theorem)
Let $P$ be the transition matrix of an irreducible aperiodic chain on a finite set $S$, with the stationary law $\pi$. There are constants $C$ and $\alpha < 1$ with
$$ d_{TV}(\mu P^n, \pi) \le C \alpha^n $$
for each initial law $\mu$ and each $n \ge 0$. In particular, $P^n(i, j) \to \pi(j)$ for all states $i$ and $j$.
:::

::: proof
Let $\nu$ be any law on $S$. Let $(X_n)$ be the chain from $\mu$ and $(Y_n)$ the chain from $\nu$, independent of each other. The pair $W_n = (X_n, Y_n)$ is a Markov chain on $S \times S$ with the transition matrix
$$ Q\big((x, y), (x', y')\big) = P(x, x') \, P(y, y') , $$
since by @prop:markov-path the probability of a path of the pair is the product of the path probabilities of the two parts. By induction, $Q^n((x, y), (x', y')) = P^n(x, x') P^n(y, y')$. By @prop:markov-positive-power there is an $n_0$ with $P^n > 0$ in each entry for $n \ge n_0$, so $Q^{n_0}$ is positive in each entry and the pair chain is irreducible. Fix a state $k$, and let $T$ be the first time $n$ with $X_n = Y_n$. Then $T \le H_{(k, k)}$, the hitting time of the state $(k, k)$ of the pair chain. By @lem:markov-geometric-tail for the pair chain there are $m$ and $\varepsilon > 0$ with $\mathbb{P}(T > tm) \le (1 - \varepsilon)^t$.

At the time $T$ the two copies are in the same state, and from then on they have the same future law. Precisely: let $m \le n$ and $l, j \in S$. The event $\{T = m, X_m = l\}$ depends only on $W_0, \dots, W_m$, and it is contained in $\{W_m = (l, l)\}$. Given it, the pair starts again at $(l, l)$ by @prop:markov-restart, so both $X_n$ and $Y_n$ equal $j$ with the probability $P^{n-m}(l, j)$. Add over $m \le n$ and $l$:
$$ \mathbb{P}(X_n = j, \ T \le n) = \mathbb{P}(Y_n = j, \ T \le n) . $$
So the laws of $X_n$ and $Y_n$ differ only through the event $\{T > n\}$:
$$ \sum_j |\mathbb{P}(X_n = j) - \mathbb{P}(Y_n = j)| = \sum_j |\mathbb{P}(X_n = j, T > n) - \mathbb{P}(Y_n = j, T > n)| \le 2 \, \mathbb{P}(T > n) . $$
By @prop:markov-tv-formula, $d_{TV}(\mu P^n, \nu P^n) \le \mathbb{P}(T > n)$. Now take $\nu = \pi$, so $\nu P^n = \pi$. For $tm \le n < (t + 1) m$,
$$ d_{TV}(\mu P^n, \pi) \le (1 - \varepsilon)^t \le \frac{1}{1 - \varepsilon} \big((1 - \varepsilon)^{1/m}\big)^n , $$
which is the claim with $C = \frac{1}{1 - \varepsilon}$ and $\alpha = (1 - \varepsilon)^{1/m}$. The constants $m$ and $\varepsilon$ of the lemma hold for each start of the pair chain, so $C$ and $\alpha$ do not depend on $\mu$. For $\mu$ the point mass at $i$, $|P^n(i, j) - \pi(j)| \le d_{TV}(\mu P^n, \pi) \to 0$.
:::

The proof gives more than convergence: $d_{TV}(\mu P^n, \nu P^n) \le \mathbb{P}(T > n)$ for any two starts. @exr:markov-coupling-glue builds the coupling of the lemma behind this inequality: a chain that follows $Y$ until the time $T$ and $X$ after it is again a chain from $\nu$, and it differs from $X_n$ only when $T > n$.

The function `CouplingTime` of the Go package runs the two copies until they meet.

```go file=examples/P1/markov/markov.go region=coupling
for t := 0; t <= maxSteps; t++ {
    if x == y {
        return t // from now on the two copies move together
    }
    x, y = c.Step(rng, x), c.Step(rng, y)
}
return -1
```

::: example ex:markov-coupling-weather (Coupling two weather chains)
Start one copy of the weather chain at sunny and one at rainy. @fig:coupling shows one run, in which they meet at the time 6, and the exact tail $\mathbb{P}(T > n)$, computed from the pair chain on the 6 pairs with $x \ne y$. The mean meeting time is $\mathbb{E}[T] = 3.572$, and $\mathbb{P}(T > 5) = 0.1886$. The test `TestCoupling` runs $10^5$ pairs and finds the mean $3.567$ and the fraction $0.1877$ of pairs that have not met by the time 5. The distance between the two laws after $n$ steps is $0.5$ at $n = 1$, $0.24$ at $n = 2$ and $0.0256$ at $n = 5$, well below $\mathbb{P}(T > 5)$. Independent copies are a poor coupling: they meet only by chance. A better coupling makes the bound sharper.
:::

::: figure fig:coupling {fig=p1-coupling width=1}
(a) Two copies of the weather chain, from sunny and from rainy (S, C, R for sunny, cloudy, rainy). They move independently until they first share a state, at $T = 6$, and together after it. (b) On a log scale, the tail $\mathbb{P}(T > n)$ of the meeting time (dots) and the distance $d_n$ between the laws after $n$ steps from sunny and from rainy (circles). The coupling inequality puts each circle below its dot. The distance is $0.5$, $0.24$ and $0.0121$ at $n = 1$, 2 and 6.
:::

@fig:convergence-tv shows the distance to the stationary law for the weather chain and for the Ehrenfest chain. For the weather chain from sunny it is $0.01196$ at $n = 5$, $2.837 \cdot 10^{-4}$ at $n = 10$ and $1.597 \cdot 10^{-7}$ at $n = 20$. These values fall by about the factor $\lambda_2 = 0.4732$ per step, the second eigenvalue of Section 2. The coupling proof gives some rate $\alpha < 1$, and the eigenvalues give the best rate.

::: figure fig:convergence-tv {fig=p1-convergence-tv width=1}
The distance $d_{TV}(\mu P^n, \pi)$ on a log scale. (a) The weather chain from each of its states, with the dashed line $\lambda_2^n$, $\lambda_2 = 0.4732$. From sunny the distance is $0.01196$ at $n = 5$ and $1.597 \cdot 10^{-7}$ at $n = 20$. (b) The Ehrenfest chain with 3 balls from the state 0 (circles) has period 2, and its distance stays at $\frac12$ for $n \ge 2$. The lazy chain $\frac12 (P + I)$ (dots) is aperiodic, and its distance falls like $\left(\frac23\right)^n$; it is $\frac{8}{81}$ at $n = 5$.
:::

The periodic Ehrenfest chain shows why the theorem needs aperiodicity. From 0, at each even time the chain is in $\{0, 2\}$, which has the stationary probability $\frac18 + \frac38 = \frac12$, so the distance is at least $\frac12$. Two copies from 0 and from 1 never meet: their states always have different parities. The lazy chain stays put with probability $\frac12$, the copies can meet, and the distance tends to 0.

How many steps make the distance small? The mixing time is the first $n$ with $d_{TV}(\mu P^n, \pi) \le \frac14$ for all starts $\mu$. It is the main question of the modern theory of Markov chains, in the book of David Levin, Yuval Peres and Elizabeth Wilmer [@levin2017]. One famous answer: about 7 riffle shuffles mix a deck of 52 cards.

::: pitfall pit:markov-convergence-path
The theorem is about laws, not about paths. The law of $X_n$ converges to $\pi$, but the chain itself keeps moving: the weather goes on changing for ever, and $X_n$ has no limit. What converges is the probability of each state. Also, the rate of the theorem depends on the chain. A chain that rarely moves between two groups of states mixes slowly, even when it is irreducible and aperiodic.
:::

::: check chk:markov-convergence
1. Compute $d_{TV}(\mu, \nu)$ for $\mu = (0.5, 0.3, 0.2)$ and $\nu = (0.2, 0.3, 0.5)$.
2. For the weather chain, compute $d_{TV}(P(0, \cdot), \pi)$ with $\pi = \frac{1}{46}(21, 13, 12)$.
3. Why do two independent copies of the simple random walk on the cycle with 6 vertices, started at neighbouring vertices, never meet?
:::
