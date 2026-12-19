---
title: Notes
---

## History

The theorems of @sec:stk-classical grew out of physics. Gauss proved cases of the divergence theorem in 1813, to compute the attraction of an ellipsoid [@gauss1813]. Green proved his identities for the potential in 1828 [@green1828], and Ostrogradsky proved the divergence theorem for a general solid. He presented it in Paris in 1826 and 1827, read a paper on the flow of heat with the theorem in St Petersburg in 1828, and published that paper in 1831 [@ostrogradsky1831]. In 1827 Gauss also defined the curvature of a surface by the area of its image on the sphere [@gauss1827], the first step to @sec:stk-link-g3.

The theorem on a surface and its edge appeared first in a letter from Thomson to Stokes of 2 July 1850. Stokes set it as question 8 of the Smith's Prize examination at Cambridge in February 1854 [@stokes1905], and the name of Stokes stayed with it (@exr:stk-katz1979). Katz tells this history in detail [@katz1979].

Volterra in 1889 [@volterra1889] and Poincaré in 1899 [@poincare1899] wrote integrals of higher order over manifolds in $n$ dimensions. They stated that the integral of a derived expression over a domain is the integral over its boundary. Cartan gave the formula its present shape, $\int_M d\omega = \int_{\partial M} \omega$, with his exterior derivative [@cartan1945]. Spivak's short book of 1965 made this statement the goal of a first course on several variables [@spivak1965], and Munkres followed with a longer treatment [@munkres1991].

Jordan stated and proved the separation theorem for plane curves in 1887 [@jordan1887], and Brouwer proved it for topological spheres in $\mathbb{R}^n$ in 1911 [@brouwer1911c]. Samelson's note of 1969 proved that each hypersurface that is a closed subset of $\mathbb{R}^n$ is orientable [@samelson1969]; the chapter proves the compact case by his idea (@exr:stk-samelson1969).

## Where it goes

Chapter 10 builds the de Rham cohomology, the closed forms modulo the exact forms. Stokes's theorem gives its first invariants: the integral $\int_{S^1} d\theta = 2\pi$ shows that $H^1(S^1) \ne 0$, and the area $4\pi$ shows that $H^2(S^2) \ne 0$. The integral over a compact connected oriented manifold gives the isomorphism $H^n(M) \cong \mathbb{R}$, and the degree of a map between such manifolds becomes an integer. Chapter 12 builds the volume forms that the left translations of a Lie group keep, as in @exr:stk-lie-orientable, and integrates over $SO(3)$ with them. G8, Riemannian geometry, uses the divergence theorem of @sec:stk-riemannian with the Laplace-Beltrami operator, and proves the Gauss-Bonnet theorem for compact surfaces with the connection form of @sec:stk-link-g3.

## Other books

[@lee2013, Chapters 15 and 16] is the closest source. Chapter 15 treats orientations, the orientation double cover and the boundary orientation, and Chapter 16 integrates forms and proves Stokes's theorem, also on manifolds with corners. [@spivak1965, Chapter 4] proves Stokes's theorem for singular chains, and Chapter 5 proves it for manifolds with boundary in $\mathbb{R}^n$. [@guillemin1974, Chapter 4] integrates forms on manifolds in $\mathbb{R}^n$, and its Chapter 2 proves the Jordan-Brouwer theorem with the degree modulo $2$.

Mathlib has the orientations of a module as `Orientation`, and the fundamental theorem of calculus `intervalIntegral.integral_eq_sub_of_hasDerivAt` (@exr:stk-lean) [@mathlib2026]. The divergence theorem on a box of $\mathbb{R}^{n+1}$ is `MeasureTheory.integral_divergence_of_hasFDerivAt_off_countable`. Mathlib does not yet have orientations of manifolds, the integral of a form over a manifold or Stokes's theorem for manifolds.
