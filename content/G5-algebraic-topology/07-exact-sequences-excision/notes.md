---
title: Notes
---

## History

Jordan stated in 1887 that a closed curve in the plane with no self crossings cuts the plane into two parts [@jordan1887]. His proof treated polygons with care and the general case less so, and Veblen gave the first proof that was accepted as complete in 1905 [@veblen1905]. Brouwer proved the theorems of Section 7.4 and Section 7.6 in 1911 and 1912, with the degree of a map and simplicial approximation, and with no homology groups. He proved that $\mathbb{R}^m$ and $\mathbb{R}^n$ are not homeomorphic for $m \ne n$ [@brouwer1911b], the separation theorem in all dimensions [@brouwer1911c], and the invariance of domain [@brouwer1912]. Alexander proved the separation theorem again in 1922 with homology [@alexander1922]. He computed the homology of the complement of a set in a sphere from the set, by the method of @prop:exc-complements, and this became Alexander duality.

Mayer found in 1929 the relation between the Betti numbers of two complexes, of their union and of their intersection [@mayer1929]. Vietoris stated it for the homology groups in 1930 [@vietoris1930]. Both wrote equations between numbers and groups, not an exact sequence. The long exact sequence of a pair appeared in the 1940s, and Kelley and Pitcher named such sequences exact in 1947. Eilenberg and Steenrod then took homotopy invariance, the exact sequence of a pair and excision as axioms in 1952 [@eilenbergsteenrod1952]. They showed that the axioms, with the homology of a point, determine the homology of each finite complex (@exr:exc-eilenberg-steenrod). McCord proved in 1966 that finite spaces have the homology of polyhedra [@mccord1966].

## Where it goes

Chapter 8 uses the pairs $(X^k, X^{k-1})$ of the skeleta of a CW complex, as in the proof of @thm:shom-simplicial-singular, to build cellular homology. It also defines the degree of a map $S^n \to S^n$ with the generator of Section 7.4. Chapter 9 dualizes the long exact sequences, excision and the Mayer-Vietoris sequence to cohomology. Chapter 11 uses local homology to define orientations of manifolds, and it proves Poincaré duality by the Mayer-Vietoris sequence, with induction over open sets. G4 Section 1.2 uses @cor:exc-invariance-dimension, G4 Section 1.7 uses @cor:exc-boundary, and G4 Section 2.6 uses @thm:exc-invariance-domain. N3 Chapter 6 promised the invariance of dimension, which @cor:exc-invariance-dimension proves.

In Mathlib [@mathlib2026], the connecting homomorphism of a short exact sequence of complexes is `ShortComplex.ShortExact.δ`, and the exactness of the long sequence is `HomologicalComplex.HomologySequence` with `homology_exact₁`, `homology_exact₂` and `homology_exact₃`. The five lemma is `CategoryTheory.Abelian.isIso_of_epi_of_isIso_of_isIso_of_mono`, and the snake lemma is `ShortComplex.SnakeInput.snake_lemma`. The axioms of Eilenberg and Steenrod are `TopPair.HomologyPretheory` and `IsEilenbergSteenrod`. Excision for singular homology, the homology of spheres, the Mayer-Vietoris sequence, the Jordan-Brouwer theorem and the invariance of domain are not in Mathlib.

## Other books

Hatcher [@hatcher2002, Section 2.1 and Section 2.2] proves excision by barycentric subdivision in the same way, and draws many diagrams of exact sequences. His Section 2.B proves the Jordan-Brouwer theorem and the invariance of domain with @prop:exc-complements. Massey [@massey1991] develops the Mayer-Vietoris sequence first and derives many computations from it. Eilenberg and Steenrod [@eilenbergsteenrod1952] remain the source for the axioms and for the role of exact sequences.
