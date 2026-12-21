---
title: Solutions
---

## Check yourself

::: answer chk:krn-opening
1. $\varphi(x) = (1, 2, 5)$ and $\varphi(y) = (0, -1, 1)$, with the inner product $0 - 2 + 5 = 3$. Also $\langle x, y \rangle = -2$ and $\lVert x \rVert^2 \lVert y \rVert^2 = 5 \cdot 1 = 5$, with the sum 3.
2. The zero set of $6 - x_1^2 - x_2^2$ is the circle of radius $\sqrt6 \approx 2.449$ about the origin. It separates the rings, since $x_1^2 + x_2^2$ is at most 1.75 on the inner ring and at least 7.31 on the outer ring.
3. $\binom{13}{3} = 286$.
:::

::: answer chk:krn-kernels
1. The Gram matrix is $\begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix}$, with the trace 3 and the determinant 1. Both eigenvalues are positive.
2. No. At the one point $x = 0$ the Gram matrix is $k(0, 0) = -1 < 0$.
3. $\exp(-d^2 / (2 \sigma^2)) = 1/2$ gives $d = \sigma \sqrt{2 \ln 2} \approx 1.177 \, \sigma$.
:::

::: answer chk:krn-rkhs
1. $f = f_w$ with $w = (3, -4)$, so $\lVert f \rVert_{\mathcal{H}} = 5$. At $x = (1, 1)$, $|f(x)| = 1 \le 5 \sqrt{k(x, x)} = 5 \sqrt2$.
2. $\lVert f \rVert_{\mathcal{H}}^2 = k(0, 0) + k(1, 1) - 2 k(0, 1) = 2 - 2 e^{-1/2} \approx 0.787$.
3. By @prop:krn-evaluation, $|f(x)| \le \lVert f \rVert_{\mathcal{H}} \sqrt{k(x, x)} = \lVert f \rVert_{\mathcal{H}}$ for each $x$.
:::

::: answer chk:krn-representer
1. $K = (1)$, so $\alpha = 3 / (1 + \lambda)$ and $\hat f(x_1) = 3 / (1 + \lambda)$: 1.5 for $\lambda = 1$ and 1 for $\lambda = 2$.
2. Then $J(f)$ depends on $f$ only through the values $f(x_i)$. Adding to a minimizer any function $g \ne 0$ orthogonal to $S$ keeps these values, since $g(x_i) = \langle g, k(\cdot, x_i) \rangle_{\mathcal{H}} = 0$, so it gives another minimizer.
3. Each $k(x, x_i)$ tends to 0, so the fit tends to $m = \bar y$.
:::

::: answer chk:krn-svm
1. 2, 0.5 and 0.
2. The 8 support vectors. A point with margin above 1 keeps a margin above 1 after a small move, so the same $(f^*, \beta^*)$ and $\lambda^*$ still satisfy the KKT conditions.
3. The step changes $\lambda_r$ by $y_r t$ and $\lambda_s$ by $-y_s t$, so $\sum_i \lambda_i y_i$ changes by $y_r^2 t - y_s^2 t = 0$. The start $\lambda = 0$ satisfies the equation.
:::

::: answer chk:krn-kpca
1. $J \mathbf{1} = 0$, so $K_c \mathbf{1} = J K J \mathbf{1} = 0$. For $\mu_j > 0$, $\mathbf{1}^{\mathsf T} u_j = \mathbf{1}^{\mathsf T} K_c u_j / \mu_j = (K_c \mathbf{1})^{\mathsf T} u_j / \mu_j = 0$. So the scores of each component have the mean 0.
2. Then $K = X X^{\mathsf T}$ and $K_c = X_c X_c^{\mathsf T}$, the Gram matrix of the centred data. By @prop:eym-gram-trick the scores are the principal scores of Chapter 3, up to sign.
3. $\operatorname{tr} K_c \approx 41.64 / 0.167 \approx 249.3$, and $(41.64 + 34.55) / 249.3 \approx 0.306$, about 30.6 percent.
:::

