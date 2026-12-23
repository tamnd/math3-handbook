---
title: Summary
---

- The carry of $[a] + [b]$ is a polynomial in the $p$-th roots of $a$ and $b$ (@prop:lwit-carry). With $x = \sum [x_i^{1/p^i}]p^i$ the roots disappear, and the components of a sum are values of polynomials.
- For each $\Phi \in \mathbb{Z}[X, Y]$ there are unique polynomials $\Phi_n$ over $\mathbb{Z}$ with $w_n(\Phi_0, \dots, \Phi_n) = \Phi(w_n(X), w_n(Y))$ (@thm:lwit-integral). The reason is Dwork's criterion (@lem:lwit-dwork).
- $W(A)$ is a ring for each ring $A$, and each $w_n: W(A) \to A$ is a homomorphism (@thm:lwit-ring). One proves identities in polynomial rings over $\mathbb{Z}$, where the ghost map is injective.
- $FV = p$, $V(F(x)y) = xV(y)$ and $[ab] = [a][b]$ hold always. If $pA = 0$, then $F$ raises the components to the $p$-th power and $VF = p$ (@prop:lwit-frobenius).
- For a perfect ring $A$ of characteristic $p$, $W(A)$ is the only strict $p$-ring with the residue ring $A$, and maps lift uniquely (@thm:lwit-perfect, @thm:lwit-universal). In particular $W(\mathbb{F}_p) = \mathbb{Z}_p$ (@cor:lwit-unramified). For a perfect field $k$, $W(k)$ is a complete discrete valuation ring with the uniformizer $p$ (@cor:lwit-dvr).
- In mixed characteristic with a perfect residue field $k$ we have $\mathcal{O}_K = W(k)[\Pi]$, where $\Pi$ is a root of an Eisenstein polynomial of degree $e_K$ (@thm:lwit-mixed).
- The number of terms of $S_n$ grows fast. For a finite field @alg:lwit-add computes sums by Teichmüller digits.
- The cyclic extensions of degree $p^n$ in characteristic $p$ come from $F(y) - y = a$ with $a_0 \notin \wp(K)$ (@thm:lwit-artin-schreier).
- Sequences of $p$-th roots in $\mathbb{C}_p$ form a perfect ring $R$ of characteristic $p$ (@prop:lwit-tilt), and $W(R)$ maps onto the valuation ring of $\mathbb{C}_p$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $w_n$ | the n-th Witt polynomial, and the n-th ghost component of a Witt vector | @sec:lwit-polynomials |
| $S_n$ | the polynomial for the n-th component of a sum | @sec:lwit-polynomials |
| $P_n$ | the polynomial for the n-th component of a product | @sec:lwit-polynomials |
| $I_n$ | the polynomial for the n-th component of the negative | @sec:lwit-polynomials |
| $W(A)$ | the ring of Witt vectors over the ring A | @sec:lwit-ring |
| $W_n(A)$ | the ring of truncated Witt vectors of length n | @sec:lwit-ring |
| $V$ | the Verschiebung, the shift of the components to the right | @sec:lwit-frobenius |
| $F$ | the Frobenius of the ring of Witt vectors | @sec:lwit-frobenius |
| $[a]$ | the Witt vector with the components a, 0, 0 and so on | @sec:lwit-frobenius |
| $\wp$ | the map that takes y to F(y) - y | @sec:lwit-artin-schreier |
| $\operatorname{Tr}$ | the trace on Witt vectors over a cyclic extension | @sec:lwit-artin-schreier |
| $\theta$ | the map of Fontaine from W(R) to the valuation ring of the p-adic complex numbers | @sec:lwit-view |
| $K^\flat$ | the tilt of a perfectoid field K | @sec:lwit-view |
