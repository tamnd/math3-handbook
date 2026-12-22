---
title: Exercises
---

::: exercise exr:krn-gram-three {level=1}
Write down the Gram matrix of the Gaussian kernel of width 1 at the points 0, 1 and 2 of the line. Show that it is positive definite by its leading principal minors.
:::

::: exercise exr:krn-square-features {level=1}
Show that $\langle x, y \rangle^2 = \langle \varphi(x), \varphi(y) \rangle$ on $\mathbb{R}^2$ for $\varphi(x) = (x_1^2, \sqrt2 \, x_1 x_2, x_2^2)$. Find a feature map into $\mathbb{R}^6$ for the kernel $(\langle x, y \rangle + 1)^2$.
:::

::: exercise exr:krn-hinge-margin {level=1}
A training point with the label $-1$ has $f(x) + \beta = -0.3$. Is it classified correctly? Find its hinge loss, and the value of its multiplier $\lambda^*_i$ by @prop:krn-support-vectors.
:::

::: exercise exr:krn-not-kernel {level=1}
Show that none of these functions on $\mathbb{R} \times \mathbb{R}$ is a positive definite kernel: (a) $-x y$; (b) $\cos(x + y)$; (c) the function that is 1 when $|x - y| \le 1$ and 0 otherwise. For (c) try the points 0, 0.9 and 1.8.
:::

::: exercise exr:krn-closure-tensor {level=2}
Give a second proof of part 3 of @prop:krn-closure. If $k_1(x, y) = \langle u(x), u(y) \rangle$ with $u(x) \in \mathbb{R}^a$ and $k_2(x, y) = \langle v(x), v(y) \rangle$ with $v(x) \in \mathbb{R}^b$, show that $k_1 k_2$ is the inner product of the features $(u_r(x) v_s(x))_{r, s}$ in $\mathbb{R}^{ab}$. Then show that every positive semidefinite $n \times n$ matrix is the Gram matrix of $n$ vectors of $\mathbb{R}^n$, and conclude for all kernels.
:::

::: exercise exr:krn-gaussian-second {level=2}
Give a second proof of @prop:krn-gaussian from @eq:krn-cos-normal. Show that $c^{\mathsf T} K c = \mathbb{E} \big[ (\sum_i c_i \cos \langle w, x_i \rangle)^2 + (\sum_i c_i \sin \langle w, x_i \rangle)^2 \big]$ for $w$ normal with mean 0 and covariance $\sigma^{-2} I$.
:::

::: exercise exr:krn-ridge-linear {level=2}
Let $X \in \mathbb{R}^{n \times p}$ and $\lambda > 0$. Prove $X^{\mathsf T} (X X^{\mathsf T} + \lambda I)^{-1} = (X^{\mathsf T} X + \lambda I)^{-1} X^{\mathsf T}$, and conclude that the two forms of the linear fit in @sec:krn-representer agree. Which form is cheaper for $n = 10^4$ and $p = 10$?
:::

::: exercise exr:krn-centring {level=2}
Show that $\operatorname{tr} K_c / n$ is the mean of $\lVert \tilde\varphi_i \rVert^2$, and that $\operatorname{tr} K_c = n (1 - r)$ for the Gaussian kernel, with $r$ the mean of all entries of $K$. What happens to $\operatorname{tr} K_c$ as $\sigma \to \infty$?
:::

::: exercise exr:krn-schur-strict {level=3}
Let $A$ be positive definite and $B$ positive semidefinite with $B_{ii} > 0$ for all $i$. Show that $A \circ B$ is positive definite. Give an example in which $A \circ B$ is singular when one $B_{ii} = 0$.
:::

::: exercise exr:krn-min-kernel {level=3}
Let $k(x, y) = \min(x, y)$ on $[0, 1]$. Show that each $f$ in the span $\mathcal{H}_0$ of the functions $k(\cdot, x)$ is continuous and piecewise linear with $f(0) = 0$, and that $\langle f, g \rangle_0 = \int_0^1 f'(t) g'(t) \, dt$. Check the reproducing property in this form.
:::

