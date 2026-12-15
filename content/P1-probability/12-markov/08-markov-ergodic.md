---
title: Long runs, reversibility and PageRank
---

The convergence theorem is about one time $n$. A single long path of a chain also carries information: the fraction of time that it spends in a state. This section shows that this fraction tends to the stationary probability. It then gives a quick way to find the stationary law of many chains, and it ends with the chain that ranks the pages of the web.

## The ergodic theorem

::: theorem thm:markov-ergodic (Ergodic theorem for Markov chains)
Let $(X_n)$ be an irreducible chain on a finite set $S$ with the stationary law $\pi$, and any initial law. For each function $f : S \to \mathbb{R}$, with probability 1,
$$ \frac1n \sum_{t=0}^{n-1} f(X_t) \to \sum_{i \in S} \pi(i) f(i) \qquad (n \to \infty) . $$ {#eq:markov-ergodic}
In particular, the fraction of the times $t < n$ with $X_t = i$ tends to $\pi(i) = \frac{1}{\mathbb{E}_i[T_i]}$.
:::

::: proof (Sketch)
Take $f$ to be the indicator of a state $k$; a general $f$ is a combination of these. Let $\tau_1 < \tau_2 < \cdots$ be the times of the visits to $k$. They are finite with probability 1, since a finite irreducible chain is recurrent. By @prop:markov-restart at each visit, the lengths $\tau_{r+1} - \tau_r$ of the excursions from $k$ are independent, and each has the law of $T_k$ under $\mathbb{P}_k$; @exr:markov-excursions proves this. Its mean $\mathbb{E}_k[T_k]$ is finite by @lem:markov-geometric-tail. By the strong law of large numbers (@thm:strong-law), $\frac{\tau_r}{r} \to \mathbb{E}_k[T_k]$ with probability 1. Let $V_n$ be the number of visits to $k$ before the time $n$, so that $\tau_{V_n} < n \le \tau_{V_n + 1}$. Divide by $V_n$, which tends to $\infty$:
$$ \frac{\tau_{V_n}}{V_n} < \frac{n}{V_n} \le \frac{\tau_{V_n + 1}}{V_n + 1} \cdot \frac{V_n + 1}{V_n} . $$
Both sides tend to $\mathbb{E}_k[T_k]$, so $\frac{V_n}{n} \to \frac{1}{\mathbb{E}_k[T_k]} = \pi(k)$ by @eq:markov-kac.
:::

The theorem needs irreducibility but not aperiodicity. The Ehrenfest chain spends the fraction $\frac38$ of its time in the state 1 in the long run, although the law of $X_n$ does not converge. The theorem is the law of large numbers for a dependent sequence, and it is the result that Markov wanted in 1906.

The test `TestOccupationMatchesStationary` runs the weather chain for $10^6$ days. The fractions of sunny, cloudy and rainy days are $0.4562$, $0.2823$ and $0.2614$, against $0.4565$, $0.2826$ and $0.2609$. This is the reason to call $\pi$ the long run law of the weather.

The central limit theorem of Chapter 11 also has a version for chains. For a finite irreducible chain, the error $\frac1n \sum_{t<n} f(X_t) - \sum_i \pi(i) f(i)$, multiplied by $\sqrt n$, converges in distribution to a normal law. Its variance is not the variance of $f$ under $\pi$: it also contains the correlations between $f(X_t)$ and $f(X_{t+s})$ for all lags $s$. We state this without proof; the notes give a reference.

The ergodic theorem is the base of Markov chain Monte Carlo. To compute a mean $\sum_i \pi(i) f(i)$ over a huge set $S$, build a chain with the stationary law $\pi$, run it, and take the average of $f$ along the path. Chapter 13 builds such chains.

## Reversible chains

Solving $\pi P = \pi$ means solving one equation for each state. Many chains satisfy a stronger condition, with one equation for each pair of states, and these equations are often easy to solve.

::: definition def:reversible-chain (Reversible chain)
A law $\pi$ satisfies the equations of **detailed balance** for $P$ if
$$ \pi(i) \, P(i, j) = \pi(j) \, P(j, i) \quad \text{for all states } i, j . $$ {#eq:markov-detailed-balance}
A chain is **reversible** if it has a law $\pi$ that satisfies @eq:markov-detailed-balance.
:::

::: proposition prop:detailed-balance-stationary (Detailed balance gives a stationary law)
If $\pi$ satisfies detailed balance for $P$, then $\pi$ is stationary. Moreover, the chain started from $\pi$ looks the same forward and backward in time: for each $n$, the path $(X_n, X_{n-1}, \dots, X_0)$ has the same law as $(X_0, X_1, \dots, X_n)$.
:::

::: proof
Add @eq:markov-detailed-balance over $i$: $\sum_i \pi(i) P(i, j) = \pi(j) \sum_i P(j, i) = \pi(j)$, since the row of $j$ adds up to 1. For the second claim, by @eq:markov-path and detailed balance applied to one factor at a time,
$$ \pi(i_0) P(i_0, i_1) \cdots P(i_{n-1}, i_n) = P(i_1, i_0) \, \pi(i_1) P(i_1, i_2) \cdots P(i_{n-1}, i_n) = \cdots = \pi(i_n) P(i_n, i_{n-1}) \cdots P(i_1, i_0) . $$
The left side is the probability that $X_0, \dots, X_n$ is the path $i_0, \dots, i_n$, and the right side is the probability that it is the reversed path $i_n, \dots, i_0$.
:::

In words, @eq:markov-detailed-balance says that in the stationary state the flow from $i$ to $j$ equals the flow from $j$ to $i$, for each pair. The Ehrenfest chain is reversible: $\binom{M}{k} 2^{-M} \frac{M - k}{M} = \binom{M}{k+1} 2^{-M} \frac{k + 1}{M}$, which is the second identity of @ex:markov-ehrenfest-stationary. Each chain that moves only between neighbouring integers, like the gambler's ruin, has this form.

The weather chain is not reversible. Its stationary law has the flows
$$ \pi(0) P(0, 1) = \tfrac{21}{46} \cdot 0.2 = \tfrac{4.2}{46} , \qquad \pi(1) P(1, 0) = \tfrac{13}{46} \cdot 0.3 = \tfrac{3.9}{46} . $$
More sunny days turn cloudy than cloudy days turn sunny. The flows from cloudy to rainy and from rainy to sunny also exceed the flows back, by the same $\frac{0.3}{46}$, so the weather has a net circulation: sunny, cloudy, rainy, sunny. A film of the stationary weather run backward would look different from the film run forward.

## Random walks on graphs

::: example ex:markov-graph-walk (The stationary law of a walk on a graph)
Let $G$ be a finite connected graph with the edge set $E$, and let the walk move from $u$ to a neighbour chosen uniformly. Let
$$ \pi(u) = \frac{\deg u}{2 |E|} . $$
This is a law, because the degrees add up to $2|E|$ by the handshake lemma (@thm:handshake). For each edge $uv$, $\pi(u) P(u, v) = \frac{\deg u}{2|E|} \cdot \frac{1}{\deg u} = \frac{1}{2|E|}$, which is symmetric in $u$ and $v$. For a pair that is not an edge, both sides of @eq:markov-detailed-balance are 0. So the walk is reversible, and $\pi$ is its stationary law by @prop:detailed-balance-stationary. The walk is irreducible, so $\pi$ is the only stationary law, and the walk spends the fraction $\frac{\deg u}{2|E|}$ of its time at $u$. @fig:random-walk-graph shows a graph with 6 vertices and 8 edges, with the degrees $2, 2, 4, 3, 3, 2$. In $10^5$ steps each fraction of time is within $0.005$ of $\frac{\deg u}{16}$.
:::

::: figure fig:random-walk-graph {fig=p1-random-walk-graph width=1}
(a) A graph with 6 vertices and 8 edges; each vertex shows its degree. (b) The fraction of time that the random walk spends at each vertex in $10^5$ steps (bars), against the stationary law $\frac{\deg u}{16}$ (dashes). The vertex of degree 4 gets the largest share, $\frac{4}{16} = 0.25$.
:::

The law does not depend on the shape of the graph beyond the degrees. With @eq:markov-kac this gives return times with no computation. A knight moves on an empty chessboard, at each step to a square chosen uniformly among its legal moves. The knight's graph has 64 vertices and 168 edges, and a corner square has degree 2. So a knight that starts in a corner comes back to it after $\frac{2 \cdot 168}{2} = 168$ moves on average.

## PageRank

In 1998 Sergey Brin and Larry Page ranked the pages of the web with a Markov chain [@brin1998]. A random surfer reads a page and then follows one of its links, chosen uniformly. A page is important if the surfer is often on it, that is, if its stationary probability is large. Two problems arise. A page with no links traps the surfer, and the web is not irreducible. Brin and Page fixed both with a jump: at each step, with probability $d$ the surfer follows a link, and with probability $1 - d$ she jumps to a page chosen uniformly among all $m$ pages. A page with no links sends her to a uniform page. The matrix is
$$ G(i, j) = \frac{1 - d}{m} + d \, \frac{\mathbb{1}[i \text{ links to } j]}{\text{number of links on } i} $$
for a page $i$ with links, and $G(i, j) = \frac1m$ for a page with none. Each entry of $G$ is positive for $d < 1$, so the chain is irreducible and aperiodic. By @thm:stationary-exists-unique it has one stationary law, the PageRank, and by @thm:markov-convergence the power iteration @alg:power-iteration finds it from each start, with the error at most $C d^n$ (@exr:markov-pagerank-rate). Brin and Page used $d = 0.85$. The function `Google` builds the matrix.

```go file=examples/P1/markov/markov.go region=google
n := len(out)
P := make([][]float64, n)
for i := range P {
    P[i] = make([]float64, n)
    if len(out[i]) == 0 { // a dead end: jump anywhere
        for j := range P[i] {
            P[i][j] = 1 / float64(n)
        }
        continue
    }
    for j := range P[i] {
        P[i][j] = (1 - d) / float64(n)
    }
    for _, j := range out[i] {
        P[i][j] += d / float64(len(out[i]))
    }
}
return P
```

::: example ex:markov-pagerank (A web of six pages)
Number six pages $0, \dots, 5$. Page 0 links to 1 and 2, page 1 to 2, page 2 to 0, page 3 to 0, 2 and 4, page 4 to 3 and 5, and page 5 has no links. With $d = 0.85$, the power iteration stops after 52 steps with the tolerance $10^{-12}$, and the PageRank is
$$ (0.3347, \ 0.1747, \ 0.3381, \ 0.0526, \ 0.0473, \ 0.0526) . $$
Pages 0, 1 and 2 link only to each other, so the surfer stays among them until she jumps; they hold about $85\%$ of the rank. Page 2 ranks first: it gets links from three pages. A random surfer that the test `TestPageRank` runs for $10^6$ steps spends the fractions $0.3347$, $0.1753$, $0.3382$, $0.0525$, $0.0472$, $0.0521$ of its time on the pages, as the ergodic theorem says.
:::

::: pitfall pit:markov-detailed-balance-not-needed
Detailed balance is enough for a stationary law, but it is not necessary. The weather chain has a stationary law, and detailed balance fails for it. To find $\pi$ for a chain, try detailed balance first, because it is easy. If its equations have no solution, go back to $\pi P = \pi$.
:::

::: check chk:markov-ergodic
1. A random walk moves on the cycle graph with 7 vertices. What fraction of its time does it spend at each vertex, and what is the mean return time to a vertex?
2. Show that the chain of @ex:markov-three is not reversible. Hint: look at the arrow from 3 to 1.
3. A rook moves on an empty chessboard, at each step to a square chosen uniformly among its 14 legal moves. What is the mean return time to the corner?
:::
