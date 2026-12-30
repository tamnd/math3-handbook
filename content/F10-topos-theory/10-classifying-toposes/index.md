---
title: Geometric theories and classifying toposes
---

A group in a topos is an object with three maps that satisfy some equations. A local ring is a ring with two more axioms, and a torsion group has an axiom with an infinite "or". For each such theory $\mathbb{T}$ there is one Grothendieck topos $\mathsf{Set}[\mathbb{T}]$ with this property: the models of $\mathbb{T}$ in any Grothendieck topos $\mathcal{E}$ are the geometric morphisms $\mathcal{E} \to \mathsf{Set}[\mathbb{T}]$. This chapter builds $\mathsf{Set}[\mathbb{T}]$ from the syntax of $\mathbb{T}$, and computes it for objects, algebraic theories, local rings and infinite decidable sets. @fig:clto-opening shows the first case.

::: figure fig:clto-opening {fig=f10-clto-opening width=0.9}
The object classifier at a point. Top: the finite sets $[0], \dots, [3]$ and three maps between them. Bottom: the values of the functor $[n] \mapsto \mathsf{FinSet}([n], [3])$, with $3^n$ elements, and the maps that the arrows induce. The program builds the functor on all maps between sets with at most 3 elements, checks that it is a functor, and checks the counts $1, 3, 9, 27$.
:::

Section 10.1 proves that the functors from finite sets to sets classify objects. Section 10.2 defines geometric formulas, theories and models, and Section 10.3 gives the rules of deduction and a normal form. Sections 10.4 and 10.5 build the syntactic category and the syntactic site of a theory. Section 10.6 proves that the sheaves on this site form the classifying topos. Section 10.7 computes examples, and Section 10.8 treats coherent theories and points. Section 10.9 compares two presentations of one topos.

## Goals

After this chapter you can:

- write a theory as geometric sequents, or show that its models are not those of a geometric theory;
- derive sequents in geometric logic, and put a geometric formula in normal form;
- build the syntactic site of a theory and prove that its sheaves classify the models;
- compute the classifying topos of an algebraic theory, of local rings and of a theory of propositions;
- prove completeness theorems from the generic model and from Deligne's theorem;
- pass between a topos of continuous actions and a topos of sheaves through the theory that both classify.

## Prerequisites

From Chapter 2 you need topologies, bases, the atomic topology, subcanonical sites and the Zariski site (@def:gtop-topology, @def:gtop-pretopology, @def:gtop-atomic, @ex:gtop-fininj, @thm:gtop-canonical, @def:gtop-zariski). From Chapter 3 you need subsheaves, quantifiers, epis, the comparison lemma and continuous actions (@prop:shfs-subsheaves, @prop:shfs-quantifiers, @thm:shfs-epi, @thm:shfs-comparison, @thm:shfs-continuous-g-sets). From Chapter 5 you need images and stable epis (@thm:etop-image, @lem:etop-epi-stable). From Chapter 6 you need the interpretation of formulas, substitution, the rules of deduction and soundness (@def:intl-interpretation, @prop:intl-substitution, @lem:intl-beck-chevalley, @def:intl-deduction, @thm:intl-soundness). From Chapter 7 you need flat and filtering functors, continuous functors, points and Deligne's theorem (@thm:gmor-diaconescu, @thm:gmor-lex-extension, @def:gmor-filtering, @thm:gmor-filtering, @thm:gmor-continuous, @def:gmor-point, @def:gmor-enough-points, @def:gmor-coherent-site, @thm:gmor-deligne). From Chapter 8 you need the double negation topology on a poset (@ex:lawt-poset-not-not).
