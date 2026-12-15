---
title: Summary
---

- A Markov chain with the transition matrix $P$ is a random sequence $X_0, X_1, \dots$ in a countable set $S$ in which the next state, given the whole past, has the law $P(X_n, \cdot)$ (@def:markov-chain). The probability of a path is the product of the initial probability and the transition probabilities along it (@prop:markov-path). A chain is a random walk on its weighted transition graph.
- The $n$-step probabilities are sums over walks of length $n$, and they satisfy the Chapman-Kolmogorov equations $P^{m+n}(i, j) = \sum_k P^m(i, k) P^n(k, j)$ (@thm:chapman-kolmogorov). The law at time $n$ is $\mathbb{P}(X_n = j) = \sum_i \mu(i) P^n(i, j)$. With matrices, $P^n$ is the $n$-th power of $P$, as the link section of @sec:markov-n-step shows.
- States that reach each other form communicating classes (@def:communicating-class). A chain with one class is irreducible (@def:irreducible-chain). The period of a state is the gcd of its return times, and it is the same for all states of a class (@def:period, @prop:markov-period-class). A finite irreducible aperiodic chain has $P^n(i, j) > 0$ for all $i, j$ and all large $n$ (@prop:markov-positive-power).
- Hitting probabilities and mean hitting times solve the first step equations, and the hitting probabilities are their least nonnegative solution (@thm:first-step-analysis). In the gambler's ruin with $\rho = \frac{q}{p} \ne 1$, the ruin probability from $i$ is $\frac{\rho^i - \rho^N}{1 - \rho^N}$ (@prop:gamblers-ruin).
- A state is recurrent if the chain returns to it with probability 1, and this holds exactly when $\sum_n P^n(i, i) = \infty$ (@thm:recurrence-criterion). Recurrence is a property of a class. The simple random walk on $\mathbb{Z}^d$ is recurrent for $d \le 2$ and transient for $d \ge 3$ (@thm:polya-recurrence).
- A stationary distribution $\pi$ satisfies $\sum_i \pi(i) P(i, j) = \pi(j)$ for each $j$ (@def:stationary-distribution). A finite irreducible chain has exactly one, and $\pi(i) = \frac{1}{\mathbb{E}_i[T_i]}$, the reciprocal of the mean return time (@thm:stationary-exists-unique). Power iteration computes $\pi$ (@alg:power-iteration).
- For a finite irreducible aperiodic chain, $d_{TV}(\mu P^n, \pi) \le C \alpha^n$ with $\alpha < 1$, for each initial law $\mu$ (@thm:markov-convergence). The proof runs two copies of the chain until they meet, and the coupling inequality bounds the distance by the probability that they have not met yet (@lem:coupling-inequality).
- The ergodic theorem: the fraction of the first $n$ steps that a finite irreducible chain spends in $i$ converges to $\pi(i)$ with probability 1, also for a periodic chain (@thm:markov-ergodic). If $\pi(i) P(i, j) = \pi(j) P(j, i)$ for all $i, j$, then $\pi$ is stationary and the chain is reversible (@prop:detailed-balance-stationary). The random walk on a connected graph has $\pi(v) = \frac{\deg v}{2|E|}$, and PageRank is the stationary law of a random surfer with the damping factor $0.85$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $P(i, j)$ | the transition probability P(i, j) of a Markov chain, the probability of a step from state i to state j | @sec:markov-property |
| $P^n(i, j)$ | the n-step transition probability P^n(i, j), the probability to be at j after n steps from i | @sec:markov-n-step |
| $\pi$ | a stationary distribution of a Markov chain, a law on the states with sum_i pi(i) P(i, j) = pi(j) | @sec:markov-stationary |
| $d_{TV}(\mu, \nu)$ | the total variation distance between two laws, the largest difference of the probabilities of an event | @sec:markov-convergence |
