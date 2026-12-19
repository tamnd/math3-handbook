---
title: Exercises
---

::: exercise exr:ept-kappa-2x2 {level=1}
Let $A$ have rows $(1, c)$ and $(0, 2)$.

1. Find right and left eigenvectors for both eigenvalues, and show that both condition numbers are $\sqrt{1 + c^{2}}$.
2. For the Jordan block $J_2$, show that the left and right eigenvectors satisfy $y^{*} x = 0$.
:::

::: exercise exr:ept-field-diagonal {level=1}
1. Show that $W(\operatorname{diag}(1, 2)) = [1, 2]$.
2. Find $W(\operatorname{diag}(1, i, -1))$.
:::

::: exercise exr:ept-diagonal-pseudospectra {level=1}
Let $A = \operatorname{diag}(0, 1)$. Describe $\Lambda_\varepsilon(A)$ for every $\varepsilon > 0$. For which $\varepsilon$ is it connected?
:::

::: exercise exr:ept-dep-2x2 {level=2}
1. Show that the matrix with rows $(1, c)$ and $(0, 2)$ has $\operatorname{dep}(A) = \lvert c \rvert$, and that $\operatorname{dep}(J_n) = \sqrt{n - 1}$.
2. Show that the real matrix with rows $(p, q)$ and $(r, s)$ is normal exactly when $q = r$, or $q = -r$ and $p = s$.
:::

::: exercise exr:ept-elliptical {level=2}
1. Use @prop:ept-elliptical-range to find $W(A)$ for the matrix with rows $(1, 2)$ and $(0, 3)$, and check the equation in @fig:ept-field.
2. Show that $W(A)$ is the closed unit disc for the matrix with rows $(0, 2)$ and $(0, 0)$.
3. The numerical radius is $r(A) = \max \{ \lvert z \rvert : z \in W(A) \}$. Show that $\lVert A \rVert / 2 \le r(A) \le \lVert A \rVert$, with equality on the left for the matrix of part 2.
:::

::: exercise exr:ept-field-basic {level=2}
Prove the second and third parts of @prop:ept-spectrum-in-field.
:::

::: exercise exr:ept-nonnormal {level=2}
Let $A$ have rows $(0, t)$ and $(0, 0)$ with $t > 0$.

1. Let $E$ have the single entry $\delta > 0$ in position $(2, 1)$. Show that @eq:ept-hw fails, with the eigenvalues matched in any order, when $2 t > \delta$.
2. Let $x = (\cos \varphi, \sin \varphi)$ and $\theta = x^{*} A x$. Show that $\lVert A x - \theta x \rVert = t \sin^{2} \varphi$, while $\theta = t \cos \varphi \sin \varphi$ is that far from the only eigenvalue 0. So @prop:ept-residual can fail by an arbitrary factor.
:::

::: exercise exr:ept-canonical-svd {level=2}
Find the canonical angles and the principal vectors between $\operatorname{span}(e_1, e_2)$ and the span of $(1, 1, 1, 1) / 2$ and $(1, -1, 1, -1) / 2$ in $\mathbb{R}^4$.
:::

::: exercise exr:ept-kato-temple-2x2 {level=2}
Let $A = \operatorname{diag}(1, 3)$ and $x = (\cos \varphi, \sin \varphi)$ with $0 < \varphi < \pi / 4$. Compute $\theta$ and $\lVert r \rVert$, and show that the lower bound of @eq:ept-kato-temple with $\beta = 3$ is exactly 1.
:::

::: exercise exr:ept-wilkinson {level=2}
Let $A$ have rows $(1, c)$ and $(0, 2)$ with $c > 0$. Find the entry $e$ in position $(2, 1)$ that makes the eigenvalues of $A + e \, e_2 e_1^{\mathsf T}$ equal. Compare $\lvert e \rvert$ with the bound @eq:ept-wilkinson for $c = 100$.
:::

::: exercise exr:ept-henrici-2x2 {level=3}
1. Follow the proof of @thm:ept-henrici for $n = 2$, and show that every eigenvalue of $A + E$ is within $\lVert E \rVert + (\nu \lVert E \rVert)^{1/2}$ of an eigenvalue of $A$.
2. For $J_n$ with $\nu = \lVert N \rVert = 1$ and the corner perturbation of size $\varepsilon$, compare the bound of the theorem with $\varepsilon^{1/n}$ as $\varepsilon \to 0$.
:::

