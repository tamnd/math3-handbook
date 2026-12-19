---
title: Notes
---

## History

Pierre-Simon Laplace used the mean of $e^{itX}$ in his analytic theory of probabilities of 1812, to approximate the law of a sum of many errors by the normal law [@laplace1812]. Aleksandr Lyapunov proved the central limit theorem in 1901 for independent terms with a moment of the order $2 + \delta$, with characteristic functions [@lyapunov1901]. His proof was the first complete one for general laws.

Paul Lévy made characteristic functions a general tool in his book of 1925 [@levy1925]. It contains the inversion formula of @thm:chf-inversion and a first form of the continuity theorem. Salomon Bochner described the characteristic functions as the continuous positive definite functions in 1932 [@bochner1932]. Harald Cramér and Herman Wold reduced laws on $\mathbb{R}^d$ to laws on the line in 1936 [@cramerwold1936]. George Pólya gave his simple sufficient condition, @exr:chf-polya-general, in 1949 [@polya1949].

## Where it goes

Chapter 7 proves Lindeberg's central limit theorem for independent terms with different laws, with the bound of @cor:chf-second-order, and studies Gaussian vectors through their characteristic functions $e^{i \langle t, m \rangle - \langle t, C t \rangle / 2}$. It also proves the Berry-Esseen bound, which needs a smoothing inequality for characteristic functions. The Fourier transform of N8 is the characteristic function of a density, up to the sign of $t$ and a factor $2\pi$, and @prop:chf-density is its inversion theorem. Volume N5 treats the exponential of a complex variable, which this chapter only needs on the imaginary axis.

## Further reading

Rick Durrett (2019) gives the inversion formula, the continuity theorem and Pólya's criterion, with many exercises [@durrett2019, Section 3.3]. Patrick Billingsley (1995) proves the same results with the same tail bound [@billingsley1995, Section 26]. William Feller's second volume proves Bochner's theorem and treats stable and infinitely divisible laws [@feller1971].

## Lean

In Mathlib, `MeasureTheory.charFun μ t` is $\int e^{i \langle x, t \rangle} \, d\mu(x)$ for a measure $\mu$ on a real inner product space, and `charFun_apply_real` writes it on $\mathbb{R}$. The basic facts are `charFun_zero`, `charFun_neg` and `norm_charFun_le_one`, which @exr:chf-lean uses. Uniqueness, @thm:chf-uniqueness, is `Measure.ext_of_charFun`. Sums are `IndepFun.charFun_map_add_eq_mul` and `charFun_conv`, and the normal law is `charFun_gaussianReal`.

Lévy's continuity theorem is `MeasureTheory.ProbabilityMeasure.tendsto_iff_tendsto_charFun` in the file `LevyConvergence.lean`, and its tightness step is `isTightMeasureSet_of_tendsto_charFun`. The central limit theorem is `ProbabilityTheory.tendstoInDistribution_inv_sqrt_mul_sum_sub`, and the Cramér-Wold device is `tendstoInDistribution_iff_tendstoInDistribution_inner` in `CramerWold.lean`. Bochner's theorem and Pólya's criterion were not found in Mathlib.
