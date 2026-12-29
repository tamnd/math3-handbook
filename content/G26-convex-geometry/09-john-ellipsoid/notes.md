---
title: Notes
---

## History

Ball opens his paper on discs in a regular tetrahedron with the theorem of Fritz John from 1948 [@john1948]: each convex body contains exactly one ellipsoid of largest volume. He states the condition of @thm:jhne-john with the contact points and the weights. He proves that the largest discs in a regular tetrahedron lie in its faces, by a proof that is closely related to John's theorem [@ball1992].

Ball proved the bounds of Section 9.6 in his paper on volume ratios [@ball1991]. His Theorems 1 and 2 give an affine image whose surface area is at most that of a regular simplex or of a cube with the same volume. He combined John's theorem with an inequality of Brascamp and Lieb from 1976, in a normal form that he had introduced in an earlier paper. His Lemma 5 is @thm:jhne-brascamp-lieb, and the proof of @thm:jhne-ball-general follows his lift to $\mathbb{R}^{n+1}$. Ball takes the $n$-th root in the volume ratio, and this book does not.

At the end of his Section 1, Ball remarks that a reverse form of the inequality of Brascamp and Lieb gives bounds for the volume of the least ellipsoid around a body. Among symmetric bodies the cross-polytope is the extreme body, and among all bodies the simplex. Barthe proved this reverse form [@barthe1998]. His Theorem 5 contains both @thm:jhne-brascamp-lieb and the inequality of @exr:jhne-barthe-reverse, and his Proposition 9 is part 1 of @lem:jhne-determinant. He writes that his method also gives a new proof of the inequality of Brascamp and Lieb. In dimension one it uses monotone maps, as Section 9.5 does, and for subspaces it uses the maps of Brenier and McCann. His Proposition 10 settles the cases of equality: a symmetric body with the volume ratio of the cube is a parallelotope, and a body with the volume ratio of the regular simplex is a simplex.

Khachiyan's paper of 1996 on the rounding of polytopes has the title *Rounding of polytopes in the real number model of computation* [@khachiyan1996]. Tao, Zhang and Lu describe the method of Section 9.7, with the start $\alpha_i = 1/m$ and the same step size, as the Frank-Wolfe method with Khachiyan's start [@taozhanglu2017]. Section 9.7 writes out the proof in full, with its own constants.

## Where it goes

Section 10.5 uses the uniqueness of the John ellipsoid. If for each direction an affine reflection that reverses it maps a body onto itself, then the body is an ellipsoid. The Banach-Mazur distance and the volume ratio lead to the local theory of normed spaces, where Ball uses them for the subspaces of $L_p$ [@ball1991].

In Mathlib [@mathlib2026] the positive definite matrices are `Matrix.PosDef`, and `Matrix.det` is the determinant. The matrices $u u^T$ are `Matrix.vecMulVec u u`, the weighted inequality of the means is `Real.geom_mean_le_arith_mean_weighted`, and Hölder's inequality for integrals is `ENNReal.lintegral_mul_le_Lp_mul_Lq`. Mathlib has no ellipsoids of largest or least volume, no John decompositions and no inequality of Brascamp and Lieb.

## Other books

Barvinok's notes [@barvinok2010] approximate a convex body by an ellipsoid in Section 30 and treat the volume ratio and almost Euclidean subspaces in Section 35.