::: exercise exr:ept-davis-kahan-residual {level=3}
Let $A$ be Hermitian, let $\hat{X}$ have $k$ orthonormal columns, and let $M = \hat{X}^{*} A \hat{X}$ and $R = A \hat{X} - \hat{X} M$. Suppose the eigenvalues of $M$ lie in $[a, b]$, and the eigenvalues of $A$ in $\Lambda_2$ lie outside $(a - \delta, b + \delta)$. Prove that $\lVert \sin \Theta(X_1, \hat{X}) \rVert \le \lVert R \rVert / \delta$, where $X_1$ is as in @thm:ept-davis-kahan.
:::

::: exercise exr:ept-pseudospectra-components {level=3}
1. Show that $\Lambda_\varepsilon(A)$ is open and lies in the disc $\lvert z \rvert < \lVert A \rVert + \varepsilon$.
2. Show that $\Lambda_\varepsilon(A^{*})$ is the complex conjugate of $\Lambda_\varepsilon(A)$.
3. Show that every connected component of $\Lambda_\varepsilon(A)$ contains an eigenvalue of $A$. Hint: apply the maximum principle to $u^{*} (z I - A)^{-1} v$ for fixed unit vectors $u$ and $v$.
:::

::: exercise exr:ept-support {level=3}
Let $H_\phi = (e^{-i \phi} A + e^{i \phi} A^{*}) / 2$.

1. Show that $\max \{ \operatorname{Re} (e^{-i \phi} z) : z \in W(A) \} = \lambda_1(H_\phi)$, attained at $x^{*} A x$ for a unit eigenvector $x$ of $H_\phi$.
2. Use @thm:ept-toeplitz-hausdorff to show that $W(A)$ is the intersection of the half planes $\operatorname{Re}(e^{-i \phi} z) \le \lambda_1(H_\phi)$ over all $\phi$. This justifies @alg:ept-field-boundary.
:::

::: exercise exr:ept-kreiss {level=4 source=trefethen2005}
1. Write $A^k$ as the Cauchy integral of $z^k (z I - A)^{-1}$ over the circle $\lvert z \rvert = 1 + 1 / (k + 1)$, and prove $\lVert A^k \rVert \le e (k + 1) K(A)$.
2. Read in Trefethen and Embree how a lemma of Spijker replaces $k + 1$ by $n$.
:::

::: exercise exr:ept-gershgorin {level=4 source=gershgorin1931}
Read Gershgorin's paper. Use his theorem on $V^{-1} (A + E) V$, as in @fig:ept-bauer-fike, to match the eigenvalues of $A + E$ one to one with those of $A$ when $\lVert V^{-1} E V \rVert_\infty$ is less than half the smallest gap. Explain how a diagonal similarity can shrink one disc at the cost of the others.
:::

::: exercise exr:ept-convection {level=3 compute=true}
Central differences for $- \nu u'' + u'$ on $(0, 1)$ with $u(0) = u(1) = 0$, $\nu = 0.02$ and $h = 1 / 41$ give the tridiagonal $A$ of order 40 with $2 \nu / h^{2}$ on the diagonal, $- \nu / h^{2} - 1 / (2 h)$ below it and $- \nu / h^{2} + 1 / (2 h)$ above it.

1. Show that the eigenvalues are real, and find them by a diagonal similarity to a symmetric matrix.
2. Draw $\Lambda_\varepsilon(A)$ for $\varepsilon = 10^{-1}, 10^{-2}, 10^{-3}$ with `Grid` from `examples/C3/pspec/`, and compare with the eigenvalues.
3. Find $\kappa(D)$ for the diagonal similarity of part 1, and explain the pictures.
:::

::: exercise exr:ept-lean {level=2 lean=true}
The matrix with rows $(4, 1)$ and $(2, 5)$ is strictly diagonally dominant. Prove in Lean that it is nonsingular, using `Matrix.det_ne_zero_of_sum_row_lt_diag`.

```lean
import Mathlib

theorem ept_nonsingular : (!![(4 : ℝ), 1; 2, 5]).det ≠ 0 := by
  sorry
```
:::

## Talk about it

- A program reports the eigenvalues of a nonnormal matrix to 16 digits. Which of the digits would you believe, and what would you compute to decide?
- Eigenvalues, the field of values and the pseudospectra are three sets in the complex plane. For which questions about $A^k$ and $e^{tA}$ is each the right one?
- Why should a library compute the invariant subspace of a cluster of eigenvalues rather than the single eigenvectors?
