---
title: Notes
---

## History

Rademacher proved his theorem in 1919, in a paper on functions of several variables and the transformation of double integrals [@rademacher1919]. Stepanoff's paper of 1923 on total differentials has the version with one point at a time [@stepanoff1923]. The short proof in @sec:lipf-stepanov is from Malý [@maly1999].

The year 1934 has three papers on extension. McShane extends the range of definition of a function [@mcshane1934], and Whitney extends differentiable functions from closed sets [@whitney1934]. Kirszbraun treats contracting and Lipschitz maps between Euclidean spaces [@kirszbraun1934]. Valentine came back to the question in 1945 [@valentine1945].

The question on the null sets is newer. Preiss studied the points of differentiability of Lipschitz functions in 1990 [@preiss1990]. Preiss and Speight settled the case of maps into spaces of smaller dimension [@preisspeight2015]. De Philippis and Rindler obtained the converse of Rademacher's theorem from a theorem on measures that satisfy a linear differential equation [@dephilippisrindler2016].

## Where it goes

Section 3.3 cuts a Lipschitz map into the pieces of @sec:lipf-linearization to prove the area formula. Section 4.2 uses @sec:lipf-lusin to cover rectifiable sets with surfaces of class $C^1$.

## Other books

[@federer1969] has these theorems and what follows from them for areas. [@evansgariepy2015] has those of Rademacher and Whitney and the approximation by $C^1$ maps. [@mattila1995] uses Lipschitz maps in the geometry of sets of any dimension. [@stein1970, Chapter VI] treats extension from closed sets and from domains.

The library Mathlib [@mathlib2026] contains Rademacher's theorem as `LipschitzWith.ae_differentiableAt` and the extension of real functions as `LipschitzOnWith.extend_real`.
