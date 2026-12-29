---
title: Kac-Moody algebras by generators and relations
---

A generalized Cartan matrix gives rules for brackets: $[e_i, f_j] = \delta_{ij} h_i$ and $[h_i, e_j] = a_{ij} e_j$. The generators of a semisimple Lie algebra of A9 satisfy these rules. But for $n \ge 2$ these rules by themselves always give an algebra of infinite dimension, so some brackets must still be set to zero. This chapter makes that choice in the one way that works: we impose the rules, then divide by the largest ideal that misses the span of the $h_i$. The result is the Kac-Moody algebra $\mathfrak{g}(A)$. We prove that it has the expected shape, that it satisfies Serre's relations, that it is the semisimple algebra of A9 for a Cartan matrix, and when it is simple. A small program computes its first root spaces.

::: figure fig:kmal-opening {fig=a20-kmal-opening width=0.95}
The first brackets of $e_1$ and $e_2$, drawn at their degrees $(k_1, k_2)$. An arrow to the right is $\operatorname{ad} e_1$, an arrow up is $\operatorname{ad} e_2$. Filled dots are nonzero brackets, crosses are brackets that must be zero. (a) For $\mathfrak{sl}_3$ the brackets stop at $(1, 1)$. (b) For $(2, -2; -2, 2)$ they go on along the diagonal; $(2, 1)$ is nonzero and $(3, 1)$ is zero.
:::

## Goals

After this chapter you can:

- build a realization of a matrix and explain why $\dim \mathfrak{h} = 2n - \operatorname{rank} A$;
- prove the triangular decomposition of the big algebra $\tilde{\mathfrak{g}}(A)$ and that its two halves are free;
- define $\mathfrak{g}(A)$ by the ideal $\mathfrak{r}$, and use @lem:kmal-vacuum to decide whether an element is zero;
- recognize a semisimple Lie algebra as $\mathfrak{g}(C^T)$, and prove Serre's relations and local nilpotence in $\mathfrak{g}(A)$;
- describe the ideals of $\mathfrak{g}(A)$ and decide when $\mathfrak{g}(A)$ is simple;
- compute root multiplicities in low degrees, by hand and with a program.

## Prerequisites

From Chapter 1 you need generalized Cartan matrices (@def:gcmx-generalized-cartan), indecomposable matrices (@def:gcmx-indecomposable) and the three types (@def:gcmx-types). From A9 you need the [[free-lie-algebra|free Lie algebra]] and algebras given by generators and relations (@def:pbw-free, @def:pbw-relations), and the [[universal-enveloping-algebra|enveloping algebra]] of a free Lie algebra (@thm:pbw-free-envelope). You also need the [[root-space-decomposition|root space decomposition]] (@prop:rtsp-decomposition), the commutation rules of $\mathfrak{sl}_2$ (@lem:sltw-commutation), and the generators of a semisimple algebra (@prop:dynk-serre-hold). The [[tensor-algebra|tensor algebra]] of A6 appears in @sec:kmal-big.
