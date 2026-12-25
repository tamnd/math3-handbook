---
title: Exercises
---

::: exercise exr:markov-weather-paths {level=1}
In the weather chain of @ex:markov-weather, today is sunny.

1. Find the probability that the next three days are cloudy, cloudy, rainy.
2. Find the probability that it rains in three days, $P^3(0, 2)$, from the row of $P^2$ in @ex:markov-weather-two.
3. Find the probability that it does not rain on any of the next three days.
:::

::: exercise exr:markov-two-state {level=1}
A chain on $\{0, 1\}$ has $P(0, 1) = a$ and $P(1, 0) = b$, with $0 < a + b < 2$.

1. Prove by induction that $P^n(0, 0) = \frac{b}{a + b} + \frac{a}{a + b} (1 - a - b)^n$.
2. Find the stationary law, and the limit of $P^n(0, 0)$.
3. What happens for $a = b = 1$?
:::

::: exercise exr:markov-doubly-stochastic {level=1}
A transition matrix on a finite set $S$ is doubly stochastic if its columns also add up to 1. Show that the uniform law on $S$ is stationary for it. A deck of cards is shuffled by a rule that picks a permutation of the cards at random, with the same law at each shuffle. Explain why the uniform law on the $52!$ orders of the deck is stationary.
:::

::: exercise exr:markov-classes-find {level=1}
A chain on $\{1, 2, 3, 4, 5, 6\}$ has the arrows $1 \to 2$, $2 \to 1$, $2 \to 3$, $3 \to 4$, $4 \to 5$, $5 \to 3$, $5 \to 6$ and $6 \to 6$, each arrow with a positive probability and no other arrows. Find the communicating classes, say which are closed, and find the period of each state.
:::

::: exercise exr:markov-roulette {level=1}
A gambler bets one unit on red at roulette, where she wins with probability $p = \frac{18}{37}$. She starts with 10 units and stops at 0 or at 20. Find the probability of ruin and the mean number of bets with @prop:gamblers-ruin. Compare with a fair game.
:::

::: exercise exr:markov-function {level=2}
Let $(X_n)$ be the chain on $\{1, 2, 3\}$ that moves $1 \to 2 \to 3 \to 1$ with probability 1, started from the uniform law. Let $Y_n = f(X_n)$ with $f(1) = f(2) = a$ and $f(3) = b$. Show that $(Y_n)$ is not a Markov chain: compare $\mathbb{P}(Y_2 = a \mid Y_1 = a, Y_0 = a)$ with $\mathbb{P}(Y_2 = a \mid Y_1 = a, Y_0 = b)$.
:::

::: exercise exr:markov-patterns {level=2}
Toss a fair coin.

1. Show with first step analysis that the mean number of tosses until the pattern head, tail appears is 4.
2. Find the mean number of tosses until three heads in a row appear.
3. The patterns HH and HT have the same probability $\frac14$ at each pair of times. Explain in words why HH takes longer on average.
:::

::: exercise exr:markov-reflecting-walk {level=2}
A walk on $\{0, 1, \dots, N\}$ moves from 0 to 1 with probability 1, and from $0 < i < N$ to $i \pm 1$ with probability $\frac12$ each. Let $k_i$ be the mean time to hit $N$ from $i$. Write the first step equations and show that $k_i = N^2 - i^2$. So a walk from 0 needs $N^2$ steps on average to reach the distance $N$.
:::

::: exercise exr:markov-period-gcd {level=2}
A state $i$ lies on two cycles of the transition graph, of lengths 3 and 5. The chain has no other ways to return to $i$ except by going round these cycles in some order. Find the period of $i$. Find the set $R(i)$, and the smallest $N$ with $n \in R(i)$ for each $n \ge N$. Compare with the bound $q^2$ of @exr:markov-large-returns.
:::

::: exercise exr:markov-biased-walk {level=2}
Let $(X_n)$ be the walk on $\mathbb{Z}$ with $P(i, i + 1) = p$ and $P(i, i - 1) = q = 1 - p$, with $p \ne \frac12$.

1. Show that $P^{2n}(0, 0) = \binom{2n}{n} (pq)^n \le (4pq)^n$, and that $4pq < 1$.
2. Conclude that the walk is transient, with @thm:recurrence-criterion.
3. Explain the result with the strong law of large numbers.
:::

