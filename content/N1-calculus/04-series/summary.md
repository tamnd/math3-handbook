---
title: Summary
---

- A series $\sum a_n$ converges when its partial sums $s_n = a_1 + \dots + a_n$ converge; the limit is its sum (@def:series-converges). The first terms change the sum but not the convergence (@prop:ser-tail).
- The geometric series $\sum r^n$ converges to $1/(1 - r)$ when $|r| < 1$ and diverges when $|r| \ge 1$ (@prop:ser-geometric). Telescoping series are the other kind whose sums we compute by hand.
- If $\sum a_n$ converges, then $a_n \to 0$ (@prop:ser-terms-to-zero). The converse is false: the harmonic series $\sum 1/n$ diverges, with $s_{2^k} \ge 1 + k/2$ (@prop:harmonic-diverges).
- A series with $a_n \ge 0$ converges exactly when its partial sums are bounded. Comparison (@thm:comparison-test), limit comparison and condensation decide many such series.
- The $p$-series $\sum 1/n^p$ converges exactly when $p > 1$ (@prop:p-series).
- The ratio test (@thm:ratio-test) and the root test: a limit $q < 1$ gives convergence, $q > 1$ divergence, and $q = 1$ no answer. The tail after $n$ is at most $a_{n+1}/(1 - q)$, which gives a stopping rule for a program (@alg:series-sum).
- An alternating series with terms that decrease to 0 converges, and its sum lies within $a_{n+1}$ of $s_n$ (@thm:alternating-series-test).
- Absolute convergence implies convergence (@prop:absolute-implies-convergent). A convergent series that does not converge absolutely converges conditionally.
- Every rearrangement of an absolutely convergent series has the same sum. A conditionally convergent series can be rearranged to any sum (@thm:riemann-rearrangement).
- The Cauchy product $c_n = \sum_{k=0}^n a_k b_{n-k}$ of two absolutely convergent series converges to the product of their sums (@thm:cauchy-product).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\sum_{n=1}^{\infty} a_n$ | the series with the terms $a_n$, or its sum | @sec:series-partial-sums |
| $\sum_{n=1}^{\infty} a_n = \infty$ | the partial sums tend to $\infty$ | @sec:series-partial-sums |
| $\sum_{n=1}^{\infty} a_{\sigma(n)}$ | the rearrangement of $\sum a_n$ by the bijection $\sigma$ | @sec:series-absolute |
