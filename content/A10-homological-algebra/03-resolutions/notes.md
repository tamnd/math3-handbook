---
title: Notes
---

## History

Hilbert resolved graded modules over polynomial rings by free modules in 1890, and proved that the process ends [@hilbert1890]. Hopf took a module over any ring, resolved it by free modules, and showed that the homology that he defined from the resolution does not depend on the choice [@hopf1945]. He used this for the homology of a group. Baer studied injective modules in 1940. He embedded every module in one, and proved the criterion that has his name [@baer1940]. Projective modules came later, in the book of Cartan and Eilenberg [@cartaneilenberg1956]. The book also introduced the two dimensions.

Buchsbaum added enough projectives and enough injectives as axioms for a category [@buchsbaum1955]. Grothendieck proved that the sheaves of abelian groups on a space have enough injectives [@grothendieck1957]. Eckmann and Schopf found the injective hull [@eckmannschopf1953]. Schanuel noticed his lemma as a student in a course of Kaplansky in 1958, and Fitting had it for free modules in 1936. We follow Weibel's history [@weibel1999].

## Where it goes

Chapter 4 applies functors to resolutions, and rests on @thm:resl-comparison and @thm:resl-horseshoe. Chapter 5 reads extensions from the arrow $\theta_1$ of the horseshoe. Chapter 11 rests on @thm:resl-injective-qis.

Mathlib [@mathlib2026] has the classes `EnoughProjectives` and `EnoughInjectives`, the structures `ProjectiveResolution` and `InjectiveResolution`, and `InjectiveResolution.homotopyEquiv` for @cor:resl-unique. Its `projectiveDimension` gives the zero object the value $-\infty$, and we give it $0$. The class `IsGrothendieckAbelian` is @def:resl-grothendieck-category.

## Other books

Chapter 2 of [@weibel1994] covers resolutions together with derived functors. [@gelfandmanin2003, Chapter III] resolves complexes on the way to the derived category. [@kashiwaraschapira2006] proves @thm:resl-grothendieck.
