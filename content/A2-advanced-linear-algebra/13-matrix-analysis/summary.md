---
title: Summary
---

- A norm on $F^n$ gives the operator norm $\lVert A \rVert = \max_{\lVert x \rVert = 1} \lVert Ax \rVert$ (@def:man-operator-norm), which is submultiplicative (@prop:man-operator-norm-rules). The 1-norm and the max norm are the largest column and row sums, and the 2-norm is $\sigma_1$ (@prop:man-norm-formulas).
- The spectral radius $\rho(A)$ is the largest size of an eigenvalue (@def:man-spectral-radius). It is at most every operator norm (@prop:man-rho-norm), and some norm comes within $\varepsilon$ of it (@lem:man-norm-near-rho).
- Gelfand's formula $\rho(A) = \lim \lVert A^k \rVert^{1/k}$ (@thm:man-gelfand) shows that $A^k \to 0$ if and only if $\rho(A) < 1$. Then $I - A$ is invertible with the Neumann series as inverse (@prop:man-neumann).
- If $\kappa(A) \lVert E \rVert / \lVert A \rVert < 1$, a change of the data by the relative amounts $\lVert E \rVert / \lVert A \rVert$ and $\lVert e \rVert / \lVert b \rVert$ changes the solution by at most about $\kappa(A)$ times their sum (@thm:man-perturbation).
- A computed $y$ solves exactly a system with a change of $A$ of size $\lVert r \rVert_2 / \lVert y \rVert_2$ (@prop:man-backward-error), and the error is at most $\kappa(A) \lVert r \rVert / \lVert b \rVert$ in relative terms (@eq:man-residual-bound).
- The eigenvalues lie in the union of the Gershgorin discs, and a group of $k$ discs apart from the others holds $k$ of them (@thm:man-gershgorin). A strictly diagonally dominant matrix is invertible (@cor:man-diagonally-dominant).
- For $A = V \Lambda V^{-1}$ the eigenvalues of $A + E$ lie within $\kappa(V) \lVert E \rVert$ of those of $A$ (@prop:man-bauer-fike). A normal matrix has $\kappa_2(V) = 1$.
- For a Hermitian matrix, $\lambda_k$ is a max-min of the Rayleigh quotient (@thm:man-courant-fischer). So each eigenvalue moves by at most $\lVert E \rVert_2$ (@cor:man-weyl), and the eigenvalues of a principal submatrix interlace those of $A$ (@cor:man-interlacing).
- An irreducible nonnegative matrix has a simple eigenvalue $r = \rho(A) > 0$, the Perron root, with a positive eigenvector, and for a primitive matrix every other eigenvalue is smaller in size (@thm:man-perron-frobenius). The bounds of Collatz and Wielandt put $r$ between the least and the largest row sum (@cor:man-collatz-wielandt).
- A primitive Markov chain approaches its steady state like $\gamma^k$, where $\gamma$ is the second largest size of an eigenvalue (@thm:man-markov-rate).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\lVert x \rVert_{p}$ | a norm of a vector of $F^n$ or the operator norm of a matrix named by its subscript, $1$, $2$ or $\infty$ | @sec:man-norms |
| $\rho(A)$ | the spectral radius of a square matrix, the largest size of its eigenvalues | @sec:man-spectral-radius |
