---
title: Families of sets
---

A *family* is a set whose members are sets. We write $[n] = \{1, 2, \dots, n\}$, and $\mathcal{P}([n])$ is the family of all $2^n$ subsets of $[n]$. A *$k$-set* is a set with $k$ elements, and $\binom{[n]}{k}$ is the family of all $k$-sets in $[n]$. It has $\binom{n}{k}$ members, and we call it a *level* of $\mathcal{P}([n])$. All families in this chapter are finite, and so are their members.

## Three questions with small numbers

**No set contains another.** Take the subsets of $[4]$. The six pairs show that a family without inclusions can have 6 members. To see that 7 are too many, build up the set $[4]$ one element at a time. There are $4! = 24$ orders to do this. Each order passes through five sets, from $\emptyset$ to $[4]$, and each of them contains the one before.

How many orders pass through a given set? A pair appears in $2! \cdot 2! = 4$ orders, a set with one or three elements in $1! \cdot 3! = 6$, and the two sets $\emptyset$ and $[4]$ in all 24. So each set uses at least 4 orders. If no set of the family contains another one, no order passes through two of them. So there are at most $24/4 = 6$ sets.

**Every two sets meet.** Now take pairs from $[4]$ such that every two chosen pairs have a common element. The six pairs form three couples of disjoint pairs: $12$ and $34$, $13$ and $24$, $14$ and $23$. We can take at most one pair from each couple, so at most 3. Two different families reach 3: the pairs $12, 13, 14$ with the common element 1, and the triangle $12, 13, 23$. For pairs from $[n]$ with $n \ge 5$ the first family grows to $n - 1$ pairs, and the triangle stays at 3.

**A small shadow.** Take $m$ triples of positive integers, and mark all pairs that lie in at least one of them. The marked pairs are the *shadow* of the triples. Four triples have at least 6 pairs in the shadow, and the four triples of $[4]$ have no more than these 6. A fifth triple must contain a new element, and with it two new pairs. So these five triples have 8 pairs in the shadow. Are there five triples with fewer?

::: example ex:sset-five-triples (Five triples have at least eight pairs)
Suppose that five triples have at most 7 pairs in their shadow. The marked pairs form a graph with at most 7 edges, and each triple is a triangle in it. Four vertices have only 4 triples, so the triples use at least 5 vertices. Each of these vertices lies in a triangle, so its degree is at least 2. The sum of the degrees is at most 14, and $14 < 5 \cdot 3$. So some vertex $v$ has degree exactly 2.

The vertex $v$ lies in only one triangle. Remove it. At most $7 - 2 = 5$ edges are left, and at least 4 triangles. But two triangles with at most 5 edges share an edge, so they are two halves of a 4-cycle with a diagonal. This graph has 5 edges and no third triangle. So 5 edges make at most 2 triangles, a contradiction. The smallest shadow of five triples has 8 pairs.
:::

An argument of this kind gets longer with each new number. @sec:sset-kruskal-katona gives the answer for every number of triples at once, and it is 8 for five triples.

## What the chapter does

@sec:sset-sperner turns the count of the 24 orders into an inequality for all $n$. @sec:sset-symmetric-chains gives a partition into chains, which is a stronger tool. It solves a problem about sums of vectors. @sec:sset-intersecting and @sec:sset-hilton-milner treat families in which every two sets meet. @sec:sset-shadows and @sec:sset-kruskal-katona find the smallest shadows. @sec:sset-traces looks at the traces of a family on smaller sets, and at sets of vertices of the cube. @sec:sset-computing lists sets with a computer.

There are links between the questions. The bound on shadows gives a second proof of the bound for families in which every two sets meet. The down-shifts in @sec:sset-traces are a variant of the shifts in @sec:sset-intersecting. The word *extremal* always has the same meaning: we want the largest size under a rule, and then the families that reach it.

::: check chk:sset-opening
1. How many subsets does $[5]$ have, and how many of them are in each level?
2. Count the $5!$ orders that pass through a given set of size $j$ in $[5]$. For which $j$ is the number smallest, and what does this give for families without inclusions?
3. For $n = 4$, are the family $12, 13, 14$ and the triangle $12, 13, 23$ the only types of families of 3 pairs in which every two pairs meet?
:::
