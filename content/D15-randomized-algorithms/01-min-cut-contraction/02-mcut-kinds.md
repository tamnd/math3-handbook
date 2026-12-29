---
title: Two kinds of randomized algorithm
---

The game of Section 1.1 rolls a die. D12 Chapter 1 measured the expected cost of an algorithm that makes random choices (@sec:amz-expected), and D12 Chapter 2 called such an algorithm a [[randomized-algorithm|randomized algorithm]]. This volume needs the model once in a precise form. We add one instruction to the word RAM (@def:amz-word-ram).

::: definition def:mcut-random-ram (The random word RAM) {lean="none: planned for Math3/D15/Ch01MinCut.lean, which is not written yet"}
The random word RAM is the word RAM with one more operation: for a register that holds a number $k$ with $1 \le k \le 2^w - 1$, write into a register a number that is uniform on $\{0, 1, \dots, k - 1\}$. This operation costs one step, and the numbers of different calls are independent.
:::

A run on a fixed input $x$ is now a random object. If it stops after the calls with the ranges $k_1, \dots, k_s$ and the results $r_1, \dots, r_s$, its probability is $1/(k_1 k_2 \cdots k_s)$. So the output of the run and its number of steps $T(x)$ are random variables. All probabilities in this volume are taken over these random numbers, for a fixed input. No law on the inputs is needed, and a bound must hold for every input.

This differs from an average over inputs. Quicksort with the first key as its pivot makes $\binom{n}{2}$ comparisons on a sorted list of $n$ keys. Over a uniformly random order of the keys it makes on average as many comparisons as randomized quicksort makes on each input. The two means are equal, but only the randomized algorithm keeps its mean on a sorted list, or on any list that an adversary chooses.

The model asks for uniform integers, not for random reals. The game of Section 1.1 needs a uniform edge out of $m$ edges, and one call with $k = m$ gives it. A die is the case $k = 6$.

## Las Vegas and Monte Carlo

::: definition def:mcut-las-vegas (Las Vegas algorithm) {lean="none: planned for Math3/D15/Ch01MinCut.lean, which is not written yet"}
Let $A$ be an algorithm for the random word RAM. Then $A$ is a **Las Vegas algorithm** for a problem if on each input $x$ it stops with probability 1 and each output that it gives is a correct answer for $x$. The expected running time of $A$ on inputs of size $n$ is the largest mean $\mathbb{E}[T(x)]$ over the inputs $x$ of size $n$.
:::

Randomized quicksort is a Las Vegas algorithm. It always sorts, and on each input of $n$ distinct keys it makes on average at most $2n \ln n$ comparisons (@thm:srt-quicksort-expected). Randomized selection is another one: it always returns the key of the wanted rank, and it makes fewer than $8n$ comparisons in expectation (@thm:srt-randomized-select). For both, a bad run is slow but never wrong.

::: definition def:mcut-monte-carlo (Monte Carlo algorithm) {lean="none: planned for Math3/D15/Ch01MinCut.lean, which is not written yet"}
Let $A$ be an algorithm for the random word RAM, and let $t(n)$ and $q(n) > 0$ be functions of $n$. Then $A$ is a **Monte Carlo algorithm** for a problem, with time bound $t(n)$ and success probability $q(n)$, if two things hold on each input $x$ of size $n$. Each run stops within $t(n)$ steps, and the run gives a correct answer for $x$ with probability at least $q(n)$. The number $1 - q(n)$ bounds its probability of error.
:::

For a problem with the answers yes and no, there are two kinds of error. A Monte Carlo algorithm has [one-sided error]{.idx} if one of the two answers is always correct. For example, it may answer no on each input whose answer is no, and err only on some inputs whose answer is yes. It has [two-sided error]{.idx} if it may err on both kinds of input. Then it is useful only when $q(n)$ is larger than $1/2$ by a margin, since a fair coin already gets $q(n) = 1/2$. Chapter 2 makes this precise.

The minimum cut is not a question with the answer yes or no, but the same idea applies. Let $G$ be a connected [[multigraph|multigraph]] with $n \ge 2$ vertices. For a set $S$ of vertices with $\emptyset \ne S \ne V$, the cut $(S, V \setminus S)$ is the set of the edges with one end in $S$ and one in $V \setminus S$, with each parallel edge counted (@def:dp-cut). The [minimum cut]{.idx} problem asks for a cut of the least size, and we write $\lambda(G)$ for this size. Every cut has at least $\lambda(G)$ edges. So an algorithm that always outputs a cut can never give an answer that is too small. Its only error is a cut that is too large, and the smallest of several outputs is the best of them. This is the one-sided error of the contraction algorithm.

## The deterministic way

D12 Chapter 9 finds a minimum cut of another kind. In a network, an $s$-$t$ cut separates two given vertices. By the theorem of the maximum flow and the minimum cut (@thm:flw-max-flow-min-cut), its least capacity is the value of a maximum flow from $s$ to $t$. Replace each edge $uv$ of $G$ by the two arcs $(u, v)$ and $(v, u)$, each with the number of edges between $u$ and $v$ as its capacity. Then the capacity of the cut of a set $S$ that contains $s$ and not $t$ is the size of $(S, V \setminus S)$ in $G$.

Fix a vertex $s$. A minimum cut of $G$ has some vertex $t$ on the other side from $s$. So $\lambda(G)$ is the least of the $n - 1$ values of the maximum flows from $s$ to each other vertex $t$. With the algorithm of Edmonds and Karp each flow takes $O(n m^2)$ steps (@thm:flw-edmonds-karp), where $m$ is the number of edges. So $n - 1$ flows find a minimum cut in $O(n^2 m^2)$ steps, with no error at all. The package `examples/D15/mincut` uses this method as its check.

```go file=examples/D15/mincut/mincut.go region=flow
func MinCutFlow(g Graph) int {
    best := -1
    for t := 1; t < g.N; t++ {
        if f := maxFlow(g, 0, t); best < 0 || f < best {
            best = f
        }
    }
    return best
}
```

Take the graph of two copies of $K_4$ joined by one edge, which comes again in Section 1.4, and let $s$ lie in the first copy. The flows from $s$ to the three other vertices of its copy have the value 3. The flows to the four vertices of the other copy have the value 1, since each of them must cross the one edge between the copies. So $\lambda(G) = 1$, found with 7 flows.

The rest of the chapter does better with random choices. Let $G$ be given by the $n \times n$ table of its numbers of parallel edges. Then the algorithm of Karger and Stein in Section 1.6 finds a minimum cut with probability at least $1 - 1/n$ in $O(n^2 \log^3 n)$ steps.

::: check chk:mcut-kinds

1. An algorithm picks a random entry of a list of $n$ distinct numbers and says that it is the largest. Is it a Las Vegas or a Monte Carlo algorithm? What is $q(n)$?
2. An algorithm answers "composite" only for composite numbers, and it answers "prime" for each prime. Which answer is always correct?
3. Find $\lambda(K_4)$ and the number of flows that the method of this section computes for $K_4$.
:::
