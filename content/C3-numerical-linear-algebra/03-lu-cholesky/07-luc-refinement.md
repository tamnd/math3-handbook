---
title: Iterative refinement in mixed precision
---

C1 proved that [[iterative-refinement|iterative refinement]] converges when the computed corrections are good to a fixed relative accuracy (@thm:dls-refinement). It also noted that the factors can come from a lower precision than the rest. This section makes that remark exact. The point is speed. The factorization costs $\frac{2}{3} n^{3}$ flops and each step of refinement costs $O(n^{2})$. So a factorization in a fast low precision followed by a few cheap steps in double precision can give a double precision answer in less time.

Single precision has the unit roundoff $u_f = 2^{-24} \approx 6.0 \cdot 10^{-8}$ (@sec:bks-precision). A vector register holds twice as many single precision numbers as double precision numbers, and a matrix in single precision takes half the memory traffic. So LU in single precision runs about twice as fast on most processors, and half precision on hardware built for it is faster again.

## The method

::: algorithm alg:luc-mixed-refinement (Refinement with factors in low precision)
1. factor $P A = L U$ in the precision $u_f$
2. solve $L U x_0 = P b$ in the precision $u_f$
3. for $k = 0, 1, 2, \dots$
4. | $r_k \leftarrow b - A x_k$ in the working precision $u$
5. | solve $L U d_k = P r_k$ in the precision $u_f$
6. | $x_{k + 1} \leftarrow x_k + d_k$ in the working precision $u$
:::

The function `Refine` of the package `lu` takes $u_f$ as single and $u$ as double precision. It rounds $A$ to single precision, factors it with partial pivoting in single precision, and keeps $A$, $b$ and the iterates in double precision:

```go file=examples/C3/lu/lu.go region=refine
x := f.solve32(b)
xs := [][]float64{append([]float64(nil), x...)}
for k := 0; k < steps; k++ {
    r := make([]float64, n) // the residual b - Ax in double precision
    for i := 0; i < n; i++ {
        s := b[i]
        for j := 0; j < n; j++ {
            s -= A.At(i, j) * x[j]
        }
        r[i] = s
    }
    d := f.solve32(r) // the correction, from the factors in single precision
    for i := range x {
        x[i] += d[i] // the update in double precision
    }
    xs = append(xs, append([]float64(nil), x...))
}
```

## Convergence

The theorem of C1 assumed an exact update. Here the update is rounded in the working precision, and the theorem needs one more term.

