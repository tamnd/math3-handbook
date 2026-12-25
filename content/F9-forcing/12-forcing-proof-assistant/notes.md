---
title: Notes
---

## History

*Boolean values.* In September 1965 Robert Solovay told Dana Scott about his idea of giving Boolean values to the sentences of the forcing language. Scott saw that the algebra is the algebra of the regular open sets. Both then worked out forcing with values, independently, and Scott gave lectures on it in Los Angeles in 1967 [@kanamori2008]. In the same year he published a proof of the independence of CH with such values, written for a wider circle of readers [@scott1967]. Petr Vopěnka and his seminar in Prague had a similar method, the theory of ∇-models [@vopenka1967]. It had less influence, partly because of its complicated formalism [@kanamori2008]. John Bell's book has been the standard text on these models since 1977 [@bell2005].

*Sets as trees.* Peter Aczel interpreted a constructive set theory in the type theory of Per Martin-Löf in 1978, with sets as trees [@aczel1978]. Benjamin Werner did it for ZFC and the type theory of Coq in 1997, and he compared the universes with inaccessible cardinals [@werner1997]. Mario Carneiro did this comparison for the type theory of Lean [@carneiro2019].

*Machines.* Lawrence Paulson built the constructible universe in Isabelle/ZF [@paulson2003]. Jesse Han and Floris van Doorn first published the unprovability of CH in Lean 3 [@han2019], and then the independence [@han2020]. In Isabelle/ZF the forcing theorems came in 2020 [@gunther2020], and the models with and without CH later [@gunther2022; @gunther2024]. Lean itself was started by Leonardo de Moura [@demoura2015]. Lean 4 is a new design [@demoura2021], and Mathlib is written for it [@mathlib2026].

## Where it goes

No later chapter of this volume uses this one. Volume F4 has more about proof assistants and their type theories. Volume F10 takes sets that vary over a space or over a category as its objects, and there the values form an algebra that need not be Boolean. The milestone of the volume, the independence of CH, is in Section 6.4.

## Other books

The book [@bell2005] has all axioms of ZFC with Boolean values, and many independence proofs in this form. The book [@jech2003, Chapter 14] introduces forcing with Boolean values beside generic filters. The guide [@chow2009] explains the idea of the values for readers without set theory, and it fits well to Sections 12.4 to 12.6. For the two projects read the papers [@han2020] and [@gunther2024]: both say much about the decisions of their authors.
