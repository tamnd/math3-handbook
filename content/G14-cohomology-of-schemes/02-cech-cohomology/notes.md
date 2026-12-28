---
title: Notes
---

## History

Serre used "the method of Čech" for algebraic varieties in 1955, with a limit over all open covers [@serre1955]. He proved @thm:cech-affine for coherent sheaves on affine varieties (Theorem 3 in No. 46), and that one finite affine cover is enough (Theorem 4 in No. 47). His cochains and the homotopies from maps of sequences are in Section 3 of Chapter I of his paper.

Grothendieck and Dieudonné proved the theorem for all affine schemes and quasi-coherent sheaves [@grothendieck1961, 1.3.1]. They also use the Čech complex. Flat base change is 1.4.15 in the same volume, for separated morphisms of finite type. The Künneth formula is a special case of Theorem 6.7.8 in the second part [@grothendieck1963].

They call @thm:cech-serre-criterion the "critère de Serre" and deduce from it the theorem of @exr:cech-chevalley [@grothendieck1961a, 5.2.1 and 6.7.1]. Chevalley had proved this theorem for algebraic schemes by other methods. The three steps of the exercise follow their proof.

## Where it goes

Chapter 3 takes the $n + 1$ standard sets of $\mathbb{P}^n$ and finds all groups $H^i(\mathbb{P}^n_A, \mathcal{O}(d))$ with the count of @ex:cech-three-pieces. The pairing of @ex:cech-pairing becomes Serre duality in Chapter 5. Chapter 8 studies how cohomology changes in a family when the base change is not flat.

Mathlib [@mathlib2026] has the Čech complex of a family of objects as `CategoryTheory.cechComplexFunctor`, and the principle of @lem:cech-induction as `AlgebraicGeometry.compact_open_induction_on`. Affine morphisms are `AlgebraicGeometry.IsAffineHom`. In the version of November 2026 we did not find @thm:cech-affine, @thm:cech-serre-criterion or higher direct images of quasi-coherent sheaves.

## Other books

Hartshorne proves the vanishing theorem for Noetherian rings with injective modules in Section III.3, and has the Čech complex in Section III.4 [@hartshorne1977]. The Stacks project has Čech cohomology of quasi-coherent sheaves in Section 30.2, Serre's criterion in Section 30.3, and flat base change as Lemma 30.5.2 [@stacksproject2026]. Vakil starts from the Čech complex and proves the properties of cohomology from it [@vakil2025].
