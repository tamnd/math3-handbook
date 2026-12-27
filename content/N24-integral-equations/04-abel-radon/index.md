---
title: Abel's equation and the Radon transform
---

A bead slides without friction along a bent wire. Give the time that it needs from each height to the ground. Can we find the shape of the wire? Niels Henrik Abel answered this question in the 1820s, and his answer solves an integral equation whose kernel is not bounded on the diagonal.

::: figure fig:abeq-cycloid {fig=n24-abeq-cycloid width=0.95}
Three beads start at rest at different heights on an arc of a cycloid. The four pictures show them at the start and after $\frac13$, $\frac23$ and all of the time of descent. They reach the ground together.
:::

The same equation is behind another question. An X-ray measures the integral of a density over a line. How do we find the density from these integrals? If the density depends only on the distance from one point, this is Abel's equation again. Johann Radon reduced the general case to this one in 1917, and today scanners in hospitals compute pictures from such data.

This chapter follows the equation from the wire to the scanner. First we solve it by a formula and see how much the solution loses in smoothness. For a general kernel we have no formula, but still a theorem on existence and uniqueness. Then we turn to functions on the plane. We prove Radon's formula, and we show that the lines that miss a disc determine the function outside the disc. The last section measures how errors in the data grow.

## Goals

After this chapter you can:

- solve Abel's equation for given data, and decide if a solution exists;
- say how fast the singular values of an integral of order $\beta$ decrease, and what this means for data with errors;
- treat an equation with a kernel that looks like Abel's only near the diagonal;
- find the curve on which a slide has a given time, and explain why the cycloid has the same time from each height;
- recover a radial function from its integrals over lines, by a formula and by a program;
- compute the value of a function at a point from the means of its line integrals;
- use Fourier series in the angle to decide what the lines that miss a disc determine;
- test if given data can be the line integrals of a function.

## Prerequisites

From Chapter 1 you need weakly singular kernels and equations of the first kind (@def:volt-weak, @lem:volt-weak-composition, @thm:volt-first-kind). From Chapter 3 you need two facts on singular values (@lem:hske-approximation-numbers).

From N6 you need Fubini's theorem (@thm:fub-tonelli, @thm:fub-fubini), dominated convergence with its rules for integrals with a parameter (@thm:mct-dominated, @thm:mct-parameter-continuity, @thm:mct-parameter-derivative), absolutely continuous functions (@thm:ldiff-ftc) and polar coordinates (@thm:cvar-polar). One exercise uses mollifiers (@prop:lsp-mollify). From N3 you need the Chebyshev polynomials (@def:sw-chebyshev-polynomial).

From N5 you need the functions $\Gamma$ and $B$ (@def:gz-beta, @prop:gz-beta-gamma, @thm:gz-reflection). Some exercises use residues (@thm:res-residue-theorem). From N7 you need the singular values of a compact operator (@def:cst-singular-values). From N8 you need Fejér's theorem for Fourier series (@thm:fejr-fejer), and the Fourier transform with its inversion and Plancherel's theorem (@thm:ftr-inversion, @thm:plch-plancherel).

Functions have complex values. Two functions in $L^1$ are equal if they are equal almost everywhere. The theorems of N6 for real functions are used for the real and the imaginary part.
