---
title: What is known
---

This section gives the sources of the chapter and states some results about the axiom that the volume does not prove. No proof of the volume uses the stated results.

## The proof of function extensionality

The univalence axiom is due to Voevodsky, and the simplicial set model motivated it [@hottbook2013, Chapter 2, Notes]. Earlier, Hofmann and Streicher proposed a similar axiom for the groupoid model under the name "universe extensionality" [@hofmann1998]. Its equivalences were inverses with two homotopies. For types whose paths have no higher structure this makes no difference, and for other types the axiom in this form fails [@hottbook2013, Chapter 2, Notes]. @rem:uafe-qinv shows why the choice of the notion matters.

Voevodsky also proved that univalence implies function extensionality. The proof of the 2013 book is a simplification of his [@hottbook2013, Chapter 4, Notes]. @sec:uafe-funext follows its plan: composing with an equivalence afterwards, then weak function extensionality, then the full form [@hottbook2013, Section 4.9]. Our last step goes through the fundamental theorem of @sec:eqvt-families in place of the direct argument of the book. The definition of an equivalence by contractible fibers is also due to Voevodsky. Joyal suggested the definition by bi-invertible maps [@hottbook2013, Chapter 4, Notes]. @thm:uafe-families-maps is the form in type theory of the object classifier of higher category theory [@hottbook2013, Section 4.8].

Voevodsky described a library of mathematics in the proof assistant Coq, built on the univalent reading of its type theory [@voevodsky2015]. In this library univalence is an axiom, as in this volume.

## Models

Models in set theory interpret the rules of Chapter 1 together with the axiom, in part or in full. We state these results and do not prove them.

- **Simplicial sets.** Kapulkin and Lumsdaine wrote out Voevodsky's model in Kan complexes, with one univalent universe. They expect that the method also gives a tower of universes [@kapulkin2021]. This is the wording of @sec:mltt-axioms.
- **Higher toposes.** A preprint of Shulman was posted in April 2019 and is not refereed. It shows that each Grothendieck $(\infty,1)$-topos is presented by a model category with strict univalent universes, which interprets the type theory [@shulman2019]. If the result holds, then the theory of this chapter has an interpretation in each such topos.
- **Cubical type theory.** Cohen, Coquand, Huber and Mörtberg give a type theory in which a path is a map from an abstract interval. In it, function extensionality and univalence are theorems, not axioms [@cohen2018]. So the term $\mathrm{ua}(e)$ is built from rules there, and it is not a constant. @sec:mltt-axioms describes what this means for computation.

## A weaker axiom

@sec:uafe-funext used the full axiom, that $\mathrm{idtoeqv}$ is an equivalence. One may ask whether a weaker statement about the universe suffices. Cavallo and Höfer study "categorical univalence", which asks that the universe, seen as a wild category of types and maps, is univalent [@cavallohofer2026]. They show that this form does not imply function extensionality. Their counter-model is a polynomial model in the sense of von Glehn, in which function extensionality always fails. Their paper appeared in November 2026. We state this result and do not prove it.

## What comes next

@prop:uafe-universe-not-set shows that $\mathcal{U}_0$ has two parallel paths that are not equal. In $\mathbf{2}$, by contrast, any two parallel paths are equal. The maps $0_{\mathbf{2}} \mapsto \mathrm{inl}(\star)$, $1_{\mathbf{2}} \mapsto \mathrm{inr}(\star)$ and back are inverse at each point, by $\mathbf{2}$-induction and by $+$-induction with $\mathbf{1}$-induction. So $\mathbf{2} \simeq \mathbf{1} + \mathbf{1}$ by part 2 of @lem:eqvt-biinv-inverse. Then @thm:eqvt-ap-equivalence and @thm:pths-coproduct make each path type of $\mathbf{2}$ equivalent to a path type of $\mathbf{1}$ or to $\mathbf{0}$. In each of these types any two elements are equal. Chapter 5 studies the types in which any two paths with the same ends are equal, and the tower of levels above them. Function extensionality is the tool there: it shows that each of these levels is closed under products, as @thm:uafe-weak-funext does for contractible types.

::: check chk:uafe-known

1. Which notion of equivalence did "universe extensionality" use, and why does it fail for the whole universe?
2. Which of the three models of this section is described in a preprint, and what is its date?
3. Why does a counter-model to function extensionality with a categorically univalent universe not contradict @thm:uafe-funext?
:::
