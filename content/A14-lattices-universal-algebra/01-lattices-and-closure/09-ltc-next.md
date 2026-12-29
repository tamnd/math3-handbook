---
title: Where lattices come from
---

This chapter met lattices in four places: as families of closed sets, as ordered sets with joins and meets, as algebras with two operations, and as the sets of fixed points of order-preserving maps. This section says where these ideas lead, in mathematics, in computing and in Lean.

## Fixed points in computing

Least fixed points describe what a program can reach. Let $S$ be a finite set of states, let $s_0 \in S$ be a start state, and let $s \to t$ mean that the program can go from $s$ to $t$ in one step. On $\mathcal{P}(S)$ define
$$ F(X) = \{s_0\} \cup \{t \in S : s \to t \text{ for some } s \in X\} . $$ {#eq:ltc-reach}
The map $F$ is order-preserving. Let $\mathrm{Reach}$ be the set of the states that a run from $s_0$ can reach in finitely many steps. Then $F(\mathrm{Reach}) = \mathrm{Reach}$, since a state is reachable if and only if it is $s_0$ or one step after a reachable state. If $F(X) \subseteq X$, then $s_0 \in X$, and $X$ contains each state one step after a state of $X$. By induction on the number of steps, $X$ contains each reachable state. So $\mathrm{Reach} \subseteq \bigwedge \{X : F(X) \subseteq X\}$, and by @thm:ltc-knaster-tarski the set $\mathrm{Reach}$ is the least fixed point of $F$. The Kleene chain $\varnothing \subseteq F(\varnothing) \subseteq F^2(\varnothing) \subseteq \cdots$ of @eq:ltc-kleene adds the states one step further out each time. It is the search for reachable states in order of distance.

Greatest fixed points describe runs that never stop. Let $G(X) = \{s \in S : s \to t \text{ for some } t \in X\}$. If $X \subseteq G(X)$, then from each state of $X$ there is a step to a state of $X$, so a run can stay in $X$ for ever. Conversely, the set $I$ of the states that start an infinite run satisfies $I \subseteq G(I)$. So $I$ is the largest set with $X \subseteq G(X)$, and by the dual of @thm:ltc-knaster-tarski it is the greatest fixed point of $G$. Program checkers compute such sets by the iteration of @eq:ltc-kleene and its dual.

## Continuous lattices and domains

An algebraic lattice is a complete lattice in which each element is a join of compact elements, and a compact element is reached by finite means. Dana Scott defined a wider class, the continuous lattices, in 1972 [@scott1972]. These lattices and the related ordered sets called domains became a tool for the meaning of programs. In this theory a program denotes an element of a complete lattice or of a related ordered set, a domain, and a recursive definition denotes the least fixed point of an order-preserving map. This book does not go further into domain theory.

## Lattices in Lean

Mathlib has most of the objects of this chapter. A complete lattice is a type with the class `CompleteLattice`. An order-preserving map, with the proof that it preserves order, is a term of the structure `OrderHom`. `OrderHom.lfp` and `OrderHom.gfp` give the least and the greatest fixed point of a map of a complete lattice to itself. The instance `fixedPoints.completeLattice` says that the fixed points form a complete lattice, as part 3 of @thm:ltc-knaster-tarski does. The structure `ClosureOperator`, the predicate `IsCompactElement`, the class `IsCompactlyGenerated` and the type `DedekindCut` cover @sec:ltc-closure-operators, @sec:ltc-algebraic and @sec:ltc-polarities. @exr:ltc-lean-lfp asks you to state the least fixed point property in Lean.

## The next chapter

The lattices of this chapter differ in the laws that they satisfy. In the lattice of the subsets of a set, $x \wedge (y \vee z) = (x \wedge y) \vee (x \wedge z)$ for all $x, y, z$. In the lattice of the closed sets of @ex:ltc-three-points, this law fails: take $x = \{1\}$, $y = \{2\}$ and $z = \{3\}$. Then $x \wedge (y \vee z) = \{1\}$, but $(x \wedge y) \vee (x \wedge z) = \varnothing$. Chapter 2 asks which laws hold in which lattices, and it finds two small lattices that decide the question.

::: check chk:ltc-next

1. Let $S = \{a, b, c, d\}$ with start state $a$ and steps $a \to b$, $b \to a$ and $c \to d$. Compute the Kleene chain of the map $F$ of @eq:ltc-reach, and find its least fixed point.
2. For the same steps, find the greatest fixed point of the map $G$.
3. In the lattice of the closed sets of @ex:ltc-three-points, compute $\{1\} \vee (\{2\} \wedge \{3\})$ and $(\{1\} \vee \{2\}) \wedge (\{1\} \vee \{3\})$.
:::
