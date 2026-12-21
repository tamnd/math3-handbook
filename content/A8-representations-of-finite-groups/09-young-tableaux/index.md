---
title: Young tableaux and Specht modules
---

Chapter 8 found one irreducible character $\chi^\lambda$ of $S_n$ for each partition $\lambda$ of $n$, as the common constituent of $\xi^\lambda$ and $\varepsilon\xi^{\lambda'}$. It did not give a representation with this character. Can we write down a module for $\chi^\lambda$, with a basis and explicit matrices? Chapter 8 also saw that the degree $\chi^\lambda(1)$ seems to be the number $f^\lambda$ of ways to fill the diagram of $\lambda$ with $1, \dots, n$ so that the rows and the columns increase. @fig:ytab-opening shows the five such fillings of $(3, 2)$, and $\chi^{(3, 2)}(1) = 5$.

::: figure fig:ytab-opening {fig=a8-ytab-opening width=0.95}
The five standard Young tableaux of shape $(3, 2)$. In each of them the numbers increase along the rows and down the columns. The chapter builds a module for $\chi^{(3, 2)}$ with one basis vector for each of these five tableaux.
:::

The answer is the Specht module $S^\lambda$. It lives inside the permutation module $M^\lambda$ of Chapter 8 and is spanned by signed sums of tabloids, one for each filling of the diagram. A submodule theorem of James shows that $S^\lambda$ is irreducible with character $\chi^\lambda$. The fillings with increasing rows and columns give a basis of $S^\lambda$, so $\chi^\lambda(1) = f^\lambda$. Three rules follow: the branching rule for the restriction to $S_{n-1}$, Young's rule for the constituents of $\xi^\mu$, and the Murnaghan-Nakayama rule for the values of $\chi^\lambda$. The hook length formula computes $f^\lambda$ as a quotient of products. A Go package lists the tableaux, computes the characters and writes the matrices of $S^\lambda$.

## Goals

After this chapter you can:

- work with Young tableaux, standard tableaux, and their row and column groups;
- build the Specht module $S^\lambda$ from polytabloids and prove that it is irreducible with the character $\chi^\lambda$;
- straighten a polytabloid with Garnir relations and write it in the basis of standard polytabloids;
- restrict $\chi^\lambda$ to $S_{n-1}$ by the branching rule, and decompose $\xi^\mu$ by Young's rule with Kostka numbers;
- compute $f^\lambda$ by the hook length formula, and character values by the Murnaghan-Nakayama rule.

## Prerequisites

From Chapter 8 you need tabloids and the modules $M^\lambda$ (@def:symr-tabloid, @def:symr-permutation-module) and the dominance order (@def:symr-dominance). You also need the lemma on rows and columns (@lem:symr-row-column), the characters $\chi^\lambda$ (@thm:symr-irreducibles), the triangular form of $\xi^\lambda$ (@prop:symr-triangular) and Young's lattice (@sec:symr-lattice). From Chapter 2 you need Maschke's theorem (@thm:msk-maschke) and orthogonal complements (@cor:msk-unitary-complement), and from Chapter 5 Frobenius reciprocity (@thm:indr-frobenius-reciprocity).
