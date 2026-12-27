---
title: Exercises
---

::: exercise exr:cgm-hand {level=1}
Let $A = \begin{pmatrix} 4 & 1 \\ 1 & 3 \end{pmatrix}$ and $b = (1, 2)^{\mathsf T}$.

1. Run two steps of @alg:cgm-cg by hand. Show that $\alpha_0 = 5/20$ and $x_2 = (1/11, 7/11)^{\mathsf T}$.
2. Check that $p_0^{\mathsf T} A p_1 = 0$.
3. Form $J_2$ by @thm:cgm-lanczos-cg and compare its eigenvalues with those of $A$.
:::

::: exercise exr:cgm-sigma {level=1}
Show that $\sigma = 9/11$ for $\kappa = 100$. Find $1/T_1(\gamma)$ and compare it with $2/(\sigma + \sigma^{-1})$.
:::

::: exercise exr:cgm-t3 {level=1}
Show that $T_3(x) = 4x^{3} - 3x$. Find its points of alternation on $[-1, 1]$, and map them to $[1, 10]$ as in @fig:cgm-equioscillation.
:::

::: exercise exr:cgm-gamma {level=2}
Show that $1/T_k((\kappa + 1)/(\kappa - 1)) = 2/(\sigma^{k} + \sigma^{-k})$ directly from $T_k(\cosh t) = \cosh k t$.
:::

::: exercise exr:cgm-steps-100 {level=2}
For $\kappa = 100$ and $\varepsilon = 10^{-6}$, show that @prop:cgm-steps asks for 80 steps, while $2\sigma^{k} \le \varepsilon$ already holds for $k = 73$ and fails for $k = 72$.
:::

::: exercise exr:cgm-outliers-m {level=2}
Extend @thm:cgm-outlier to $m$ eigenvalues above $b$: show that they cost at most $m$ steps. C1 (@exr:itm-cg-cluster) met this count; here we prove it.
:::

::: exercise exr:cgm-small-outlier {level=2}
Let $\lambda_1 < a$ and the other eigenvalues lie in $[a, b]$. Show that $\lVert e_k \rVert_A / \lVert e_0 \rVert_A \le \tfrac{b - \lambda_1}{\lambda_1} \cdot 2 \sigma_{b/a}^{k - 1}$, and estimate the extra steps.
:::

::: exercise exr:cgm-cgnr {level=2}
Show that $\kappa(A^{\mathsf T} A) = \kappa(A)^{2}$ from the SVD, and that the rate of CGNR is $1 - 2/(\kappa(A) + 1)$.
:::

::: exercise exr:cgm-conjugate {level=2}
Show that the directions $p_0, \dots, p_{k - 1}$ of @alg:cgm-cg are conjugate directions, using $P_k^{\mathsf T} A P_k = D_k$ from the proof of @thm:cgm-lanczos-cg. Show that conjugate directions are linearly independent.
:::

::: exercise exr:cgm-stop {level=2}
Prove @eq:cgm-stop. For $A = \operatorname{diag}(1, 100)$ and $e = A^{-1} r$, find unit vectors $r$ with $\lVert e \rVert_A = 1$ and with $\lVert e \rVert_A = 1/10$.
:::

::: exercise exr:cgm-minmax-unique {level=3}
Prove the uniqueness in @thm:cgm-chebyshev-minmax by counting zeros, as in step 2. Let $\lvert p \rvert \le M$ on $[a, b]$, and show that $d = p^{*}_k - p$ has $k + 1$ zeros in $\{0\} \cup [a, b]$, counted with multiplicity.
:::

::: exercise exr:cgm-lanczos-cg {level=3}
Prove part 2 of @thm:cgm-lanczos-cg and the signs in part 1. Use $v_{j + 1} = (-1)^j r_j / \lVert r_j \rVert$ and the recurrences of @alg:cgm-cg to write $A v_{j + 1}$ in terms of $v_j, v_{j + 1}, v_{j + 2}$.
:::

::: exercise exr:cgm-error-estimate {level=3}
Prove @thm:cgm-error-estimate by Gauss quadrature. Show that $\lVert e_k \rVert_A^{2} = \lVert b \rVert^{2} \bigl( v_1^{\mathsf T} A^{-1} v_1 - e_1^{\mathsf T} J_k^{-1} e_1 \bigr)$, and that $\lVert b \rVert^{2} e_1^{\mathsf T} J_k^{-1} e_1 = \sum_{j < k} \alpha_j \lVert r_j \rVert^{2}$.
:::

::: exercise exr:cgm-lsqr-cgls {level=3}
Prove that @eq:cgm-gkl gives orthonormal $u_j$ and $v_j$ and the relation @eq:cgm-gkl-relation. Show that $B_k^{\mathsf T} B_k$ is the Lanczos matrix of $A^{\mathsf T} A$ from $A^{\mathsf T} b$.
:::

::: exercise exr:cgm-hestenes {level=4 source=hestenes1952}
Hestenes and Stiefel proved that the error of CG also decreases in the 2-norm: $\lVert e_{k + 1} \rVert < \lVert e_k \rVert$ while $r_k \ne 0$. Prove this, following [@hestenes1952].
:::

::: exercise exr:cgm-greenbaum {level=4 source=greenbaum1989}
Following [@greenbaum1989], show that $k$ steps of a perturbed Lanczos recurrence can be continued to an exact Lanczos recurrence for a larger matrix with eigenvalues near those of $A$. Deduce @thm:cgm-greenbaum.
:::

::: exercise exr:cgm-compute {level=2 compute=true}
Use `examples/C3/cg` or your own program. For the model problem with $m = 15, 31, 63, 127, 255$, run CG to $10^{-6}$ in the energy norm and check the bound of @cor:cgm-kappa-bound at each step. Plot the steps against $m$, and compare with the step count of the bound.
:::

::: exercise exr:cgm-lean {level=2 lean=true}
In Lean with Mathlib, prove that a real polynomial $P$ of degree at most $n$ with $\lvert P(x) \rvert \le 1$ on $[-1, 1]$ satisfies $P(x) \le T_n(x)$ for $x \ge 1$. Use `Polynomial.Chebyshev.eval_iterate_derivative_le_of_forall_abs_le_one` with $k = 0$. This is the inequality of the uniqueness proof of @thm:cgm-chebyshev-minmax.
:::

::: lean exr:cgm-lean
:::

## Talk about it

- The bound of @cor:cgm-kappa-bound is the best that $\kappa$ can give, and CG often beats it by a factor of two. Would you report the bound or a measured count of steps to someone who plans a computation?
- CG in floating point loses the property from which it was derived and still converges. What does this say about proofs in exact arithmetic?
