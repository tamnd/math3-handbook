---
title: Notes
---

## History

Martin-Löf gave the identity type with its eliminator in his predicative type theory of 1973 [@martinlof1975]. The lectures of 1980 used the extensional form, with the rule that turns a proof of an equation into a definitional equality [@martinlof1984]. Streicher stated axiom K in his habilitation thesis of 1993. Hofmann and Streicher built the groupoid model and so showed that UIP does not follow from the intensional rules [@hofmann1998]. Hofmann's thesis studied how much of extensional type theory the intensional one can reach [@hofmann1997]. Hedberg proved UIP for types with decidable equality [@hedberg1998].

Awodey and Warren read the identity types in the homotopy theory of model categories [@awodey2009], and Lumsdaine and, independently, van den Berg and Garner proved that each type is a weak ∞-groupoid [@lumsdaine2010; @vandenberg2011]. Voevodsky proposed the univalence axiom and built the model in simplicial sets that Kapulkin and Lumsdaine wrote up [@kapulkin2021]. The special year on univalent foundations at the Institute for Advanced Study in 2012 and 2013 produced the HoTT book [@hottbook2013]. Cohen, Coquand, Huber and Mörtberg gave cubical type theory, in which univalence is a theorem [@cohen2018]. Ahrens, Kapulkin and Shulman built the theory of univalent categories [@ahrens2015].

## Where it goes

Chapter 12 reads the three axioms of Lean, `propext`, `Quot.sound` and `Classical.choice`. `#print axioms` lists all three for the theorem of Section 11.7, though its argument uses none of them. F11 Homotopy Type Theory starts from the identity type, the h-levels and the univalence axiom of this chapter, and adds higher inductive types. The Lean side of this chapter rests on two rules of Chapter 10: the one that lets `Eq` eliminate from `Prop` into every sort, and the proof irrelevance that gives UIP.

## Other books

[@hottbook2013] is the standard text: its Chapter 1 gives the rules and path induction, Chapter 2 the groupoid structure and transport, and Chapter 4 the definitions of equivalence. [@martinlof1984] gives the rules in the extensional form, and [@hofmann1997] compares the intensional and the extensional theories.
