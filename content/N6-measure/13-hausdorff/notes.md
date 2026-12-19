---
title: Notes
---

## History

Constantin Carathéodory defined outer measures by axioms in 1914, gave his test for measurable sets, and built the linear measure of sets in space by covers of small diameter [@caratheodory1914]. This linear measure is $\mathcal{H}^1$.

Felix Hausdorff extended the construction in 1918 to measures of any order $s > 0$, with powers of the diameter [@hausdorff1918]. He showed that the Cantor set has a positive and finite measure of order $\log 2/\log 3$, so dimensions need not be whole numbers.

P. A. P. Moran found in 1946 the dimension of sets built from similar pieces that do not overlap much, as the root of $\sum_i r_i^s = 1$ [@moran1946]. John Hutchinson showed in 1981 that the attractor of contractions exists and is unique, and proved @thm:haus-self-similar under the open set condition [@hutchinson1981].

## Where it goes

The isodiametric inequality and a covering theorem of the kind proved in Chapter 10 give the exact constant $\kappa_n = 2^n/\alpha_n$ [@mattila1995, Chapter 4]. Geometric measure theory measures curves and surfaces in $\mathbb{R}^n$ with $\mathcal{H}^1$ and $\mathcal{H}^2$. Cantor sets come back in N10 Dynamical Systems, in symbolic dynamics, and invariant measures on such sets in a later volume on ergodic theory.

## Other books

[@falconer2014, Chapters 2 to 4] treats Hausdorff and box-counting dimension with no constant, as here, and the mass distribution principle. [@falconer2014, Chapter 9] proves @thm:haus-self-similar. [@mattila1995, Chapter 4] uses the normalised measure and proves the isodiametric inequality. [@folland1999, Chapter 11] and [@steinshakarchi2005, Chapter 7] are standard texts that cover Hausdorff measure and self-similar sets.

In Mathlib, the Hausdorff measure is `MeasureTheory.Measure.hausdorffMeasure`, written `μH[d]`, with no constant [@mathlib2026]. It is built by `MeasureTheory.OuterMeasure.mkMetric`, a metric outer measure in the sense of `MeasureTheory.OuterMeasure.IsMetric`, and `MeasureTheory.OuterMeasure.IsMetric.borel_le_caratheodory` is @thm:haus-metric-borel. The theorem `MeasureTheory.hausdorffMeasure_pi_real` says that $\mathcal{H}^n$ is Lebesgue measure on the type `ι → ℝ`, whose distance is $d_\infty$, so there the constant is $1$. On Euclidean $\mathbb{R}^n$ the constant $2^n/\alpha_n$ remains. The theorem `MeasureTheory.hausdorffMeasure_real` is part (1) of @prop:haus-lebesgue-line. The dimension is `dimH`, and `hausdorffMeasure_of_lt_dimH` and `hausdorffMeasure_of_dimH_lt` give @thm:haus-jump on each side of it. For @prop:haus-countable-stability there are `dimH_iUnion`, `Set.Countable.dimH_zero` and `LipschitzOnWith.dimH_image_le`, and `Real.dimH_of_nonempty_interior` gives the dimension of open sets. Mathlib has no self-similar sets and no box-counting dimension.
