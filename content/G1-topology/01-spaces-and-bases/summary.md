---
title: Summary
---

- A topology on $X$ is a family of sets, the open sets, that contains $\varnothing$ and $X$ and is closed under unions and finite intersections (@def:tsp-topology). The open sets of a metric space form a topology. The discrete, indiscrete, cofinite and cocountable topologies and the Sierpiński space are other examples, and many of them come from no metric.
- A set is closed when its complement is open. The closure is the smallest closed set around a set, the interior the largest open set inside it, and the boundary their difference. A point is in the closure exactly when each open set about it meets the set (@prop:tsp-closure-limit-points).
- The closure is a Kuratowski closure operator, and each such operator comes from exactly one topology (@thm:tsp-closure-axioms). Closure and complement give at most 14 sets from one set (@thm:tsp-fourteen).
- A set is open exactly when it is a neighbourhood of each of its points. Limits of sequences need not be unique, and in the cocountable topology sequences do not find the closure (@prop:tsp-cocountable-sequences).
- A basis generates a topology whose open sets are the unions of basis sets (@thm:tsp-basis-criterion). Bases compare topologies (@prop:tsp-finer-bases): the Sorgenfrey line is strictly finer than $\mathbb{R}$.
- A finite topology is fixed by the smallest open sets $U_x$. A program counts 209 527 topologies on six points (@alg:tsp-count).
- Each family of sets is a subbasis of a topology (@prop:tsp-subbasis-generates). The open rays of a total order give the order topology, as on $\mathbb{R}$, on the ordered square and on $[0, \omega_1)$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{T}$ | a topology on a set $X$, the family of its open sets | @sec:tsp-axioms |
| $\overline{A}$ | the closure of a set $A$ of a topological space | @sec:tsp-closed |
| $\operatorname{int} A$ | the interior of a set $A$ of a topological space | @sec:tsp-closed |
| $\partial A$ | the boundary of a set $A$ of a topological space | @sec:tsp-closed |
| $\mathbb{R}_{\ell}$ | the Sorgenfrey line, the real line with the half-open intervals $[a, b)$ as a basis | @sec:tsp-bases |
