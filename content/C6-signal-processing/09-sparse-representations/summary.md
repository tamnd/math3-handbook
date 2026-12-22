---
title: Summary
---

- A best approximation with $k$ terms keeps the $k$ entries of largest size (@def:sprs-sparse). Its error is at most $\frac{\lVert x \rVert_1}{2\sqrt k}$ (@thm:sprs-stechkin).
- For functions with jumps and Lipschitz pieces the Haar error is at most of order $\frac1k$, and the Fourier error is of order $k^{-1/2}$ (@prop:sprs-piecewise).
- Among $N$ standard normal variables the largest size seldom exceeds $\sqrt{2 \log N}$ (@prop:sprs-largest-noise). Thresholding at this level is worse than an oracle by a factor of about $2 \log N$ at most (@thm:sprs-oracle, @alg:sprs-denoise).
- A redundant dictionary gives many representations of each vector (@def:sprs-dictionary). A representation with fewer than half the spark nonzero entries is the only sparsest one, and the spark is at least $1 + \frac1\mu$ (@def:sprs-spark, @def:sprs-coherence, @thm:sprs-uniqueness). The coherence is at least the Welch bound (@prop:sprs-welch).
- In two orthonormal bases a vector has $pq \ge \frac1{\mu^2}$ and $p + q \ge \frac2\mu$ (@thm:sprs-uncertainty).
- A program that finds the sparsest solution for every matrix also decides exact covers (@prop:sprs-exact-cover).
- For $k < \frac12(1 + \frac1\mu)$ orthogonal matching pursuit finds $x$ in $k$ steps (@def:sprs-pursuit, @alg:sprs-pursuit, @thm:sprs-pursuit), and basis pursuit has $x$ as its only solution (@def:sprs-basis-pursuit, @thm:sprs-basis-pursuit). A dual certificate proves this for one $x$ (@prop:sprs-dual-certificate).
- Dictionary learning alternates between sparse coding and least squares. Its error never grows, and its limit depends on the start (@alg:sprs-dictionary-learning, @prop:sprs-dictionary-learning).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{supp} x$ | the support of a vector, the set of the indices with a nonzero entry | @sec:sprs-opening |
| $\lVert x \rVert_0$ | the number of nonzero entries of x | @sec:sprs-opening |
| $\sigma_k(x)$ | the error of the best approximation of x with k nonzero entries; with the index 1 outside, the error in the 1-norm | @sec:sprs-opening |
| $S_\lambda$ | soft thresholding at the level lambda | @sec:sprs-denoising |
| $\operatorname{spark}(A)$ | the smallest number of dependent columns of A | @sec:sprs-dictionary |
| $\mu(A)$ | the mutual coherence of A | @sec:sprs-dictionary |
| $A_S$, $x_S$ | the columns of A and the entries of x with the indices in S | @sec:sprs-hardness |
| $\operatorname{sign}(x_S)$ | the vector of the signs of the entries with indices in S | @sec:sprs-basis-pursuit |
| $\lVert M \rVert_F$ | the Frobenius norm of a matrix | @sec:sprs-learning |
