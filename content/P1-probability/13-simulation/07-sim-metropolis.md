---
title: Markov chains and the Metropolis algorithm
---

The samplers so far make independent samples. For many laws this is too hard. Examples are the law of the positions of a thousand atoms in a gas, and the law of the parameters of a model given the data. Each has a density that a program can evaluate up to a constant. The space has a high dimension, and nobody knows a good envelope for rejection. In 1953 Nicholas Metropolis, Arianna Rosenbluth, Marshall Rosenbluth, Augusta Teller and Edward Teller found a way around this on one of the first computers [@metropolis1953]. Give up independence. Build a Markov chain whose stationary law is the target, and run it. The ergodic theorem of Chapter 12 does the rest.

## Simulating a chain

@alg:markov-simulate simulates a Markov chain with a given transition matrix: at each step it draws the next state from the row of the present state, by the table method of @sec:sim-discrete. For an irreducible chain on a finite set with the stationary law $\pi$, the ergodic theorem (@thm:markov-ergodic) says that for each function $f$,
$$ \frac1n \sum_{t=0}^{n-1} f(X_t) \to \sum_{i} \pi(i) f(i) \quad \text{with probability 1} . $$
So the path of the chain is a source of samples of $\pi$. The samples are dependent, and the first ones still remember the start, but their averages converge to the means under $\pi$. If the chain is also aperiodic, then the law of $X_n$ converges to $\pi$ (@thm:markov-convergence), and a state late in the path is close to a sample of $\pi$.

The question is how to build a chain with a given stationary law. Detailed balance gives the answer: a law $\pi$ with $\pi(i) P(i, j) = \pi(j) P(j, i)$ for all $i, j$ is stationary for $P$ (@prop:detailed-balance-stationary).

## The Metropolis chain

Let $S$ be a finite set and $\pi$ a law on $S$ with $\pi(i) > 0$ for all $i$. Let $Q$ be a transition matrix on $S$ that is symmetric: $Q(i, j) = Q(j, i)$. We call $Q$ the proposal. It is a simple way to move, such as a step to a random neighbour, and it knows nothing about $\pi$.

::: algorithm alg:metropolis (The Metropolis algorithm)
Input: a law $\pi$ on $S$, known up to a constant factor, a symmetric proposal $Q$, a start $x_0$ and a number $n$ of steps. Output: a path $x_0, x_1, \dots, x_n$.

1. For $t = 1, 2, \dots, n$:
2. | Let $i = x_{t-1}$. Draw a proposal $j$ from the row $Q(i, \cdot)$.
3. | Draw $V$ uniform on $[0, 1)$. If $V \, \pi(i) < \pi(j)$, accept: $x_t = j$.
4. | Otherwise reject: $x_t = i$.
5. Return $x_0, x_1, \dots, x_n$.
:::

Step 3 accepts with the probability $\min\big(1, \pi(j) / \pi(i)\big)$. A move up to a more probable state is always accepted. A move down is accepted with the ratio of the two probabilities. The algorithm uses only ratios of values of $\pi$, so a constant factor of $\pi$ cancels. This is the property that makes the method useful: the constant of a law on a huge set is a sum over the whole set, and nobody can compute it.

::: theorem thm:metropolis-stationary (The Metropolis chain has the stationary law π)
The path of @alg:metropolis is a Markov chain with the transition matrix
$$ P(i, j) = Q(i, j) \min\Big( 1, \frac{\pi(j)}{\pi(i)} \Big) \quad (j \ne i) , \qquad P(i, i) = 1 - \sum_{j \ne i} P(i, j) . $$
The law $\pi$ satisfies detailed balance for $P$, so it is stationary. If $Q$ is irreducible, then $P$ is irreducible, and the averages along the path converge to the means under $\pi$. If moreover $P(i, i) > 0$ for some $i$, then the law of $x_n$ converges to $\pi$.
:::

::: proof
Each step uses the present state and new independent draws only, so the path is a Markov chain, as in @alg:markov-simulate. From $i$, the next state is $j \ne i$ when the proposal is $j$ and step 3 accepts. These two events have the probabilities $Q(i, j)$ and $\min(1, \pi(j) / \pi(i))$, and the second draw is independent of the first. This gives $P(i, j)$ for $j \ne i$. All other cases leave the chain at $i$, and $P(i, i)$ is the rest of the row. It is not negative, since $P(i, j) \le Q(i, j)$ and the row of $Q$ adds up to 1.

