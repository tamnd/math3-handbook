---
title: Summary
---

- The knapsack problem has a scheme whose time is a polynomial in the length of the input and in $1/\varepsilon$ (@prop:inap-knapsack). The travelling salesman problem with arbitrary distances has no ratio $\rho(n)$ that is computed in time polynomial in $n$, if $\mathrm{P} \neq \mathrm{NP}$ (@prop:inap-tsp).
- If $\mathrm{Gap}_{c, s}(P)$ is $\mathrm{NP}$-hard and $\mathrm{P} \neq \mathrm{NP}$, then no approximation algorithm for $P$ has a ratio $\rho$ with $s \leq \rho c$ (maximize) or $s \geq \rho c$ (minimize) (@lem:inap-gap).
- MAX-3SAT with few occurrences, independent set and vertex cover with bounded degree, and MAX-CUT are APX-hard. So they have no scheme if $\mathrm{P} \neq \mathrm{NP}$ (@thm:inap-apx-hard, @lem:inap-l-reduction).
- Start a random walk with $t$ steps in a uniformly random vertex of a $d$-regular graph with $\lambda(G) \leq \lambda \leq d$. It stays in a set with the part $\mu$ of the vertices with probability at most $\mu(\mu + \frac{\lambda}{d}(1 - \mu))^t$ (@lem:inap-expander-walk).
- For some $\delta > 0$ no approximation algorithm finds cliques with the ratio $N^{-\delta}$ in graphs with $N$ vertices, if $\mathrm{P} \neq \mathrm{NP}$ (@thm:inap-clique).
- By Raz's theorem, for each $\eta$ with $0 < \eta < 1$ there are fixed alphabets for which it is $\mathrm{NP}$-hard to distinguish label cover instances of value $1$ from those of value at most $\eta$ (@cor:inap-label-cover). So set cover has no constant ratio if $\mathrm{P} \neq \mathrm{NP}$ (@cor:inap-set-cover).
- By Håstad's theorem the following ratios are impossible for each $\varepsilon > 0$, if $\mathrm{P} \neq \mathrm{NP}$: $\frac78 + \varepsilon$ for MAX-3SAT, $\frac76 - \varepsilon$ for vertex cover and $\frac{16}{17} + \varepsilon$ for MAX-CUT with parallel edges (@cor:inap-hastad).
- Let the weights $w_{ij} \geq 0$ and $\varepsilon \in (0, \frac12)$ be rational. By the fact @eq:inap-accuracy on semidefinite programs, an algorithm with random bits and polynomial time finds a cut with the mean weight at least $(\alpha - \varepsilon)\, \mathrm{maxcut}(G)$. Here $\alpha = 0.878567\dots$ (@thm:inap-goemans-williamson).
- If the unique games conjecture is true, then the ratio $\alpha + \varepsilon$ is $\mathrm{NP}$-hard for MAX-CUT for each $\varepsilon > 0$ (@thm:inap-kkmo).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathrm{opt}(x)$ | the best value of a feasible solution of $x$ | @sec:inap-ratios |
| $\rho$ | the approximation ratio | @sec:inap-ratios |
| $\varepsilon_0$ | the part of the clauses that is violated in the no instances of MAX-3SAT | @sec:inap-gaps |
| $\mathrm{Gap}_{c, s}(P)$ | the gap problem with the bounds $c$ and $s$ | @sec:inap-gaps |
| $\Gamma$, $\mathrm{val}(\Gamma)$ | a label cover instance and its value | @sec:inap-label-cover |
| $\Gamma^k$ | the game with $k$ questions at once | @sec:inap-label-cover |
| $\mathrm{sdp}(G)$ | the largest value of the vector program | @sec:inap-goemans-williamson |
| $\alpha$ | the ratio $0.878567\dots$ of the random plane | @sec:inap-goemans-williamson |
