---
title: Winter rain in Los Angeles
---

Los Angeles gets most of its rain in winter. The record of this book holds the daily rain at the station Los Angeles Downtown/USC for the 30 winters from December 1991 to February 2021, 2708 days in all [@noaaghcnd2026; @menne2012]. A day is wet when the gauge measures rain, at least 0.3 mm, and dry otherwise. Of the 2708 days, 536 are wet, a fraction of $0.1979$, and @fig:cmc-opening shows them. Two questions guide this section. What fraction of the days is wet in the long run? How long does a dry spell last?

::: figure fig:cmc-opening {fig=p4-cmc-opening width=1.0 panels=2}
(a) The 30 winters from 1991/92 (top) to 2020/21 (bottom), one row of 90 or 91 days each, from 1 December on the left. A dark cell is a wet day. (b) The chain with two states fitted to these days, with the probabilities $a = 269/2148$ of a step from dry to wet and $b = 265/530$ of a step from wet to dry.
:::

The wet days come in clusters (@fig:cmc-opening). A model in which each day is wet with the probability $0.1979$, independently of the other days, misses the clusters. Gabriel and Neumann proposed a Markov chain with two states for the rain at Tel Aviv [@gabrielneumann1962]: the state of today depends on the past only through the state of yesterday. We fit their model to the record of Los Angeles. There are $2708 - 30 = 2678$ pairs of consecutive days in the same winter, and the Go function `data.Transitions` counts them.

| | to a dry day | to a wet day | total |
| --- | --- | --- | --- |
| from a dry day | 1879 | 269 | 2148 |
| from a wet day | 265 | 265 | 530 |

The estimate of the probability of a step from dry to wet is the fraction of the dry days that a wet day follows. So $a = 269/2148 \approx 0.1252$ and $b = 265/530 = 0.5$, with the transition matrix
$$ P = \begin{pmatrix} 1 - a & a \\ b & 1 - b \end{pmatrix} , \qquad \text{states } 0 = \text{dry}, \ 1 = \text{wet} . $$ {#eq:cmc-rain-chain}
The chain is irreducible and aperiodic on a finite set. By @thm:stationary-exists-unique it has one stationary law, $\pi = (b, a) / (a + b)$, and by @thm:markov-ergodic the fraction of wet days tends to
$$ \pi(1) = \frac{a}{a + b} = \frac{269}{1343} \approx 0.2003 . $$ {#eq:cmc-rain-wet}
The record has the fraction $0.1979$. This agreement is no test of the model, because $a$ and $b$ come from the same days. The second question has a direct answer. After a dry day, each next day stays dry with the probability $1 - a$, independently of the earlier steps. So a dry spell has a geometric length with the mean $1/a = 2148/269 \approx 7.985$ days, and a wet spell has the mean $1/b = 2$ days.

::: example ex:cmc-rain-spells (The spells in the record)
Cut each winter into its runs of dry days and of wet days. A run at the start or the end of a winter is cut by the edge, so we keep only the runs with a day of the other kind on both sides. The 30 winters have 263 such wet spells, with the mean length $1.97$ days, against $2$ for the chain. They have 241 such dry spells, with the mean $7.17$ days and the longest of 44 days, against $7.985$ for the chain. A long spell is more likely to touch the edge of a winter, so the kept spells are biased toward short ones. A simulation of the chain for $10^6$ days, with seed $1$, gives the fraction $0.1998$ of wet days and the mean dry spell $7.996$, close to the two predictions.
:::

These answers come from the theory of P1 on a finite set. The rest of the chapter needs a countable set of states. The first chain on an infinite set is the reflected walk on $\mathbb{N} = \{0, 1, 2, \ldots\}$, with
$$ P(k, k + 1) = p , \qquad P(k, k - 1) = 1 - p \ (k \ge 1) , \qquad P(0, 0) = 1 - p , $$ {#eq:cmc-reflected-walk}
for a $p$ in $(0, 1)$. It is the length of a queue that grows by one or shrinks by one at each step. The chain is irreducible, and it is aperiodic since $P(0, 0) > 0$. The next listing simulates any chain on the integers from a rule that draws the next state.

::: algorithm alg:cmc-simulate (Simulate a chain on a countable set)
```go file=examples/P4/chains/chains.go region=simulate
// Simulate runs the chain with the step rule step from x0 for n steps. The result holds X_0, ..., X_n.
func Simulate(rng *rand.Rand, step Step, x0, n int) []int {
    x := make([]int, n+1)
    x[0] = x0
    for k := 0; k < n; k++ {
        x[k+1] = step(rng, x[k])
    }
    return x
}
```
:::

::: lean alg:cmc-simulate
:::

@fig:cmc-reflected-walk shows paths for three values of $p$. With $p = 0.6$ the drift is up, and the path leaves $0$ for good. With $p = 0.4$ the drift is down, and the path stays near $0$. With $p = \frac12$ the path comes back to $0$, but the visits grow rare. On a finite set each irreducible chain visits each state a positive fraction of the time. On $\mathbb{N}$ three cases appear, and the chapter proves that they are the only ones. For $p = 0.4$ the stationary law is $\pi(k) = \frac13 (\frac23)^k$, and a simulated path of $10^6$ steps has time average $1.980$, close to the mean $2$ of this law.

::: figure fig:cmc-reflected-walk {fig=p4-cmc-reflected-walk width=1.0}
Paths of the reflected walk on $\mathbb{N}$ for $1000$ steps from $0$, with the probabilities $p = 0.6$, $0.5$ and $0.4$ of a step up, from numpy seed $7$. The path with $p = 0.6$ drifts up at the speed $2p - 1 = 0.2$. The path with $p = 0.4$ stays near $0$.
:::

::: check chk:cmc-opening
1. From the table, find the fraction of the wet days that are followed by a wet day, and compare it with the fraction $0.1979$ of all days that are wet.
2. Find $\mathbb{P}(\text{a dry spell lasts more than } 14 \text{ days})$ for the chain @eq:cmc-rain-chain.
3. For the reflected walk with $p = 0.4$, check that $\pi(k) = \frac13 (\frac23)^k$ satisfies $\pi P = \pi$ at $k = 0$ and at $k = 1$.
:::
