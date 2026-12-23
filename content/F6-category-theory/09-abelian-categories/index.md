---
title: Additive and abelian categories
---

In the category $\mathsf{Ab}$ of abelian groups, the morphisms between two objects form an abelian group. Two homomorphisms $f, g \colon A \to B$ have the sum $f + g$, and composition distributes over this sum. Each homomorphism has a kernel and a cokernel, and the first isomorphism theorem identifies $A / \ker f$ with the image of $f$. The categories $\mathsf{Mod}_R$ of modules have the same structure. An abelian category is a category with this structure, written only in terms of morphisms. In an abelian category exact sequences make sense, and @fig:abc-exact shows two short exact sequences of finite abelian groups.

::: figure fig:abc-exact {fig=f6-abc-exact width=0.9}
Short exact sequences of finite abelian groups, where the order of the middle group is the product of the orders of the outer groups. Left: the sequence $0 \to \mathbb{Z}/4 \to \mathbb{Z}/12 \to \mathbb{Z}/3 \to 0$, where the first map is $x \mapsto 3x$ and the second is the reduction mod $3$. The orders are $4$, $12$ and $3$, and $12 = 4 \cdot 3$. Right: the sequences $0 \to \mathbb{Z}/2 \to \mathbb{Z}/4 \to \mathbb{Z}/2 \to 0$ and $0 \to \mathbb{Z}/2 \to \mathbb{Z}/2 \oplus \mathbb{Z}/2 \to \mathbb{Z}/2 \to 0$ have the same orders $2$, $4$ and $2$, but $\mathbb{Z}/4$ has an element of order $4$ and $\mathbb{Z}/2 \oplus \mathbb{Z}/2$ has none. The program checks exactness at each place by listing kernels and images, and finds the orders of the elements.
:::

The chapter builds the definition in steps. A zero object gives zero morphisms. Abelian groups of morphisms give preadditive categories, and biproducts give additive categories, where a morphism between direct sums is a matrix of morphisms. Kernels and cokernels are limits and colimits of a special form. An abelian category is an additive category with kernels and cokernels in which the coimage and the image of each morphism agree. Then functors between abelian categories can keep exactness on the left, on the right or on both sides, and the hom-functors and the adjoints are the first examples.

The last part of the chapter proves the five lemma and the snake lemma by diagram chases in modules. The Freyd-Mitchell embedding theorem says that every small abelian category embeds in a category of modules by a fully faithful exact functor. So these chases prove the lemmas in every abelian category.

A Go package `abelian` computes with homomorphisms between finite abelian groups $\mathbb{Z}/n_1 \oplus \dots \oplus \mathbb{Z}/n_k$, given by integer matrices. It finds kernels and images and checks exactness. It computes the kernel and the cokernel of an integer matrix by the Smith normal form. It also computes the connecting map of the snake lemma and checks the five lemma on finite examples.

## Goals

After this chapter you can:

- define zero objects and zero morphisms, and find them in pointed sets, groups and modules;
- define preadditive and additive categories and biproducts, and compute with morphisms between biproducts as matrices;
- define kernels and cokernels by universal properties, compute them for integer matrices by the Smith normal form, and test monomorphisms by kernels;
- define abelian categories, prove that an additive category with kernels and cokernels is abelian exactly when coimages and images agree, and show that some additive categories are not abelian;
- define left exact, right exact and exact functors, and prove that hom-functors are left exact and that adjoints keep exactness on one side;
- prove the five lemma, the snake lemma and the three by three lemma by diagram chases;
- state the Freyd-Mitchell embedding theorem, and explain why the chases in modules prove the lemmas in every abelian category.

## Prerequisites

The chapter uses [[category|categories]], [[functor|functors]], [[monomorphism|monomorphisms]] and [[epimorphism|epimorphisms]] (@def:cat-mono-epi), [[categorical-product|products]] and [[coproduct|coproducts]] (@def:lim-product), [[equalizer|equalizers]] and [[coequalizer|coequalizers]] (@def:lim-equalizer), and [[adjunction|adjunctions]] (@def:adj-adjunction). The instances come from [[abelian-group|abelian groups]] and [[module|modules]] (A3 and A4). The chapter also uses [[exact-sequence|exact sequences]] of vector spaces (@def:quo-exact-sequence), the [[split-exact-sequence|split exact sequences]] of modules (@def:modh-split) and the [[smith-normal-form|Smith normal form]] (@thm:snf-smith).
