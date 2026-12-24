---
title: Summary
---

- The spaces $\mathbb{K}^n$, $\ell^2$, $L^2(\mu)$ and $H_0^1$ are Hilbert spaces. In $H_0^1$, $|f(a)| \le \sqrt{a (1 - a)} \, \lVert f \rVert$ (@prop:hilb-h01).
- A norm comes from an inner product exactly when it satisfies the parallelogram law (@thm:hilb-jordan-von-neumann). The norms of $\ell^p$ for $p \ne 2$, of $c_0$ and of $C[0, 1]$ fail the law (@ex:hilb-law-fails).
- Each closed subspace $M$ gives $H = M \oplus M^\perp$, and $P_M x$ is the point of $M$ nearest to $x$ (@thm:hilb-decomposition). For each subspace, $(M^\perp)^\perp = \overline M$ (@prop:hilb-perp-perp). On a finite system the projection solves the normal equations (@alg:hilb-best).
- By the Riesz-Fréchet theorem, each bounded linear functional is $f(x) = \langle y, x \rangle$ for exactly one $y$, and $\lVert f \rVert = \lVert y \rVert$ (@thm:hilb-riesz-frechet). On $H_0^1$ the point value at $a$ has the tent $G_a$ as its vector (@ex:hilb-green).
- A complete orthonormal system gives $x = \sum \langle e_i, x \rangle e_i$ and Parseval's identity (@thm:hilb-parseval). Each Hilbert space has one (@prop:hilb-zorn), and a separable one is a copy of $\mathbb{K}^n$ or $\ell^2$ (@thm:hilb-separable).
- The Legendre polynomials, the functions $e^{i n x}$ and the Haar functions form complete systems (@prop:hilb-legendre, @thm:hilb-trig-complete, @prop:hilb-haar-complete). Parseval for $x$ gives $\sum 1/n^2 = \pi^2/6$ (@prop:hilb-basel).
- By the Lax-Milgram theorem, $-u'' + u = f$ with $u(0) = u(1) = 0$ has exactly one weak solution in $H_0^1$ (@thm:hilb-lax-milgram). The Galerkin error is at most $C / \alpha$ times the best error (@prop:hilb-galerkin).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $H_0^1$ | the space of the absolutely continuous functions $f$ on $[0, 1]$ with $f' \in L^2$ and $f(0) = f(1) = 0$, with the inner product of the derivatives | @sec:hilb-examples |
| $M^\perp$ | the orthogonal complement of a subspace $M$, the set of the vectors orthogonal to each vector of $M$ | @sec:hilb-projection |
| $P_M$ | the orthogonal projection onto a closed subspace $M$, which maps $x$ to its nearest point in $M$ | @sec:hilb-projection |
| $P_n$ | the Legendre polynomial of degree $n$, with $P_n(1) = 1$ | @sec:hilb-orthonormal |
| $\psi_{j,k}$ | the Haar function of level $j$ and position $k$, equal to $2^{j/2}$ and $-2^{j/2}$ on the two halves of $[k 2^{-j}, (k + 1) 2^{-j})$ | @sec:hilb-fourier |