::: exercise exr:markov-king {level=2}
A king moves on an empty chessboard, at each step to a square chosen uniformly among its legal moves. A king in a corner has 3 moves, on an edge 5 and inside the board 8. Find the stationary law, and the mean number of moves for a king that starts in a corner to come back to it.
:::

::: exercise exr:markov-restart {level=2}
Prove @prop:markov-restart. Write $A$ as a disjoint union of the events $\{X_0 = i_0, \dots, X_m = i_m\}$ with $i_m = i$, and sum @eq:markov-path over these paths.
:::

::: exercise exr:markov-large-returns {level=2}
Prove @lem:markov-aperiodic-power. First write 1 as an integer combination $c_1 a_1 + \dots + c_r a_r$ of finitely many elements of $A$, with @thm:bezout and induction on $r$. Then collect the positive and the negative terms into $p$ and $q$ with $p - q = 1$, and write each $n \ge q^2$ as a sum of copies of $p$ and $q$.
:::

::: exercise exr:markov-mean-time-eq {level=2}
Prove part 2 of @thm:first-step-analysis. Start from $k_i = \sum_{m \ge 1} \mathbb{P}_i(H_A \ge m)$ (@prop:tail-formula), and for the minimality follow the induction of part 1.
:::

::: exercise exr:markov-central-binomial {level=2}
Prove @lem:markov-central-binomial. Show that $a_n = \prod_{k=1}^{n} \frac{2k - 1}{2k}$, and compare the square of each factor with $\frac{2k - 1}{2k + 1}$ and with $\frac{k - 1}{k}$.
:::

::: exercise exr:markov-geometric-tail {level=2}
Prove @lem:markov-geometric-tail. Choose $m_i$ with $P^{m_i}(i, k) > 0$, let $m$ be the largest $m_i$ and $\varepsilon$ the smallest $P^{m_i}(i, k)$, and prove the bound on $\mathbb{P}_i(H_k > tm)$ by induction on $t$ with @prop:markov-restart. Then use the tail formula and first step analysis.
:::

::: exercise exr:markov-tv-formula {level=2}
Prove @prop:markov-tv-formula. For an event $B$, compare $\mu(B) - \nu(B)$ with the sum of $\mu(i) - \nu(i)$ over $B \cap B^*$, and use that both laws have the total mass 1.
:::

::: exercise exr:markov-lean {level=2 lean=true}
In Mathlib, `Matrix.rowStochastic R n` is the set of the square matrices with nonnegative entries whose rows add up to 1, the transition matrices of @def:transition-matrix on a finite set. It is a submonoid of the matrices under multiplication. Complete the proofs.

```lean
open Matrix

example {n : Type*} [Fintype n] [DecidableEq n] (P Q : Matrix n n ℝ)
    (hP : P ∈ rowStochastic ℝ n) (hQ : Q ∈ rowStochastic ℝ n) :
    P * Q ∈ rowStochastic ℝ n := by
  sorry

example {n : Type*} [Fintype n] [DecidableEq n] (P : Matrix n n ℝ)
    (hP : P ∈ rowStochastic ℝ n) (k : ℕ) :
    P ^ k ∈ rowStochastic ℝ n := by
  sorry
```

Then explain which statement of the chapter the second example expresses, and why the first example is the step of its induction.
:::

::: lean exr:markov-lean
:::

::: exercise exr:markov-pagerank-compute {level=2 compute=true}
Use the functions `Google` and `PowerIteration` of `examples/P1/markov` on the web of @ex:markov-pagerank with the damping $d = 0.5$, $0.85$ and $0.99$ and the tolerance $10^{-12}$. Report the PageRank and the number of steps for each $d$. How do the ranks of the pages 3, 4 and 5 change as $d$ grows, and why?
:::

::: exercise exr:markov-return-compute {level=2 compute=true}
Use the function `ReturnFraction` of `examples/P1/markov` to estimate the probability that the simple random walk on $\mathbb{Z}^d$ returns to 0 within $10^4$ steps, for $d = 1, 2, 3$, with $10^4$ walks. Compare with the return probabilities 1, 1 and $0.3405$. For $d = 1$, compare the fraction of walks with no return with $a_{5000} = \binom{10000}{5000} 2^{-10000}$.
:::

