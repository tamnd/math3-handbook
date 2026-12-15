---
title: Summary
---

- Polynomials over a field divide with remainder, and the remainder has smaller degree than the divisor (@prop:minp-division). The Euclidean algorithm computes the monic gcd $g$ and polynomials $s, t$ with $s a + t b = g$ (@prop:minp-bezout). Each polynomial of positive degree is a product of irreducible polynomials in one way, up to order and constant factors (@prop:minp-unique-factorization).
- For an operator $T$ and a polynomial $p$, the operator $p(T)$ replaces $x$ with $T$. The map $p \mapsto p(T)$ keeps sums and products, so polynomials in $T$ commute, and their kernels and images are invariant under $T$. If $Tv = \lambda v$, then $p(T) v = p(\lambda) v$, and the eigenvalues of $p(T)$ are the numbers $p(\lambda)$ (@prop:minp-spectral-mapping).
- The polynomials that kill $T$ are the multiples of one monic polynomial $m_T$, the minimal polynomial (@thm:minp-minimal-polynomial). Its roots are the eigenvalues of $T$. The minimal polynomial $m_{T,v}$ of a vector comes from the first linear relation in the Krylov sequence $v, Tv, T^2 v, \dots$, and $m_T$ is the lcm of the $m_{T,v_i}$ over a basis (@prop:minp-lcm).
- The Cayley-Hamilton theorem: $\chi_T(T) = 0$ (@thm:minp-cayley-hamilton). So $m_T$ divides $\chi_T$, and the two have the same irreducible factors. The proof with the adjugate works over each commutative ring. The substitution $\det(TI - T) = 0$ is not a proof.
- If $m_T = p_1^{e_1} \cdots p_k^{e_k}$ with distinct monic irreducible $p_i$, then $V$ is the direct sum of the invariant subspaces $V_i = \ker p_i(T)^{e_i}$, and the projections onto them are polynomials in $T$ that Bézout gives (@thm:minp-primary-decomposition).
- An operator is diagonalizable exactly when its minimal polynomial splits into distinct linear factors (@thm:minp-diagonalizable). A squarefree $m_T$ has $\gcd(m_T, m_T') = 1$, which the Euclidean algorithm tests without roots. Restrictions of a diagonalizable operator to invariant subspaces are diagonalizable.
- If $m_T$ splits, then $T = S + N$ in one way with $S$ diagonalizable, $N$ nilpotent and $SN = NS$, and $S$ and $N$ are polynomials in $T$ (@thm:minp-jordan-chevalley). Then $e^{tT} = e^{tS} e^{tN}$, and the series for $e^{tN}$ stops.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $F[x]$ | the polynomials in $x$ with coefficients in a field $F$ | @sec:minp-polynomials |
| $\gcd(a, b)$ | the monic greatest common divisor of two polynomials | @sec:minp-polynomials |
| $m_T$ | the minimal polynomial of an operator $T$ | @sec:minp-minimal-polynomial |
| $m_{T,v}$ | the minimal polynomial of the vector $v$ under $T$ | @sec:minp-minimal-polynomial |
