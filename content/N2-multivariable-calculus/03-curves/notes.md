---
title: Notes
---

## History

The length of a curve is one of the oldest problems of calculus. Archimedes trapped the circumference of the circle between the perimeters of regular polygons inside and outside it, and with the 96-gons he found $3\tfrac{10}{71} < \pi < 3\tfrac{1}{7}$ [@heath1897]. For almost two thousand years after him, no curve other than the circle and the line had a known length. Many mathematicians thought that no other algebraic curve could be rectified, that is, have a length equal to that of a segment that one can construct.

The first case came in 1657, when William Neile rectified the curve $y^2 = x^3$, the trace of $(t^2, t^3)$ of @exr:cur-lengths-practice. In 1658 Christopher Wren found that an arch of the cycloid is 8 times the radius of the wheel, as in @ex:cur-cycloid-length. Christiaan Huygens studied the cycloid for his pendulum clock. His book of 1673 defined the centre of curvature of a curve, the centre of our osculating circle, and used the curve that these centres trace [@huygens1673]. Newton and Leibniz then gave the length as an integral, our @thm:arc-length-integral, and Newton computed the radius of curvature with fluxions.

The frame of @def:frenet-frame and its equations came from two French mathematicians at the same time. Jean Frédéric Frenet found the equations in his thesis of 1847 and published them in 1852 [@frenet1852]. Joseph Alfred Serret found them independently and published them in 1851 [@serret1851], so they are often called the Frenet-Serret formulas. The definition of length by inscribed polygons, for all continuous curves, came later in the nineteenth century, with the curves of infinite length of @ex:cur-non-rectifiable. The four vertex theorem of @exr:cur-four-vertex is from 1909 [@mukhopadhyaya1909].

## Where it goes

Chapter 12 integrates functions and vector fields along curves, with the element of arc length $ds = \lVert \boldsymbol{\gamma}'(t) \rVert \, dt$ of this chapter. Chapter 14 does for surfaces what this chapter does for curves. It measures area with an integral of a speed, now the norm of a cross product, and its normal vector plays the part of $\mathbf{N}$. The curvature and the torsion are the start of differential geometry, where the curvature of a surface is measured by the curvatures of the curves on it.

## Other books

[@docarmo1976, Chapter 1] treats plane and space curves, the Frenet frame, the fundamental theorem of @rem:cur-fundamental-theorem and the four vertex theorem. [@rudin1976, Chapter 6] defines rectifiable curves by inscribed polygons and proves @thm:arc-length-integral. Mathlib has the derivative of a curve with values in a product or a normed space, `HasDerivAt`, and measures the length of a curve with its variation, `eVariationOn` [@mathlib2026].
