---
title: "Random walks on graphs: hitting times, cover times and electrical networks"
---

A walker stands on a vertex of a graph. At each step it moves to a neighbour chosen at random. How long does it take to reach a given vertex, and how long to visit every vertex? This chapter answers these questions with an unexpected tool. Put a resistor of one ohm on each edge and connect a battery. The voltages and the currents of the network give the hitting times of the walk. In particular, the mean time to go from $u$ to $v$ and back is $2m$ times the resistance between $u$ and $v$, where $m$ is the number of edges.

::: figure fig:rwg-c4 {fig=d15-rwg-c4 width=0.8}
Left: the cycle $C_4$. Each vertex carries the mean number of steps of the walk from it to the vertex $2$: $4$ at the vertex $0$, $3$ at the vertices $1$ and $3$, and $0$ at the vertex $2$. Right: the same cycle with the chord from $0$ to $2$, drawn in color, with the values $\frac{5}{2}$, $\frac{9}{4}$, $0$ and $\frac{9}{4}$.
:::

The walks are also algorithms. A walk that flips the variables of false clauses solves 2-SAT in a mean time of $n^2$ steps, and with restarts it solves 3-SAT in time about $(4/3)^n$. Walks also draw uniform random spanning trees, by the algorithms of Aldous and Broder and of Wilson. The second one gives the probability that an edge is in the tree as a resistance.

## Goals

After this chapter you can:

- compute hitting times, commute times and cover times of small graphs by first steps, and the stationary law $d(v)/2m$;
- bound the cover time with a spanning tree and with the method of Matthews;
- define an electrical network and its effective resistance, and compute resistances by the series and parallel rules and by the Laplacian;
- prove the principle of Thomson and the monotonicity of Rayleigh, and use them to bound resistances;
- prove that the commute time is $2mR(u, v)$, and use it for the lollipop graph, the graph with the largest hitting times;
- analyse the walks for 2-SAT and for $k$-SAT;
- prove that the algorithms of Aldous and Broder and of Wilson give a uniform spanning tree, and that an edge $uv$ is in this tree with probability $R(u, v)$.

## Prerequisites

From P1 Chapter 12 you need the [[simple-random-walk|simple random walk]], the [[stationary-distribution|stationary law]] with its existence and uniqueness (@thm:stationary-exists-unique), [[detailed-balance|detailed balance]] (@prop:detailed-balance-stationary), the geometric tail of hitting times (@lem:markov-geometric-tail) and first step analysis (@thm:first-step-analysis). From P4 Chapter 2 you need [[hitting-time|hitting times]] (@def:cmc-hitting-time) and the return times of a positive recurrent chain (@thm:cmc-positive-recurrence). From P4 Chapter 3 you need [[harmonic-function-chain|harmonic functions]] of a chain (@def:drift-harmonic). From P3 you need [[stopping-time|stopping times]], [[martingale|martingales]] and the optional stopping theorem (@thm:mart-optional-stopping) of Chapter 10, and the strong Markov property (@thm:mkv-strong-markov) of Chapter 12.

From A1 you need the [[graph-laplacian|Laplacian]] of a graph (Chapter 9) and the rank-nullity theorem (@thm:rank-nullity-maps). From D1 you need [[spanning-tree|spanning trees]] with Cayley's formula (@thm:cayley-formula) and the coupon collector (@prop:coupon-collector). D3 Chapter 10 gives the matrix-tree theorem (@thm:gmx-matrix-tree). @sec:rwg-sat uses formulas in [[cnf-sat|conjunctive normal form]] from D12 Chapter 12. From Chapter 1 you need the idea of a randomized algorithm with one-sided error.
