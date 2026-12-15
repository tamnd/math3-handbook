---
title: Counting principles
---

You have three shirts and two pairs of trousers. How many outfits can you make? Draw the choices as a tree, as in @fig:product-tree. The first step picks a shirt, so three branches leave the root. The second step picks the trousers, so two branches leave each shirt. Each outfit is one path from the root to a leaf, and the leaves come in three groups of two. So there are $3 \cdot 2 = 6$ outfits, and you know it without listing them.

::: figure fig:product-tree {fig=d1-product-tree width=0.8}
The tree of choices for an outfit: three shirts, then two pairs of trousers. Each path from the root to a leaf is one outfit. Each shirt has the same number of branches, so the six leaves come in three equal groups.
:::

This chapter turns that picture into rules that you can trust. Counting starts with a bijection: to say that a set has 12 elements is to pair its elements with the numbers 1 to 12. From this one idea come the sum rule for sets with no common element and the product rule for choices made one after another. With them you count functions, subsets and words, the objects that the rest of the volume counts again and again. The last two sections give two methods of proof that you will use in every chapter of this part. The first is a bijection that moves the count from a hard set to an easy one. The second is double counting, which counts one set in two ways and sets the two answers equal. The handshake count at the end is the first theorem about graphs, ahead of Chapter 9.

## Goals

After this chapter you can:

- count a set by a bijection with $\{1, \dots, n\}$, and avoid the error of one in a count of consecutive numbers;
- split a count into cases and add the cases with the sum rule;
- count lists of choices with the product rule, and check that the number of choices at each step does not depend on the earlier choices;
- count the functions between two finite sets, the subsets of a set and the words over an alphabet, and list them with a program;
- prove that two sets have the same size by a bijection, and prove an identity by counting one set in two ways;
- use the handshake count to decide whether a party, a network or a polyhedron with given counts can exist.

## Prerequisites

You need the sets of F1 Chapter 4: unions, [[disjoint]] sets, the [[cartesian-product|Cartesian product]] and the [[power-set|power set]]. From F1 Chapter 5 you need [[function|functions]], and above all [[bijective]] functions and their inverses, and [[sequence|sequences]] as functions on $\{1, \dots, n\}$. From F1 Chapter 6 you need [[relation|relations]] as subsets of $A \times B$. You also need proof by induction on $n$, which F1 Chapter 7 treats in full. No calculus is used in this chapter.
