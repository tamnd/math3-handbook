---
title: Summary
---

- The Kuratowski pair is $(a, b) = \{\{a\}, \{a, b\}\}$ (@def:zrel-kuratowski-pair). It satisfies $(a, b) = (c, d)$ if and only if $a = c$ and $b = d$ (@thm:zrel-pair). The coordinates come back from the set: $\bigcap p = \{a\}$, and $\bigcup p = \{a, b\}$.
- The product $A \times B$ is a set, cut out of $\mathcal{P}(\mathcal{P}(A \cup B))$ by separation (@prop:zrel-product-set, @def:zrel-product). A relation is a set of pairs. Its domain and range are in $\bigcup \bigcup R$, and its inverse, compositions, restrictions and images are sets.
- A function is a relation in which each element of the domain has exactly one value (@def:zrel-function). The functions from $A$ to $B$ form the set $B^A \subseteq \mathcal{P}(A \times B)$ (@prop:zrel-functions-set). Families, their unions and their products are sets.
- The successor is $S(x) = x \cup \{x\}$ (@def:zrel-successor), and a set is transitive when its elements are subsets of it (@def:zrel-transitive). The von Neumann naturals are $0 = \emptyset$, $1 = \{0\}$, $2 = \{0, 1\}$, and $\omega$ is the least inductive set (@def:zrel-omega). Each natural and $\omega$ are transitive (@prop:zrel-nat-transitive).
- Induction on $\omega$ follows from the definition of $\omega$ (@thm:zrel-omega-induction). $(\omega, 0, s)$ is a Peano system (@thm:zrel-omega-peano), and the recursion theorem holds in ZF (@thm:zrel-recursion), with replacement when the values do not lie in a given set.
- Addition and multiplication on $\omega$ are defined by recursion, and the rules of F1 hold. The order is membership: $m < n$ if and only if $m \in n$, and then $m \subsetneq n$ (@prop:zrel-order-membership). Each nonempty set of naturals has a least element (@prop:zrel-omega-well-ordered).
- $\mathbb{Z}$ and $\mathbb{Q}$ are quotients of sets of pairs, and $\mathbb{R}$ is the set of cuts in $\mathcal{P}(\mathbb{Q})$. Each number system is a set of ZF, and each contains a copy of the one before it.
- @alg:zrel-pair and @alg:zrel-nat compute the Ackermann codes of pairs and of naturals. The code of $S(n)$ is $c(n) + 2^{c(n)}$.
- In Mathlib, `ZFSet.pair` is the Kuratowski pair, `ZFSet.prod` and `ZFSet.funs` are $A \times B$ and $B^A$, and `Ordinal.toZFSet` sends each natural to its von Neumann set.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $(a, b)$ | the Kuratowski pair $\{\{a\}, \{a, b\}\}$ | @sec:zrel-pairs |
| $A \times B$ | the set of pairs $(a, b)$ with $a \in A$ and $b \in B$ | @sec:zrel-relations |
| $\operatorname{dom} R$ | the domain of the relation $R$ | @sec:zrel-relations |
| $\operatorname{ran} R$ | the range of the relation $R$ | @sec:zrel-relations |
| $R^{-1}$ | the inverse of the relation $R$ | @sec:zrel-relations |
| $S \circ R$ | the composition of the relations $R$ and $S$ | @sec:zrel-relations |
| $R \restriction C$ | the restriction of $R$ to the set $C$ | @sec:zrel-relations |
| $R[C]$ | the image of the set $C$ under $R$ | @sec:zrel-relations |
| $A/E$ | the set of the classes of the equivalence relation $E$ on $A$ | @sec:zrel-relations |
| $B^A$ | the set of functions from $A$ to $B$ | @sec:zrel-functions |
| $\prod_{i \in I} A_i$ | the product of the family $(A_i)_{i \in I}$ | @sec:zrel-functions |
| $S(x)$ | the successor $x \cup \{x\}$ | @sec:zrel-von-neumann |
| $\omega$ | the least inductive set, the set of the natural numbers of ZF | @sec:zrel-von-neumann |
| $s$ | the successor function $n \mapsto S(n)$ on $\omega$ | @sec:zrel-recursion |