::: theorem thm:luc-mixed-refinement (Refinement with an inexact update)
Let $A$ be invertible, $Ax = b$, and let $\lVert \cdot \rVert$ be an operator norm. Suppose that at each step the computed correction satisfies $(A + E_k) d_k = r_k + f_k$, where $r_k = b - A x_k$ is the exact residual, and that the computed update is $x_{k + 1} = x_k + d_k + g_k$. Suppose that for all $k$
$$ \lVert A^{-1} E_k \rVert \le \eta < \tfrac{1}{2} , \qquad \lVert A^{-1} f_k \rVert \le \varphi , \qquad \lVert g_k \rVert \le \psi . $$
Then the errors $e_k = x_k - x$ satisfy
$$ \lVert e_{k + 1} \rVert \le \frac{\eta}{1 - \eta} \lVert e_k \rVert + \frac{\varphi}{1 - \eta} + \psi , \qquad \limsup_{k \to \infty} \lVert e_k \rVert \le \frac{\varphi + (1 - \eta) \psi}{1 - 2 \eta} . $$ {#eq:luc-mixed-refinement}
:::

::: proof
Put $F = A^{-1} E_k$, so that $A + E_k = A (I + F)$ with $\lVert F \rVert \le \eta < 1$. By the Neumann series $I + F$ is invertible and $\lVert (I + F)^{-1} \rVert \le 1/(1 - \eta)$. The proof of @thm:dls-refinement shows that $e_k + d_k = (I + F)^{-1} A^{-1} (E_k e_k + f_k)$. Since $e_{k + 1} = e_k + d_k + g_k$,
$$ \lVert e_{k + 1} \rVert \le \frac{\eta \lVert e_k \rVert + \varphi}{1 - \eta} + \psi . $$
Put $c = \eta/(1 - \eta)$ and $\beta = \varphi/(1 - \eta) + \psi$. Then $c < 1$ because $\eta < \frac{1}{2}$, and by induction
$$ \lVert e_k \rVert \le c^{k} \lVert e_0 \rVert + \beta (1 + c + \dots + c^{k - 1}) . $$
The first term tends to 0 and the sum tends to $\beta/(1 - c)$. Since $1 - c = (1 - 2\eta)/(1 - \eta)$,
$$ \frac{\beta}{1 - c} = \Bigl( \frac{\varphi}{1 - \eta} + \psi \Bigr) \frac{1 - \eta}{1 - 2 \eta} = \frac{\varphi + (1 - \eta) \psi}{1 - 2 \eta} . $$
:::

Now insert the sizes for @alg:luc-mixed-refinement, in the $\infty$-norm.

- **The solve.** The rounding of $A$ to single precision changes each entry by a relative amount of at most $u_f$. By @thm:dls-wilkinson in the precision $u_f$, the solve with the computed factors is exact for a matrix $A + E_k$ with $\lvert E_k \rvert \le u_f \lvert A \rvert + \gamma_{3n}^{f} P^{\mathsf T} \lvert \hat{L} \rvert \lvert \hat{U} \rvert$, where $\gamma^{f}$ is $\gamma$ of @sec:bks-model with $u_f$ in place of $u$. The rounding of $r_k$ to single precision is a relative change of at most $u_f$ in each entry, and it can be moved into $E_k$ in the same way. So $\eta \le c_n u_f \kappa_\infty(A)$, where $c_n$ grows with $n$ and with the growth factor $\rho_n$.
- **The residual.** In double precision the computed residual has the error $\lvert f_k \rvert \le \gamma_{n + 1} (\lvert b \rvert + \lvert A \rvert \lvert x_k \rvert)$. Since $x_k$ is near $x$ and $\lvert b \rvert \le \lvert A \rvert \lvert x \rvert$, the componentwise condition number of @def:cond-skeel gives $\varphi \approx 2 \gamma_{n + 1} \operatorname{cond}(A, x) \lVert x \rVert_\infty$.
- **The update.** The rounding of the sum gives $\lvert g_k \rvert \le u \lvert x_{k + 1} \rvert$, so $\psi \approx u \lVert x \rVert_\infty$.

So the method converges when $c_n u_f \kappa_\infty(A) < \frac{1}{2}$, which for modest $n$ asks that $u_f \kappa(A)$ is well below 1. Each step multiplies the error by at most about $c_n u_f \kappa(A)$. The limit is of the size $2 \gamma_{n + 1} \operatorname{cond}(A, x) + u$ in relative terms. That is the accuracy of a backward stable solve in double precision, and it does not depend on $u_f$. The low precision decides only how fast the error falls and whether it falls at all.

## An experiment

The test `TestRefine` builds three matrices of order 100 as $A = H_1 \Sigma H_2$, with two random Householder reflections $H_1$, $H_2$ and singular values from 1 down to $10^{-2}$, $10^{-6}$ and $10^{-10}$, spaced evenly on a log scale. So $\kappa_2(A) = 10^{2}$, $10^{6}$ and $10^{10}$, while $u_f \kappa_2(A)$ is about $6 \cdot 10^{-6}$, $0.06$ and 600. The solution $x$ has standard normal entries. @fig:luc-refinement shows the relative errors $\lVert x_k - x \rVert_\infty / \lVert x \rVert_\infty$.

- For $\kappa = 10^{2}$ the errors are $9.2 \cdot 10^{-7}$, $1.6 \cdot 10^{-12}$ and $9.7 \cdot 10^{-16}$ after 0, 1 and 2 steps, and then stay between $6 \cdot 10^{-16}$ and $1.1 \cdot 10^{-15}$.
- For $\kappa = 10^{6}$ the errors are $1.1 \cdot 10^{-3}$, $2.0 \cdot 10^{-7}$ and $3.8 \cdot 10^{-11}$, and then stay between $3 \cdot 10^{-12}$ and $8 \cdot 10^{-12}$.
- For $\kappa = 10^{10}$ the error starts at 46, so the single precision solution has no correct digit. After ten steps it is still 3.6.

In the first two runs each step gains a factor of about $2 \cdot 10^{-6}$ and about $2 \cdot 10^{-4}$. Both are smaller than $u_f \kappa_2(A)$, as the bound of the theorem allows. LU with partial pivoting in double precision gives the errors $1.7 \cdot 10^{-15}$ and $6.7 \cdot 10^{-12}$ on the same systems, so refinement reaches the accuracy of double precision at the cost of a factorization in single precision. In the third run the hypothesis $\eta < \frac{1}{2}$ fails, and the theorem promises nothing. LU in double precision gives the error $1.5 \cdot 10^{-7}$ there.

::: figure fig:luc-refinement {fig=c3-luc-refinement width=0.85}
The relative error of refinement with LU in single precision and the residual in double precision, against the step $k$. The matrices have order 100 and $\kappa_2 = 10^{2}$ (accent), $10^{6}$ (black) and $10^{10}$ (grey), and the errors are on a scale of powers of ten. The first two runs reach the level of a double precision solve in two and three steps and then stay there. The third run starts with an error above 1 and is still above 1 after ten steps. The dashed line is the unit roundoff $u$ of double precision.
:::

For matrices beyond $1/u_f$ there is a better use of the low precision factors. Instead of a solve with $L U$, one solves the equation for the correction with GMRES, preconditioned by $L U$. The residual of that equation is then reduced by a method that does not need $u_f \kappa(A) < 1$, and refinement converges for much larger $\kappa(A)$. Carson and Higham analysed this method with three precisions, for the factors, the working values and the residual [@carsonhigham2018]. Chapter 11 returns to it after GMRES has been analysed.

::: check chk:luc-refinement
1. In @thm:luc-mixed-refinement, what is the limit of the error for $\eta = \frac{1}{4}$, $\varphi = 10^{-15}$ and $\psi = 10^{-16}$?
2. With LU in half precision, $u_f = 2^{-11} \approx 4.9 \cdot 10^{-4}$. Up to about which $\kappa(A)$ can refinement be expected to converge?
3. Why does the limit of refinement not depend on $u_f$?
:::
