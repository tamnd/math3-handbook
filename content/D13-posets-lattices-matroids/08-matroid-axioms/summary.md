---
title: Summary
---

- A matroid on a finite set $E$ is a family $\mathcal{I}$ of independent sets with three laws. The empty set is independent, subsets of independent sets are independent, and a smaller independent set can grow from a larger one (@def:mtd-matroid). Vectors over any field and the forests of a multigraph are matroids (@prop:mtd-vectors, @prop:mtd-graphs); the matchings of a graph are not (@ex:mtd-matchings-not).
- All bases have the same size, and two bases exchange elements in both directions (@prop:mtd-bases).
- The rank $r(A)$ is the size of a largest independent subset of $A$. It obeys $0 \le r(A) \le \lvert A \rvert$, it grows with $A$, and $r(A \cup B) + r(A \cap B) \le r(A) + r(B)$; these three laws define matroids again (@thm:mtd-rank). In a graph $r(A) = n - c(A)$ (@eq:mtd-graph-rank).
- Circuits are the minimal dependent sets. Their three laws, with the elimination law, define matroids again (@thm:mtd-circuits). A base with one more element contains exactly one circuit (@prop:mtd-fundamental), and the elimination can keep a chosen element (@prop:mtd-strong-elimination).
- The closure $\operatorname{cl}(A)$ holds the elements that do not raise the rank. It is a closure operator with the exchange law, and these laws define matroids again (@thm:mtd-closure). The closed sets are the flats; along each chain of flats that cannot be refined the rank goes up by one at each step, and the hyperplanes are the flats of rank $r(M) - 1$ (@def:mtd-flat, @prop:mtd-flats).
- The greedy algorithm finds a base of largest weight for each weight exactly when the family is a matroid (@thm:mtd-greedy). Kruskal's algorithm and the jobs with deadlines are two cases (@prop:mtd-jobs).
- The sets that a matching can cover in a family of sets are the independent sets of a matroid, the transversal matroid (@thm:mtd-transversal).
- The uniform matroids $U_{k,n}$, the Fano matroid $F_7$, its relative $F_7^-$ and the Vámos matroid $V_8$ are small examples; matroids of rank 3 are drawn as points and lines (@sec:mtd-small). $U_{2,4}$ is not representable over $\mathbb{F}_2$, and no vectors over any field give $V_8$ (@sec:mtd-small).
- Up to isomorphism there are $1, 2, 4, 8, 17$ matroids on $0, 1, 2, 3, 4$ elements, and $383172$ on nine (@sec:mtd-small).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{I}$ | the family of the independent sets of a matroid | @sec:mtd-independence |
| $M[A]$ | the matroid of the columns of a matrix $A$ | @sec:mtd-independence |
| $M(G)$ | the cycle matroid of a multigraph $G$, whose independent sets are the forests | @sec:mtd-independence |
| $M \vert X$ | the restriction of $M$ to a subset $X$ | @sec:mtd-rank |
| $r(A)$ | the rank of a set $A$, the size of a largest independent subset of $A$; $r(M) = r(E)$ is the rank of $M$ | @sec:mtd-rank |
| $C(e, I)$ | the unique circuit in $I \cup \{e\}$, for $I$ independent and $I \cup \{e\}$ dependent | @sec:mtd-circuits |
| $\operatorname{cl}(A)$ | the closure of $A$, the set of elements $e$ with $r(A \cup \{e\}) = r(A)$ | @sec:mtd-closure |
| $N_t(A)$ | the number of jobs in $A$ with deadline at most $t$ | @sec:mtd-greedy |
| $U_{k,n}$ | the uniform matroid of rank $k$ on $n$ elements | @sec:mtd-small |
| $F_7$ | the Fano matroid | @sec:mtd-small |
| $F_7^-$ | the non-Fano matroid, the Fano matroid without one line | @sec:mtd-small |
| $V_8$ | the Vámos matroid | @sec:mtd-small |
