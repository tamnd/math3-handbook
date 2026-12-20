---
title: Notes
---

## History

Bounded operators came from integral equations. Ivar Fredholm solved the equations of the second kind, $f - T_k f = g$ with a continuous kernel, as limits of finite linear systems in 1903 [@fredholm1903]. David Hilbert's communications of 1904 to 1910 began with integral equations [@hilbert1904]. The fourth, of 1906, turned them into forms in infinitely many variables, and called a form bounded when it stays bounded for $\sum x_i^2 \le 1$ [@hilbert1906]. In 1911 Issai Schur proved the test of @prop:bop-schur, and showed that $\pi$ is the best constant in Hilbert's inequality (@thm:bop-hilbert-inequality) [@schur1911].

The first duals were found in 1907. Frigyes Riesz and Maurice Fréchet showed, independently, that each bounded linear functional on $L^2$ is an inner product [@riesz1907; @frechet1907]. Riesz described the dual of $C[a, b]$ by Stieltjes integrals in 1909 [@riesz1909], and the dual of $L^p$ by $L^q$ in 1910 [@riesz1910]. His paper of 1918 on the equations $x - K x = y$ worked in the normed space $C[a, b]$ with the norm of operators, and began the theory of compact operators [@riesz1918].

Stefan Banach's book of 1932 [@banach1932] set up the space of bounded operators between Banach spaces, and called the dual of a space its conjugate space. It listed the bounded functionals on the spaces of sequences and of functions, as in this chapter, and used the duals to compare spaces.

## Where it goes

Chapter 4 proves that each normed space has many bounded functionals, by the Hahn-Banach theorem. It builds a functional on $\ell^\infty$ that is not of the form $\varphi_b$, and Section 4.7 makes it a Banach limit. Chapter 5 proves the bounded inverse theorem in Section 5.4, and with it the converse of @thm:bop-closed-range. Chapter 6 finds the duals of the spaces $L^p$, and Chapter 7 studies the weak* topology on a dual, with Alaoglu's theorem in Section 7.5. Chapter 8 defines the adjoint and the spectrum of an operator, and Section 8.5 proves the formula for the spectral radius. Chapters 9 and 10 study compact operators such as $V$ and $K$, and diagonalize $K$ and $V^* V$.

## Other books

[@folland1999, Section 5.1] defines bounded operators and dual spaces, and [@folland1999, Section 7.3] finds the dual of $C_0(X)$. [@brezis2011, Chapter 4] finds the duals of the spaces $L^p$, and the spaces $\ell^p$ are the case of counting measure.

In Mathlib [@mathlib2026], a bounded operator is a continuous linear map `E →L[𝕜] F`, with the norm `ContinuousLinearMap.opNorm` and its bound `le_opNorm`. The dual of a normed space is `StrongDual 𝕜 E`. The theorem `SeparatingDual.completeSpace_continuousLinearMap_iff` is @thm:bop-complete. `Units.isOpen` says that the invertible elements of a complete normed ring form an open set, and `NormedRing.inverse_one_sub` is the Neumann series. An isometric isomorphism is a `LinearIsometryEquiv`. The pairing of $\ell^q$ with $\ell^p$ is a special case of `lp.dualPairing`, with the bound `lp.norm_dualPairing`. That this map is onto the dual, as in @thm:bop-dual-ellp, is not yet in Mathlib.
