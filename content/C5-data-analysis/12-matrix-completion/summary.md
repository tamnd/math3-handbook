---
title: Summary
---

- Matrix completion finds the hidden entries of a matrix that is close to a matrix of low rank. On the digits with half the pixels hidden it lowers the error on the hidden entries from 0.555 for the column means to 0.406 (@sec:mcp-opening).
- The nuclear norm is the sum of the singular values. It is the dual of the spectral norm (@eq:mcp-dual) and the convex envelope of the rank on the spectral unit ball (@prop:mcp-fazel). Its subgradients at $U_r \Sigma_r V_r^{\mathsf T}$ are $U_r V_r^{\mathsf T} + W$ with $W$ orthogonal to both spaces and $\lVert W \rVert_2 \le 1$ (@thm:mcp-subdifferential). It is the least value of $\frac12 (\lVert U \rVert_F^2 + \lVert V \rVert_F^2)$ over $Z = U V^{\mathsf T}$ (@thm:mcp-variational).
- Singular value thresholding $\mathcal{D}_\lambda$ is the proximal operator of $\lambda \lVert \cdot \rVert_*$ (@thm:mcp-svt). Hard thresholding solves the problem with the rank (@sec:mcp-svt).
- A matrix with its mass in few entries, or a mask with an empty row, cannot be completed (@prop:mcp-unrecoverable). For incoherent matrices, of the order of $r (n_1 + n_2) \log^2 n_2$ uniform samples suffice for nuclear norm minimization (@thm:mcp-recovery).
- Soft-impute fills the hidden entries and thresholds. It decreases the penalized objective at each step, and each limit point of its iterates is a minimizer (@thm:mcp-soft-impute, @alg:mcp-soft-impute).
- Alternating least squares on $U V^{\mathsf T}$ solves a ridge regression for each row (@prop:mcp-als-ridge). It decreases its objective, which is never below the convex one and has the same least value when $k$ is large enough (@thm:mcp-als-descent).
- Principal component pursuit splits a matrix into a low rank part and a sparse part (@prop:mcp-rpca).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\lVert A \rVert_*$ | the nuclear norm of $A$ | @sec:mcp-nuclear |
| $\langle A, B \rangle$ | the inner product $\operatorname{tr}(A^{\mathsf T} B)$ of matrices | @sec:mcp-nuclear |
| $\mathcal{D}_\lambda(A)$ | the singular value thresholding of $A$ at $\lambda$ | @sec:mcp-svt |
| $H_\tau(A)$ | the hard thresholding of $A$ at $\tau$ | @sec:mcp-svt |
| $\Omega$ | the set of observed positions | @sec:mcp-problem |
| $P_\Omega$ | the sampling operator | @sec:mcp-problem |
| $\mu(\mathcal{U})$ | the coherence of a subspace | @sec:mcp-problem |
| $f(Z)$ | the penalized objective of soft-impute | @sec:mcp-soft-impute |
| $F(U, V)$ | the objective of alternating least squares | @sec:mcp-als |