For detailed balance, take $i \ne j$. Then
$$ \pi(i) P(i, j) = Q(i, j) \min\big( \pi(i), \pi(j) \big) = Q(j, i) \min\big( \pi(j), \pi(i) \big) = \pi(j) P(j, i) , $$
by the symmetry of $Q$ and of the minimum. For $i = j$ the two sides are equal. So $\pi$ is stationary by @prop:detailed-balance-stationary.

If $Q(i, j) > 0$, then $P(i, j) > 0$, because $\pi(j) > 0$. So each path of positive probability under $Q$ has positive probability under $P$, and $P$ is irreducible when $Q$ is. The ergodic theorem (@thm:markov-ergodic) gives the convergence of the averages. A state $i$ with $P(i, i) > 0$ has the period 1, so the irreducible chain is aperiodic (@prop:markov-period-class), and @thm:markov-convergence gives the convergence of the law.
:::

The condition $P(i, i) > 0$ holds as soon as some proposal can be rejected, so it fails only when $\pi$ is uniform on each set that $Q$ connects in one step. Then a lazy step helps: let the chain stay put with the probability $\frac12$ at each step, which keeps detailed balance.

::: example ex:sim-metropolis-three (A worked example: three states)
Let $S = \{1, 2, 3\}$ and $\pi \propto (1, 2, 4)$, so $\pi = (\frac17, \frac27, \frac47)$. The proposal moves to a neighbour on the path $1 - 2 - 3$, with $Q(1, 2) = Q(2, 1) = Q(2, 3) = Q(3, 2) = \frac12$, and stays with $Q(1, 1) = Q(3, 3) = \frac12$. The Metropolis matrix is
$$ P = \begin{pmatrix} \frac12 & \frac12 & 0 \\ \frac14 & \frac14 & \frac12 \\ 0 & \frac14 & \frac34 \end{pmatrix} . $$
For example $P(2, 1) = \frac12 \min(1, \frac12) = \frac14$, and $P(2, 2) = 1 - \frac14 - \frac12 = \frac14$. Check the stationary law on the first column: $\frac17 \cdot \frac12 + \frac27 \cdot \frac14 = \frac17$. The algorithm never used the constant $\frac17$.
:::

The theorem also holds with a proposal that is not symmetric if step 3 accepts with the probability $\min\big(1, \pi(j) Q(j, i) / (\pi(i) Q(i, j))\big)$. This is the Metropolis-Hastings algorithm of Keith Hastings (1970) [@hastings1970], and @exr:sim-hastings proves it.

## A chain on the real line