::: exercise exr:markov-excursions {level=3}
Let $(X_n)$ be a recurrent irreducible chain started at $k$, and let $\tau_1 < \tau_2 < \cdots$ be the times $n \ge 1$ of its visits to $k$. Let $L_1 = \tau_1$ and $L_r = \tau_r - \tau_{r-1}$ for $r \ge 2$. Show with @prop:markov-restart that for all positive integers $l_1, \dots, l_r$,
$$ \mathbb{P}_k(L_1 = l_1, \dots, L_r = l_r) = \prod_{s=1}^{r} \mathbb{P}_k(T_k = l_s) . $$
So the excursion lengths are independent, each with the law of $T_k$. This is the step that the proof of @thm:markov-ergodic leaves to you.
:::

::: exercise exr:markov-coupling-glue {level=3}
In the proof of @thm:markov-convergence, let $Z_n = Y_n$ for $n < T$ and $Z_n = X_n$ for $n \ge T$.

1. Show that $(Z_n)$ is a Markov chain with the transition matrix $P$ and the initial law $\nu$. Hint: given the past of the pair up to the time $n$, the next state of $Z$ has the law $P(Z_n, \cdot)$, whether $T \le n$ or not.
2. Deduce $d_{TV}(\mu P^n, \nu P^n) \le \mathbb{P}(T > n)$ from @lem:coupling-inequality.
:::

::: exercise exr:markov-pagerank-rate {level=3}
Let $G$ be the PageRank matrix with the damping $d$ on $m$ pages. Write $G = (1 - d) U + d Q$, where each row of $U$ is the uniform law and $Q$ is the matrix of the surfer who only follows links, with a uniform row for a page with no links.

1. Show that $\mu U = \nu U$ for any two laws $\mu$ and $\nu$, so $\mu G - \nu G = d (\mu - \nu) Q$.
2. Show that $\sum_j |(\mu - \nu) Q (j)| \le \sum_i |\mu(i) - \nu(i)|$ for each transition matrix $Q$.
3. Conclude that $d_{TV}(\mu G^n, \pi) \le d^n$, where $\pi$ is the PageRank.
:::

::: exercise exr:markov-tree-reversible {level=3}
Let $P$ be an irreducible transition matrix on a finite set with $P(i, j) > 0$ exactly when $P(j, i) > 0$. Suppose that the graph with an edge $ij$ for each such pair $i \ne j$ is a tree. Show that the chain is reversible. Hint: fix a root $r$, set $\pi(r) = 1$, and define $\pi$ along the unique path from $r$ to each vertex with @eq:markov-detailed-balance. Then normalize.
:::

::: exercise exr:markov-polya-three {level=4 source=polya1921}
This exercise completes the proof of @thm:polya-recurrence for $d = 3$. Let $Q_n$ be the largest of the numbers $\frac{n!}{i! \, j! \, k!} 3^{-n}$ over $i + j + k = n$.

1. Show that the largest value is attained when $i$, $j$, $k$ differ by at most 1. Hint: if $i \ge j + 2$, compare the terms for $(i, j, k)$ and $(i - 1, j + 1, k)$.
2. Use Stirling's formula (@thm:stirling) to show $Q_n \le \frac{c}{n}$ for a constant $c$ and all $n \ge 1$.
3. Conclude that $\sum_n P^{2n}(0, 0) < \infty$ for the walk on $\mathbb{Z}^3$.
4. Pólya also proved that the walk on $\mathbb{Z}^d$ is transient for each $d \ge 3$. Adapt the argument to $\mathbb{Z}^4$.
:::

## Talk about it

1. A board game moves a token by the roll of a die. Is the position of the token a Markov chain? What about a card game where the cards played are not put back?
2. The weather chain is not reversible. Is real weather reversible? What would a film of the sky run backward look like?
3. PageRank says that a page is important if important pages link to it. Is this definition circular? How does the stationary law resolve this?
4. A gambler in a fair game against a rich casino is ruined with probability 1, yet the mean of her fortune stays at her start. How can both be true?
