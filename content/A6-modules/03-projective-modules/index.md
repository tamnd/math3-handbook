---
title: Free and projective modules
---

A map out of a free module may send the basis anywhere. So if $p: M \to N$ is onto and $f: F \to N$ is a map from a free module, each basis vector of $F$ has a preimage under $p$, and choosing one for each gives a map $g: F \to M$ with $pg = f$. A module with this lifting property is called projective. Free modules are projective, and @fig:proj-opening shows a module that is not: the identity of $\mathbb{Z}/2$ does not lift through $\mathbb{Z} \to \mathbb{Z}/2$.

::: figure fig:proj-opening {fig=a6-proj-opening width=0.95}
Left: a module $P$ is projective when every map $f: P \to N$ lifts through every surjection $p: M \to N$, that is, there is $g: P \to M$ with $pg = f$. Right: $\mathbb{Z}/2$ is not projective over $\mathbb{Z}$. The identity of $\mathbb{Z}/2$ has no lift through the reduction $\mathbb{Z} \to \mathbb{Z}/2$, since every homomorphism $\mathbb{Z}/2 \to \mathbb{Z}$ is $0$.
:::

Projective modules are the direct summands of free modules. Over a principal ideal domain the finitely generated ones are free, so A4 did not need them. Over other rings there are many more. This chapter finds them in four places. The first two are a product of rings such as $\mathbb{Z}/6$ and the matrix ring $M_2(k)$. The third is the ring $\mathbb{Z}[\sqrt{-5}]$, where an ideal that is not principal is projective. The fourth is the ring of polynomial functions on the sphere. There the tangent vector fields give a module that is not free but becomes free after adding one copy of the ring. Idempotent matrices describe all of them. The last section uses free modules to resolve a module, which is the start of homological algebra. The Go package of the chapter tests idempotent matrices over $\mathbb{Z}$, $\mathbb{Q}$ and $\mathbb{Z}[\sqrt{-5}]$, and computes free resolutions over $\mathbb{Z}$ and $k[x]$.

## Goals

After this chapter you can:

- write a presentation of a module and lift a map out of a free module through a surjection;
- prove that the four forms of the definition of a projective module agree, and use the one that fits the problem;
- give projective modules that are not free over $\mathbb{Z}/6$, over $M_2(k)$ and over $\mathbb{Z}[\sqrt{-5}]$, and prove that over a principal ideal domain the finitely generated projective modules are free;
- describe a finitely generated projective module by an idempotent matrix, and compute its trace and rank;
- prove that the module of tangent vector fields on the sphere is stably free, and say why it is not free;
- write free resolutions of $\mathbb{Z}/n$ over $\mathbb{Z}$, of $k$ over $k[x, y]$ and of $k$ over $k[x]/(x^2)$.

## Prerequisites

From A4, Chapter 8 you need [[free-module|free modules]], the universal property of a basis (@thm:modh-free-universal), [[short-exact-sequence|short exact sequences]] and the splitting lemma (@thm:modh-split). From A4, Chapter 9 you need submodules of free modules over a principal ideal domain (@thm:snf-submodule-free) and the Smith normal form. From A4, Chapters 3, 4 and 7 you need the norm of $\mathbb{Z}[\sqrt{-5}]$ (@def:idom-norm), the ideal $(2, 1 + \sqrt{-5})$ of @sec:ufd-failure, and the [[ring-chinese-remainder|Chinese remainder theorem]]. From Chapter 1 you need idempotents and direct summands (@thm:lmod-summands-idempotents) and invariant basis number, and from Chapter 2 the splitting lemma over any ring and [[chain-complex|chain complexes]]. From A4, Chapters 5 and 11 you need that $k[x, y]$ is a unique factorization domain (@thm:pring-ufd) and Noetherian rings (@def:noeth-noetherian-ring), and from A2 exterior powers (@thm:wedge-basis).
