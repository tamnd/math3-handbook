---
title: Free groups and presentations
---

Take two letters $a$ and $b$, and multiply them with no rules at all except $a a^{-1} = a^{-1} a = e$ and $b b^{-1} = b^{-1} b = e$. The products $ab$ and $ba$ are different, $a^2 b$ and $b a^2$ are different, and no word equals $e$ unless it cancels down to nothing. The Cayley graph of this group is a tree: from each element, four edges lead to four new elements, and no walk comes back without retracing its steps. @fig:pres-opening draws the first five levels of the tree.

::: figure fig:pres-opening {fig=a3-pres-opening width=0.6}
The Cayley graph of the free group on $a$ and $b$. Horizontal edges are labelled $a$, vertical edges $b$, and the step halves at each level so that the branches do not meet. There are $4 \cdot 3^{n-1}$ elements at distance $n$ from $e$.
:::

This group is the free group $F_2$. Every group with two generators is a quotient of it, and you get a particular group by adding rules such as $a^n = e$ or $ab = ba$. A list of generators and rules is a presentation, and it is the shortest way to write down most groups. This chapter builds the free groups, defines presentations, and finds the order of a presented group by the method of Todd and Coxeter. We prove that the subgroups of a free group are free, and we end with a limit: no algorithm decides equality of words in every presented group.

## Goals

After this chapter you can:

- reduce a word in letters and their inverses, and explain why the result does not depend on the order of the cancellations;
- describe the free group on a set by its reduced words and by its universal property;
- read a presentation, prove that a given group has a given presentation, and find presentations of $D_n$, $\mathbb{Z}^2$ and $Q_8$;
- run coset enumeration by hand on a small presentation, and by program on a larger one;
- find free generators of a subgroup of finite index in a free group from its Schreier graph, and compute its rank;
- state what is known about the word problem, and read the presentation of the braid group on three strands.

## Prerequisites

From Chapter 2 you need [[subgroup-generated|generated subgroups]] and words in generators (@prop:cos-words), [[cayley-graph|Cayley graphs]] (@def:cos-cayley-graph) and the quaternion group (@def:cos-quaternion). From Chapter 3 you need [[normal-subgroup|normal subgroups]], quotients and the maps out of a quotient (@prop:hom-universal, @thm:hom-first-isomorphism), and the abelianization (@prop:hom-abelianization). From Chapter 4 you need [[group-action|actions]] and the orbit-stabilizer theorem (@thm:act-orbit-stabilizer). From Chapter 8 you need free abelian groups and their rank (@def:fab-free-abelian, @thm:fab-rank-invariant).
