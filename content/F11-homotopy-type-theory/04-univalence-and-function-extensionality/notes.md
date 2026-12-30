---
title: Notes
---

## History

The univalence axiom is due to Voevodsky, and the simplicial set model motivated it [@hottbook2013, Chapter 2, Notes]. Hofmann and Streicher had proposed "universe extensionality" from their groupoid model [@hofmann1998]. Their equivalences were inverses with two homotopies. For types whose paths have no higher structure this makes no difference, and for other types the axiom in this form fails [@hottbook2013, Chapter 2, Notes]. Voevodsky proved that univalence implies function extensionality, and the book of 2013 gave a simpler proof, which @sec:uafe-funext follows [@hottbook2013, Chapter 4, Notes]. The definition of an equivalence by contractible fibers is his, and Joyal suggested bi-invertible maps [@hottbook2013, Chapter 4, Notes]. Voevodsky described his library of mathematics in Coq, built on univalent foundations, in 2015 [@voevodsky2015]. Kapulkin and Lumsdaine published the simplicial model in 2021 [@kapulkin2021]. Cohen, Coquand, Huber and Mörtberg gave a cubical type theory in which univalence is a theorem [@cohen2018]. Shulman posted models in all $(\infty,1)$-toposes as a preprint in 2019 [@shulman2019]. Cavallo and Höfer showed in 2026 that categorical univalence does not give function extensionality [@cavallohofer2026].

## Where it goes

Chapter 5 uses function extensionality to prove that the levels of types, from contractible types up, are closed under products. It reads @prop:uafe-universe-not-set in the words of these levels. The higher inductive types of Chapter 6 have universal properties of the form of @prop:uafe-universal. Chapters 7 to 10 define families of codes over a type by values in a universe. Univalence turns equivalences into the paths that such a family needs. This is how Chapter 8 computes the loops of the circle. In F7 the axiom was stated and shown false in Lean (@thm:idty-not-lean). F10 has a classifier of subobjects, and @rem:uafe-object-classifier is its analogue for families of types.

## Other books

The book of 2013 treats the axiom in its Sections 2.10, 4.8 and 4.9 [@hottbook2013]. Its order is different: it assumes function extensionality before univalence and proves the implication at the end of Chapter 4. Rijke [@rijke2025] is an introductory textbook on univalent mathematics with more than 200 exercises.
