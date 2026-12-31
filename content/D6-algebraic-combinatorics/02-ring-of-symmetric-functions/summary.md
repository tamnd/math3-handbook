---
title: Summary
---

- The symmetric polynomials in $n$ variables form a ring $\Lambda_n$ with the $\mathbb{Z}$-basis $m_\lambda$, $\ell(\lambda) \le n$ (@prop:symf-monomial-basis). The ring $\Lambda$ of symmetric functions works for all $n$ at once. The map $\pi_n \colon \Lambda \to \Lambda_n$ is injective in each degree $d \le n$ (@prop:symf-truncation).
- The matrices with entries $0$ and $1$ give $e_\lambda = \sum_\mu M_{\lambda\mu} m_\mu$, triangular for the dominance order (@prop:symf-zero-one). So $\Lambda = \mathbb{Z}[e_1, e_2, \dots]$, with free generators (@thm:symf-fundamental).
- The identity $\sum_i (-1)^i e_i h_{n-i} = 0$ has a proof by a sign-reversing involution. The involution $\omega$ exchanges $e_n$ and $h_n$ (@thm:symf-omega), and $\Lambda = \mathbb{Z}[h_1, h_2, \dots]$ (@cor:symf-complete-generators).
- Newton's identities link $p_k$ to $e_k$ and $h_k$ over $\mathbb{Z}$ (@thm:symf-newton). Over $\mathbb{Q}$ the $p_k$ are free generators, and $h_n = \sum_{\lambda \vdash n} p_\lambda / z_\lambda$ is the cycle index of $S_n$ (@prop:symf-power-expansions). For a prime $q$, $f^q - f(x_1^q, x_2^q, \dots) \in q\Lambda$ (@prop:symf-prime).
- The principal specialization gives Gaussian binomial coefficients and their limits (@prop:symf-specializations). The exponential specialization reads off the coefficient of $x_1 \cdots x_n$ (@prop:symf-exponential).
- The plethysm $f[g]$ is a substitution for sums of monomials, and it keeps $\Lambda$ (@prop:symf-plethysm).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Lambda_n$ | the ring of symmetric polynomials in $x_1, \dots, x_n$ over $\mathbb{Z}$ | @sec:symf-polynomials |
| $m_\lambda$ | the monomial symmetric function of $\lambda$ | @sec:symf-polynomials |
| $\Lambda$ | the ring of symmetric functions | @sec:symf-ring |
| $\Lambda^n$ | the part of degree $n$ of $\Lambda$ | @sec:symf-ring |
| $\Lambda_{\mathbb{Q}}$ | the symmetric functions with coefficients in $\mathbb{Q}$ | @sec:symf-ring |
| $\pi_n$ | the map $\Lambda \to \Lambda_n$ that puts $x_i = 0$ for $i > n$ | @sec:symf-ring |
| $e_\lambda$ | the elementary symmetric function $e_{\lambda_1} e_{\lambda_2} \cdots$ | @sec:symf-elementary |
| $M_{\lambda\mu}$ | the number of $0$-$1$ matrices with row sums $\lambda$ and column sums $\mu$ | @sec:symf-elementary |
| $h_\lambda$ | the complete homogeneous symmetric function $h_{\lambda_1} h_{\lambda_2} \cdots$ | @sec:symf-complete |
| $\omega$ | the involution of $\Lambda$ with $\omega(e_n) = h_n$ | @sec:symf-complete |
| $p_\lambda$ | the power sum $p_{\lambda_1} p_{\lambda_2} \cdots$ | @sec:symf-power-sums |
| $z_\lambda$ | the number $\prod_i i^{m_i} m_i!$ | @sec:symf-power-sums |
| $\varepsilon_\lambda$ | the sign $(-1)^{\lvert \lambda \rvert - \ell(\lambda)}$ | @sec:symf-power-sums |
| $\operatorname{ex}$ | the exponential specialization $\Lambda_{\mathbb{Q}} \to \mathbb{Q}[t]$ | @sec:symf-specializations |
| $f[g]$ | the plethysm of $f$ and $g$ | @sec:symf-plethysm |
