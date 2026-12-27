---
title: Summary
---

- An operator $A$ between Banach spaces is a Fredholm operator exactly when it has an inverse up to compact operators (@thm:gkrn-atkinson). For a Hilbert space this says that the class $[A]$ is invertible in the Calkin algebra. The index depends only on the class, and it is constant along a path of Fredholm operators (@cor:gkrn-calkin).
- By @eq:gkrn-essential the essential spectrum of $A$ is the set of all $\lambda$ for which $A - \lambda$ is not a Fredholm operator.
- If $a$ or $b$ is continuous, then $T(a) T(b) - T(ab)$ is compact (@prop:gkrn-semicommutator). No compact operator $K$ hides the symbol: $\lVert (T(a) + K)(z^n q) \rVert_2 \to \lVert aq \rVert_2$ (@lem:gkrn-translates).
- The Toeplitz algebra consists of the operators $T(a) + K$ with $a \in C(\mathbb{T})$ and $K$ compact. Modulo compact operators it is $C(\mathbb{T})$ (@thm:gkrn-toeplitz-algebra).
- For $a \in C(\mathbb{T})$ and compact $K$ the operator $T(a) + K$ is a Fredholm operator exactly when $a$ has no zero on $\mathbb{T}$, and its index is $-\operatorname{wind} a$ (@thm:gkrn-gohberg-krein). The proof joins $a = z^\kappa e^b$ to $z^\kappa$.
- For $a \ne 0$ one of the null spaces of $T(a)$ and $T(a)^*$ is 0 (@lem:gkrn-coburn). So the index of a Toeplitz operator gives both dimensions.
- The spectrum of $T(a)$ for a continuous $a$ is the curve $a(\mathbb{T})$ with all points around which it has a winding number other than 0 (@thm:gkrn-spectrum). The eigenvalues of the matrices $T_n(a)$ can miss most of it (@ex:gkrn-ellipse).
- If $I - BA$ and $I - AB$ are products of two Hilbert-Schmidt operators, then $\operatorname{ind} A = \operatorname{tr}(I - BA) - \operatorname{tr}(I - AB)$ (@thm:gkrn-trace-formula). For smooth $a$ this gives $-\frac{1}{2\pi i} \int \frac{a'}{a} \, dz$ (@cor:gkrn-trace-symbol).
- On a closed curve $\Gamma$ the operator $aI + bS + K$ with continuous $a$ and $b$ is a Fredholm operator on $L^2(\Gamma)$ exactly when $a^2 \ne b^2$ everywhere. The index is $+\operatorname{wind} \frac{a-b}{a+b}$ (@thm:gkrn-noether).
- The map $\omega \mapsto \frac{\omega - i}{\omega + i}$ carries $W_\sigma$ on $L^2(0, \infty)$ to $T(a)$ on $H^2$ (@prop:gkrn-cayley). So $W_\sigma$ is a Fredholm operator exactly when $\sigma$ has no zero, also not at infinity, and the index is $-\operatorname{wind} \sigma$ (@thm:gkrn-half-line).
- For a matrix symbol the condition is $\det a \ne 0$, and the index is $-\operatorname{wind} \det a$ (@thm:gkrn-matrix). Coburn's lemma is false for matrices, and an operator of index 0 need not be invertible (@ex:gkrn-matrix-null).
- For a symbol with jumps the curve is closed by segments. The operator is a Fredholm operator on $H^2$ exactly when the closed curve does not contain 0 (@thm:gkrn-jumps, @ex:gkrn-jump).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{ind} A$ | the index $\dim \ker A - \operatorname{codim} \operatorname{ran} A$ | @sec:gkrn-opening |
| $\operatorname{wind} a$ | the winding number of the curve of $a$ around 0 | @sec:gkrn-opening |
| $S$ | the singular Cauchy operator; the right shift is $T(z)$ | @sec:gkrn-opening |
| $\mathcal{K}$ | the compact operators on a Hilbert space | @sec:gkrn-atkinson |
| $[A]$ | the class of $A$ in the Calkin algebra $B(H) / \mathcal{K}$ | @sec:gkrn-atkinson |
| $\sigma_{\mathrm{ess}}(A)$ | the essential spectrum | @sec:gkrn-atkinson |
| $E_0$, $E_{jk}$ | the projection onto the constants, and the operator $z^k \mapsto z^j$ that sends all other powers to 0 | @sec:gkrn-commute |
| $T(a)$, $H(a)$, $\tilde a$ | the Toeplitz and the Hankel operator, and $\tilde a(z) = a(z^{-1})$, as in Chapter 10 | @sec:gkrn-commute |
| $\mathcal{T}$ | the Toeplitz algebra | @sec:gkrn-commute |
| $c$ | the reciprocal $\frac1a$ of a symbol, in Sections 4 to 6 | @sec:gkrn-gohberg-krein |
| $P$, $Q$ | the projection of $L^2(\mathbb{T})$ onto $H^2$, and $Q = I - P$ | @sec:gkrn-noether |
| $c$, $d$ | the functions $a + b$ and $a - b$ of a singular integral equation, in Section 7 | @sec:gkrn-noether |
| $t(\omega)$ | the map $\frac{\omega - i}{\omega + i}$ from the line to the circle | @sec:gkrn-half-line |
| $W_\sigma$ | the operator $u \mapsto P_{>} \mathcal{F}^{-1}(\sigma \mathcal{F} u)$ on $L^2(0, \infty)$ | @sec:gkrn-half-line |
| $H^2_N$ | the columns of $N$ functions in $H^2$ | @sec:gkrn-systems |
| $a^{\#}$ | the curve of $a$, closed by a segment at each jump | @sec:gkrn-systems |
