---
title: Notes
---

## History

Serre published his duality theorem for holomorphic vector bundles on complex manifolds in 1955 [@serre1955b]. In the same year he extended a part of it to algebraic varieties over any algebraically closed field [@serre1955]. For this he studies the groups $H^q(X, \mathcal{F}(m))$ for $m \to -\infty$ (No. 75 and 76).

Grothendieck found his theorems in the winters of 1955 and 1956, and he spoke about them in the Séminaire Bourbaki in May 1957 [@grothendieck1958]. The talk begins with $\operatorname{Ext}$ sheaves and their spectral sequence. No. 5 has the duality for nonsingular projective varieties, and No. 6 treats varieties with singularities by the sheaves $\mathcal{E}xt^i(\mathcal{O}_X, \omega_P)$ on a projective space $P$. Theorem 3 bis there compares duality in some degrees with the vanishing of $H^i(X, \mathcal{O}_X(-m))$ for large $m$. So @thm:sdua-duality goes back to this talk. It also names the local rings of Cohen and Macaulay, and local complete intersections as examples.

The first full account of the relative theory is the book of Hartshorne [@hartshorne1966]. Altman and Kleiman wrote an introduction [@altmankleiman1970].

@cor:sdua-enriques-severi has its name from a lemma of Enriques and Severi. Zariski generalized it to normal varieties in 1952 [@zariski1952].

Tate proved the residue theorem in 1968 by a trace of commutators [@tate1968]. His proofs do not depend on the characteristic, and he deduces that the sum of the residues is $0$ from the finiteness of $H^0(C, \mathcal{O}_C)$ and $H^1(C, \mathcal{O}_C)$. Our proof takes another way. It goes through the projective line and a check with integer coefficients.

The duality of @exr:sdua-linkage has older roots. Migliore and Nagel write in their notes that the roots of linkage are more than a century old, and that its modern form begins with Peskine and Szpiro in 1974 [@migliorenagel2002].

## Where it goes

Chapter 6 uses duality for curves: @cor:sdua-smooth turns $H^1$ of a line bundle into the sections of another one, and this gives the theorem of Riemann and Roch. Chapter 7 uses it for surfaces, and @cor:sdua-connected for curves on them.

Mathlib [@mathlib2026] has regular sequences, `RingTheory.Sequence.IsRegular`. It also has the theorem of Rees, `ModuleCat.exists_isRegular_tfae`, which contains part 1 of @lem:sdua-depth. In the version of November 2026 we did not find Cohen-Macaulay rings, $\operatorname{Ext}$ sheaves or dualizing sheaves there.

## Other books

Hartshorne's textbook [@hartshorne1977] treats duality in its third chapter, over an algebraically closed field. The Stacks project [@stacksproject2026] builds the theory for complexes first and deduces the sheaf $\omega^\circ_X$ from it. For Cohen-Macaulay rings read Serre [@serre1965] and Eisenbud [@eisenbud1995]. Vakil [@vakil2025] also has a chapter on duality.