::: answer chk:krn-random-features
1. With all $b_j = 0$ the proof of @thm:krn-random-features gives $\mathbb{E} \langle z(x), z(y) \rangle = \mathbb{E} \cos \langle w, x - y \rangle + \mathbb{E} \cos \langle w, x + y \rangle = k(x, y) + \exp(-\lVert x + y \rVert^2 / (2 \sigma^2))$. The second term makes the estimate biased.
2. $D \ge 8 \ln(200) / 0.05^2 \approx 16\,955$.
3. Its mean is $k(x, x) = 1$. It equals $1 + \frac1D \sum_j \cos(2 \langle w_j, x \rangle + 2 b_j)$, which differs from 1 in general.
:::

## Exercises

::: solution exr:krn-gram-three
With $a = e^{-1/2} \approx 0.6065$ and $b = e^{-2} \approx 0.1353$,
$$ K = \begin{pmatrix} 1 & a & b \\ a & 1 & a \\ b & a & 1 \end{pmatrix} . $$
The leading principal minors are 1, $1 - a^2 = 1 - e^{-1} \approx 0.632$ and $\det K = 1 - 2 a^2 - b^2 + 2 a^2 b \approx 0.345$. All are positive, so $K$ is positive definite.
:::

::: solution exr:krn-square-features
$\langle x, y \rangle^2 = x_1^2 y_1^2 + 2 x_1 x_2 y_1 y_2 + x_2^2 y_2^2 = \langle \varphi(x), \varphi(y) \rangle$. Next, $(\langle x, y \rangle + 1)^2 = \langle x, y \rangle^2 + 2 \langle x, y \rangle + 1$, which is the inner product of the features $(1, \sqrt2 \, x_1, \sqrt2 \, x_2, x_1^2, \sqrt2 \, x_1 x_2, x_2^2)$.
:::

::: solution exr:krn-hinge-margin
The margin is $(-1)(-0.3) = 0.3 > 0$, so the point is classified correctly. Its hinge loss is $1 - 0.3 = 0.7$. Its margin is below 1, so $\lambda^*_i = C$.
:::

::: solution exr:krn-not-kernel
(a) $k(1, 1) = -1 < 0$. (b) $k(\pi/2, \pi/2) = \cos \pi = -1 < 0$. (c) The Gram matrix at 0, 0.9 and 1.8 has the rows $(1, 1, 0)$, $(1, 1, 1)$ and $(0, 1, 1)$, since only the points 0 and 1.8 are more than 1 apart. For $c = (1, -1, 1)$, $c^{\mathsf T} K c = 3 - 2 - 2 = -1 < 0$.
:::

::: solution exr:krn-closure-tensor
$\sum_{r, s} u_r(x) v_s(x) u_r(y) v_s(y) = \sum_r u_r(x) u_r(y) \sum_s v_s(x) v_s(y) = k_1(x, y) k_2(x, y)$, so part 1 of @prop:krn-closure applies. A positive semidefinite $M = \sum_l \mu_l v_l v_l^{\mathsf T}$ is the Gram matrix of the vectors $a_i = (\sqrt{\mu_l} \, v_{li})_l$, as in the proof of @thm:krn-svm-dual. For general kernels, fix the points $x_1, \dots, x_n$. Then $K_1$ and $K_2$ are Gram matrices of vectors in $\mathbb{R}^n$, and the first part, applied to $u(x_i) = a_i$ and $v(x_i) = b_i$ on the set of the $n$ points, shows that $K_1 \circ K_2$ is a Gram matrix.
:::

::: solution exr:krn-gaussian-second
By @eq:krn-cos-normal, $k(x_i, x_l) = \mathbb{E} \cos \langle w, x_i - x_l \rangle = \mathbb{E} [\cos \langle w, x_i \rangle \cos \langle w, x_l \rangle + \sin \langle w, x_i \rangle \sin \langle w, x_l \rangle]$. Multiply by $c_i c_l$ and sum. The expectation of a sum of two squares is at least 0, and $k$ is symmetric.
:::

::: solution exr:krn-ridge-linear
$(X^{\mathsf T} X + \lambda I) X^{\mathsf T} = X^{\mathsf T} X X^{\mathsf T} + \lambda X^{\mathsf T} = X^{\mathsf T} (X X^{\mathsf T} + \lambda I)$. Both matrices with $\lambda I$ are positive definite and so invertible. Multiply on the left by $(X^{\mathsf T} X + \lambda I)^{-1}$ and on the right by $(X X^{\mathsf T} + \lambda I)^{-1}$. Apply the identity to $y$ and take the inner product with $x$. For $n = 10^4$ and $p = 10$ the second form is cheaper. It forms $X^{\mathsf T} X$ in about $n p^2 = 10^6$ operations and solves a system of size 10, while the first factors a matrix of size $10^4$ in about $3 \cdot 10^{11}$ operations.
:::

