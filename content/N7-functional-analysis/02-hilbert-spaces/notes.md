---
title: Notes
---

## History

David Hilbert studied integral equations with a symmetric kernel as limits of linear systems in a series of six papers that began in 1904 [@hilbert1904]. The fourth paper of 1906 studied linear and quadratic forms in infinitely many variables that stay bounded on the sequences with a finite sum of squares [@hilbert1906]. This space is now $\ell^2$.

Jørgen Gram made functions orthogonal one after another in 1883, to expand them in series by least squares [@gram1883]. Erhard Schmidt gave the process its present form in his thesis, printed in 1907 [@schmidt1907]. In 1908 he described the square-summable sequences in the language of geometry, with distances, orthogonality and projections [@schmidt1908].

In 1907 four short notes in the Comptes rendus made $L^2$ a geometric space. Ernst Fischer proved that $L^2$ is complete [@fischer1907]. Frigyes Riesz proved that each square-summable sequence of coefficients for an orthonormal system comes from a function [@riesz1907a]. Riesz and Maurice Fréchet also found at the same time that each bounded linear functional on $L^2$ is an inner product with a fixed function [@riesz1907; @frechet1907]. Alfréd Haar built his system of step functions in his thesis of 1910 [@haar1910].

John von Neumann gave the axioms of an abstract Hilbert space in 1930 [@vonneumann1930], and used it for quantum mechanics in his book of 1932 [@vonneumann1932]. Pascual Jordan and von Neumann characterized the norms that come from an inner product by the parallelogram law in 1935 [@jordanvonneumann1935]. Peter Lax and Arthur Milgram proved their lemma on coercive bilinear forms in 1954, to solve parabolic equations [@laxmilgram1954].

## Where it goes

By @cor:hilb-dual, a Hilbert space is its own dual in the sense of Chapter 3, up to conjugation. Chapter 4 extends functionals by the Hahn-Banach theorem, and @prop:hilb-extension is the Hilbert space case, where the extension is unique. Chapter 8 defines the adjoint of a bounded operator through @thm:hilb-riesz-frechet.

Chapters 9 and 10 study compact operators, and prove that a compact self-adjoint operator has a complete orthonormal system of eigenvectors. The operator $K$ with kernel $\min(x, t) - xt$ of @sec:hilb-riesz is the first example, with eigenvectors $\sqrt{2} \sin(n \pi x)$. A later volume on partial differential equations uses Sobolev spaces like $H_0^1$ and @thm:hilb-lax-milgram for elliptic equations in several variables.

## Other books

[@folland1999, Chapter 5] proves the projection theorem, the Riesz representation and Parseval's identity. [@brezis2011, Chapter 5] proves the projection theorem for closed convex sets, the theorems of Stampacchia and Lax-Milgram, and the existence of a Hilbert basis. [@evans2010, Section 6.2] uses the Lax-Milgram theorem to find weak solutions of second-order elliptic equations.

In Mathlib [@mathlib2026], `parallelogram_law_with_norm` is @def:hilb-parallelogram-law, `Submodule.orthogonalProjectionOnto` is the orthogonal projection, and `Submodule.orthogonal_orthogonal_eq_closure` is @prop:hilb-perp-perp. The map $y \mapsto \langle y, \cdot \rangle$ is `InnerProductSpace.toDual`. A complete orthonormal system is a `HilbertBasis`, with `HilbertBasis.tsum_inner_mul_inner` for Parseval and `exists_hilbertBasis` for @prop:hilb-zorn. The trigonometric system is `fourierBasis`, and `hasSum_zeta_two` is @prop:hilb-basel. A coercive form is `IsCoercive`, and `IsCoercive.continuousLinearEquivOfBilin` gives @thm:hilb-lax-milgram.
