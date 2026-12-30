---
title: Summary
---

- A generalized Cartan matrix has $2$ on the diagonal, nonpositive integers off it, and $a_{ij} = 0$ exactly when $a_{ji} = 0$ (@def:gcmx-generalized-cartan). We use $a_{ij} = \langle \alpha_i^\vee, \alpha_j \rangle$, so $A = C^T$ for the matrix $C$ of A9, and the diagram has the arrows of A9 (@def:gcmx-diagram).
- $A$ is symmetrizable when $A = DB$ with $D$ positive diagonal and $B$ symmetric. This holds exactly when the products around each cycle agree in both directions (@prop:gcmx-cycles).
- An indecomposable matrix is of finite, affine or indefinite type when the Perron root of $2I - A$ is less than, equal to or greater than $2$. The transpose $A^T$ has the same type (@thm:gcmx-trichotomy). One positive vector often decides the type (@cor:gcmx-vector-test).
- Matrices of finite and affine type are symmetrizable, and the type is the sign pattern of $B$: positive definite, positive semidefinite and singular, or neither (@thm:gcmx-form). Proper parts of an affine matrix are of finite type (@prop:gcmx-affine-submatrix).
- The finite type gives the list of A9. The affine type gives seven infinite families and seven single diagrams, some untwisted and some twisted (@thm:gcmx-classification).
- The marks span the kernel of $A$ and the comarks span the kernel of $A^T$, and their sums are $h$ and $h^\vee$. The untwisted diagrams come from the highest root, with marks $1, \theta_1, \dots, \theta_\ell$ (@prop:gcmx-highest-root).
- A hyperbolic matrix is indefinite with all proper parts finite or affine. $E_{10}$ is one, with $\det E_{10} = -1$ (@prop:gcmx-e10), and no hyperbolic diagram has more than $10$ vertices (@exr:gcmx-rank-bound).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $A = (a_{ij})$ | a generalized Cartan matrix, with $a_{ij} = \langle \alpha_i^\vee, \alpha_j \rangle$ | @sec:gcmx-matrices |
| $N = 2I - A$ | the nonnegative matrix whose Perron root decides the type | @sec:gcmx-matrices |
| $D$, $B$ | the diagonal factor and the symmetric factor of a symmetrization $A = DB$ | @sec:gcmx-symmetrizable |
| $\delta$ | the positive vector in the kernel of an affine matrix | @sec:gcmx-trichotomy |
| $X_\ell^{(k)}$ | an affine diagram with the vertices $0, \dots, \ell$ | @sec:gcmx-classification |
| $T_{p,q,r}$ | the tree with three arms of $p$, $q$, $r$ vertices, the centre counted in each | @sec:gcmx-classification |
| $a_i$, $a_i^\vee$ | the marks and the comarks of an affine matrix | @sec:gcmx-marks |
| $h$, $h^\vee$ | the Coxeter number and the dual Coxeter number | @sec:gcmx-marks |
| $E_n$ | the tree with the path $1, 3, 4, \dots, n$ and the vertex $2$ joined to $4$ | @sec:gcmx-hyperbolic |
