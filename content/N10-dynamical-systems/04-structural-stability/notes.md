---
title: Notes
---

## History

Andronov and Pontryagin introduced structural stability in 1937 under the name of rough systems [@andronov1937]. Andronov worked on oscillators in radio engineering, and he wanted the models whose portraits a physicist could trust. Their note stated the conditions for a flow on a disc: hyperbolic equilibria and cycles, and no orbit from saddle to saddle. Peixoto proved the theorem on compact orientable surfaces in 1962 [@peixoto1962], together with the density of stable fields, which is the content of @thm:sst-peixoto.

Smale hoped at first that the Morse-Smale systems would be dense in every dimension, as on surfaces. His horseshoe showed that a stable diffeomorphism can have infinitely many periodic points, and the cat map gave a stable example with dense periodic points. Anosov proved in 1967 that every diffeomorphism and flow that is hyperbolic at every point is structurally stable, and that geodesic flows in negative curvature are of this kind [@anosov1967]. Arnold and Avez made the toral automorphism the standard example, with their picture of a cat [@arnoldavez1968]. Smale's survey of the same year [@smale1967] set the programme of hyperbolic dynamics. Palis and Smale proved the stability of Morse-Smale systems in 1970 [@palis1970], and Shub proved that expanding maps are stable in 1969 [@shub1969].

## Where it goes

Chapter 5 studies what happens where stability fails. In a family of maps or flows, the parameters at which the system is not stable are the bifurcation values, and the fold of @fig:sst-persistence is the saddle-node bifurcation. The expanding maps of @sec:sst-expanding are coded by their binary digits, which Chapter 8 develops into symbolic dynamics. Chapter 9 shows that a horseshoe near a transverse homoclinic point is structurally stable, although the system around it is not Morse-Smale. The density of the periodic points of the cat map and its expansiveness return in Chapter 10 as marks of chaos.

## Other books

[@palis1982, Chapter 4] proves that Morse-Smale systems are structurally stable, and that on surfaces they are dense, which gives Peixoto's theorem. [@guckenheimer1983, Section 1.7] discusses structural stability and genericity for flows in the plane, with Peixoto's theorem.

Mathlib has no structural stability, no Morse-Smale systems and no expanding maps [@mathlib2026]. It has integer matrices and their determinants, which @exr:sst-lean uses for the cat matrix, and the additive circle `AddCircle`, on which the maps of @sec:sst-expanding live.
