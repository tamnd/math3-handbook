---
title: Notes
---

## History

Lorenz found sensitive dependence in 1961, when he restarted a weather model from numbers rounded to three digits. His paper of 1963 [@lorenz1963] reduced a model of convection to three equations, and plotted the successive maxima of $z$ as in @fig:chao-lorenz-map. It was read by meteorologists and hardly by mathematicians for ten years. Li and Yorke [@li1975] gave the word chaos its mathematical use. Devaney's definition, in the first edition of [@devaney2003] in 1986, became the one of the textbooks. Banks, Brooks, Cairns, Davis and Stacey [@banks1992] showed that its third condition follows from the first two.

Adler, Konheim and McAndrew [@adler1965] defined the topological entropy by open covers, after the entropy of Kolmogorov and Sinai for measures. Bowen [@bowen1971] and Dinaburg gave the definition by separated and spanning sets that this chapter uses. Misiurewicz and Szlenk [@misiurewicz1980] related it to lap numbers. Adler and Weiss [@adler1970] computed the entropy of the cat map by a Markov partition.

Oseledets [@oseledets1968] proved the multiplicative ergodic theorem, which gives the exponents of @def:chao-lyapunov-exponent for almost every point of an invariant measure. Ruelle and Takens [@ruelle1971] introduced the name strange attractor for turbulence. Hénon [@henon1976] found his map as a simpler model of the return map of the Lorenz system. Kaplan and Yorke [@kaplan1979] proposed their dimension in a conference volume of 1979. Bowen [@bowen1975] proved shadowing for hyperbolic sets. Tucker [@tucker2002] proved that the Lorenz attractor exists, with interval arithmetic and a normal form near the origin.

## Where it goes

Chapter 9 builds the horseshoe and the hyperbolic sets on which shadowing and positive entropy are proved in general. Chapter 11 turns the averages of @eq:chao-mean-log into Birkhoff averages and asks when they converge. Chapter 13 meets chaos again on the Julia sets of polynomials. N16, Chapter 8 defines the entropy of a measure and proves the variational principle, which relates it to @def:chao-entropy. The theorem of Oseledets belongs to the planned volume N42 Smooth Ergodic Theory and Rigidity.

## Other books

[@devaney2003] treats Devaney chaos, the shift, the Hénon map and symbolic dynamics, with many examples. [@strogatz2018, Chapters 9, 10 and 12] introduces the Lorenz system, its return map, Lyapunov exponents and the Hénon map through numerical experiments. [@lind1995] is the reference for the entropy of shifts of finite type. [@demelo1993] proves the theorem of Misiurewicz and Szlenk and treats the kneading theory of the entropy of unimodal maps. [@guckenheimer1983] discusses the geometric Lorenz attractor and strange attractors in general.

Mathlib defines the topological entropy of a map of a uniform space as `coverEntropy`, by covers in the style of Bowen and Dinaburg, with values in the extended reals [@mathlib2026]. `coverEntropy_eq_iSup_netEntropyEntourage` gives the version with separated sets, and `Metric.IsSeparated` the separated sets of a metric space. `coverEntropy_image_of_comap` and `coverEntropy_image_le_of_uniformContinuous` are the invariance of @thm:chao-entropy-conjugacy and the inequality for factors. `HasDerivAt.iterate` is the chain rule along an orbit behind @eq:chao-mean-log, used in @exr:chao-lean. The Hausdorff dimension is `dimH`. Lyapunov exponents, shadowing and the box-counting dimension are not in Mathlib.