::: exercise exr:krn-representer-offset {level=3}
Kernel ridge regression with an offset minimizes $\sum_i (y_i - f(x_i) - \beta)^2 + \lambda \lVert f \rVert_{\mathcal{H}}^2$ over $f$ and $\beta$. Let $A = K + \lambda I$. Show that the minimum has $\beta = \mathbf{1}^{\mathsf T} A^{-1} y / \mathbf{1}^{\mathsf T} A^{-1} \mathbf{1}$ and $\alpha = A^{-1} (y - \beta \mathbf{1})$. Is $\beta = \bar y$, as in @alg:krn-ridge?
:::

::: exercise exr:krn-svm-dual-direct {level=3}
Derive @eq:krn-svm-dual without the points $a_i$. Write the Lagrangian of @eq:krn-soft-svm with the slacks $\xi_i$ in $\mathcal{H} \times \mathbb{R} \times \mathbb{R}^n$, and minimize it over $f$ by completing the square in $\mathcal{H}$.
:::

::: exercise exr:krn-aronszajn {level=4 source=aronszajn1950}
Let $k_1$ and $k_2$ be kernels with the spaces $\mathcal{H}_1$ and $\mathcal{H}_2$. Show that $\mathcal{H}_{k_1 + k_2}$ is the set of sums $f_1 + f_2$ with $f_i \in \mathcal{H}_i$, with $\lVert f \rVert^2 = \min \{ \lVert f_1 \rVert^2 + \lVert f_2 \rVert^2 : f_1 + f_2 = f \}$.
:::

::: exercise exr:krn-rahimi {level=4 source=rahimi2007}
Let $\tilde z(x) = D^{-1/2} (\cos \langle w_j, x \rangle, \sin \langle w_j, x \rangle)_{j = 1, \dots, D} \in \mathbb{R}^{2D}$, with $w_j$ as in @def:krn-random-features. Show that $\mathbb{E} \langle \tilde z(x), \tilde z(y) \rangle = k(x, y)$ and that the error exceeds $\varepsilon$ with probability at most $2 \exp(-D \varepsilon^2 / 2)$. With the same number of coordinates, which of $z$ and $\tilde z$ has the better bound?
:::

::: exercise exr:krn-tumour-cv {level=2 compute=true}
On the 400 training tumours of @sec:krn-svm, choose $\sigma$ and $C$ of the Gaussian support vector machine by 5-fold cross-validation over the grid of @fig:krn-tumours, and count the test errors. Do the same for kernel ridge regression on the labels $\pm 1$, classified by sign, and for a linear support vector machine on $D = 100$ and $D = 1000$ random Fourier features.
:::

::: exercise exr:krn-cars-width {level=2 compute=true}
For the cars of @fig:krn-ridge, compute the test mean squared error of kernel ridge regression on the split of @sec:krn-representer for widths from 1 to 200 and $\lambda = 0.1$, 1 and 10. Compare the best with the cubic spline of Chapter 2 on the same split.
:::

::: exercise exr:krn-smo-steps {level=2 compute=true}
Run @alg:krn-svm-smo on the rings with $\sigma = 1$ and $C = 10$, and record $\delta$ and the dual objective at each step. How many steps reach $\delta \le 10^{-3}$, $10^{-6}$ and $10^{-9}$? Compare with @alg:ldual-svm-coordinate, which takes the pairs in turn.
:::

::: exercise exr:krn-lean-gram {level=2 lean=true}
In Lean with Mathlib, prove part 1 of @prop:krn-closure: the Gram matrix of features in a real inner product space is positive semidefinite. Mathlib has the fact for vectors as `Matrix.posSemidef_gram`.

```lean
import Mathlib.Analysis.InnerProductSpace.GramMatrix

open Matrix
open scoped InnerProductSpace

theorem krn_feature_gram {X E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (φ : X → E) {n : ℕ} (x : Fin n → X) :
    (Matrix.of fun i j => ⟪φ (x i), φ (x j)⟫_ℝ).PosSemidef := by
  sorry
```
:::

::: lean exr:krn-lean-gram
:::

## Talk about it

- The width and the penalty decide most of the result on the tumours. Who should choose them, and on which data?
- A kernel method keeps all training points to classify a new one. What does that mean for the privacy of the people in the data?
- The Gaussian support vector machine draws a boundary that no one wrote down as a formula. When would you prefer a linear rule that a doctor can read?
