---
title: "Link: Newton's method for systems and the cost of the Newton system"
---

The methods of this chapter solve the equation $\nabla f(x) = 0$, and C1 solves nonlinear equations. C3 solves the linear systems inside each step. This section connects the three. The later chapters do not depend on it.

## Minimization as a system of equations {#sec:qnwt-link-systems link=C1,C3}

[[newton-method-systems|Newton's method for systems]] (@def:nle-newton-system) solves $F(x) = 0$ by the steps $J_F(x_k) p_k = -F(x_k)$. With $F = \nabla f$, the Jacobian matrix of $F$ is the Hessian $\nabla^2 f$, and the step is the Newton step @eq:qnwt-newton-system. So Newton's method for minimization is Newton's method for the system $\nabla f = 0$. Let $\nabla^2 f(x^*) \succeq \mu I$ and let $\nabla^2 f$ be $L$-Lipschitz. Then @thm:nle-newton-system holds with $\lVert \nabla^2 f(x^*)^{-1} \rVert \le 1/\mu$ and gives the error bound $(2L/\mu) \lVert e_k \rVert^2$ in a ball of radius below $\mu/(2L)$. @thm:qnwt-local-quadratic gives the factor $L/\mu$ in the same ball.

Minimization adds structure, and the methods use it.

| | C1: $F(x) = 0$ | this chapter: minimize $f$ |
| --- | --- | --- |
| the matrix | $J_F(x)$, any square matrix | $\nabla^2 f(x)$, symmetric |
| the solve | LU with pivoting, $2n^3/3$ flops | Cholesky, $n^3/3$ flops |
| the measure of progress | $\lVert F(x) \rVert$ | the value $f(x)$ |
| other solutions | none | maxima and saddle points |
| quasi-Newton update | Broyden, rank one | BFGS, rank two, symmetric |

A maximum or a saddle point also solves $\nabla f = 0$. The equation does not see the difference, but the value $f$ does. So the line search and the trust region test use $f$, and a positive definite matrix makes the step a descent direction.

### The secant method

In one variable the secant equation @eq:qnwt-secant reads $b_{k+1} (x_{k+1} - x_k) = f'(x_{k+1}) - f'(x_k)$. It fixes the number $b_{k+1}$: the slope of the secant of $f'$. The step $x_{k+2} = x_{k+1} - f'(x_{k+1})/b_{k+1}$ is then the [[secant-method|secant method]] (@def:nle-secant) applied to $f'$. By @thm:nle-secant-order its order is $(1 + \sqrt5)/2 \approx 1.618$ near a minimizer with $f''(x^*) > 0$, when $f'''$ is bounded. This is [[superlinear-convergence|superlinear convergence]] in the sense of @def:nle-superlinear.

In $n$ variables the secant equation gives $n$ equations for the $n(n+1)/2$ entries of a symmetric matrix, so a method must choose among many updates. Broyden's method for $F(x) = 0$ [@broyden1965] takes the smallest change in the Frobenius norm:
$$ B_{k+1} = B_k + \frac{(y_k - B_k s_k) s_k^{\mathsf T}}{s_k^{\mathsf T} s_k} , $$
a matrix of rank one that is not symmetric [@nocedal2006, Chapter 11]. BFGS keeps the matrix symmetric and positive definite, and @thm:qnwt-bfgs-superlinear keeps the superlinear convergence.

### The cost of the Newton system

A Newton step needs the Hessian and a [[cholesky-factorization|Cholesky factorization]] (@alg:cholesky of A1, treated again in Chapter 3 of C3) of about $n^3/3$ flops. A BFGS step costs $O(n^2)$ and stores $n^2$ numbers. An L-BFGS step costs $O(mn)$ (@prop:qnwt-two-loop) and stores $2mn$ numbers. For $n = 10^4$ and the memory $m = 10$:

| method | flops per step | numbers stored |
| --- | --- | --- |
| Newton by Cholesky | $3.3 \cdot 10^{11}$ | $10^8$ |
| BFGS | about $10^9$ | $10^8$ |
| L-BFGS | about $8 \cdot 10^5$ | $2 \cdot 10^5$ |

Large Hessians are often sparse, for example when $f$ is a sum of terms that each depend on a few variables. Then the sparse Cholesky factorization of C3 needs much less. The fill depends on the order of the variables (@thm:spm-fill-path). For the matrix of a $k \times k$ grid, nested dissection needs $O(k^3)$ flops (@thm:spm-nested-dissection-grid), that is $O(n^{3/2})$ for $n = k^2$.

### Inexact Newton

When even a sparse factorization is too expensive, inexact Newton methods solve the Newton system only approximately. The [[conjugate-gradient|conjugate gradient method]] (@alg:cgm-cg of C3) runs on $\nabla^2 f(x_k) p = -\nabla f(x_k)$ and stops when
$$ \lVert \nabla^2 f(x_k) p + \nabla f(x_k) \rVert \le \eta_k \lVert \nabla f(x_k) \rVert . $$ {#eq:qnwt-inexact}
If $\eta_k \to 0$, the convergence near $x^*$ is superlinear, and if $\eta_k = O(\lVert \nabla f(x_k) \rVert)$, it is quadratic [@nocedal2006, Theorem 7.2]. Conjugate gradients need only products $\nabla^2 f(x) v$. One product costs about one more gradient, by the difference $(\nabla f(x + hv) - \nabla f(x))/h$ or exactly by automatic differentiation. So the Hessian is never formed. The number of inner steps depends on the condition number of the Hessian (@cor:cgm-kappa-bound). If the Hessian is not positive definite, the method stops conjugate gradients at a direction of negative curvature [@nocedal2006, Section 7.1].

::: check chk:qnwt-link-systems
Let $f(x) = x^4/4 - x$. Do one step of the secant method on $f'$ from $x_0 = 2$ and $x_1 = 1.5$, and one Newton step from $x_1 = 1.5$. Then, for $n = 10^5$ and $m = 10$, compare the memory of a dense BFGS matrix with the memory of L-BFGS, in bytes of double precision numbers.
:::
