---
title: Notes
---

## History

Schwarz found his polyhedra around 1880 and published the example in his collected works [@schwarz1890]. It shows that the areas of inscribed polyhedra need not converge to the area of the surface. Integral, length and area are the three words in the title of Lebesgue's thesis of 1902 [@lebesgue1902].

Cauchy wrote a memoir on the lengths of curves and the areas of curved surfaces [@cauchy2009]. The formula of @sec:arco-cauchy has his name. The inequality of @sec:arco-eilenberg has the name of Samuel Eilenberg.

Federer has the coarea formula for Lipschitz maps in his paper on curvature measures [@federer1959]. One year later Fleming and Rishel gave the formula for functions whose gradient is a measure [@flemingrishel1960]. Weyl computed the volumes of tubes around submanifolds in 1939 [@weyl1939b].

## Where it goes

Chapter 4 extends both formulas from $\mathbb{R}^n$ to rectifiable sets. Section 6.4 proves the coarea formula for functions of bounded variation. Section 8.7 uses slices to cut currents.

## Other books

[@federer1969] has the area formula, the coarea formula and Eilenberg's inequality in great generality. [@evansgariepy2015] proves both formulas for Lipschitz maps, and [@krantzparks2008] is a second textbook.

The library Mathlib [@mathlib2026] has the case $m = N$ of @cor:arco-change, for an injective map with a derivative at each point of a measurable set. Its name is `MeasureTheory.lintegral_image_eq_lintegral_abs_det_fderiv_mul`.
