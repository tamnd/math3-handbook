---
title: Summary
---

- A stochastic matrix has entries at least 0 and columns that add up to 1. It maps probability vectors to probability vectors, and the Markov chain $\mathbf{x}_{k+1} = P\mathbf{x}_k$ follows the probabilities of a random process from step to step.
- Each stochastic matrix has the eigenvalue 1, and each of its eigenvalues has $|\lambda| \le 1$. A steady state is a probability vector with $P\mathbf{q} = \mathbf{q}$.
- If some power of $P$ has positive entries, the chain is regular. Then the steady state is unique and the chain converges to it from each start, with the error shrinking like $|\lambda_2|^k$.
- PageRank is the steady state of the matrix $G = \alpha M + \frac{1 - \alpha}{n}J$ of a random surfer who follows links with the probability $\alpha$ and jumps at random otherwise. Its other eigenvalues have size at most $\alpha$, so the power method converges at the rate $\alpha^k$ on any web.
- The incidence matrix $B$ of a graph takes differences along the edges. The Laplacian matrix $L = D - A = B^{\mathsf T}B$ is symmetric and positive semidefinite, with the form $\mathbf{x}^{\mathsf T}L\mathbf{x} = \sum (x_i - x_j)^2$ over the edges.
- The nullity of $L$ is the number of connected components of the graph. The second smallest eigenvalue measures how well a connected graph hangs together, and the signs of its eigenvector suggest a cut.
- The system $\mathbf{x}' = A\mathbf{x}$ has the solutions $e^{\lambda t}\mathbf{v}$ for each eigenpair. For a diagonalizable $A$ each solution is $\sum c_ie^{\lambda_it}\mathbf{v}_i$, and the eigenvalues decide the phase portrait: saddle, node, spiral or center.
- The matrix exponential $e^{tA} = I + tA + t^2A^2/2! + \dots$ converges for each matrix, and $\mathbf{x}(t) = e^{tA}\mathbf{x}_0$ is the only solution with $\mathbf{x}(0) = \mathbf{x}_0$. For $A = SDS^{-1}$, $e^{tA} = Se^{tD}S^{-1}$. In general $e^{A+B} \ne e^Ae^B$.
- The system $\mathbf{x}' = A\mathbf{x}$ is stable when each eigenvalue has a negative real part, and the iteration $\mathbf{u}_{k+1} = A\mathbf{u}_k$ when each eigenvalue has $|\lambda| < 1$. A real $2 \times 2$ system is stable exactly when $\operatorname{tr} A < 0$ and $\det A > 0$.
- Euler's method replaces $e^{hA}$ by $I + hA$. It is stable only when each $|1 + h\lambda_i| < 1$, so a stiff system forces a small step.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathbf{1}$ | the vector whose entries are all 1 | @sec:markov-chains |
| $L$ | the Laplacian matrix of a graph | @sec:laplacian |
| $e^{tA}$ | the exponential of a square matrix, the sum of the series $I + A + A^2/2! + \dots$ | @sec:matrix-exponential |
