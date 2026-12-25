---
title: Notes
---

## History

Prony published his method in 1795, in a paper on the expansion of gases and vapors [@prony1795]. Donoho and Stark proved in 1989 that a sparse signal can be recovered from incomplete frequencies [@donohostark1989]. The subject got its present form in a few papers around 2005. Candès, Romberg and Tao recovered signals from random frequencies [@candesrombergtao2006], Candès and Tao introduced the restricted isometry constants [@candestao2005], and Donoho gave the field its name [@donoho2006]. Cohen, Dahmen and DeVore studied the null space property in general [@cohendahmendevore2009]. The short proof in @sec:cpsr-stable is from Candès's note of 2008 [@candes2008]. The proof for random matrices by nets is from Baraniuk, Davenport, DeVore and Wakin [@baraniuk2008]. Achlioptas proved the bounds for random signs in 2003, for random projections [@achlioptas2003].

Rudelson and Vershynin treated random rows of the Fourier matrix [@rudelsonvershynin2008]. Blumensath and Davies analyzed iterative hard thresholding [@blumensathdavies2009]. Donoho and Tanner compared the border in the experiments with the geometry of random polytopes [@donohotanner2009]. Lustig, Donoho and Pauly brought the method to magnetic resonance scanners [@lustig2007].

## Where it goes

The null space property and the isometry constants have versions for matrices of small rank, for vectors whose nonzero entries come in blocks, and for data that keep only the signs of the products. In all of them a random measurement and a convex problem work together. The Link section shows the first case.

## Other books

[@foucartrauhut2013] treats the subject with full proofs. Its Chapter 4 has the null space property, Chapter 6 the isometry constants, Chapter 9 random matrices, Chapter 10 the lower bounds, and Chapter 12 random frequencies.

Mathlib has some of the tools [@mathlib2026]. Nets are `Metric.IsCover`, and the volume of a ball is `EuclideanSpace.volume_ball`. The moment generating function of a normal variable is `ProbabilityTheory.mgf_gaussianReal`. Tail bounds for sums are in `ProbabilityTheory.HasSubgaussianMGF.measure_sum_ge_le_of_iIndepFun`, and `Nat.choose_le_pow_div` is the first step of our bound for $\binom Ns$. We found no null space property and no restricted isometry constant in Mathlib.
