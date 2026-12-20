---
title: Summary
---

- The least squares line of the fuel economy in the weight of the 392 cars is $\hat y = 46.217 - 7.647\, x$, with $x$ in 1000 pounds and $R^2 = 0.693$. Its residual vector is orthogonal to the column space.
- QR has an error of the order $u\,\kappa$ for a close fit, while the normal equations square $\kappa$. Centring gives the least condition number among shifts (@thm:linm-centring).
- A basis expansion keeps the model linear in $\beta$. Raw powers give $\kappa_2 \ge m^d$ for $\lvert x_i \rvert \ge m \ge 1$, and $\kappa_2 \ge 2^{d-1}$ on $[-1, 1]$ (@prop:linm-vandermonde).
- The splines of degree $k$ with $K$ knots form a space of dimension $k + 1 + K$ (@prop:linm-spline-dimension). The B-splines are a local, nonnegative and well conditioned basis of it.
- A categorical predictor enters by indicators, and an interaction term lets the slope differ by level. With the indicators the fit is the separate line of each level (@prop:linm-interaction).
- Residual plots show the bend and the growing spread of the cars. Hat values and Cook's distances find the cars that pull most.
- Least squares breaks down with one bad point, and the median resists half of the data (@thm:linm-breakdown). Huber's loss is convex with a bounded derivative (@prop:linm-huber-convex), and IRLS lowers its objective at each step (@thm:linm-irls-descent).
- The check loss $\rho_\tau$ has the sample quantiles as minimizers (@thm:linm-quantile-minimizer). Quantile regression is a linear program with an optimal fit through $p$ points (@thm:linm-quantile-lp).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\kappa_2(X)$ | the condition number of the design | @sec:linm-computing |
| $B_{j,k}(x)$ | the B-spline of degree $k$ that starts at the knot $t_j$ | @sec:linm-basis |
| $\varepsilon^*$ | the finite-sample breakdown point of an estimator | @sec:linm-robust |
| $\rho_c$ | the Huber loss with the cut-off $c$ | @sec:linm-robust |
| $\psi_c$ | the derivative of the Huber loss, $\max(-c, \min(c, r))$ | @sec:linm-robust |
| $w_i$ | the weight $\min(1, c/\lvert r_i \rvert)$ of observation $i$ in a step of iteratively reweighted least squares | @sec:linm-robust |
| $\rho_\tau$ | the check loss at the level $\tau$ | @sec:linm-quantile |
| $F_\tau$ | the objective of quantile regression at the level $\tau$ | @sec:linm-quantile |
