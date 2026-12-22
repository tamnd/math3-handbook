---
title: Notes
---

## History

Killing found the roots in a series of papers that began in 1888 [@killing1888]. For an element $x$ of a Lie algebra he studied the characteristic equation $\det(t - \operatorname{ad} x) = 0$, whose roots are functions of $x$. This is the origin of the name root. He took an $x$ for which $0$ has the smallest multiplicity. The root strings and the integers of Section 6.7 are in the second paper [@killing1888b], and so is the algebra $G_2$. Several of his proofs had gaps. Cartan gave complete proofs in his thesis of 1894 [@cartan1894], and the subalgebra $H$ now carries his name. Hawkins tells this history in [@hawkins2000]. The conjugacy theorem (@thm:rtsp-conjugacy) is due to Chevalley.

## Where it goes

Chapter 7 takes the properties of @thm:rtsp-euclidean as the definition of a root system and studies such sets of vectors without a Lie algebra. Chapter 8 studies the group that the reflections generate. Chapter 9 classifies the root systems and returns from them to the algebras. Chapter 10 collects the information of all brackets in one algebra, and Chapters 11 and 12 study the weights of all modules.

In Mathlib [@mathlib2026] a Cartan subalgebra is `LieSubalgebra.IsCartanSubalgebra`, and a root space is `LieAlgebra.rootSpace`. For algebras with nondegenerate Killing form, @thm:rtsp-dim-one is `LieAlgebra.IsKilling.finrank_rootSpace_eq_one`, and `LieAlgebra.IsKilling.rootSystem` gives the roots as a root system. The conjugacy theorem is not yet in Mathlib.

## Other books

[@humphreys1972, Section 8] has the same route from maximal toral subalgebras to the Euclidean space, and its Sections 15 and 16 treat Cartan subalgebras in general. [@erdmannwildon2006, Chapter 10] goes slowly, with many examples. [@fultonharris1991, Part III] computes the roots and the modules of each classical series in lectures of its own.
