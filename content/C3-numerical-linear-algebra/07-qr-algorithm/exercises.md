---
title: Exercises
---

::: exercise exr:qra-unshifted-2x2 {level=1}
Let $A$ have rows $(2, 1)$ and $(1, 2)$. Do one QR step without a shift by hand. By what factor did the entry $(2, 1)$ shrink, and how does it compare with $\lambda_2 / \lambda_1$?
:::

::: exercise exr:qra-hessenberg-cost {level=1}
Count the flops of @alg:qra-hessenberg for $n = 4$ term by term, and compare with $10 n^{3} / 3$.
:::

::: exercise exr:qra-block-complex {level=1}
Find the eigenvalues of the block with rows $(a, b)$ and $(c, a)$ when $b c < 0$. This is the standard form of a $2 \times 2$ block in LAPACK.
:::

::: exercise exr:qra-tridiagonal-kept {level=2}
Show that a QR step with any real shift keeps a symmetric tridiagonal matrix symmetric tridiagonal.
:::

::: exercise exr:qra-rayleigh-fails {level=2}
Prove @prop:qra-rayleigh-fails. Then show that every symmetric $2 \times 2$ matrix with zero diagonal is a fixed point of the step with the Rayleigh shift.
:::

::: exercise exr:qra-first-column {level=2}
Show that the first column of $(H - \sigma_1 I)(H - \sigma_2 I)$ for an upper Hessenberg $H$ has at most three nonzero entries, and that it is real when $H$ is real and $\sigma_2 = \bar\sigma_1$.
:::

::: exercise exr:qra-interlace {level=2}
Let $d_1 < d_2$, $z_1 z_2 \ne 0$ and $\rho > 0$. Show directly that the eigenvalues of $\operatorname{diag}(d_1, d_2) + \rho z z^{\mathsf T}$ satisfy $d_1 < \lambda_1 < d_2 < \lambda_2$. What happens when $\rho < 0$?
:::

::: exercise exr:qra-cuppen-cost {level=2}
Derive @eq:qra-cuppen-cost. How does the count change if each merge costs $r^{2}$ instead of $r^{3}$?
:::

::: exercise exr:qra-exact-shift {level=2}
Let $H$ be unreduced and $\lambda$ an eigenvalue. Show that one QR step with the shift $\lambda$ gives $h'_{n, n - 1} = 0$ and $h'_{nn} = \lambda$.
:::

::: exercise exr:qra-cyclic {level=2}
Let $H$ be the cyclic shift of order $n \ge 3$, with ones on the subdiagonal and at $(1, n)$. Show that the Francis step with the shifts of @eq:qra-double-shift returns $H$ up to signs.
:::

::: exercise exr:qra-implicit-q-proof {level=3}
Prove @thm:qra-implicit-q. Then find two orthogonal similarities of $\operatorname{diag}(1, 1, 2)$ to Hessenberg form with the same first column but different results.
:::

::: exercise exr:qra-rayleigh-quadratic-proof {level=3}
Prove @thm:qra-rayleigh-quadratic. Then show that the Wilkinson shift also gives $\lvert h'_{n, n - 1} \rvert = O(\varepsilon^{2})$.
:::

::: exercise exr:qra-real-schur-proof {level=3}
Prove @thm:qra-real-schur, and show that the $2 \times 2$ blocks can be chosen so that the complex pairs appear in any given order.
:::

::: exercise exr:qra-secular-proof {level=3}
Prove @thm:qra-secular, and derive @eq:qra-gu-eisenstat from the determinant of $D + \rho z z^{\mathsf T} - \lambda I$.
:::

::: exercise exr:qra-francis-kublanovskaya {level=4 source=francis1961}
Read the papers of Francis [@francis1961; @francis1962] and Kublanovskaya [@kublanovskaya1962]. How did each arrive at the QR algorithm, what did Francis add to make it practical, and what did Kublanovskaya prove about convergence?
:::

::: exercise exr:qra-wilkinson-global {level=4 source=wilkinson1968}
Read Wilkinson's proof of @thm:qra-wilkinson-global and Parlett's version [@parlett1998, Chapter 8]. Which quantity decreases at each step, and why does the argument fail for the Rayleigh shift?
:::

::: exercise exr:qra-laplacian {level=2 compute=true}
Use `Francis`, `SymmetricQR` and `DivideConquer` from `examples/C3/hqr/` on the discrete Laplacian of order 100. Compare the eigenvalues with $2 - 2 \cos(k \pi / 101)$, and count the steps of the two QR methods.
:::

::: exercise exr:qra-lean-trace {level=2 lean=true}
Prove in Lean that $\operatorname{tr}(Q^{\mathsf T} A Q) = \operatorname{tr} A$ for $Q$ in `Matrix.orthogonalGroup`, using `Matrix.trace_mul_comm` and `Matrix.mem_orthogonalGroup_iff'`. So the QR algorithm keeps the trace.

```lean
import Mathlib

open Matrix

theorem qra_trace {n : Type*} [Fintype n] [DecidableEq n]
    (A : Matrix n n ℝ) (Q : Matrix.orthogonalGroup n ℝ) :
    ((Q : Matrix n n ℝ)ᵀ * A * Q).trace = A.trace := by
  sorry
```
:::

::: lean exr:qra-lean-trace
:::

## Talk about it

- The QR algorithm has no proof of global convergence for nonsymmetric matrices, yet every library relies on it. What evidence makes that reasonable?
- Why compute polynomial roots through an $O(n^{3})$ eigenvalue method rather than by Newton's method on $p$?
- When would you choose bisection, symmetric QR or divide and conquer for a symmetric tridiagonal matrix?
