---
title: Iterative refinement
---

The computed $\hat{x}$ of a system has an error $e = \hat{x} - x$, and the error solves a linear system of its own: $Ae = A\hat{x} - b = -r$, where $r = b - A\hat{x}$ is the residual. We already have the factors of $A$, so a correction costs only $O(n^{2})$ flops. Solve $Ad = r$ and replace $\hat{x}$ by $\hat{x} + d$. If everything were exact, one step would give $x$. In floating point the question is how much the step gains, and the answer depends on the precision of the residual.

## The method

::: definition def:dls-refinement (Iterative refinement)
Let $\hat{L} \hat{U} \approx PA$ be computed factors and $x_0$ a computed solution of $Ax = b$. **Iterative refinement** repeats, for $k = 0, 1, 2, \dots$:

1. compute the residual $r_k = b - A x_k$;
2. solve $A d_k = r_k$ with the factors $\hat{L}$ and $\hat{U}$;
3. set $x_{k + 1} = x_k + d_k$.
:::

::: lean def:dls-refinement
:::

In the Go function `Refine` one step is the loop below. The flag `extra` selects the residual: `Residual` computes it in working precision, and `Residual2` computes it with a fused multiply-add and an error-free sum, so that it is accurate to about twice the working precision.

```go file=examples/C1/linsys/linsys.go region=refine
for i := 0; i < n; i++ { // r = b - Ax
    if extra {
        r[i] = Residual2(A[i], x, b[i])
    } else {
        r[i] = Residual(A[i], x, b[i])
    }
}
d := f.Solve(r) // solve Ad = r with the old factors
for i := range x {
    x[i] += d[i]
}
```

The residual is the dangerous step. Its entries are differences of nearly equal numbers $b_i$ and $(A x_k)_i$, so in working precision it has an absolute error of size $u (\lvert b \rvert + \lvert A \rvert \lvert x_k \rvert)$, which may be as large as the residual itself.

## Convergence

The following theorem separates the two sources of error: the solve with the old factors, and the residual.

::: theorem thm:dls-refinement (Convergence of iterative refinement)
Suppose that the computed correction satisfies $(A + E_k) d_k = r_k + f_k$, where $r_k = b - A x_k$ is the exact residual, and that the update $x_{k + 1} = x_k + d_k$ is exact. Let $\lVert \cdot \rVert$ be an operator norm, and suppose that $\lVert A^{-1} E_k \rVert \le \eta < \frac{1}{2}$ and $\lVert A^{-1} f_k \rVert \le \varphi$ for all $k$. Then the errors $e_k = x_k - x$ satisfy
$$ \lVert e_{k + 1} \rVert \le \frac{\eta}{1 - \eta} \lVert e_k \rVert + \frac{\varphi}{1 - \eta} , \qquad \limsup_{k \to \infty} \lVert e_k \rVert \le \frac{\varphi}{1 - 2\eta} . $$ {#eq:dls-refinement}
:::

::: proof
Put $F = A^{-1} E_k$. Since $\lVert F \rVert < 1$, the matrix $I + F$ is invertible with $\lVert (I + F)^{-1} \rVert \le 1/(1 - \eta)$ by the Neumann series, and $A + E_k = A(I + F)$. Since $r_k = -A e_k$,
$$ e_{k + 1} = e_k + d_k = (A + E_k)^{-1} \bigl( (A + E_k) e_k - A e_k + f_k \bigr) = (I + F)^{-1} A^{-1} (E_k e_k + f_k) . $$
Take norms: $\lVert e_{k + 1} \rVert \le (\eta \lVert e_k \rVert + \varphi)/(1 - \eta)$. The factor $c = \eta/(1 - \eta)$ is less than 1 because $\eta < \frac{1}{2}$. By induction $\lVert e_k \rVert \le c^{k} \lVert e_0 \rVert + \frac{\varphi}{1 - \eta}(1 + c + \dots + c^{k - 1})$, and the sum tends to $\frac{\varphi}{1 - \eta} \cdot \frac{1}{1 - c} = \frac{\varphi}{1 - 2\eta}$.
:::

::: lean thm:dls-refinement
:::

Now insert the sizes. By @thm:dls-wilkinson, $E_k$ is the backward error of a solve, so $\eta \approx \kappa(A) \gamma_{3n} n^{2} \rho_n$, and the condition $\eta < \frac{1}{2}$ asks that $A$ is not too ill conditioned for the precision. The term $f_k$ is the error of the residual.

- With the residual in working precision, $\lVert A^{-1} f_k \rVert \lesssim u \lVert \lvert A^{-1} \rvert (\lvert b \rvert + \lvert A \rvert \lvert x_k \rvert) \rVert$, which is of the size $\kappa(A) u \lVert x \rVert$. The limit is no better than the first solution: the forward error stays at $\kappa u$.
- With the residual in twice the precision, $f_k$ is the rounding of $r_k$ to working precision plus an error of order $\kappa u^{2}$. The rounding is $u \lvert r_k \rvert = u \lvert A e_k \rvert$, which belongs to the $\eta$ term. So $\varphi$ is of order $\kappa(A) u^{2} \lVert x \rVert$, and with the rounding of the update the limit is of order $u \lVert x \rVert$: the solution is correct to working precision [@moler1967].

Example: @fig:dls-refinement runs both kinds of refinement on $H_8$ from @sec:dls-backward. The working-precision residual moves the error around at the level $10^{-8}$; the doubled residual gives the rounded exact solution in two steps. Each step costs $2n^{2}$ flops for the residual and $2n^{2}$ for the solve, small next to the $\frac{2}{3} n^{3}$ of the factorization.

::: figure fig:dls-refinement {fig=c1-dls-refinement width=0.85}
The relative error of refinement on the Hilbert matrix of order 8, with $b$ the vector of ones and $\kappa_2 \approx 1.5 \cdot 10^{10}$, against the step $k$, on a scale of powers of ten. Both runs start at the error $1.0 \cdot 10^{-8}$ of LU with partial pivoting. With the residual in working precision (black) the error stays between $10^{-8}$ and $10^{-7}$. With the residual in twice the precision (accent) it is $1.3 \cdot 10^{-16}$ after one step and 0 after two: every entry is the correctly rounded solution.
:::

Refinement in working precision is still useful. It does not improve the forward error, but it can turn a solution with a poor componentwise backward error into one with a backward error of order $u$; one step is usually enough [@higham2002, Chapter 12]. This matters for solvers that are not backward stable entry by entry, such as elimination with a poor choice of pivots.

The theorem also works in the other direction. One can factor $A$ in a low precision, which is cheap on hardware with fast single or half precision, and refine with residuals in double precision. Then $\eta$ is of the size $\kappa(A) u_{\text{low}}$, and the method converges to a double precision solution as long as $\kappa(A) u_{\text{low}}$ is well below $\frac{1}{2}$ [@higham2002, Chapter 12].

Non-example: for the Hilbert matrix of order 12, $\kappa_2 \approx 1.7 \cdot 10^{16}$ and $\kappa u > 1$. Then $\eta$ is not small, the computed corrections can have no correct digits, and refinement need not converge at all.

::: pitfall pit:dls-refinement
Refinement with a residual computed in the same precision as the factors does not give more correct digits, however many steps one takes. To gain digits the residual must be computed more accurately than the factors.
:::

::: check chk:dls-refinement
1. Why does one step of refinement cost only $O(n^{2})$ flops?
2. In @thm:dls-refinement, what is the limit of the error if $\eta = \frac{1}{4}$ and $\varphi = 10^{-16}$?
3. Why can refinement not help when $\kappa(A) u \ge 1$?
:::
