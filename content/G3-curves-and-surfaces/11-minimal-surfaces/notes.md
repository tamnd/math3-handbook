---
title: Notes
---

## History

Lagrange posed the problem of the surface of least area with a given boundary in 1760, as an example of his new method of variations. He derived the minimal surface equation for graphs [@lagrange1760] (@exr:msf-lagrange-source). He found only the planes as solutions. Meusnier found the catenoid and the helicoid in 1785, and he saw that the condition means that the two principal radii of curvature are equal and opposite [@meusnier1785] (@exr:msf-meusnier-source). Scherk found his surface in 1835 by the separation of variables of @sec:msf-examples [@scherk1835], and Catalan proved in 1842 that the helicoid is the only ruled minimal surface besides the plane [@catalan1842].

Enneper in 1864 and Weierstrass in 1866 found the formulas of @sec:msf-weierstrass, which give all minimal surfaces from complex functions [@enneper1864; @weierstrass1866]. Plateau, a physicist, studied soap films for many years and stated the laws of their shapes in his book of 1873 [@plateau1873]. Bernstein proved his theorem in 1915 [@bernstein1915]. Radó and Douglas solved Plateau's problem for all curves in 1930 and 1931 [@rado1930; @douglas1931], and Douglas received one of the first two Fields Medals for this work in 1936 (@exr:msf-douglas-source).

Osserman's paper of 1964 began the global theory of complete minimal surfaces [@osserman1964]. Bombieri, De Giorgi and Giusti showed in 1969 that the theorem of Bernstein fails for graphs over $\mathbb{R}^n$ with $n \ge 8$ [@bombieri1969]. Jorge and Meeks found in 1983 the formula for the total curvature in terms of the topology [@jorge1983]. Costa found in 1984 the first new embedded example of finite total curvature since the catenoid [@costa1984]. Hoffman and Meeks proved that it is embedded, with the help of computer pictures [@hoffman1985] (@exr:msf-costa-source).

## Where it goes

The volume on the calculus of variations computes the second variation of area and studies stable minimal surfaces, for which the catenoid between two rings is the first example. It also proves the existence part of Plateau's problem. The volume on complex analysis gives the Weierstrass-Enneper formulas with holomorphic and meromorphic data, in which $g$ can have poles and the surfaces can have handles and ends. The volume on geometric flows studies the mean curvature flow, which moves a surface with the speed $H$ along its normal. By @eq:msf-first-variation it decreases the area as fast as possible, and the minimal surfaces are its stationary points. In higher dimensions the minimal submanifolds of Riemannian manifolds are critical points of volume, and they appear in the proofs of the positive mass theorem and of the Willmore conjecture.

## Other books

[@docarmo2016, Section 3-5] treats minimal surfaces in isothermal coordinates, with the catenoid, the helicoid, Enneper's surface and Scherk's surface. Its exercises include the Weierstrass-Enneper formulas and the associate family. [@pressley2010, Chapter 12] proves the first variation of area, the theorem on harmonic coordinates and the conformality of the Gauss map, and it gives many examples with pictures. Mathlib has harmonic functions on inner product spaces as `InnerProductSpace.HarmonicOnNhd`, and the hyperbolic functions with `Real.cosh_sq_sub_sinh_sq` [@mathlib2026]. It has no mean curvature of a surface.
