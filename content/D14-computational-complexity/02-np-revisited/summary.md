---
title: Summary
---

- Let $T$ be time-constructible and let $N$ decide $A$ in nondeterministic time $c \, T$. For each $x$ of length $n$ there is a formula $\varphi_x$ in conjunctive normal form with $O(T(n) \log T(n))$ clauses of at most three literals (@thm:npcr-short-cook-levin). Its satisfying assignments correspond one to one to the accepting paths of $N$ on $x$. It consists of a formula $\Phi_n$, which depends only on $n$, and of $n$ clauses with one literal that fix $x$. If $\operatorname{bin}(T(n))$ can be computed from $\operatorname{bin}(n)$ in time polynomial in $\log T(n)$, then the $j$-th clause of $\Phi_n$ can be computed from $\operatorname{bin}(n)$ and $\operatorname{bin}(j)$ in such a time.
- $\mathrm{E} = \mathrm{NE}$ if and only if each tally set in $\mathrm{NP}$ is in $\mathrm{P}$ (@thm:npcr-tally).
- If $\mathrm{P} \neq \mathrm{NP}$, some set in $\mathrm{NP}$ is neither in $\mathrm{P}$ nor NP-complete (@thm:npcr-ladner).
- Two paddable sets that reduce to each other are isomorphic in polynomial time (@thm:npcr-berman-hartmanis). $\mathrm{SAT}$, $\mathrm{3SAT}$ and $\mathrm{CLIQUE}$ are paddable (@prop:npcr-sat-paddable).
- If $\mathrm{P} \neq \mathrm{NP}$, no sparse set is NP-hard (@thm:npcr-mahaney).
- One machine finds a satisfying assignment of each satisfiable $\varphi$ in at most $c_A (t \log t + q(|\varphi|))$ steps, if a machine $A$ finds one in $t \geq 2$ steps (@thm:npcr-levin-search). Here $q$ is a fixed polynomial, and the constant $c_A$ depends only on $A$.
- $\mathrm{FACTOR} \in \mathrm{NP} \cap \mathrm{coNP}$ (@prop:npcr-factoring). If a problem in $\mathrm{TFNP}$ is NP-hard, then $\mathrm{NP} = \mathrm{coNP}$ (@prop:npcr-tfnp).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathrm{SAT}$, $\mathrm{3SAT}$ | the codes of the satisfiable formulas in conjunctive normal form, and of those with three literals per clause | @sec:npcr-opening |
| $\Phi_n$, $\varphi_x$ | the formula for all inputs of length $n$, and the formula for the input $x$ | @sec:npcr-short |
| $U_A$ | the tally set for $A$ | @sec:npcr-tally |
| $H(n)$, $S$ | the slowly growing function and the set in the proof of Ladner's theorem | @sec:npcr-ladner |
| $\mathrm{pad}$, $\mathrm{dec}$ | the padding function of a set and its decoder | @sec:npcr-isomorphism |
| $\mathrm{Left}$, $a^*$ | the left set of $\mathrm{SAT}$, and the leftmost satisfying assignment | @sec:npcr-sparse |
| $\mathrm{FACTOR}$ | the pairs $\langle N, d \rangle$ for which $N$ has a divisor $e$ with $1 < e \leq d$ | @sec:npcr-tfnp |
| $\mathrm{TFNP}$ | the search problems that always have a solution of polynomial length, which can be checked in polynomial time | @sec:npcr-tfnp |
| $\mathrm{PPAD}$ | the search problems that reduce to this one: given a start of a path in a directed graph with at most one edge in and one edge out at each vertex, find another end | @sec:npcr-tfnp |
