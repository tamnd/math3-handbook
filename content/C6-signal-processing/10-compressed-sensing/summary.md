---
title: Summary
---

- Compressed sensing recovers a sparse vector from few linear measurements, by basis pursuit with a fixed measurement matrix. The running vector with $8$ nonzero entries among $256$ comes back from $64$ random measurements (@ex:cpsr-vector).
- Basis pursuit recovers all $k$-sparse vectors if and only if the matrix has the null space property of order $k$ (@def:cpsr-null-space-property, @thm:cpsr-null-space).
- The restricted isometry constant $\delta_k$ measures how far a matrix is from keeping the lengths of $k$-sparse vectors (@def:cpsr-isometry). For unit columns $\delta_k \le (k-1)\mu$ (@prop:cpsr-coherence). Images of sparse vectors with disjoint supports are nearly orthogonal (@lem:cpsr-disjoint).
- If $\delta_{2k} < \frac13$, basis pursuit recovers every $k$-sparse vector (@thm:cpsr-exact-recovery). If $\delta_{2k} < \sqrt2 - 1$, the error is at most $C_0 \frac{\sigma_k(x)_1}{\sqrt k} + C_1 \varepsilon$ for all vectors and for data with an error up to $\varepsilon$ (@thm:cpsr-stable-recovery).
- A random matrix keeps the length of one vector with high probability (@lem:cpsr-concentration). A net and the union bound extend this to all $s$-sparse vectors with $\frac{24}{\delta^2} \big( s \log \frac{9eN}{s} + \log \frac2\eta \big)$ rows (@lem:cpsr-net, @lem:cpsr-subspace, @thm:cpsr-gaussian). Random signs satisfy the same condition (@prop:cpsr-signs).
- Basis pursuit for all $2k$-sparse vectors needs at least $\frac{1}{\log 9} k \log \frac{N}{4k}$ measurements (@lem:cpsr-packing, @thm:cpsr-lower-bound). Prony's method needs only $2k$ exact numbers, but it is not stable (@prop:cpsr-prony, @alg:cpsr-prony).
- Random rows of the Fourier matrix also work (@prop:cpsr-fourier). ADMM solves basis pursuit with cheap steps (@alg:cpsr-basis-pursuit), and iterative hard thresholding multiplies the error by $2\delta_{3k}$ in each step (@alg:cpsr-hard-thresholding, @thm:cpsr-hard-thresholding).
- In experiments success changes to failure in a narrow region near $m = k \log \frac{eN}{k}$ (@fig:cpsr-transition).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $h_S$ | the vector that agrees with $h$ on $S$ and is 0 elsewhere | @sec:cpsr-opening |
| $S^c$ | the set of the indices that are not in $S$ | @sec:cpsr-opening |
| $\delta_k$ | the restricted isometry constant of order $k$ | @sec:cpsr-isometry |
| $C_0$, $C_1$ | the constants in the stable recovery | @sec:cpsr-stable |
| $\lVert w \rVert_A$ | the smallest 1-norm of a vector with the image $w$ | @sec:cpsr-lower |
| $H_n$ | the matrix of the numbers $y_{i+j}$ in Prony's method | @sec:cpsr-lower |
| $H_k(u)$ | the $k$ entries of $u$ of largest size, with 0 for the others | @sec:cpsr-algorithms |
