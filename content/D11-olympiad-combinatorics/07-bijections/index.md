---
title: Bijections and combinatorial identities
---

Cut a hexagon into four triangles by three diagonals that do not cross, as on the left of @fig:bij-opening. Put a dot in each triangle and join the dots of two triangles that share a side. The triangle on the bottom side is a root, and each triangle has at most two neighbours above it, one across its left side and one across its right side. So the dots form a binary tree, drawn again in the middle. On the right is the Dyck path of the same tree, from D1 Chapter 7. Each of the three objects gives the other two back, so the three families have the same size.

::: figure fig:bij-opening {fig=d11-bij-opening}
One object in three forms. Left: a triangulation of a hexagon with the corners 0 to 5, and the dual tree of its triangles, with the root in the triangle on the base. Middle: the same binary tree with four nodes. Right: its Dyck path $UUDUDDUD$, made by the rule $w(T) = U \, w(L) \, D \, w(R)$.
:::

A bijection proves that two sets have the same size, and it often explains why. In an olympiad problem the bijection is rarely given. You have to find it, and the search has a few standard moves. Cut an object at a natural place, as the first return of a path. Rotate it and pick the one good rotation. Pair objects of opposite sign, so that the pairs cancel. Or send many objects to one, and count how many go to each.

Section 1 recalls the bijective proof and solves the lamps of IMO 2008 with a map that is $2^{k-n}$ to 1. Section 2 links the Catalan families directly and proves the cycle lemma, which counts the good rotations of a sequence. Section 3 turns alternating sums into counts with involutions, and gives two proofs about derangements. Section 4 proves Glaisher's theorem on partitions and Franklin's proof of Euler's pentagonal theorem. Section 5 uses maps that are not bijections: an injection for the permutations of IMO 1989, and a shift for the subsets of IMO 1995.

## Goals

After this chapter you can:

- prove that two sets have the same size by a bijection, and find the inverse map to check it;
- count with a map that is $k$ to 1, as in the lamps of IMO 2008, Problem 5;
- pass between Dyck paths, binary trees, bracketings and triangulations, and count the good rotations of a sequence by the cycle lemma;
- evaluate an alternating sum by an involution that pairs objects of opposite sign, and count derangements in this way;
- prove partition identities by Glaisher's map and by Franklin's move on Ferrers diagrams;
- prove an inequality by an injection, and divide a set into orbits of a shift, as in IMO 1989, Problem 6 and IMO 1995, Problem 6.

## Prerequisites

You need the [[bijective-proof|bijective proof]] and [[double-counting|double counting]] of D1 Chapter 1, and the [[binomial-coefficient|binomial coefficients]] of F1 Chapter 7. Section 2 uses the [[catalan-number|Catalan numbers]], [[lattice-path|lattice paths]] and the [[ballot-problem|ballot problem]] of D1 Chapters 3 and 7, and the cycle lemma for the sum 1 from Chapter 5. Section 3 uses [[permutation|permutations]], [[derangement|derangements]] and [[inclusion-exclusion|inclusion and exclusion]] from D1 Chapters 2 and 5. Section 4 uses [[integer-partition|integer partitions]] and the [[conjugate-partition|conjugate partition]] from D1 Chapters 7 and 8.
