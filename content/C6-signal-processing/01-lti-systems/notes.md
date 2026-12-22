---
title: Notes
---

## History

N. Wiener wrote his book on the extrapolation, interpolation and smoothing of stationary time series during the Second World War. It circulated in 1942 as a classified memorandum and appeared in print in 1949 [@wiener1949]. The best filter for removing noise carries his name, and Chapter 5 derives it.

The matched filter also comes from the radar work of those years. G. Turin's tutorial of 1960 [@turin1960] defines the filter, shows where it arises, and refers to a report by D. O. North of 1943 on the ratio of signal to noise in radar.

R. H. Barker described his codes at a symposium on communication theory in London in 1952, and the paper appeared in 1953 [@barker1953]. In 1961 R. Turyn and J. Storer proved that a Barker code of odd length has at most 13 signs [@turyn1961]. Codes are known only for the lengths 2, 3, 4, 5, 7, 11 and 13, apart from the length 1. P. Borwein and M. Mossinghoff [@borwein2014] showed in 2014 that a longer one would need more than $3.9 \cdot 10^{33}$ signs. Whether a longer one exists is an open question.

## Where it goes

Chapter 2 asks what is lost between the samples. Chapter 3 replaces $e^{i\omega}$ by a complex number $z$ and reads stability from the poles of a filter. Chapter 4 designs filters with a given frequency response, with the overshoot of @fig:ltis-hilbert as the first obstacle. Chapter 5 studies noise that is not white, by the transform of its autocorrelation. Chapters 6 and 7 replace the tones by short wave packets and by wavelets, which also know when something happens.

@thm:ltis-multiplier has versions for $\ell^p$ with other $p$. There no simple condition on $m$ is known for $1 < p < \infty$ with $p \ne 2$.

## Other books

A. V. Oppenheim and R. W. Schafer [@oppenheimschafer2010, Chapters 2 and 5] cover this chapter with many exercises from engineering. S. Mallat [@mallat2009, Chapters 2 and 3] starts from Fourier analysis and gives proofs close to ours.

Mathlib [@mathlib2026] has the parts of this chapter that belong to analysis. The spaces $\ell^p$ are `lp`, and the unit impulse is `lp.single`, with the value at its own index in `lp.single_apply_self`. The sum of the geometric response is `hasSum_geometric_of_norm_lt_one`, and `summable_geometric_iff_norm_lt_one` says when it exists. The step from the Cauchy-Schwarz inequality to the matched filter is `norm_inner_le_norm`. @thm:ltis-convolution and @thm:ltis-stability would be new. A Lean module for this chapter would be `Math3/C6/Ch01LtiSystems.lean`.