::: solution exr:krn-centring
By @prop:krn-centring, $(K_c)_{ii} = \lVert \tilde\varphi_i \rVert^2$. From the entries $K_{il} - r_i - r_l + r$, $\operatorname{tr} K_c = \sum_i K_{ii} - 2 n r + n r = \sum_i K_{ii} - n r$. For the Gaussian kernel $K_{ii} = 1$, so $\operatorname{tr} K_c = n (1 - r)$. As $\sigma \to \infty$ every entry of $K$ tends to 1, so $r \to 1$ and $\operatorname{tr} K_c \to 0$: all features come together.
:::

::: solution exr:krn-schur-strict
Let $c^{\mathsf T} (A \circ B) c = 0$. In the proof of @thm:krn-schur each term $\mu_l (c \circ v_l)^{\mathsf T} A (c \circ v_l)$ is at least 0, so each is 0. Since $A$ is positive definite, $c \circ v_l = 0$ for each $l$ with $\mu_l > 0$. Then $B_{ii} c_i^2 = \sum_l \mu_l v_{li}^2 c_i^2 = 0$, and $B_{ii} > 0$ gives $c_i = 0$. For the example, take $A = I$ and $B$ diagonal with the entries 1 and 0. Then $A \circ B = B$ is singular.
:::

::: solution exr:krn-min-kernel
The function $k(\cdot, x)$ is $t$ on $[0, x]$ and $x$ on $[x, 1]$. It is continuous and piecewise linear with the value 0 at 0, and its slope is 1 on $(0, x)$ and 0 on $(x, 1)$. Finite sums keep these properties. Then $\int_0^1 k(\cdot, x)' k(\cdot, y)' \, dt$ is the length of $[0, \min(x, y)]$, which is $k(x, y) = \langle k(\cdot, x), k(\cdot, y) \rangle_0$. Both sides are bilinear, so they agree on $\mathcal{H}_0$. In this form the reproducing property reads $\int_0^x f'(t) \, dt = f(x) - f(0) = f(x)$. The completion is the space of functions $f(x) = \int_0^x g(t) \, dt$ with $\int_0^1 g^2$ finite.
:::

::: solution exr:krn-representer-offset
For fixed $\beta$ the problem is kernel ridge regression with the responses $u = y - \beta \mathbf{1}$, so @prop:krn-ridge gives $\alpha = A^{-1} u$. The residual is $u - K A^{-1} u = \lambda A^{-1} u$, since $I - K A^{-1} = (A - K) A^{-1}$. The objective becomes
$$ \lambda^2 u^{\mathsf T} A^{-2} u + \lambda u^{\mathsf T} A^{-1} K A^{-1} u = \lambda u^{\mathsf T} A^{-1} (\lambda I + K) A^{-1} u = \lambda u^{\mathsf T} A^{-1} u . $$
This is a convex quadratic in $\beta$, least where $\mathbf{1}^{\mathsf T} A^{-1} (y - \beta \mathbf{1}) = 0$. In general $\beta \ne \bar y$. They agree when $\mathbf{1}$ is an eigenvector of $K$, and in the limit $\lambda \to \infty$.
:::

::: solution exr:krn-svm-dual-direct
With multipliers $\lambda_i, \eta_i \ge 0$ the Lagrangian is
$$ \frac12 \lVert f \rVert_{\mathcal{H}}^2 + C \sum_i \xi_i - \sum_i \lambda_i \big(y_i (f(x_i) + \beta) - 1 + \xi_i\big) - \sum_i \eta_i \xi_i . $$
Let $h = \sum_i \lambda_i y_i k(\cdot, x_i)$. By the reproducing property $\sum_i \lambda_i y_i f(x_i) = \langle f, h \rangle_{\mathcal{H}}$, so the terms with $f$ are $\frac12 \lVert f - h \rVert^2 - \frac12 \lVert h \rVert^2$, least at $f = h$. The terms with $\beta$ are $-\beta \sum_i \lambda_i y_i$, bounded below only if $\sum_i \lambda_i y_i = 0$. The terms with $\xi_i$ are $(C - \lambda_i - \eta_i) \xi_i$, bounded below only if $\lambda_i + \eta_i = C$, which with $\eta_i \ge 0$ gives $\lambda_i \le C$. The dual function is then $\sum_i \lambda_i - \frac12 \lVert h \rVert^2$, and $\lVert h \rVert^2 = \sum_{i, l} \lambda_i \lambda_l y_i y_l K_{il}$ by @eq:krn-finite. Strong duality follows from Slater's condition, as in the proof of @thm:krn-svm-dual.
:::