The same algorithm runs on the real line, with a density $f$ in place of $\pi$. From the state $x$, propose $y = x + w (2V' - 1)$, a uniform point in $[x - w, x + w]$. This proposal is symmetric: the density of $y$ given $x$ is $\frac1{2w}$ on $|y - x| \le w$, the same as the density of $x$ given $y$. Accept $y$ with the probability $\min(1, f(y) / f(x))$. The proof of @thm:metropolis-stationary with integrals in place of sums shows that $f$ is stationary: if $X_0$ has the density $f$, so has $X_1$. We use this without the proof. The convergence of chains on the line needs more theory, and Sean Meyn and Richard Tweedie give it [@meyn2009].

```go file=examples/P1/sampling/sampling.go region=metropolis
xs := make([]float64, n)
x, fx, acc := x0, f(x0), 0
for k := range xs {
    y := x + w*(2*rng.Float64()-1) // a symmetric proposal
    fy := f(y)
    if rng.Float64()*fx < fy { // accept with the probability min(1, f(y)/f(x))
        x, fx = y, fy
        acc++
    }
    xs[k] = x
}
return xs, float64(acc) / float64(n)
```

The test is `rng.Float64()*fx < fy`, the test of step 3 with no division. The function $f$ may lack its constant.

::: example ex:sim-two-humps (A worked example: a density with two humps)
Let $f(x) \propto e^{-(x - 2)^2/2} + e^{-(x + 2)^2/2}$, the mixture of $\mathcal N(-2, 1)$ and $\mathcal N(2, 1)$ with equal weights. Its mean is 0 and $\mathbb{E}[X^2] = 1 + 4 = 5$. The test of the package runs $2 \cdot 10^5$ steps from $x_0 = 0$ for three step sizes $w$, and drops the first 1000 states.

| $w$ | acceptance | mean | $\mathbb{E}[X^2]$ | fraction $> 0$ |
|---:|---:|---:|---:|---:|
| $0.5$ | $0.915$ | $0.145$ | $5.047$ | $0.533$ |
| $2.5$ | $0.649$ | $0.010$ | $5.009$ | $0.502$ |
| $20$ | $0.155$ | $-0.004$ | $4.993$ | $0.499$ |

With $w = 0.5$ almost all proposals are accepted, but the chain moves slowly. It stays in one hump for hundreds of steps, and the long run spends 53 percent of its time on the right. The mean $0.145$ is far from 0 for $2 \cdot 10^5$ samples. With $w = 20$ most proposals land far out in the tails and are rejected, and the chain stands still 85 percent of the time. The middle step $w = 2.5$ moves between the humps often, and its mean $0.010$ is close to 0.
:::

@fig:metropolis-trace shows two paths and the histogram of a long run.

::: figure fig:metropolis-trace {fig=p1-metropolis-trace width=1}
The Metropolis chain for the density with two humps at $-2$ and $2$, with uniform proposals on $[x - w, x + w]$. (a) The first 2000 states with $w = 0.5$: the chain stays near one hump for long stretches. (b) The first 2000 states with $w = 2.5$: it moves between the humps often. (c) The histogram of $10^5$ states with $w = 2.5$, after 1000 steps of burn-in, against the density.
:::

## Error bars for a chain

The states of a chain are dependent, so the standard error $s_n / \sqrt n$ of @def:monte-carlo-estimator is wrong for their average. Chapter 12 stated a central limit theorem for chains, in which the variance contains the correlations between $f(X_t)$ and $f(X_{t+s})$ for all lags $s$. For a chain that moves slowly these correlations are positive and large, and the true error is many times $s_n / \sqrt n$.

A simple remedy is the method of batch means. Cut the path of length $n$ into $b$ batches of length $n / b$, say $b = 20$. If the batches are much longer than the time that the chain needs to forget its state, their means are nearly independent. Then the standard error of the $b$ batch means, their sample standard deviation divided by $\sqrt b$, is an honest error bar. The function `BatchMeans` of the package computes it.

```go file=examples/P1/sampling/sampling.go region=batch-means
l := len(x) / b // the length of a batch
m := make([]float64, b)
for k := range m {
    for _, v := range x[k*l : (k+1)*l] {
        m[k] += v
    }
    m[k] /= float64(l)
}
e := estimate(m)
e.N = b * l
return e
```

For the runs of @ex:sim-two-humps, the naive standard error $s_n / \sqrt n$ is $0.0050$ for both step sizes. With 20 batches, the error bar is $0.0250$ for $w = 2.5$, five times larger, and $0.0957$ for $w = 0.5$, nineteen times larger. So the mean $0.145$ of the slow chain is within two of its honest standard errors of the true mean 0, and the naive error bar would call it a clear failure. The batch means of the slow chain swing between the two humps, and the error bar is wide, as it should be.

Two more rules of practice follow from the example. First, the start matters at the beginning: a chain started in the tail spends its first steps on the way to the bulk, and these states are dropped as burn-in. Second, the step size matters. For a proposal with a random walk in high dimension, a rule of thumb from the theory of Gareth Roberts and others puts the best acceptance rate near $0.23$, and in one dimension near $0.44$.

::: pitfall pit:sim-mcmc-no-mixing (A chain that has not mixed)
A chain can look settled and still be wrong. Move the humps of @ex:sim-two-humps to $-4$ and $4$, take $w = 0.5$ and start at $x_0 = 4$. In 100 runs of $10^4$ steps each, 88 runs never entered the left half of the line, and their histograms look like a good normal law around 4. Nothing in such a path shows the other hump. With $w = 2.5$, 99 of the 100 runs crossed. Run several chains from different starts, compare their averages, and prefer proposals that can cross the gaps between the regions of high density.
:::

::: check chk:sim-metropolis
1. In @alg:metropolis with $\pi(i) = 0.1$ and $\pi(j) = 0.04$, what is the probability that a proposed move from $i$ to $j$ is accepted? And a move from $j$ to $i$?
2. Why does the Metropolis algorithm not need the constant of $\pi$?
3. A chain accepts 99 percent of its proposals. Is this good?
:::
