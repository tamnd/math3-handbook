---
title: Summary
---

- Matrix coefficients of different irreducible representations are orthogonal, and those of $V$ have the mean square $\lVert v \rVert^2\lVert w \rVert^2/d_V$ (@thm:pewe-orthogonality).
- The character decides a representation up to isomorphism (@cor:pewe-characters).
- The operator $h \mapsto k * h$ with a continuous $k$ is compact and commutes with the translations $R_a$ (@lem:pewe-compact). Its eigenspaces for eigenvalues $\ne 0$ consist of matrix coefficients.
- The matrix coefficients span a dense subspace of $C(G)$ and of $L^2(G)$ (@thm:pewe-peter-weyl).
- A compact Lie group is a closed group of unitary matrices (@cor:pewe-faithful). A compact group with no small subgroups is a Lie group (@cor:pewe-compact-lie).
- $f = \sum_V d_V \, f * \chi_V$ in $L^2(G)$ (@thm:pewe-plancherel), and uniformly for smooth $f$ on a Lie group (@prop:pewe-smooth-series). The characters are an orthonormal basis of the class functions (@cor:pewe-class-functions).
- A unitary representation of a compact group is an orthogonal sum of finite-dimensional irreducible ones (@thm:pewe-unitary).
- $V$ occurs in $L^2(G/H)$ as often as the dimension of $V^H$ (@thm:pewe-frobenius).
- After $n$ steps of a conjugation-invariant walk the distance from Haar measure is at most $\frac12\big( \sum_{V \ne 1} d_V^2|r_V|^{2n} \big)^{1/2}$ (@thm:pewe-random-walk).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $d_V$, $\chi_V$ | the dimension and the character of $V$ | @sec:pewe-orthogonality |
| $\varphi_{v,w}$ | the matrix coefficient $\langle v, gw \rangle$ | @sec:pewe-orthogonality |
| $\mathcal{M}(V)$ | the span of the matrix coefficients of $V$ | @sec:pewe-orthogonality |
| $\mathcal{R}(G)$ | the algebra of the representative functions | @sec:pewe-orthogonality |
| $\widehat{G}$ | the set of the classes of irreducible representations of $G$ | @sec:pewe-orthogonality |
| $L_a$, $R_a$ | the translations $h(a^{-1}g)$ and $h(ga)$ | @sec:pewe-convolution |
| $f * h$ | the convolution on $G$ | @sec:pewe-convolution |
| $T_k$ | the operator $h \mapsto k * h$ | @sec:pewe-convolution |
| $\hat f(V)$ | the Fourier coefficient of $f$, a linear map of $V$ | @sec:pewe-plancherel |
| $\operatorname{Hom}_G(V, H)$ | the space of the $G$-maps $V \to H$ | @sec:pewe-unitary |
| $\operatorname{Ind}_H^G$ | the induced representation, as in $\operatorname{Ind}_H^G E$ | @sec:pewe-frobenius |
| $\mu_n$ | the law of the walk after $n$ steps | @sec:pewe-random-walk |
| $r_V$ | the factor of one step of the walk on $V$ | @sec:pewe-random-walk |
| $d_{TV}(\mu_n, \mu_G)$ | the total variation distance | @sec:pewe-random-walk |
