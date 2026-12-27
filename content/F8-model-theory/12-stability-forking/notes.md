---
title: Notes
---

## History

Shelah studied stable theories in a paper of 1969 [@shelah1969] and single formulas in 1971 [@shelah1971b]. His book appeared in 1978 and in a revised edition in 1990 [@shelah1990]. The lecture notes of Pillay say that he developed stability to generalize Morley's theorem [@pillay2003]. The notion of forking is due to him too, as Lascar and Poizat say. In 1979 they gave an introduction that starts from extensions of types [@lascarpoizat1979].

Kim showed in 1998 that forking and dividing are the same in simple theories, and that forking is symmetric and transitive there [@kim1998]. The theorem of Kim and Pillay is in a paper of 1997 [@kimpillay1997]. In 1992 Laskowski connected the independence property with the classes of Vapnik and Chervonenkis [@laskowski1992].

Stability also reached finite combinatorics. Hrushovski used its ideas for subsets of groups with small doubling [@hrushovski2012]. Breuillard, Green and Tao then described approximate groups [@breuillardgreentao2012]. After the regularity lemma of Malliaris and Shelah [@malliarisshelah2014], Chernikov and Starchenko proved one for distal structures, a class without the independence property [@chernikovstarchenko2018].

The library Mathlib has the VC dimension as `Finset.vcDim`, the bound for the opposite family as `Finset.vcDim_dualFamily_le`, and the lemma of Szemerédi as `szemeredi_regularity` [@mathlib2026].

## Open questions

Which infinite fields are stable? The conjecture is that they are the separably closed ones. The notes of Chapter 10 tell what a preprint of November 2026 claims [@conantfreitagterry2026].

## Where it goes

Chapter 13 studies ordered structures, which are not stable, and has the VC dimension there. The planned volume F19 treats simple theories, theories without the independence property, and the regularity lemma for stable graphs.

## Other books

- The chapters on simple and on stable theories in the book of Tent and Ziegler [@tentziegler2012, Chapters 7 and 8].
- The course of Poizat [@poizat2000].
- Open lecture notes with full proofs, for stable and simple theories [@casanovas2007] and for stable formulas and forking [@chernikov2015].
- A book on simple theories [@casanovas2011] and one on theories without the independence property [@simon2015].
