---
title: Notes
---

## History

Cartan and Eilenberg defined derived functors by resolutions, for additive functors of modules, in the book that gave the subject its name [@cartaneilenberg1956]. With this one definition they united the homology theories of groups, of associative algebras and of Lie algebras. Chapters 5 to 7 follow them.

Leray invented sheaves and their cohomology at the end of his imprisonment in World War II, and announced them in 1946 [@leray1946]. His definition did not use injective resolutions. Grothendieck saw that the sheaves of abelian groups on a space form an abelian category with enough injectives. So he could define sheaf cohomology as a derived functor [@grothendieck1957]. The same paper has the names delta functor and universal delta functor, and the notion of an acyclic object for a functor. Godement's book made the flasque sheaves a standard tool [@godement1958]. We follow [@weibel1999] for this history.

Milnor defined the derived functor of the limit of a tower as the cokernel of $\Delta$, a construction that he had from Steenrod [@milnor1962]. He used it for the cohomology of an increasing union of CW complexes, where the same exact sequence appears as in @thm:drvf-milnor. He names two earlier studies of this functor, the thesis of Yeh from 1959 and the work of Roos [@roos1961]. The condition of @def:drvf-mittag-leffler has the name of Mittag-Leffler because of his theorem on functions with given poles [@mittagleffler1884]. Its proof corrects the choice on each disk by a function that is close to $0$ on the disk before it, and the corrections converge.

## Where it goes

Chapter 5 takes $F = \operatorname{Hom}(M, -)$ and $F = M \otimes -$, and its groups are Ext and Tor. Chapter 6 takes the invariants of any group. The group $T^1$ of @eq:drvf-t1 is its first cohomology group for $C_2$. Chapter 10 finds the derived functors of a composite, and it has the cohomology of a cover with many sets. In Chapter 13 the complex $F(I)$ itself is the value of the derived functor, before one takes cohomology. The planned volume on the cohomology of schemes will use the sheaf cohomology of @sec:drvf-sheaf.

Mathlib [@mathlib2026] has `CategoryTheory.Functor.rightDerived` for @def:drvf-right. It defines sheaf cohomology by Ext groups, as `CategoryTheory.Sheaf.H`. The class of the flasque sheaves is `TopCat.Sheaf.IsFlasque`, and part 1 of @lem:drvf-flasque-sequence is `TopCat.Sheaf.IsFlasque.epi_of_shortExact`.

## Other books

[@weibel1994, Chapter 2] treats derived functors and delta functors, and Section 3.5 there the derived limit. [@gelfandmanin2003, Chapter III] reaches derived functors through the derived category. [@godement1958] is still a good place to read about flasque and soft sheaves.
