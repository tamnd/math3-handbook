---
title: "Link: modules and the snake lemma"
---

A6 proves the long exact sequence for complexes of modules from one lemma about a single diagram. This section compares that proof with the chase of Section 7.2. The later chapters do not depend on it.

## The snake lemma and the long exact sequence {#sec:exc-link-snake link=A6}

The snake lemma of A6 (@thm:exsq-snake) takes a map of two exact rows of three modules, and joins the kernels and the cokernels of the vertical maps into one exact sequence of six terms. The new map $\delta \colon \ker c \to \operatorname{coker} a$ is built by the same four steps as the map $\partial$ of @eq:exc-connecting: lift, push down, pull back and take the class.

A6 then derives the long exact sequence for a short exact sequence $0 \to A \to B \to C \to 0$ of complexes of modules (@thm:exsq-long-exact). In degree $k$ it applies the snake lemma to the rows
$$ A_k / \operatorname{im} \partial \to B_k / \operatorname{im} \partial \to C_k / \operatorname{im} \partial \to 0 , \qquad 0 \to Z_{k-1}(A) \to Z_{k-1}(B) \to Z_{k-1}(C) , $$
with the maps induced by $\partial$ as vertical maps. The kernels of these maps are the groups $H_k$, and the cokernels are the groups $H_{k-1}$. So the six terms of the snake are two blocks of the long exact sequence, and $\delta$ is the connecting map. For $R = \mathbb{Z}$ the modules are abelian groups, and this is @thm:exc-long-exact. The two proofs check the same equations. A6 puts the chase in one lemma, and Section 7.2 does it on the complexes.

The A6 form has two uses here. First, nothing in this chapter used more than the module structure of the chains. Singular chains with coefficients in a ring $R$, the free $R$-modules on the singular simplices, have homology $H_n(X; R)$. The long exact sequences, excision and the Mayer-Vietoris sequence hold for them with the same proofs. With $R = \mathbb{Q}$ these are the vector spaces of @eq:exc-mv-ranks. Second, the snake lemma gives the short five lemma directly, for a map of two short exact sequences. The full five lemma needs a reduction to that case. The snake lemma is also the form that Mathlib uses. There the snake lemma is `ShortComplex.SnakeInput.snake_lemma`, and the long exact sequence is built from it in `HomologicalComplex.HomologySequence`.
