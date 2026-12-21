---
title: Representations of the symmetric group
---

Chapter 4 found the five irreducible characters of $S_4$ and named them $1$, $\operatorname{sgn}$, $\chi_2$, $\chi_3$ and $\chi_3'$ (@sec:ctab-opening). These names only record the order in which we found the characters. The group $S_{10}$ has $42$ irreducible characters, and names of this kind do not help there. Is there a rule that gives each irreducible character of $S_n$ a name, and a way to compute it from the name? The classes of $S_n$ match the partitions of $n$, so the number of irreducible characters is the number of partitions. @fig:symr-opening shows the five partitions of $4$ as rows of boxes, each with its class of $S_4$. This chapter attaches one irreducible character to each partition.

::: figure fig:symr-opening {fig=a8-symr-opening width=0.95}
The five partitions of $4$ as Young diagrams, each above a permutation of that cycle type and the size of its class in $S_4$. The diagram $(4)$ stands for the $4$-cycles, and the diagram $(1, 1, 1, 1)$ stands for the identity. The chapter attaches to each diagram an irreducible character of $S_4$.
:::

The tool is a permutation module $M^\lambda$ for each partition $\lambda$. The group $S_n$ acts on the ways to split $\{1, \dots, n\}$ into rows of the sizes $\lambda_1, \lambda_2, \dots$, and $M^\lambda$ is the permutation representation of this action. Its character $\xi^\lambda$ is easy to compute, but it is not irreducible. The Mackey formula of Chapter 6 shows that $\xi^\lambda$ and $\varepsilon\xi^{\lambda'}$ have exactly one irreducible character in common, where $\varepsilon$ is the sign and $\lambda'$ is the conjugate partition. We call it $\chi^\lambda$. A partial order on partitions, the dominance order, controls the other constituents of $\xi^\lambda$. So the Gram-Schmidt process turns the $\xi^\lambda$ into the table of $S_n$. The last section restricts the $\chi^\lambda$ to $A_n$. Chapter 9 builds a module for each $\chi^\lambda$ and computes its degree. A Go package lists the classes, computes the $\xi^\lambda$, and finds the tables of $S_5$ and $S_6$.

## Goals

After this chapter you can:

- count the classes of $S_n$ and compute the order $z_\lambda$ of a centralizer;
- draw Young diagrams, find conjugate partitions, and compare partitions in the dominance order;
- build the Young permutation module $M^\lambda$ and compute its character by counting fixed tabloids;
- prove that $\xi^\lambda$ and $\varepsilon\xi^{\lambda'}$ share exactly one irreducible character $\chi^\lambda$, and that these are all the irreducible characters of $S_n$;
- compute the table of $S_n$ for small $n$ by the Gram-Schmidt process;
- restrict the irreducible characters of $S_n$ to $A_n$.

## Prerequisites

From A3 you need the cycle type of a permutation (@def:alt-cycle-type), conjugacy in $S_n$ (@thm:alt-conjugacy), the sizes of the classes (@prop:alt-class-size) and the classes that split in $A_n$ (@prop:alt-class-split). From Chapter 1 you need the sign representation (@prop:rgal-sign-standard). From Chapter 3 you need the inner product of characters (@def:chor-inner-product), the orthogonality relations (@thm:chor-orthogonality), the test $\langle \chi, \chi \rangle = 1$ (@thm:chor-irreducibility) and the count of irreducible characters (@cor:chor-sum-squares). From Chapter 5 you need induced characters (@thm:indr-induced-character), Frobenius reciprocity (@thm:indr-frobenius-reciprocity), the trivial character induced (@prop:indr-induced-perm), the product formula (@prop:indr-push-pull) and doubly transitive actions (@thm:indr-doubly-transitive). From Chapter 6 you need double cosets (@def:mck-double-coset), the intertwining numbers (@cor:mck-intertwining) and the restriction to a subgroup of index $2$ (@cor:mck-index-two). From D1 you need partitions of an integer and conjugate partitions.
