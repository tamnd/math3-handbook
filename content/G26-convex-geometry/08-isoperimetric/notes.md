---
title: Notes
---

## History

The story of Dido in @sec:isym-opening comes from Book 1 of the Aeneid [@vergil2026]. Steiner used the steps of @sec:isym-steiner in 1838, first for polygons and then for curves [@steiner1838, Sections 3 to 5]. Each step keeps the area, makes the perimeter smaller and gives a figure that is symmetric in an axis. He concluded that a figure of least perimeter for its area is symmetric in all directions, so it is a circle. This takes for granted that such a figure exists. The limit in @thm:isym-convergence does not need this. Hurwitz proved the plane inequality with Fourier series in 1902, first for convex curves and then for all rectifiable closed curves [@hurwitz1902]. @exr:isym-hurwitz follows his proof with Fourier series. Lindelöf found the polyhedra of @sec:isym-lindelof in 1869 [@lindelof1869]. The proof of Bonnesen's inequality in @sec:isym-bonnesen counts meeting points of moving circles, as in the integral-geometric proof of Santaló that Gage reviews [@gage2024].

Hales proved the honeycomb conjecture of @exr:isym-honeycomb, and he writes that L. Fejes Tóth proved it in 1943 for convex cells [@hales2001]. Fusco, Maggi and Pratelli proved the sharp quantitative inequality of @sec:isym-stability in 2008 [@fuscomaggipratelli2008]. Cicalese and Leonardi gave a second proof by a selection principle [@cicaleseleonardi2012].

## Where it goes

Section 9.6 of Chapter 9 uses the surface area $S(K)$ and the isoperimetric inequality of this chapter. Chapter 10 uses the Steiner symmetral of @prop:isym-steiner and the convergence of @thm:isym-convergence. Chapter 11 uses the surface area of @def:isym-surface-area. For sets that are not convex, the volume N20 treats Steiner symmetrization and the isodiametric inequality.

Mathlib [@mathlib2026] has the Hausdorff measure `MeasureTheory.Measure.hausdorffMeasure`, the diameter `Metric.diam`, the volume of a ball `EuclideanSpace.volume_ball`, and the inradius and circumradius of a simplex `Affine.Simplex.inradius` and `Affine.Simplex.circumradius`. A search of the pinned Mathlib for isoperimetric, isodiametric, Steiner and Bonnesen finds none of these words. So @exr:isym-lean-rectangle proves the inequality for rectangles from `four_mul_le_sq_add`.

## Other books

The open course notes of Hug and Weil [@hugweil2011] prove the Brunn-Minkowski inequality with its case of equality in Theorem 3.4.2.
