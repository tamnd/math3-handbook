---
title: Open sets as axioms
---

::: definition def:tsp-topology (Topology)
Let $X$ be a set. A **topology** on $X$ is a family $\mathcal{T}$ of subsets of $X$ with three properties.

1. $\varnothing \in \mathcal{T}$ and $X \in \mathcal{T}$.
2. The union of any family of members of $\mathcal{T}$ is in $\mathcal{T}$.
3. The intersection of two members of $\mathcal{T}$ is in $\mathcal{T}$.

A **topological space** is a pair $(X, \mathcal{T})$, and the members of $\mathcal{T}$ are its **open sets**.
:::

::: lean def:tsp-topology
:::

By induction, property 3 gives the intersection of finitely many open sets. We write $X$ for the space when the topology is clear. By @thm:mtop-open-set-algebra the open sets of a metric space form a topology, the topology of the metric. In $\mathbb{R}$ this is the standard topology. Property 3 does not extend to infinite families: in $\mathbb{R}$ the intersection of the open intervals $(-1/n, 1/n)$ is $\{0\}$, which is not open.

::: example ex:tsp-five (Five topologies)
Let $X$ be a set.

1. The power set of $X$ is a topology, the **discrete topology**. Each set is open.
2. The family $\{\varnothing, X\}$ is a topology, the **indiscrete topology**.
3. The **cofinite topology** has as open sets $\varnothing$ and the sets $U$ with $X \setminus U$ finite.
4. The **cocountable topology** has as open sets $\varnothing$ and the sets $U$ with $X \setminus U$ countable.
5. On $X = \{0, 1\}$ the family $\{\varnothing, \{1\}, X\}$ is a topology. This space is the **Sierpiński space**.
:::

Parts 1, 2 and 5 are direct checks. For part 3, let $U_i$ be open with complements $F_i$. By De Morgan (@prop:sets-de-morgan-families), the complement of the union of the $U_i$ is the intersection of the $F_i$. If some $U_i$ is not empty, this intersection lies in the finite set $F_i$. The complement of $U_1 \cap U_2$ is $F_1 \cup F_2$, which is finite. Part 4 has the same proof, since a union of two countable sets is countable.

On a finite set the cofinite topology is discrete. On an infinite set two nonempty open sets $U$ and $V$ of the cofinite topology always meet: $U \cap V$ has a finite complement, so it is infinite.

On the set $\{a, b, c\}$ there are $2^8 = 256$ families of subsets, and 29 of them are topologies. @fig:tsp-opening shows them up to a change of names. @sec:tsp-bases counts the topologies on larger finite sets with a program.

## Metrizable spaces

A topological space $(X, \mathcal{T})$ is metrizable when some metric on $X$ has $\mathcal{T}$ as its family of open sets. The discrete topology is metrizable: in the discrete metric each ball $B(x, 1)$ is $\{x\}$, so each set is a union of balls. Many topologies are not metrizable.

::: example ex:tsp-not-metrizable (A topology that comes from no metric)
Let $X = \{a, b\}$ with the indiscrete topology. Let $d$ be a metric on $X$ and $r = d(a, b) > 0$. Then $B(a, r) = \{a\}$ is open for $d$, but $\{a\}$ is not open in the indiscrete topology. So no metric gives this topology.
:::

The same idea works whenever two points cannot be put in disjoint open sets. In a metric space the balls $B(x, r/2)$ and $B(y, r/2)$ with $r = d(x, y)$ are disjoint. So the Sierpiński space and the cofinite topology on an infinite set are not metrizable. Chapter 6 studies this property of separation.

::: check chk:tsp-axioms
1. Is $\{\varnothing, \{a\}, \{b\}, \{a, b, c\}\}$ a topology on $\{a, b, c\}$?
2. In the cofinite topology on $\mathbb{N}$, is the set of even numbers open?
3. Show that the Sierpiński space is not metrizable.
:::
