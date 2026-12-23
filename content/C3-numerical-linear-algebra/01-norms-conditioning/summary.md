---
title: Summary
---

- The condition number $\kappa(A) = \lVert A \rVert \, \lVert A^{-1} \rVert$ bounds how much a relative change of the data of $Ax = b$ can move $x$ (@eq:cond-kappa). Forward error is at most about condition number times backward error (@eq:cond-rule-of-thumb).
- The $p$-norms satisfy Hölder's inequality (@def:cond-p-norm, @thm:cond-holder). Every norm has a dual norm, the dual of the dual is the norm, and every $x \ne 0$ has a dual vector (@def:cond-dual-norm, @prop:cond-dual-dual). A norm is absolute exactly when it is monotone (@prop:cond-absolute-monotone).
- Operator norms are consistent, and a rank-one matrix has the norm $\lVert a \rVert \, \lVert b \rVert_D$ (@def:cond-consistent-norm, @lem:cond-rank-one). The 2-norm is bounded by the 1-norm and the $\infty$-norm (@prop:cond-two-norm-bound) and computed by the power method (@alg:cond-norm-two). The Schatten and Ky Fan norms depend only on the singular values (@def:cond-unitarily-invariant, @def:cond-schatten).
- The condition numbers of $x \mapsto Ax$, $b \mapsto A^{-1} b$ and $A \mapsto A^{-1}$ are at most $\kappa(A)$, and the last is equal to it (@prop:cond-matvec, @prop:cond-inverse-condition). With changes of relative size $\varepsilon$ in $A$ and $b$, the relative change of $x$ is at most $2 \varepsilon \kappa(A)/(1 - \varepsilon \kappa(A))$, and the first bound is sharp (@thm:cond-perturbation).
- The relative distance from $A$ to the singular matrices is $1/\kappa(A)$ in every operator norm, and the distance itself is $\sigma_n$ in the 2-norm (@thm:cond-gastinel-kahan).
- Skeel's condition number $\operatorname{cond}(A) = \lVert\, |A^{-1}| \, |A| \,\rVert_\infty$ does not change when the rows are scaled, and the best scaling of the rows makes $\kappa_\infty(DA)$ equal to it (@def:cond-skeel, @thm:cond-bauer-scaling, @alg:cond-skeel).
- The Hilbert matrices have $\kappa_\infty(H_n)$ growing by a factor of about 34 a step, computed exactly in rational arithmetic (@alg:cond-hilbert-exact). Vandermonde matrices grow exponentially too, more slowly on Chebyshev points (@fig:cond-vandermonde).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\lVert x \rVert_p$ | a norm named by its subscript: the $p$-norm of a vector, the operator norm of a matrix, the Frobenius norm with $F$, a Schatten norm with $S_p$, a Ky Fan norm with $(k)$ and the dual norm with $D$ | @sec:cond-vector-norms |
| $\kappa_p(A)$ | the condition number $\lVert A \rVert \, \lVert A^{-1} \rVert$ of a matrix $A$ in the norm named by its subscript | @sec:cond-problems |
| $\lvert A \rvert$ | the matrix of the moduli of the entries of $A$, with inequalities between such matrices entry by entry | @sec:cond-componentwise |
| $\operatorname{cond}(A)$ | Skeel's condition number $\lVert\, \lvert A^{-1} \rvert \, \lvert A \rvert \,\rVert_\infty$ of a matrix $A$, and $\operatorname{cond}(A, x)$ the componentwise condition number at $x$ | @sec:cond-componentwise |
