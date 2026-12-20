---
title: "Link: steepest descent and conjugate gradients"
---

C1 and C3 solve a symmetric positive definite system $Ax = b$ by iterations that are methods of this chapter in other words. This section puts the two views side by side and shows what conjugate gradients gain. The later chapters do not depend on it.

## Linear systems as minimization {#sec:gdes-link-cg link=C1,C3}

Let $A$ be symmetric positive definite. By @prop:itm-quadratic of C1, the quadratic @eq:itm-quadratic, $f(x) = \frac12 x^{\mathsf T} A x - b^{\mathsf T} x$, has the gradient $Ax - b = -r$, minus the residual. Its minimizer is the solution $x^* = A^{-1} b$, and $f(x) - f^* = \frac12 \lVert x - x^* \rVert_A^2$. Its constants are $\mu = \lambda_{\min}(A)$ and $L = \lambda_{\max}(A)$, so $\kappa$ is the condition number of $A$ in the norm 2.

| This chapter | C1 and C3 |
| --- | --- |
| the gradient $\nabla f(x)$ | minus the residual, $-r = Ax - b$ |
| the gap $f(x) - f^*$ | $\frac12 \lVert e \rVert_A^2$ with $e = x^* - x$ |
| gradient descent with the fixed step $t$ | Richardson iteration with $\alpha = t$ |
| exact line search | steepest descent |
| cyclic coordinate descent | Gauss-Seidel iteration |
| scaling by $\mathrm{diag}(A)^{-1/2}$ with $t = 1$ | Jacobi iteration |

With a fixed step, gradient descent is $x_{k+1} = x_k + t r_k$, the [[richardson-iteration|Richardson iteration]] of C3 (@def:cit-richardson). Its best step in @prop:cit-richardson-optimal is $2/(\lambda_{\min} + \lambda_{\max})$, with the spectral radius $(\kappa - 1)/(\kappa + 1)$. This is @prop:gdes-optimal-step with $\mu = \lambda_{\min}$ and $L = \lambda_{\max}$. With exact line search, gradient descent is the steepest descent of C1 (@def:itm-steepest-descent), whose step @eq:itm-line-search with $p = r$ is the step of the function `Exact`. Then @thm:itm-descent-rate gives $\lVert e_{k+1} \rVert_A \le \frac{\kappa - 1}{\kappa + 1} \lVert e_k \rVert_A$. Since $f - f^* = \frac12 \lVert e \rVert_A^2$, a rate $q$ for the A-norm is the rate $q^2$ for the gap, and this is @prop:gdes-exact-line-search. @fig:itm-zigzag shows the same zigzag as @fig:gdes-opening.

### Conjugate gradients

Gradient descent forgets: $x_{k+1}$ depends on $x_k$ and on nothing earlier. The [[conjugate-gradient|conjugate gradient method]] keeps one more vector, the previous direction, and makes each new direction A-conjugate to all earlier ones. By @thm:nla-cg-optimal, with $x_0 = 0$, the iterate $x_k$ minimizes the A-norm of the error over the Krylov space $\mathcal{K}_k(A, b)$, so it minimizes $f$ there. Gradient descent with any steps $t_0, \dots, t_{k-1}$ has $e_k = (I - t_{k-1} A) \cdots (I - t_0 A) e_0$, and its $x_k$ lies in the same space. So conjugate gradients at step $k$ are at least as good as gradient descent with the best $k$ steps.

The bound @thm:itm-cg-chebyshev is
$$ \lVert e_k \rVert_A \le 2 \Bigl( \frac{\sqrt\kappa - 1}{\sqrt\kappa + 1} \Bigr)^k \lVert e_0 \rVert_A , $$
the bound @eq:itm-cg-bound. The factor of a step is about $1 - 2/\sqrt\kappa$, against $1 - 2/\kappa$ for gradient descent with the best fixed step. A step of either method costs one product with $A$. The table gives the step counts that the bounds need to reduce the A-norm of the error by the factor $10^{-6}$.

| $\kappa$ | step $1/L$, factor $1 - 1/\kappa$ | best step or steepest descent | conjugate gradients |
| --- | --- | --- | --- |
| $10^2$ | $1375$ | $691$ | $73$ |
| $10^4$ | $138\,149$ | $69\,078$ | $726$ |

The gain is a factor of about $\sqrt\kappa$. Chapter 7 reaches $\sqrt\kappa$ in place of $\kappa$ for general $L$-smooth strongly convex functions. The Chebyshev iteration of C3 (@thm:cit-chebyshev-semi) is closest to it: its fixed coefficients need $\lambda_{\min}$ and $\lambda_{\max}$, as Chapter 7 needs $\mu$ and $L$. Conjugate gradients compute their coefficients from inner products and need neither.

