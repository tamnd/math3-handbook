---
title: The Markov property
---

The chapters before this one studied sequences of independent variables. Many random systems do not have independent steps. Tomorrow's weather depends on today's weather, the next square in a board game depends on the present square, and the next page that a reader of the web opens depends on the page in front of her. In each case the past matters, but only through the present state. This section makes that idea precise.

Let $S$ be a finite or countable set, the [state space]{.idx}. Its elements are the states. We write $i, j, k$ for states and $X_0, X_1, X_2, \dots$ for a sequence of random variables with values in $S$, all on one probability space. We think of $n$ as time and of $X_n$ as the state at time $n$.

::: definition def:transition-matrix (Transition matrix)
A **transition matrix** on $S$ is a family of numbers $P(i, j)$, one for each pair of states, with
$$ P(i, j) \ge 0 \quad \text{and} \quad \sum_{j \in S} P(i, j) = 1 \quad \text{for each } i \in S . $$
The row of $i$ is the list of the numbers $P(i, j)$ for $j \in S$. Each row is a law on $S$.
:::

::: definition def:markov-chain (Markov chain)
Let $P$ be a transition matrix on $S$ and $\mu$ a law on $S$. A sequence $X_0, X_1, \dots$ with values in $S$ is a [Markov chain]{.idx} with the initial law $\mu$ and the transition matrix $P$ if $\mathbb{P}(X_0 = i) = \mu(i)$ for each $i$, and
$$ \mathbb{P}(X_{n+1} = j \mid X_0 = i_0, \dots, X_{n-1} = i_{n-1}, X_n = i) = P(i, j) $$ {#eq:markov-property}
for each $n \ge 0$ and all states $i_0, \dots, i_{n-1}, i, j$ with $\mathbb{P}(X_0 = i_0, \dots, X_n = i) > 0$.
:::

Equation @eq:markov-property is the **Markov property**. It says two things. The law of the next state given the whole past depends only on the present state $i$. And this law is the same at each time $n$: the row $P(i, \cdot)$ does not depend on $n$. Chains with this second property are called time homogeneous. In this book each chain is time homogeneous.

The concept of a Markov chain is older than the theory of measure. Andrei Markov introduced it in 1906 to show that the law of large numbers holds for some dependent variables [@markov1906]. A1 met Markov chains as a product of a matrix with a vector. This chapter builds them as random sequences, with sums in place of matrices. The reader of A1 finds the matrix form in a link section at the end of @sec:markov-n-step.

## Paths and their probabilities

The Markov property gives the probability of each finite path. The multiplication rule of conditional probability (@prop:cp-multiplication-rule) does the work.

::: proposition prop:markov-path (Probability of a path)
Let $(X_n)$ be a Markov chain with the initial law $\mu$ and the transition matrix $P$. For each $n \ge 0$ and all states $i_0, \dots, i_n$,
$$ \mathbb{P}(X_0 = i_0, X_1 = i_1, \dots, X_n = i_n) = \mu(i_0) \, P(i_0, i_1) \, P(i_1, i_2) \cdots P(i_{n-1}, i_n) . $$ {#eq:markov-path}
Conversely, a sequence that satisfies @eq:markov-path for all $n$ and all states is a Markov chain with the initial law $\mu$ and the transition matrix $P$.
:::

::: proof
Induction on $n$. For $n = 0$ the formula is $\mathbb{P}(X_0 = i_0) = \mu(i_0)$. Let $A_n$ be the event $\{X_0 = i_0, \dots, X_n = i_n\}$, and suppose the formula holds for $A_n$. If $\mathbb{P}(A_n) = 0$, then $\mathbb{P}(A_{n+1}) = 0$ as well, because $A_{n+1} \subset A_n$. The right side is then 0 too, since it is the right side for $A_n$ times $P(i_n, i_{n+1})$. If $\mathbb{P}(A_n) > 0$, then
$$ \mathbb{P}(A_{n+1}) = \mathbb{P}(A_n) \, \mathbb{P}(X_{n+1} = i_{n+1} \mid A_n) = \mathbb{P}(A_n) \, P(i_n, i_{n+1}) $$
by the Markov property, and the induction hypothesis gives the formula for $A_{n+1}$.

For the converse, take an event $A_n$ with $\mathbb{P}(A_n) > 0$ and its last state $i_n = i$. The definition of conditional probability (@def:conditional-probability) and @eq:markov-path for $n$ and $n + 1$ give
$$ \mathbb{P}(X_{n+1} = j \mid A_n) = \frac{\mathbb{P}(A_n \cap \{X_{n+1} = j\})}{\mathbb{P}(A_n)} = \frac{\mu(i_0) P(i_0, i_1) \cdots P(i_{n-1}, i) P(i, j)}{\mu(i_0) P(i_0, i_1) \cdots P(i_{n-1}, i)} = P(i, j) . $$
:::

So the pair $(\mu, P)$ fixes the law of each finite piece of the path. Two Markov chains with the same $\mu$ and $P$ have the same probabilities for all events that depend on finitely many times. We write $\mathbb{P}_i$ for probabilities of the chain with the initial law that puts mass 1 on the state $i$, and $\mathbb{E}_i$ for its expectations. "The chain started at $i$" means this chain.

Each pair $(\mu, P)$ has a chain. The next algorithm builds one from independent uniform numbers, and it is also the way to simulate a chain on a computer.

::: algorithm alg:markov-simulate (Simulate a Markov chain)
Input: a transition matrix $P$ on the states $0, 1, \dots, m - 1$, a start state $x_0$, the count $n$ of steps. Output: a path $x_0, x_1, \dots, x_n$.

1. For $t = 1, 2, \dots, n$:
2. | Let $i = x_{t-1}$. Draw $U$ uniform on $[0, 1)$, independent of all earlier draws.
3. | Let $x_t$ be the first state $j$ with $U < P(i, 0) + P(i, 1) + \dots + P(i, j)$.
4. Return $x_0, x_1, \dots, x_n$.
:::

Step 3 is the inverse transform method of Chapter 3 (@thm:quantile-transform) for the law on row $i$: the state $j$ comes out with probability $P(i, j)$, whatever the earlier states were. So the path satisfies @eq:markov-path with $\mu$ the point mass at $x_0$, and it is a Markov chain by @prop:markov-path. A random start $x_0$ drawn from $\mu$ gives the initial law $\mu$. The Go package `examples/P1/markov` holds a chain as its matrix `P`. The method `Step` does step 3, and the loop of `Simulate` is the algorithm.

```go file=examples/P1/markov/markov.go region=simulate
path := make([]int, steps+1)
path[0] = start
for t := 1; t <= steps; t++ {
    path[t] = c.Step(rng, path[t-1]) // depends only on the present state
}
return path
```

The same construction proves that every pair $(\mu, P)$ has a Markov chain on some probability space: the space of Chapter 1 that carries an infinite sequence of independent uniform variables is enough.

## The graph of a chain

A transition matrix is a weighted directed graph. Draw a dot for each state and an arrow from $i$ to $j$ for each pair with $P(i, j) > 0$, and write $P(i, j)$ on the arrow. An arrow from $i$ to $i$ is a loop. This picture is the **transition graph** of the chain. The weights on the arrows that leave a state add up to 1, and the chain moves along the arrows like a token in a board game: at each tick it leaves its state along one arrow, chosen with the weights.

::: example ex:markov-three (A chain on three states)
On $S = \{1, 2, 3\}$ let the chain go from 1 to 2 for sure, from 2 to 1 or 3 with probability $\frac12$ each, and from 3 to each state with probability $\frac13$. @fig:markov-chain-diagram shows its graph. Entries 0 have no arrow, so the graph has 6 arrows for the 9 entries. The path $1, 2, 3, 3, 1$ from the start 1 has the probability
$$ P(1, 2) \, P(2, 3) \, P(3, 3) \, P(3, 1) = 1 \cdot \tfrac12 \cdot \tfrac13 \cdot \tfrac13 = \tfrac{1}{18} . $$
The path $1, 3$ has the probability $P(1, 3) = 0$: no arrow goes from 1 to 3.
:::

::: figure fig:markov-chain-diagram {fig=p1-chain-diagram width=0.85}
The chain of @ex:markov-three as a weighted directed graph, beside its transition matrix. Row $i$ of the matrix lists the weights of the arrows that leave $i$. An entry 0, such as $P(1, 3)$, is an arrow that is not there.
:::

A path of the chain is a [[walk]] along the arrows of the graph, in the sense of D1 (@def:walk) with directions on the edges. Its probability @eq:markov-path is the product of the weights along the walk, times $\mu$ of the start.

::: example ex:markov-weather (The weather chain)
A town has three kinds of days: sunny, cloudy and rainy. A simple model says that the weather of tomorrow depends only on the weather of today, with the probabilities in the rows
$$ \begin{array}{c|ccc} & \text{sunny} & \text{cloudy} & \text{rainy} \\ \hline \text{sunny} & 0.7 & 0.2 & 0.1 \\ \text{cloudy} & 0.3 & 0.4 & 0.3 \\ \text{rainy} & 0.2 & 0.3 & 0.5 \end{array} $$
A sunny day is followed by a sunny day with probability 0.7, so sunny days come in runs. The length of a run of sunny days is geometric (@def:geometric) with the parameter $1 - 0.7 = 0.3$ and the mean $\frac{1}{0.3} \approx 3.3$ days, because each day of the run ends it with probability 0.3, independently of the past. @fig:weather-chain shows the graph and 60 days of the chain, drawn with @alg:markov-simulate.
:::

## Four chains that come back

Four chains appear again and again in this chapter.

1. The simple random walk on the integers. The states are the integers $\mathbb{Z}$, and $P(i, i + 1) = p$, $P(i, i - 1) = 1 - p$. With $X_0 = 0$ and independent steps $\xi_1, \xi_2, \dots$ equal to $+1$ with probability $p$ and $-1$ with probability $1 - p$, the walk is $X_n = \xi_1 + \dots + \xi_n$. For $p = \frac12$ it is the **simple random walk**. Section 5 also takes the walk on the lattice $\mathbb{Z}^d$, which moves to one of its $2d$ neighbours with probability $\frac{1}{2d}$ each.
2. The gambler's ruin. A gambler has $i$ units and plays games of one unit. She wins a game with probability $p$ and loses it with probability $q = 1 - p$. She stops when she has $N$ units or nothing. The states are $0, 1, \dots, N$; for $0 < i < N$ the rows are those of the walk, and the states $0$ and $N$ have $P(0, 0) = P(N, N) = 1$.
3. The Ehrenfest urns. Paul and Tatiana Ehrenfest proposed this model of the flow of gas between two boxes in 1907 [@ehrenfest1907]. There are $M$ balls in two urns. At each step a ball is chosen uniformly at random and moved to the other urn. The state is the number $k$ of balls in the left urn, and $P(k, k - 1) = \frac{k}{M}$, $P(k, k + 1) = \frac{M - k}{M}$.
4. The random walk on a graph. Let $G$ be a finite [[simple-graph|graph]] with no isolated vertex. From a vertex $u$ the walk moves to a neighbour of $u$ chosen uniformly: $P(u, v) = \frac{1}{\deg u}$ if $v$ is adjacent to $u$ and 0 otherwise. The [[vertex-degree|degree]] $\deg u$ is the number of neighbours (@def:degree).

In each of these, check that the rows add up to 1. For the Ehrenfest urns, $\frac{k}{M} + \frac{M - k}{M} = 1$; for the graph, the row of $u$ has $\deg u$ entries equal to $\frac{1}{\deg u}$.

## Starting again

The Markov property has a stronger form. Given that the chain is at $i$ at time $m$, the whole future after $m$ is a fresh chain started at $i$, independent of the past. This is the form that the proofs of this chapter use.

::: proposition prop:markov-restart (The chain starts again)
Let $(X_n)$ be a Markov chain with the transition matrix $P$, let $m \ge 0$, and let $i$ be a state with $\mathbb{P}(X_m = i) > 0$. Let $A$ be an event that depends only on $X_0, \dots, X_m$, with $A \subset \{X_m = i\}$ and $\mathbb{P}(A) > 0$. Then for each $n \ge 0$ and all states $j_1, \dots, j_n$,
$$ \mathbb{P}(X_{m+1} = j_1, \dots, X_{m+n} = j_n \mid A) = \mathbb{P}_i(X_1 = j_1, \dots, X_n = j_n) . $$
In words: given $A$, the sequence $X_m, X_{m+1}, \dots$ is a Markov chain with the transition matrix $P$ started at $i$.
:::

::: proof
The event $A$ is a disjoint union of events $\{X_0 = i_0, \dots, X_m = i_m\}$ with $i_m = i$, one for each path in a set $B$ of paths. Sum @eq:markov-path over these paths:
$$ \mathbb{P}(A \cap \{X_{m+1} = j_1, \dots, X_{m+n} = j_n\}) = \sum_{(i_0, \dots, i_m) \in B} \mu(i_0) P(i_0, i_1) \cdots P(i_{m-1}, i) \cdot P(i, j_1) P(j_1, j_2) \cdots P(j_{n-1}, j_n) . $$
The sum of the first factors is $\mathbb{P}(A)$, and the last factors do not depend on the path. So the left side is $\mathbb{P}(A) \, P(i, j_1) \cdots P(j_{n-1}, j_n)$. Divide by $\mathbb{P}(A)$ and use @eq:markov-path for the chain started at $i$.
:::

The proposition is the reason why a Markov chain "forgets" its past. Two gamblers with 5 units each have the same future, whatever games they played to get there.

::: pitfall pit:markov-not-independent
The Markov property does not say that $X_{n+1}$ is independent of $X_{n-1}$. In the weather chain, a rainy day two days ago makes rain today more probable, through yesterday. The property says that $X_{n+1}$ and the past are independent given the present $X_n$. Also, a function of a Markov chain need not be a Markov chain. @exr:markov-function gives an example.
:::

::: check chk:markov-property
1. In the chain of @ex:markov-three, find the probability of the path $2, 3, 2, 1$ from the start 2.
2. In the weather chain, what is the probability that a sunny day is followed by exactly two more sunny days and then a day that is not sunny?
3. Write the rows of the Ehrenfest chain with $M = 2$ balls.
:::
