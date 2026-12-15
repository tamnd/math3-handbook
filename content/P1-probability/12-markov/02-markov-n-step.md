---
title: Steps of length n
---

The transition matrix gives the law of one step. How probable is rain in three days, given sun today? The answer is a sum over the paths of length 3 from sunny to rainy. This section organizes such sums.

For $n \ge 0$ define numbers $P^n(i, j)$ by
$$ P^0(i, j) = \begin{cases} 1 & i = j , \\ 0 & i \ne j , \end{cases} \qquad P^{n+1}(i, j) = \sum_{k \in S} P^n(i, k) \, P(k, j) . $$ {#eq:markov-n-step}
So $P^1 = P$. When $S$ is countable the sums are series of nonnegative terms. By induction they are at most 1, and each row of $P^n$ adds up to 1: $\sum_j P^{n+1}(i, j) = \sum_k P^n(i, k) \sum_j P(k, j) = \sum_k P^n(i, k) = 1$. The order of the two sums can change because all terms are nonnegative. So $P^n$ is a transition matrix.

Unfold the recursion and $P^n(i, j)$ becomes a sum over walks:
$$ P^n(i, j) = \sum_{k_1, \dots, k_{n-1} \in S} P(i, k_1) P(k_1, k_2) \cdots P(k_{n-1}, j) . $$ {#eq:markov-paths}
Each term is the weight of one walk of length $n$ from $i$ to $j$ in the transition graph. A walk that uses an arrow that is not there has the weight 0.

::: theorem thm:chapman-kolmogorov (Chapman-Kolmogorov equations)
Let $(X_n)$ be a Markov chain with the initial law $\mu$ and the transition matrix $P$.

1. For all $m, n \ge 0$ and states $i, j$ with $\mathbb{P}(X_m = i) > 0$, $\mathbb{P}(X_{m+n} = j \mid X_m = i) = P^n(i, j)$.
2. The law of $X_n$ is $\mu P^n$: $\mathbb{P}(X_n = j) = \sum_{i} \mu(i) P^n(i, j)$.
3. For all $m, n \ge 0$ and states $i, j$,
$$ P^{m+n}(i, j) = \sum_{k \in S} P^m(i, k) \, P^n(k, j) . $$ {#eq:markov-ck}
:::

::: proof
Part 2. The event $\{X_n = j\}$ is the disjoint union of the events $\{X_0 = i, X_1 = k_1, \dots, X_{n-1} = k_{n-1}, X_n = j\}$ over all $i, k_1, \dots, k_{n-1}$. Add their probabilities from @eq:markov-path, and use @eq:markov-paths:
$$ \mathbb{P}(X_n = j) = \sum_i \mu(i) \sum_{k_1, \dots, k_{n-1}} P(i, k_1) \cdots P(k_{n-1}, j) = \sum_i \mu(i) P^n(i, j) . $$

Part 1. By @prop:markov-restart with $A = \{X_m = i\}$, the chain after time $m$ is the chain started at $i$. Part 2 for this chain, with $\mu$ the point mass at $i$, gives $\mathbb{P}(X_{m+n} = j \mid X_m = i) = \mathbb{P}_i(X_n = j) = P^n(i, j)$.

Part 3. Split each walk of length $m + n$ from $i$ to $j$ in @eq:markov-paths at its state $k$ after $m$ steps. The walks with a given $k$ contribute the product of the sum over the first $m$ steps, which is $P^m(i, k)$, and the sum over the last $n$ steps, which is $P^n(k, j)$.
:::

Sydney Chapman wrote equations of this form in 1928 for the motion of particles, and Andrey Kolmogorov made them the base of his theory of Markov processes in 1931. In words, @eq:markov-ck says: to go from $i$ to $j$ in $m + n$ steps, be somewhere at time $m$.

::: example ex:markov-weather-two (Two days ahead)
In the weather chain, number the states sunny 0, cloudy 1, rainy 2. The row of sunny in $P^2$ is
$$ P^2(0, j) = \sum_k P(0, k) P(k, j) = 0.7 \, P(0, j) + 0.2 \, P(1, j) + 0.1 \, P(2, j) . $$
For $j = 0, 1, 2$ this is
$$ 0.49 + 0.06 + 0.02 = 0.57 , \qquad 0.14 + 0.08 + 0.03 = 0.25 , \qquad 0.07 + 0.06 + 0.05 = 0.18 . $$
Rain two days after a sunny day has the probability 0.18, against 0.1 for rain on the next day. One more step gives the row $(0.510, 0.268, 0.222)$ of $P^3$, and after 5 steps the row is $(0.46848, 0.2794, 0.25212)$. @fig:n-step shows these laws. They approach the law $\left(\frac{21}{46}, \frac{13}{46}, \frac{12}{46}\right) \approx (0.4565, 0.2826, 0.2609)$, and after 20 steps they agree with it to 6 decimals. Sections 6 and 7 explain this limit.
:::

::: figure fig:n-step {fig=p1-n-step width=1}
The law of the weather after $n$ days, from a sunny day 0, for $n = 1, 2, 5, 20$: the row of sunny in $P^n$, with S, C, R for sunny, cloudy, rainy. The dashes mark the law $\frac{1}{46}(21, 13, 12)$. The bars move to the dashes, and at $n = 20$ the largest gap is below $10^{-6}$.
:::

Part 2 of the theorem is the way to compute the law of $X_n$ on a computer. Do not form $P^n$. Move the law forward one step at a time: $\mu P^{n+1} = (\mu P^n) P$. Each step costs one pass over the matrix. The method `Forward` of the Go package does one step.

```go file=examples/P1/markov/markov.go region=forward
n := c.N()
next := make([]float64, n)
for i := 0; i < n; i++ {
    if mu[i] == 0 {
        continue
    }
    for j := 0; j < n; j++ {
        next[j] += mu[i] * c.P[i][j] // P(X_t = i) P(i -> j)
    }
}
return next
```

::: pitfall pit:markov-power-entry
The entry $P^n(i, j)$ is not the power $P(i, j)^n$. In the weather chain, $P(0, 2)^2 = 0.01$, but $P^2(0, 2) = 0.18$. The power $P(i, j)^n$ is the probability of one path, the one that stays on the arrow $i \to j$; it makes sense only for $i = j$, as $P(i, i)^n$, the probability of staying at $i$ for $n$ steps. The entry $P^n(i, j)$ adds up all the paths.
:::

## The transition matrix as a matrix {#sec:markov-matrix-link link=A1}

This section uses matrices from A1, and the rest of the chapter does not depend on it. For a finite state space $S = \{1, \dots, m\}$ the numbers $P(i, j)$ form an $m \times m$ [[matrix]] $P$. The recursion @eq:markov-n-step is the [[matrix-product]]: $P^{n+1} = P^n P$, so $P^n$ is the $n$-th power of $P$, and @eq:markov-ck is the rule $P^{m+n} = P^m P^n$. A law $\mu$ is a row vector, and the law of $X_n$ is the row vector $\mu P^n$.

A1 writes a Markov chain with columns: its [[stochastic-matrix|stochastic matrix]] (@def:stochastic-matrix) has columns that add up to 1, and the state vector is a column $\mathbf{x}_{n+1} = A \mathbf{x}_n$. The two forms are transposes of each other: $A = P^{\mathsf T}$. Probability books use rows, as here, because a path is read from left to right.

Two facts of A1 explain the limit in @fig:n-step. First, 1 is an eigenvalue of each stochastic matrix (@thm:stochastic-eigenvalue). In the row form, the vector $\mathbf{1}$ of all ones satisfies $P \mathbf{1} = \mathbf{1}$, because the entry $i$ of $P \mathbf{1}$ is the row sum $\sum_j P(i, j) = 1$. Second, if $P$ has a basis of eigenvectors, then the powers $P^n$ are a sum of terms $\lambda^n$ times fixed matrices. The weather matrix has the eigenvalues
$$ 1 , \qquad \lambda_2 = \frac{3 + \sqrt 3}{10} \approx 0.4732 , \qquad \lambda_3 = \frac{3 - \sqrt 3}{10} \approx 0.1268 . $$
So $P^n$ tends to the matrix with the eigenvalue 1 part, and the error falls like $0.4732^n$. Each row of the limit is the left eigenvector $\pi$ with $\pi P = \pi$ and entries that add up to 1. Section 6 finds this vector with no matrices, and Section 7 proves the limit with no eigenvalues. The matrix proof needs the eigenvalues of $P$; the proof by coupling works for each finite irreducible aperiodic chain.

::: check chk:markov-n-step
1. In the chain of @ex:markov-three, compute $P^2(1, j)$ for $j = 1, 2, 3$.
2. In the weather chain, find $P^2(2, 0)$, the probability of sun two days after rain.
3. Explain with @eq:markov-ck why $P^{2n}(i, i) \ge P^n(i, j) P^n(j, i)$ for all states $i, j$.
:::