C3 proves the bound again (@cor:cgm-kappa-bound) and applies it with a [[preconditioner|preconditioner]] $M$, where $\kappa(M^{-1} A)$ replaces $\kappa(A)$. The scaling of @sec:gdes-practice is the same idea for gradient descent. The step @eq:gdes-scaled with $DD^{\mathsf T} = \mathrm{diag}(A)^{-1}$ and $t = 1$ is $x_{k+1} = x_k + \mathrm{diag}(A)^{-1} r_k$, the [[jacobi-iteration|Jacobi iteration]] of C1 (@def:itm-jacobi). By @eq:gdes-contraction-factor and the argument of @exr:gdes-quadratic-steps, it converges from every start if and only if the eigenvalues of $\mathrm{diag}(A)^{-1} A$ are all below $2$. So the Jacobi iteration can fail for a symmetric positive definite $A$: its step $1$ may be too long.

### Least squares

For $f(x) = \frac12 \lVert Ax - b \rVert^2$ the gradient is $A^{\mathsf T}(Ax - b)$. Gradient descent is the Richardson iteration on the normal equations $A^{\mathsf T} A x = A^{\mathsf T} b$ of @thm:normal-equations. This is the Landweber iteration of @sec:gdes-least-squares, with $\kappa(f) = \kappa(A)^2$ by @prop:gdes-least-squares-constants. Conjugate gradients on the normal equations, run without forming $A^{\mathsf T} A$, are [[cgnr|CGNR]], and CGLS (@alg:cgm-cgls) is a careful way to run them. By @prop:cgm-cgnr-rate their factor for each step is $(\kappa - 1)/(\kappa + 1)$ with $\kappa = \kappa(A)$. So CGLS needs of order $\kappa(A)$ steps where the Landweber iteration needs of order $\kappa(A)^2$. [[lsqr|LSQR]] (@alg:cgm-lsqr) gives the same iterates in exact arithmetic (@thm:cgm-lsqr-cgls) and behaves better in floating point. CGLS and LSQR also show the semiconvergence of @fig:gdes-least-squares, and early stopping makes them regularization methods [@hansen2010].

For a small dense $A$, a factorization is better. The QR factorization gives an error of order $\kappa(A) u$ when the residual is small, and the normal equations give $\kappa(A)^2 u$. The rounding floor @eq:gdes-rounding with $\kappa(f) = \kappa(A)^2$ is of the second order, so the Landweber iteration reaches at best the accuracy of the normal equations.

Gradient methods are still the right tool in four cases.

- The matrix is large and sparse, or it is given only as a program that computes $Av$ and $A^{\mathsf T} w$. A factorization would need too much memory.
- A low accuracy is enough, or early stopping is the regularization.
- The variables are constrained, for example to a box or a simplex. Projected gradient (@sec:gdes-projected) handles such sets, and conjugate gradients do not.
- The function is not quadratic. The rates of this chapter need only smoothness and convexity, while conjugate gradients are a method for quadratics. Nonlinear variants of conjugate gradients exist [@nocedal2006].

### Coordinate descent and Gauss-Seidel

In the cyclic order, a step of coordinate descent on $f$ sets $(Ax - b)_i = 0$, so
$$ x_i \leftarrow \frac{1}{a_{ii}} \Bigl( b_i - \sum_{j \ne i} a_{ij} x_j \Bigr) $$
with the newest values of the other coordinates. One sweep is one step @eq:itm-gauss-seidel of the [[gauss-seidel-iteration|Gauss-Seidel iteration]]. C1 proves convergence for every symmetric positive definite $A$ (@prop:itm-gauss-seidel-spd) by a study of eigenvalues. This chapter explains why no condition on a step is needed: each step is an exact minimization along a line and lowers $f$ by $g_i^2 / (2 a_{ii})$, by @eq:gdes-coordinate-decrease. The Jacobi iteration is a scaled gradient step, which can be too long.

Successive over-relaxation fits the same frame. It multiplies each coordinate step by a factor $\omega$, and the same computation as for @eq:gdes-coordinate-decrease gives
$$ f\Bigl( x - \omega \frac{g_i}{a_{ii}} e_i \Bigr) = f(x) - \omega (2 - \omega) \frac{g_i^2}{2 a_{ii}} . $$
Each step lowers $f$ exactly when $0 < \omega < 2$, the condition of the Ostrowski-Reich theorem of C1 (@thm:itm-ostrowski-reich).

::: check chk:gdes-link-c1
Let $A$ be the $3 \times 3$ matrix with $1$ on the diagonal and $0.9$ everywhere else. Show that $A$ is positive definite. Find the eigenvalues of $\mathrm{diag}(A)^{-1} A$, and decide whether the Jacobi iteration converges for every start. Does the Gauss-Seidel iteration converge?
:::
