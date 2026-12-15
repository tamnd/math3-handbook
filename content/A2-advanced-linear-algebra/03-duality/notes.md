---
title: Notes
---

## History

The oldest part of this chapter is its last section. Edward Waring published the interpolation formula @eq:dual-lagrange in 1779 [@waring1779], as a sum of products over the values at the nodes. Euler used it in 1783, and Lagrange gave it again in his lectures of 1795, so it carries his name. Newton and Cotes had found the weights of rules such as Simpson's rule around 1700, by integrating the interpolating polynomial. Gauss showed in 1814 that free nodes double the degree of exactness, the effect of @exr:dual-gauss-two-point.

Linear functionals came later, from analysis. Around 1900 Volterra, Hadamard and Fréchet studied functions whose arguments are themselves functions, and Hadamard named them functionals. Frigyes Riesz showed in 1909 that the continuous functionals on the continuous functions on an interval are integrals. Banach and his school made the dual of a normed space a central tool in the 1920s and 1930s. For spaces of finite dimension, the dual space, the dual basis and the annihilator took their present form in the textbooks of the 1940s and 1950s. Halmos built his book on finite-dimensional spaces around them [@halmos1958], with the aim of preparing the reader for Hilbert spaces. That the double dual is "natural" while the dual is not was one of the examples with which Eilenberg and Mac Lane introduced natural transformations in 1945.

## Where it goes

Chapter 8 compares $V^{*}$ with $V$ through an inner product. There each functional is $v \mapsto \langle v, u \rangle$ for one vector $u$, and the dual map becomes the adjoint $T^{*}$. Chapter 10 studies bilinear forms, which are maps $V \to V^{*}$, and Chapter 11 builds tensor products, whose elements pair with functionals. In analysis, the dual of a space of functions holds measures and distributions, and the Hahn-Banach theorem replaces the extension of a basis that this chapter used. Numerical analysis uses the dual basis of evaluations for interpolation, quadrature and finite element methods.

## Other books

[@roman2008, Chapter 3] treats the dual space and the annihilator in any dimension, with the result of @exr:dual-erdos-kaplansky. [@halmos1958, Chapter 1] is a classic account of dual spaces and annihilators in finite dimension, and its Chapter 2 adds the dual map. [@axler2024, Chapter 3] covers duality in its Section 3F, with the dual map and the rank of the transpose. [@hoffmankunze1971, Chapter 3] gives the same theory with many matrix computations and applies it to Lagrange interpolation. [@lang2002, Chapter 6] uses the trace form of @exr:dual-trace-form-field to study field extensions.
