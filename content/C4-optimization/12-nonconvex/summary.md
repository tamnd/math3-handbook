---
title: Summary
---

- Without convexity a critical point need not be a minimum. Gradient descent with the step $1/L$ on an L-smooth function that is bounded below reaches an ε-stationary point within $2L(f(x_0) - f_{\inf})/\varepsilon^2$ steps, and no first-order method can improve the order $1/\varepsilon^2$. Limit points of the iterates are critical (@def:ncvx-eps-stationary, @thm:ncvx-gd-stationary, @alg:ncvx-gd-stationary, @prop:ncvx-limit-points).
- The PL inequality $\frac12 \lVert \nabla f(x) \rVert^2 \ge \mu (f(x) - f_{\inf})$ holds for strongly convex functions, for some nonconvex ones such as $x^2 + 3\sin^2 x$, and for least squares of any rank with $\mu = \sigma_r^2$. Under it gradient descent converges linearly to a global minimizer. The Łojasiewicz inequality is its local form for analytic functions (@def:ncvx-pl, @prop:ncvx-strongly-convex-pl, @prop:ncvx-pl-example, @thm:ncvx-pl-linear, @prop:ncvx-least-squares-pl).
- A second-order stationary point has a zero gradient and a positive semidefinite Hessian. At a strict saddle the Hessian has a negative eigenvalue. On $\frac12 x^2 - \frac12 y^2 + \frac14 y^4$ the stable manifold of the saddle is the line $y = 0$, and the time spent near the saddle grows like $\log(1/\delta)$ (@def:ncvx-second-order-stationary, @def:ncvx-strict-saddle, @prop:ncvx-saddle-example).
- Gradient descent with a step below $1/L$ converges to a strict saddle only from a set of starts of measure zero. Perturbed gradient descent finds an ε-second-order stationary point in $O(L(f(x_0) - f_{\inf})/\varepsilon^2)$ steps up to logarithms. Newton's method is attracted by saddles (@thm:ncvx-saddle-measure-zero, @alg:ncvx-perturbed, @thm:ncvx-perturbed, @prop:ncvx-newton-saddle).
- Deciding whether a point is a local minimizer is NP-hard. A global minimum of an L-Lipschitz function to within $\varepsilon$ needs at least $L(b - a)/(2\varepsilon)$ evaluations in one variable, and Piyavskii's algorithm needs at most $L(b - a)/\varepsilon + 1$. In $n$ variables it needs about $(L/(2\varepsilon))^n$. Branch and bound uses relaxations as bounds (@thm:ncvx-local-min-hard, @def:ncvx-piyavskii, @alg:ncvx-piyavskii, @prop:ncvx-piyavskii-count, @prop:ncvx-lower-bound-dimension, @alg:ncvx-branch-bound).
- On a benign function every local minimizer is global and the other critical points are strict saddles. The Rayleigh quotient on the sphere is benign, the power method is gradient ascent on it, and principal components and the factorization $UV^{\mathsf T}$ have no bad local minima (@def:ncvx-benign, @thm:ncvx-rayleigh-landscape, @alg:ncvx-power, @prop:ncvx-baldi-hornik).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\varepsilon$ | a tolerance $\varepsilon > 0$, on the norm of the gradient or on the value of $f$ | @sec:ncvx-stationary |
| $L$ | a Lipschitz constant, of the gradient of $f$, or of $f$ itself for a global method | @sec:ncvx-stationary |
| $\mu$ | the constant $\mu > 0$ of the Polyak-Lojasiewicz inequality | @sec:ncvx-pl |
| $\theta$ | the exponent $\theta$ in $[1/2, 1)$ of the Lojasiewicz inequality | @sec:ncvx-pl |
| $\lambda_{\min}(\cdot)$ | the smallest eigenvalue of a symmetric matrix | @sec:ncvx-saddles |
| $\rho$ | the Lipschitz constant $\rho$ of the Hessian matrix of $f$ | @sec:ncvx-escape |
| $\ell_k$ | the sawtooth lower bound $\ell_k$ of Piyavskii's algorithm after $k$ evaluations | @sec:ncvx-hard |
| $\lambda_i$ | the $i$-th largest eigenvalue of a symmetric matrix | @sec:ncvx-benign |
