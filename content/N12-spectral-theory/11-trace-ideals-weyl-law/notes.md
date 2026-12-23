---
title: Notes
---

## History

Weyl proved in 1912 that the eigenvalues of a membrane count its area, by bracketing with squares [@weyl1912], which answered a question of physicists about the radiation in a cavity. Carleman gave the first Tauberian proof in 1934, through the Green's function [@carleman1934], and the route of @sec:trid-weyl joins that idea with Karamata's theorem of 1931 [@karamata1931]. Kac's paper of 1966 [@kac1966] made the question of @sec:trid-opening famous. Gordon, Webb and Wolpert answered it in 1992 with two plane domains that are not congruent and have the same eigenvalues [@gordonwebbwolpert1992].

Ky Fan proved his inequality in 1951 [@fan1951]. Birman and Schwinger found their principle independently in 1961 [@birman1961; @schwinger1961]. The bound by $\int |V|^{3/2}$ was proved by Rozenblum in 1972, by Lieb in 1976 and by Cwikel in 1977, with three different methods [@rozenblum1972; @lieb1976; @cwikel1977]. Berezin proved the bound for $\sum_k (\lambda - \lambda_k)_+$ in 1972 [@berezin1972], and Li and Yau found the short proof by the Fourier transform in 1983 [@liyau1983]. Ivrii found the second term of Weyl's law in 1980 [@ivrii1980]. Pólya stated his conjecture in 1954 and proved it for domains that tile the plane in 1961 [@polya1961]. Filonov, Levitin, Polterovich and Sher proved it in 2023 for the disk, for planar sectors and for the Dirichlet problem in balls of every dimension, partly with a step checked by computer [@filonovlevitinpolterovichsher2023].

## Where it goes

N13 develops complex interpolation, the tool behind @thm:trid-kss, and the interpolation of the Schatten classes. T11 meets traces of a different kind in Selberg's trace formula, which expresses the heat trace of a compact hyperbolic surface by the lengths of its closed geodesics.

## Other books

Simon [@simon2005], Chapters 1 to 4, treats the Schatten classes, the trace and the operators $f(x) g(-i\nabla)$ in full. Reed and Simon [@reedsimon1978] give Weyl's law in Section XIII.15 and the Birman-Schwinger bound in Section XIII.3. Frank, Laptev and Weidl [@franklaptevweidl2022], Chapters 3 and 4, treat the Berezin-Li-Yau inequality and the Cwikel-Lieb-Rozenblum bound with their sharp constants. Lieb and Loss [@liebloss2001], Chapter 12, use the Birman-Schwinger principle.

## Mathlib

Mathlib [@mathlib2026] has the trace of a linear map on a finite-dimensional space, `LinearMap.IsSymmetric.trace_eq_sum_eigenvalues`, used in @exr:trid-lean-trace, and the singular values of a linear map between finite-dimensional inner product spaces, `LinearMap.singularValues`. It has no Schatten classes in infinite dimensions, no Karamata theorem and no Weyl law.
