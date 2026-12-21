---
title: "Link: the lasso and ridge regression"
---

P2 treats ridge regression, an older relative of the lasso. This section compares the two penalties through their proximal operators. The later chapters do not depend on it.

## Two penalties on the same fit {#sec:prox-link-ridge link=P2}

[[ridge-regression|Ridge regression]] (@def:ols-ridge) minimizes $\lVert \mathbf{Y} - X\mathbf{b} \rVert^2 + \lambda \lVert \mathbf{b} \rVert^2$. Divide by $2$: this is the problem $\frac12 \lVert X\mathbf{b} - \mathbf{Y} \rVert^2 + \frac{\lambda}{2} \lVert \mathbf{b} \rVert^2$ of this chapter, with the design matrix $X$ in the place of $A$ and the responses $\mathbf{Y}$ in the place of $b$. It is Tikhonov regularization under another name. The lasso @eq:prox-lasso puts $\lambda \lVert \mathbf{b} \rVert_1$ in the place of the squared 2-norm. Both pull the coefficients towards $0$. Only the lasso sets some of them exactly to $0$.

The difference is clearest when the columns of $X$ are orthonormal, $X^{\mathsf T} X = I$. Then $\frac12 \lVert X\mathbf{b} - \mathbf{Y} \rVert^2 = \frac12 \lVert \mathbf{b} - X^{\mathsf T} \mathbf{Y} \rVert^2 + \frac12 \lVert \mathbf{Y} \rVert^2 - \frac12 \lVert X^{\mathsf T} \mathbf{Y} \rVert^2$, and each penalized problem is the proximal operator of its penalty at the least squares estimate $\hat{\boldsymbol{\beta}} = X^{\mathsf T} \mathbf{Y}$:
$$ \hat{\boldsymbol{\beta}}_{\text{ridge}} = \frac{1}{1 + \lambda} \hat{\boldsymbol{\beta}} , \qquad \hat{\boldsymbol{\beta}}_{\text{lasso}} = S_\lambda(\hat{\boldsymbol{\beta}}) . $$ {#eq:prox-ridge-lasso}
The first is @eq:prox-quadratic with $A = I$ and $b = 0$. The second is @prop:prox-soft-thresholding. Ridge regression multiplies every coefficient by the same factor, and no coefficient becomes $0$ unless it was $0$. The lasso moves every coefficient towards $0$ by the same amount $\lambda$, and sets to $0$ each coefficient with $\lvert \hat\beta_j \rvert \le \lambda$. So the lasso selects variables, and ridge regression does not. In @fig:prox-opening the ellipses of the fit touch the diamond of the 1-norm at a corner and the round ball at a smooth point.

For a general $X$, @prop:ols-ridge-svd gives the same picture in the singular coordinates: ridge regression multiplies the component along $\mathbf{v}_j$ by $d_j^2/(d_j^2 + \lambda)$. These coordinates mix all the variables, so the ridge estimate has no zero entries in general. The 1-norm is not invariant under rotations, and the zeros of the lasso appear in the coordinates of the variables.

The two paths show the same difference. The ridge path of @fig:ols-ridge-path is smooth in $\lambda$, and all coefficients reach $0$ only in the limit. The lasso path of @fig:prox-lasso-path is piecewise linear in $\lambda$: it is $0$ for $\lambda \ge \lambda_{\max}$ by @prop:prox-lasso-zero, and the variables enter one at a time as $\lambda$ decreases. In that figure two of the eight variables have not entered at $\lambda_{\max}/100$.

*The penalty of the elastic net.* The penalty $\lambda_1 \lVert \mathbf{b} \rVert_1 + \frac{\lambda_2}{2} \lVert \mathbf{b} \rVert^2$ has the proximal operator $S_{\lambda_1}(v)/(1 + \lambda_2)$ in each entry: threshold first, then shrink. When two columns of $X$ are almost equal, the lasso tends to pick one of them, and this penalty shares the weight between them.

*The choice of $\lambda$.* Both methods need a weight, and P2 chooses it by [[cross-validation]] (@def:ols-loocv). The ridge estimate is linear in $\mathbf{Y}$, so leave-one-out cross-validation needs one fit for each $\lambda$. The lasso estimate is not linear in $\mathbf{Y}$, so this shortcut fails. In practice one splits the data into $K$ parts, often $K = 10$, and fits the lasso path @alg:prox-lasso-path once for each part left out. The warm starts make a whole path cost a few times one fit.

*Sparse recovery.* Let $\mathbf{Y} = X \boldsymbol{\beta} + \text{noise}$ with more unknowns than observations, as in the lasso of @sec:prox-fista. Least squares cannot find $\boldsymbol{\beta}$, since the equations have many solutions. The lasso can, when $\boldsymbol{\beta}$ has few nonzero entries and the columns of $X$ are close to orthogonal on small sets. The theory of compressed sensing makes this precise.

As Bayes estimates, ridge regression is the posterior mode for a normal prior on $\boldsymbol{\beta}$, and the lasso is the mode for a Laplace prior.
