---
title: Summary
---

- A relation from $A$ to $B$ is a subset $R$ of $A \times B$, and $a \mathrel{R} b$ means $(a, b) \in R$ (@def:relation). A relation on a finite set is a table of zeros and ones or a directed graph. The graph of a function is a relation with exactly one pair for each element of the domain. Each relation has an inverse $R^{-1}$.
- A relation on $A$ can be reflexive, symmetric, antisymmetric and transitive (@def:reflexive, @def:rel-symmetric, @def:antisymmetric, @def:transitive). You prove each property with arbitrary elements and disprove it with one counterexample.
- An equivalence relation is reflexive, symmetric and transitive (@def:equivalence-relation). Its classes $[a]$ are nonempty, and two classes are equal or disjoint; $[a] = [b]$ exactly when $a \sim b$ (@prop:class-equal-or-disjoint). Congruence modulo $n$ is the main example.
- A partition of $A$ is a set of nonempty, pairwise disjoint subsets whose union is $A$ (@def:partition). Equivalence relations and partitions are the same data (@thm:equivalence-partition).
- The quotient set $A/{\sim}$ is the set of the classes (@def:quotient-set). A rule on it is well defined when equivalent representatives give the same value, and then it is a function (@prop:well-defined-quotient-map). Addition and multiplication on $\mathbb{Z}_n$ are well defined, and the integers are the classes of pairs of natural numbers (@def:int-pair, @prop:int-from-pairs).
- A partial order is reflexive, antisymmetric and transitive (@def:partial-order), and a total order is a partial order in which any two elements are comparable (@def:total-order). A Hasse diagram draws a finite partial order by its covers.
- A greatest element is above everything; a maximal element has nothing above it. An upper bound of $S$ is above each element of $S$, and the least upper bound $\sup S$ is the least of the upper bounds (@def:least-upper-bound). It is unique when it exists (@prop:lub-unique), and in $\mathbb{Q}$ it can fail to exist.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $a \mathrel{R} b$ | $a$ is related to $b$ by the relation $R$ | @sec:relations-as-pairs |
| $R^{-1}$ | the inverse relation of $R$ | @sec:relations-as-pairs |
| $\Delta_A$ | the diagonal of $A$, the relation of equality | @sec:relations-as-pairs |
| $a \sim b$ | $a$ is equivalent to $b$ | @sec:equivalence-classes |
| $a \equiv b \pmod{n}$ | $a$ is congruent to $b$ modulo $n$ | @sec:equivalence-classes |
| $[a]$ | the equivalence class of $a$ | @sec:equivalence-classes |
| $A/{\sim}$ | the quotient set of $A$ by $\sim$ | @sec:quotient-sets |
| $\mathbb{Z}_n$ | the integers modulo $n$ | @sec:quotient-sets |
| $a \preceq b$ | $a$ is below $b$ in a partial order | @sec:orders-hasse |
| $a \prec b$ | $a \preceq b$ and $a \neq b$ | @sec:orders-hasse |
| $\sup S$ | the least upper bound of $S$ | @sec:upper-bounds |
| $\inf S$ | the greatest lower bound of $S$ | @sec:upper-bounds |
