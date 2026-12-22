---
title: Notes
---

## History

Weyl proved complete reducibility in 1925 for all semisimple groups, with integration over a compact group and the unitary trick [@weyl1925]. The theorem is a statement of algebra, and its first proof used analysis. In 1931 Casimir, a student of physics, introduced his operator as a differential operator on a group [@casimir1931]. In 1935 Casimir and van der Waerden used it for the first algebraic proof [@casimirwaerden1935]. The proof of Section 5.5 is a shorter one of later books, which first treats a submodule of codimension $1$. The first lemma in Section 5.6 and the second in Section 5.7 carry the name of J. H. C. Whitehead.

## Where it goes

Chapter 6 needs three results of this chapter. The abstract Jordan decomposition gives subalgebras of semisimple elements. By @thm:ssla-preserve-jordan these act by diagonalizable operators on every module. By @cor:ssla-integer-eigenvalues, the triples in $L$ give integers, which become the entries of the Cartan matrix. Chapters 11 and 12 use Weyl's theorem to reduce the study of all modules to the irreducible ones, and the Casimir element for the character formula.

In Mathlib [@mathlib2026] the Jordan-Chevalley decomposition is `Module.End.exists_isNilpotent_isSemisimple`. For a Lie algebra over a perfect field with nondegenerate Killing form, `LieAlgebra.IsKilling.isSemisimple_ad_of_mem_isCartanSubalgebra` says that the elements of a Cartan subalgebra are semisimple elements. The Casimir element, @thm:ssla-weyl and @prop:ssla-whitehead are not yet in Mathlib.

## Other books

[@humphreys1972, Chapter II] proves Weyl's theorem in its Section 6 by the same route, and it gives @prop:ssla-parts-in-l there. [@erdmannwildon2006, Chapter 9] introduces the abstract Jordan decomposition, and it proves Weyl's theorem in an appendix. [@jacobson1962, Chapter III] proves the lemmas of Whitehead and Levi's theorem over any field of characteristic $0$.
