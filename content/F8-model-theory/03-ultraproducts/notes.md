---
title: Notes
---

## History

The survey [@keisler2010] tells the history. It finds the first idea in the nonstandard models of arithmetic of Thoralf Skolem [@skolem1934], and it names a study of ultraproducts of fields by Edwin Hewitt in 1948. Jerzy Łoś defined the construction for all first-order structures in 1955 [@los1955]. Work of Thomas Frayne, Anne Morel, Dana Scott and Alfred Tarski from 1958 on led to the paper [@fraynemorelscott1962], and the size over a regular ultrafilter is from there. The paper of Simon Kochen is from the same years [@kochen1961]. H. Jerome Keisler proved the theorem on countably many conditions, and the theorem on isomorphic ultrapowers under the generalized continuum hypothesis [@keisler1961]. Under the same hypothesis he built ultrafilters that solve more than countably many conditions [@keisler1964]. Saharon Shelah removed the hypothesis from the theorem on isomorphic ultrapowers ten years later [@shelah1971].

James Ax and Simon Kochen published their theorem on local fields in 1965 [@axkochen1965], and Ax described the pseudofinite fields in 1968 [@ax1968]. Abraham Robinson published a paper with the title *Non-standard analysis* in 1961 [@robinson1961] and a book in 1966 [@robinson1966].

## Where it goes

Chapter 5 compares $\mathbb{C}$ with the fields $\overline{\mathbb{F}_p}$, Chapter 7 studies the property of Section 3.4, and Chapter 9 has pseudofinite graphs. F9 takes an ultrapower of the universe of sets. Ultraproducts are also a tool for finite sets in groups that are almost closed under products, in work of Ehud Hrushovski [@hrushovski2012] and of Emmanuel Breuillard, Ben Green and Terence Tao [@breuillardgreentao2012].

## Other books

[@changkeisler1990], [@hodges1993], [@marker2002] and [@tentziegler2012] are textbooks of model theory. The survey [@keisler2010] goes further than this chapter and is short.

Mathlib has the theorem of Łoś for sentences as `FirstOrder.Language.Ultraproduct.sentence_realize`, functions modulo a filter as `Filter.Germ`, the field ${}^*\mathbb{R}$ as `Hyperreal` and the standard part as `ArchimedeanClass.stdPart` [@mathlib2026].
