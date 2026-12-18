---
title: Notes
---

## History

Otto Hölder proved his inequality for finite sums in 1889, as an inequality between means [@holder1889a]. Hermann Minkowski proved the triangle inequality for $p$-th power sums in his book on the geometry of numbers [@minkowski1896], where convex bodies like the unit balls of @fig:lsp-unit-balls play the main part. Johan Jensen gave his inequality for convex functions in 1906 [@jensen1906].

In 1907 Ernst Fischer proved that $L^2$ is complete [@fischer1907]. In the same year Frigyes Riesz proved the equivalent statement that the square-summable coefficient sequences of an orthonormal system come from functions of $L^2$ [@riesz1907a]. He also represented each bounded linear functional on $L^2$ by an inner product [@riesz1907]. In 1910 Riesz introduced the spaces $L^p$ for $1 < p < \infty$ [@riesz1910]. He proved the inequalities of Hölder and Minkowski for integrals and found the dual of each $L^p$. W. H. Young proved his inequalities for convolutions in 1912 [@young1912].

The compactness test of @sec:lsp-compact goes back to Kolmogorov 1931, for functions on a bounded set [@kolmogorov1931], and to M. Riesz 1933, for all of $\mathbb{R}^n$ [@riesz1933]. [@hancheolsen2010] tells its history and gives a short proof.

## Where it goes

Chapter 9 uses @prop:lsp-l2-functional, in a proof by von Neumann, to find the density of one measure with respect to another. A later volume studies Hilbert spaces and the duals of the spaces $L^p$. In probability, P3 proves that conditional expectation exists by a projection in $L^2$, and adds convergence in law to the modes of @fig:lsp-modes.

## Other books

[@folland1999, Chapter 6] treats $L^p$ spaces, with duality and interpolation. [@steinshakarchi2005, Chapters 2 and 4] works with $L^1$ and $L^2$ of $\mathbb{R}^n$ and with Hilbert spaces. [@tao2011, Section 1.5] compares the modes of convergence, as in @fig:lsp-modes. [@billingsley1995, Sections 19 and 20] treats $L^p$ and the modes of convergence for probability.

In Mathlib [@mathlib2026], the norm $\lVert f \rVert_p$ is `MeasureTheory.eLpNorm`, and $L^p$ is `MeasureTheory.Lp`, with `MeasureTheory.MemLp` for its functions. Hölder's inequality is `ENNReal.lintegral_mul_le_Lp_mul_Lq`, Minkowski's inequality is `MeasureTheory.eLpNorm_add_le`, and Jensen's inequality is `ConvexOn.map_integral_le`. The completeness of $L^p$ is the instance `MeasureTheory.Lp.instCompleteSpace`. Convergence in measure is `MeasureTheory.TendstoInMeasure`, and Riesz's subsequence theorem is `MeasureTheory.TendstoInMeasure.exists_seq_tendsto_ae`. The density of continuous functions with compact support is `MeasureTheory.MemLp.exists_hasCompactSupport_eLpNorm_sub_le`. The projection theorem is `exists_norm_eq_iInf_of_complete_convex`, and the Riesz representation is `InnerProductSpace.toDual`.
