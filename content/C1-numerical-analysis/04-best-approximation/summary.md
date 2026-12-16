---
title: Summary
---

- A best approximation from a subspace of finite dimension always exists (@thm:bap-existence). It is unique in the 2-norm (@prop:bap-unique-2-norm) and need not be unique in the 1-norm; in the max norm it is unique from $\mathcal{P}_n$.
- Least squares with the monomial basis leads to the Hilbert matrix, whose condition number grows by a factor of about 30 per row (@def:bap-hilbert, @fig:bap-hilbert). An orthogonal basis makes the normal equations diagonal (@eq:bap-ls-orth).
- Orthogonal polynomials satisfy a three-term recurrence (@thm:bap-three-term), and their zeros are real, simple and inside the interval (@prop:bap-zeros-real). The Legendre polynomials are the case $w = 1$.
- $T_n(\cos \theta) = \cos n\theta$ defines the Chebyshev polynomials (@def:bap-chebyshev-t). They satisfy $T_{n + 1} = 2x T_n - T_{n - 1}$, and $2^{1 - n} T_n$ has the least max norm among monic polynomials of degree $n$ on $[-1, 1]$ (@thm:bap-chebyshev-minimal).
- $p$ is the best uniform approximation of degree $n$ exactly when $f - p$ equioscillates at $n + 2$ points (@thm:bap-equioscillation). Alternation at any $n + 2$ points gives a lower bound for $E_n(f)$ (@prop:bap-de-la-vallee-poussin), and the Remez algorithm uses this to compute the best approximation.
- The Chebyshev coefficients of $f$ fall like $k^{-\nu - 1}$ when $f^{(\nu)}$ has bounded variation (@prop:bap-bv-decay) and like $\rho^{-k}$ when $f$ is analytic inside the Bernstein ellipse $E_\rho$ (@thm:bap-analytic-decay).
- The Chebyshev interpolant is within a factor $2 + \frac{2}{\pi} \log(n + 1)$ of the best approximation (@prop:bap-near-best), so in practice we interpolate in Chebyshev points and evaluate with Clenshaw's algorithm.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $E_n(f)$ | the error of the best uniform approximation of $f$ by polynomials of degree at most $n$ | @sec:bap-normed |
| $H_n$ | the Hilbert matrix of order $n$, with the entries $1/(i + j + 1)$ | @sec:bap-least-squares |
| $P_k$ | the Legendre polynomial of degree $k$ | @sec:bap-least-squares |
| $T_n$ | the Chebyshev polynomial of degree $n$, with $T_n(\cos \theta) = \cos n\theta$ | @sec:bap-chebyshev |
| $a_k$ | the Chebyshev coefficients of $f$ | @sec:bap-series |
| $E_\rho$ | the Bernstein ellipse, the image of the circle $\lvert z \rvert = \rho$ under $x = \frac{1}{2}(z + z^{-1})$ | @sec:bap-series |
