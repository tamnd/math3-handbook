---
title: Summary
---

- A valuation ring $V$ of $K$ contains $\alpha$ or $\alpha^{-1}$ for each nonzero $\alpha \in K$. It is local and integrally closed, and its finitely generated ideals are principal (@prop:dede-valuation-local). Valuation rings and valuations determine each other (@prop:dede-value-group).
- Every local subring of a field is dominated by a valuation ring of the field (@thm:dede-existence). So the integral closure of a ring in a field is an intersection of valuation rings (@cor:dede-intersection).
- For a Noetherian local domain of dimension $1$ these are equivalent: it is a DVR, it is integrally closed, its maximal ideal is principal, its nonzero ideals are the powers of the maximal ideal (@thm:dede-dvr). A field is a valuation ring and not a DVR.
- A Dedekind domain is a Noetherian integrally closed domain of dimension at most $1$. For a Noetherian domain this means that the localization at each nonzero prime is a DVR (@prop:dede-local). Fields are included.
- The integral closure of a Dedekind domain in a finite separable extension is a Dedekind domain (@prop:dede-closure). So rings of integers are Dedekind domains.
- A domain is Dedekind exactly when its nonzero fractional ideals are invertible (@thm:dede-invertible). Then they form a group, and each is a product of prime powers with exponents $v_{\mathfrak{p}}(I)$ (@thm:dede-factorization).
- Residues and valuations can be prescribed at finitely many primes (@prop:dede-crt). Every ideal has two generators, and the first can be any nonzero element (@prop:dede-two-generators).
- The class group is the group of nonzero fractional ideals modulo the principal ones. It is trivial exactly for principal ideal domains (@prop:dede-class-trivial). For $\mathbb{Z}[\sqrt{-5}]$ it has order $2$ (@prop:dede-class-z-sqrt-5).
- A finitely generated torsion-free module $M \ne 0$ over a Dedekind domain $R$ is projective and isomorphic to $R^{n-1} \oplus J$. The rank $n$ and the class of $J$ determine it (@thm:dede-steinitz).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $N(\alpha)$ | the norm $a^2 - db^2$ of an element $\alpha = a + b\sqrt d$ of $\mathbb{Z}[\sqrt d]$ | @sec:dede-opening |
| $v(\alpha)$ | the value of $\alpha$ under a valuation $v$, with $v(0) = \infty$ | @sec:dede-valuation |
| $v_{\mathfrak{p}}(I)$ | the exponent of a nonzero prime $\mathfrak{p}$ in $I$, and $v_{\mathfrak{p}}(\alpha) = v_{\mathfrak{p}}(\alpha A)$ | @sec:dede-dedekind, @sec:dede-fractional |
| $[a, b, c]$ | the Hermite form of an ideal of $\mathbb{Z}[\sqrt d]$, the lattice with the basis $a$, $b + c\sqrt d$ | @sec:dede-fractional |
| $I^{-1}$ | the inverse $\{\beta \in K : \beta I \subseteq A\}$ of a nonzero fractional ideal | @sec:dede-fractional |
| $\operatorname{Cl}(A)$ | the ideal class group of a Dedekind domain | @sec:dede-class-group |
| $[I]$ | the class of a nonzero fractional ideal $I$ in $\operatorname{Cl}(A)$ | @sec:dede-class-group |
| $N(I)$ | the norm of a nonzero ideal, the number of elements of $A/I$ | @sec:dede-class-group |
| $T(M)$ | the torsion submodule of $M$ | @sec:dede-modules |
