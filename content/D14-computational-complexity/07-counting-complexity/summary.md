---
title: Summary
---

- The permanent of a matrix is the sum of the weights of the cycle covers of its graph (@prop:shrp-covers). For entries $0$ and $1$ it is the number of perfect matchings of a bipartite graph.
- $\mathrm{\#3SAT}$ and $\mathrm{\#SAT}$ are #P-complete, with parsimonious reductions to $\mathrm{\#3SAT}$ (@thm:shrp-sharp-sat).
- For a 3-CNF $\varphi$ with $m \geq 1$ clauses and $s$ satisfying assignments one can compute in polynomial time a matrix $M_\varphi$ with $\operatorname{perm} M_\varphi = 4^{3m} s$ (@thm:shrp-valiant). The permanent for entries $0$ and $1$ is #P-complete (@thm:shrp-zero-one).
- Let $p > n + 1$ be a prime, and let $\beta$ be the permanent on all but the fraction $\delta$ of the $n \times n$ matrices over $\mathbb{F}_p$. Then $n + 1$ values of $\beta$ give $\operatorname{perm} A$ for each $A$ with probability at least $1 - (n + 1) \delta$ (@thm:shrp-lipton).
- A probabilistic machine turns each satisfiable 3-CNF with $n$ variables into one with exactly one satisfying assignment, with probability at least $\frac{1}{8n}$. It turns each other 3-CNF into one that is not satisfiable (@thm:shrp-valiant-vazirani).
- $\mathrm{PH} \subseteq \mathrm{BPP}^{\mathrm{\oplus P}}$ (@thm:shrp-ph-parity) and $\mathrm{PH} \subseteq \mathrm{P}^{\mathrm{\#P}}$ with one question (@thm:shrp-toda). If $\mathrm{P}^{\mathrm{\#P}} \subseteq \mathrm{PH}$, then $\mathrm{PH} = \Sigma_k^p$ for some $k$ (@cor:shrp-above).
- With an oracle in $\mathrm{NP}$ a probabilistic machine finds each $f \in \mathrm{\#P}$ up to the factors $1 \pm \frac{1}{p(n)}$, with probability at least $1 - 2^{-n}$ (@thm:shrp-stockmeyer).
- If $\mathrm{\#SAT}$ has a fully polynomial randomized approximation scheme, then $\mathrm{NP} = \mathrm{RP}$ (@prop:shrp-no-scheme). The count for a disjunctive normal form has one (@thm:shrp-karp-luby), and so does the permanent for entries $0$ and $1$ (@thm:shrp-permanent-scheme, stated).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{perm} M$ | the permanent of the matrix $M$ | @sec:shrp-opening |
| $\mathrm{\#P}$ | the functions that count certificates of polynomial length | @sec:shrp-class |
| $\mathrm{\#SAT}$, $\mathrm{\#3SAT}$ | the number of satisfying assignments of a CNF, of a 3-CNF | @sec:shrp-class |
| $\mathrm{P}^{\mathrm{\#P}}$ | the sets that a machine decides in polynomial time with an oracle for a function in $\mathrm{\#P}$ | @sec:shrp-class |
| $M_\varphi$ | Valiant's matrix for the formula $\varphi$ | @sec:shrp-valiant |
| $X(O; I)$ | the matrix $X$ without the rows in $O$ and the columns in $I$ | @sec:shrp-valiant |
| $\mathrm{\oplus P}$ | the sets with an $f \in \mathrm{\#P}$ that is odd exactly on them | @sec:shrp-parity |
| $\mathrm{BPP}^{\mathrm{\oplus P}}$ | the sets that a machine with coins decides in polynomial time with an oracle in $\mathrm{\oplus P}$ and an error of at most $\frac13$ | @sec:shrp-parity |
| $g^{(i)}$ | the polynomial $g(t) = 4t^3 + 3t^4$, applied $i$ times | @sec:shrp-toda |
