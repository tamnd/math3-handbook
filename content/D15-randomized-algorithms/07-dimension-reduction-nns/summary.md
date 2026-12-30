---
title: Summary
---

- For a $k \times d$ matrix $G$ of independent standard normal entries and $f(x) = Gx/\sqrt k$, $\lVert f(x) \rVert^2 = \lVert x \rVert^2 Y/k$ with $Y \sim \chi^2(k)$, and $\mathbb{E}[e^{sY}] = (1 - 2s)^{-k/2}$ for $s < \frac12$ (@eq:dimr-length, @eq:dimr-mgf).
- With $D = \varepsilon^2/2 - \varepsilon^3/3$, both tails $\mathbb{P}(Y \ge (1 + \varepsilon)k)$ and $\mathbb{P}(Y \le (1 - \varepsilon)k)$ are at most $e^{-kD/2}$ (@lem:dimr-chi-square).
- The lemma of Johnson and Lindenstrauss: $k \ge 4 \ln n/D$ rows keep all squared distances among $n$ points within the factors $1 \pm \varepsilon$ with probability at least $1/n$, and $k \ge 6 \ln n/D$ rows with probability at least $1 - 1/n$ (@thm:dimr-jl). The number $k$ does not depend on $d$.
- A matrix of random signs does as well. The upper tail follows from $\mathbb{E}[Q^{2m}] \le \mathbb{E}[N^{2m}]$, and the lower tail from $\mathbb{E}[Q^4] \le 3$ (@thm:dimr-achlioptas).
- Such a map keeps inner products of vectors of length at most $1$ within $\pm\varepsilon$ (@prop:dimr-inner-product), and the cosine of the angle of two unit vectors within $\pm 2\varepsilon/(1 - \varepsilon)$. For the inner products of $n = 10^3$ points it needs $6516$, $1755$ and $365$ rows for $\varepsilon = 0.1$, $0.2$ and $0.5$ (@sec:dimr-keeps).
- The approximate near neighbour problem asks for a point within $cr$ of the query when a point within $r$ exists (@def:dimr-ann). A family is $(r, cr, p_1, p_2)$-sensitive if near points collide with probability at least $p_1$ and far points with probability at most $p_2$; its exponent is $\rho = \ln(1/p_1)/\ln(1/p_2)$ (@def:dimr-lsh).
- With $k = \lceil \log_{1/p_2} n \rceil$ and $L = \lceil n^\rho/p_1 \rceil$, $L$ hash tables answer a query with at most $4L$ distance computations and succeed with probability more than $0.38$; a returned point is always within $cr$ (@thm:dimr-lsh, @alg:dimr-lsh-query).
- Bit sampling is $(r, cr, 1 - r/d, 1 - cr/d)$-sensitive for the Hamming distance, with $\rho \le 1/c$ (@prop:dimr-bit-sampling).
- MinHash collides with probability $J(A, B)$, the Jaccard similarity (@prop:dimr-minhash). SimHash separates two vectors at the angle $\theta$ with probability $\theta/\pi$ (@prop:dimr-simhash).
- As of 2026-12-29, the bound $k = O(\varepsilon^{-2} \log n)$ is optimal for every map when $1/\min\{n, d\}^{0.4999} < \varepsilon < 1$, by Larsen and Nelson (@sec:dimr-known).
- As of 2026-12-29, bit sampling, MinHash and the family of Andoni and Indyk are optimal, up to terms that tend to $0$, among data-independent locality-sensitive families (@sec:dimr-known). This holds for a suitable radius $r$ and for families whose $p_2$ is not exponentially small in $d$. Data-dependent hashing does better.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $D$ | the number $\varepsilon^2/2 - \varepsilon^3/3$ in the bounds on $k$ | @sec:dimr-jl |
| $f(x)$ | the image $Gx/\sqrt k$ or $Rx/\sqrt k$ of a point $x$ | @sec:dimr-jl |
| $Y$ | the sum $Z_1^2 + \dots + Z_k^2$ of squares of independent standard normal numbers | @sec:dimr-jl |
| $Q$ | the sum $r_1 x_1 + \dots + r_d x_d$ with random signs $r_j$ | @sec:dimr-achlioptas |
| $\rho$ | the exponent $\ln(1/p_1)/\ln(1/p_2)$ of a locality-sensitive family | @sec:dimr-lsh |
| $g_j(p)$ | the key $(h_1(p), \dots, h_k(p))$ of the point $p$ in hash table $j$ | @sec:dimr-lsh |
| $J(A, B)$ | the Jaccard similarity $\lvert A \cap B \rvert/\lvert A \cup B \rvert$ | @sec:dimr-minhash |
| $h_g(x)$ | the SimHash value, $1$ if $\langle g, x \rangle \ge 0$ and $0$ otherwise | @sec:dimr-minhash |
