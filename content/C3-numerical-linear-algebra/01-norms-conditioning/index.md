---
title: Norms and conditioning
---

Take the matrix with the rows $(1, 1)$ and $(1, 1 + 10^{-10})$. Its two rows are almost parallel, so the two equations of $Ax = b$ describe two lines that cross at a small angle. For $b = (2, 2 + 10^{-10})$ the solution is $x = (1, 1)$. Change the second entry of $b$ by $10^{-10}$, to $2 + 2 \cdot 10^{-10}$, and the solution becomes $(0, 2)$. A change in the eleventh digit of the data changed the first digit of the answer. @fig:cond-opening shows the same effect with a larger angle, so that the eye can see it.

::: figure fig:cond-opening {fig=c3-cond-opening width=0.8}
The lines $x_1 + x_2 = 2$ and $x_1 + 1.2 x_2 = 2.2$ cross at $(1, 1)$. When the right side of the second line changes from $2.2$ to $2.4$ (dashed), the crossing moves to $(0, 2)$. Here $\delta = 0.2$ and $\kappa_\infty(A) = (2 + \delta)^2/\delta = 24.2$. With $\delta = 10^{-10}$ the lines could not be told apart in the picture, and $\kappa_\infty(A) \approx 4 \cdot 10^{10}$.
:::

No algorithm is to blame here. The problem itself magnifies changes of its data, and the condition number $\kappa(A) = \lVert A \rVert \, \lVert A^{-1} \rVert$ measures by how much. This chapter makes that measure precise. It needs norms of vectors and of matrices in more variety than A1 and A2 used, so it starts with them. Then it finds the condition numbers of the basic problems of linear algebra. It proves that $1/\kappa(A)$ is the relative distance from $A$ to the nearest singular matrix. It then measures changes entry by entry, which leads to Skeel's condition number and to the scaling of rows. The last section draws the condition numbers of two famous families of matrices.

The programs are in `examples/C3/mat/` and `examples/C3/norms/`, and each figure is drawn by a program in `figs/C3/` that checks its numbers.

## Goals

After this chapter you can:

- compute the $p$-norms of a vector, prove Hölder's inequality, and find the dual of a norm;
- say when a norm is absolute or monotone, and prove that the two properties are the same;
- compute the 1, 2, $\infty$ and Frobenius norms of a matrix, and bound one of them by the others;
- define the unitarily invariant norms, and compute the Schatten and Ky Fan norms from the singular values;
- find the condition numbers of $x \mapsto Ax$, of $b \mapsto A^{-1} b$ and of $A \mapsto A^{-1}$;
- prove the perturbation theorem for $Ax = b$ with changes in $A$ and $b$, and show that it is sharp;
- prove that $1/\kappa(A)$ is the relative distance from $A$ to the singular matrices;
- compute Skeel's condition number, and use the scaling of rows to make $\kappa_\infty$ small;
- explain why Hilbert and Vandermonde matrices are ill conditioned, and how fast they become so.

## Prerequisites

From N2 you need the [[norm|norm]] on $\mathbb{R}^n$ (@def:rn-norm), the [[max-norm|max norm]] and the [[one-norm|1-norm]] (@def:max-norm), [[equivalent-norms|equivalent norms]] (@def:equivalent-norms) and the [[operator-norm|operator norm]] (@def:operator-norm). From A1 you need the [[singular-value|singular values]] (@def:singular-value), the singular value decomposition (@thm:svd) and the image of the unit sphere (@prop:ellipse). You also need the [[spectral-norm|spectral norm]] and the [[frobenius-norm|Frobenius norm]] (@thm:norm-sigma), the [[condition-number|condition number]] (@def:condition-number) and the theorem of Eckart and Young (@thm:eckart-young). From A2 you need the operator norms and their formulas (@def:man-operator-norm, @prop:man-norm-formulas), the [[spectral-radius|spectral radius]] (@prop:man-rho-norm), the lemma on matrices near an invertible matrix (@lem:man-near-invertible) and the perturbation theorem (@thm:man-perturbation). From C1 you need the [[relative-condition-number|relative condition number]] (@def:flp-condition-number), the [[unit-roundoff|unit roundoff]] $u$, the [[hilbert-matrix|Hilbert matrix]] (@def:bap-hilbert), the [[vandermonde-matrix|Vandermonde matrix]] and the [[chebyshev-points|Chebyshev points]].
