---
title: Notes
---

## History

Cantor showed in 1878 that a segment has as many points as a square, and Peano found his curve in 1890. Between 1890 and 1910 several faulty proofs of the invariance of dimension appeared, and the cases of $I$, $I^2$ and $I^3$ were settled [@engelking1978, notes to Section 1.1]. Brouwer proved in 1911 that $\mathbb{R}^n$ and $\mathbb{R}^m$ are not homeomorphic for $n \ne m$, in the paper "Beweis der Invarianz der Dimensionenzahl" [@hurewicz1941, Chapter I, §3].

In the same volume of Mathematische Annalen, Lebesgue described his bricks. He conjectured that small bricks always have $n + 1$ members with a common point [@hurewicz1941, Chapter I, §3]. His outline of a proof had a gap, which he filled only in 1921. The first proof was Brouwer's, in his paper of 1913 on the "Dimensionsgrad" [@engelking1978, notes to Section 1.8]. Menger in 1924 and Urysohn in 1925 proved $\operatorname{ind} \mathbb{R}^n = n$, and they found the theorem on subsets with interior points (@prop:eucd-interior). Our proof of it follows Engelking, who changes a proof of Sierpiński of 1922 a little. Engelking finds @thm:eucd-faces implicit in a paper of Eilenberg and Otto of 1938 [@engelking1978, notes to Section 1.8].

Urysohn introduced the Cantor-manifolds in 1925. Hurewicz and Menger, and independently Tumarkin, proved the Cantor-manifold theorem in 1928. The short proof by extension of maps into spheres is due to Hurewicz and to Kuratowski, in 1937 [@engelking1978, notes to Section 1.9]. Mazurkiewicz proved his theorem on cuts in 1929. Hurewicz proved in 1928 that the Hilbert cube is not countable-dimensional, and he defined the countable-dimensional spaces in the same paper [@engelking1978, notes to Section 1.8].

## Where it goes

The next chapter asks where a compactum of dimension $n$ fits, and it proves that the compactum embeds in $\mathbb{R}^{2n+1}$. The chapter on cohomological dimension reads $\dim X \le n$ from cohomology, in the spirit of @thm:covd-spheres. The chapters on continua study a stronger kind of unity than that of a Cantor-manifold: an indecomposable continuum is not the union of two proper subcontinua. The last chapter studies the Hilbert cube, whose infinite dimension @thm:eucd-hilbert-cube measures.

Dimension also meets measure. Hurewicz and Wallman prove that the Hausdorff dimension of a separable metric space is at least its dimension [@hurewicz1941, Chapter VII, §4]. The Hausdorff dimension need not be an integer: for the Cantor set it is $\log 2 / \log 3$. Volume N6 of this handbook studies the Hausdorff dimension.

## Other books

Hurewicz and Wallman prove the dimension of $\mathbb{R}^n$ in Chapter IV of their book, and they treat the Cantor-manifolds in Chapter VI [@hurewicz1941]. Their proof of @thm:eucd-faces is the one of Section 6.2. Engelking gives the theorems of this chapter in Sections 1.8 and 1.9 of his book [@engelking1978]. He proves @thm:eucd-faces by a map into the boundary of the cube, as described after its proof, and Lebesgue's covering theorem from it. Our proof of Lebesgue's theorem by the KKM lemma of Chapter 1 is a third route. For the Lean side, Mathlib [@mathlib2026] has the small inductive dimension as `HasSmallInductiveDimensionLE` and `smallInductiveDimension`, and the zero-dimensional spaces as `ZeroDimensionalSpace`. It has no covering dimension, no theorem on the dimension of $\mathbb{R}^n$, and no Brouwer fixed point theorem.
