---
title: Notes
---

## History

Fejér's paper of 1916 collects what the theorem of Section 5.6 gives for nonnegative trigonometric sums [@fejer1916]. He writes that he had the algebra since 1910, except for the existence of a factor, and that the proof is due to F. Riesz. Riesz's own paper follows in the same volume and applies the theorem to power series with a positive real part [@riesz1916].

Schur studied power series that are bounded by $1$ in the unit disc [@schur1917b]. His algorithm takes one number from the series in each step, as in @exr:ztrf-schur-algorithm. A. Cohn's paper of 1922 is about the number of roots of an equation in a circle [@cohn1922].

Butterworth's paper of 1930 has six pages [@butterworth1930]. He factors $1 + x^{2N}$ into quadratic factors and builds one stage of the amplifier for each, with a valve between the stages. This is the idea of the sections of Section 5.8.

## Where it goes

Chapter 7 uses @thm:ztrf-fejer-riesz to build wavelets. The numbers $\gamma_n$ of @thm:ztrf-schur-cohn return in the prediction of stationary signals, where each of them is a correlation.

## Other books

[@oppenheimschafer2010, Chapters 3, 5, 6 and 7] covers this chapter for engineers, with many forms of a filter and their rounding errors.

Mathlib [@mathlib2026] has the geometric series as `hasSum_geometric_of_norm_lt_one`, and the product of two series as `tsum_mul_tsum_eq_tsum_sum_antidiagonal_of_summable_norm`. Poles are in `MeromorphicAt` and `meromorphicOrderAt`. We found neither @thm:ztrf-schur-cohn nor @thm:ztrf-fejer-riesz there. A Lean module for this chapter would be `Math3/C6/Ch05ZTransform.lean`.