::: solution exr:krn-aronszajn
Let $P = \mathcal{H}_1 \times \mathcal{H}_2$ with $\langle (f_1, f_2), (g_1, g_2) \rangle = \langle f_1, g_1 \rangle + \langle f_2, g_2 \rangle$. It is complete. Let $T(f_1, f_2) = f_1 + f_2$ and $e_x = (k_1(\cdot, x), k_2(\cdot, x))$. By the reproducing property $\langle u, e_x \rangle = (T u)(x)$, so the null space $N$ of $T$ is the set of $u$ orthogonal to all $e_x$, and $N$ is closed. Let $M$ be the set of $u$ orthogonal to $N$. It is closed and so complete, and the argument by the parallelogram law in the proof of @thm:krn-moore-aronszajn splits each $u$ as $u_M + u_N$ with $u_M \in M$ and $u_N \in N$. Then $T u = T u_M$, $T$ is one to one on $M$, and $\lVert u_M \rVert \le \lVert u \rVert$ by Pythagoras. So the norm $\lVert T u \rVert = \lVert u_M \rVert$ is the minimum of the claim, and $T$ maps $M$ onto $\mathcal{H} = T(P)$ preserving inner products. So $\mathcal{H}$ is complete. Each $e_x$ lies in $M$, and $T e_x = k_1(\cdot, x) + k_2(\cdot, x)$. For $f = T u$, $\langle f, T e_x \rangle_{\mathcal{H}} = \langle u_M, e_x \rangle = \langle u, e_x \rangle = f(x)$. So $\mathcal{H}$ has the reproducing kernel $k_1 + k_2$, and it is $\mathcal{H}_{k_1 + k_2}$ by the uniqueness in @thm:krn-moore-aronszajn.
:::

::: solution exr:krn-rahimi
$\langle \tilde z(x), \tilde z(y) \rangle = \frac1D \sum_j \cos \langle w_j, x - y \rangle$, by $\cos a \cos b + \sin a \sin b = \cos(a - b)$. The terms are independent, with values in $[-1, 1]$ and the mean $k(x, y)$ by @eq:krn-cos-normal. @thm:hoeffding with $b - a = 2$ gives $2 \exp(-2 D \varepsilon^2 / 4) = 2 \exp(-D \varepsilon^2 / 2)$. With $2D$ coordinates the map $z$ of @def:krn-random-features has the bound $2 \exp(-2 D \varepsilon^2 / 8) = 2 \exp(-D \varepsilon^2 / 4)$, so $\tilde z$ has the better bound.
:::

::: hint exr:krn-tumour-cv
Split the 400 tumours into 5 folds once, with a fixed seed. Standardize each fold by the means and standard deviations of the other four. Report the test errors of the chosen pair, not the least test error of the grid. Use the chosen width for the random features.
:::

::: hint exr:krn-cars-width
Fit the deviations from the mean of the 294 cars and add the mean back. The test error has a broad minimum. For small $\lambda$ and large widths, $K + \lambda I$ is close to singular, so check the Cholesky factor.
:::

::: hint exr:krn-smo-steps
The dual objective is $\frac12 \sum_i \lambda_i (1 + G_i)$, so it costs $O(n)$ per step. Plot $\log_{10} \delta$ against the step.
:::

::: solution exr:krn-lean-gram
The matrix is the Gram matrix of the vectors $\varphi(x_i)$, so the Mathlib fact applies to the composite map $\varphi \circ x$.

```lean
import Mathlib.Analysis.InnerProductSpace.GramMatrix

open Matrix
open scoped InnerProductSpace

theorem krn_feature_gram {X E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (φ : X → E) {n : ℕ} (x : Fin n → X) :
    (Matrix.of fun i j => ⟪φ (x i), φ (x j)⟫_ℝ).PosSemidef :=
  Matrix.posSemidef_gram ℝ (φ ∘ x)
```
:::
