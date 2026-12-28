---
title: Exercises
---

::: exercise exr:lcvf-six-functions {level=1}
Which of these functions on $\mathbb{R}$ are in $\Gamma_0(\mathbb{R})$? (1) $e^x$. (2) $\lvert x \rvert^3$. (3) $\iota_{(0, 1]}$. (4) $-\log x$ for $x > 0$ and $+\infty$ for $x \le 0$. (5) $\sqrt{\lvert x \rvert}$. (6) $0$ for $x < 0$, $-\infty$ for $x \ge 0$.
:::

::: exercise exr:lcvf-three-conjugates {level=1}
Find the conjugates of $\lvert x \rvert$, of $\max(x, 0)$ and of $\iota_{[a, b]}$ for $a \le b$.
:::

::: exercise exr:lcvf-closure-interval {level=1}
Let $f(x) = 1 + x$ for $0 < x < 1$ and $f(x) = +\infty$ otherwise. Find $\operatorname{cl} f$ and $f^{**}$.
:::

::: exercise exr:lcvf-inf-conv-point {level=1}
Show that $f \mathbin{\square} \iota_{\{0\}} = f$ and $f \mathbin{\square} \iota_{\{a\}} = f(\cdot - a)$. Check the second identity with @thm:lcvf-inf-conv-conjugate and rule 1 of @prop:lcvf-conjugate-rules.
:::

::: exercise exr:lcvf-recession-abs {level=1}
Find the recession function of $f(x) = \lvert x \rvert + x$ on $\mathbb{R}$, and find $\operatorname{dom} f^*$. Does $f$ have bounded sublevel sets?
:::

::: exercise exr:lcvf-least-squares {level=2}
Let $H$ be a real Hilbert space, $b \in H$ and $f(x) = \frac12 \lVert A x - b \rVert^2$. Find $f^*$ when $A$ is a bounded linear bijection of $H$, and when $A = P$ is the orthogonal projection onto a closed subspace $M$.
:::

::: exercise exr:lcvf-norm-function {level=2}
Let $X \ne \{0\}$ be a normed space and $\varphi \colon \mathbb{R} \to (-\infty, +\infty]$ an even function. Show that $f(x) = \varphi(\lVert x \rVert)$ has the conjugate $f^*(y) = \varphi^*(\lVert y \rVert_*)$.
:::

::: exercise exr:lcvf-parallel-sum {level=2}
Let $A$ and $B$ be symmetric positive definite $n \times n$ matrices. Show that $\frac12 \langle A x, x \rangle \mathbin{\square} \frac12 \langle B x, x \rangle = \frac12 \langle (A^{-1} + B^{-1})^{-1} x, x \rangle$, the parallel sum.
:::

::: exercise exr:lcvf-c00 {level=2}
On the space $c_{00}$ of @sec:lcvf-continuity let $f(x) = \sum_n n \lvert x_n \rvert$. Show that $f$ is convex, finite and lower semicontinuous, and that it is not continuous at $0$. Which hypothesis of @thm:lcvf-core fails?
:::

::: exercise exr:lcvf-lipschitz-x2 {level=2}
Find the largest function $h \le x^2$ on $\mathbb{R}$ with the Lipschitz constant $L > 0$, once from the definition of @prop:lcvf-lipschitz-envelope and once through $h^*$.
:::

::: exercise exr:lcvf-grid {level=2 compute=true}
Run the function `GridError` of `examples/C17/conjugate` with $f(x) = \frac14 x^4$ on $[-2, 2]$ for the steps $h = 0.1$, $0.05$, $0.025$ and $0.0125$. From the four errors, estimate the order $k$ in an error bound $C h^k$. Then prove a bound $C h^2$ at the slopes in $[-1, 1]$.

Hint: compare the maximizer $x^*$ of $sx - f(x)$ with the nearest grid point, and use that $f'(x^*) = s$.
:::

::: exercise exr:lcvf-max-eigenvalue {level=2}
Take the space of symmetric $n \times n$ matrices with $\langle X, Y \rangle = \operatorname{tr}(X Y)$. Show that the largest eigenvalue $\lambda_{\max}$ has the conjugate $\iota_C$, where $C$ is the set of the positive semidefinite $Y$ with $\operatorname{tr} Y = 1$.
:::

::: exercise exr:lcvf-composition {level=3}
Let $(X, Y)$ and $(Z, W)$ be dual pairs, and let $A \colon X \to Z$ and $A^\top \colon W \to Y$ be linear with $\langle A x, w \rangle = \langle x, A^\top w \rangle$. Let $g \in \Gamma_0(Z)$ with $A x_0 \in \operatorname{dom} g$ for some $x_0$. Show that $(g \circ A)^* = \operatorname{cl} h$ with $h(y) = \inf \{ g^*(w) : A^\top w = y \}$. Find an example in which $h$ is not lower semicontinuous.

Hint: compute $h^*$ first. For the example, let $g$ be the support function of a closed convex set in the plane whose projection to an axis is not closed.
:::

::: exercise exr:lcvf-line-coercive {level=3}
Let $f(x) = \sum_n x_n^2 / n^2$ on $\ell^2$. Show that $f(x + t u) \to \infty$ as $\lvert t \rvert \to \infty$ for all $x$ and all $u \ne 0$, and that $f$ is not coercive. Find a direction that leaves $\operatorname{dom} f^*$ at once.
:::

::: exercise exr:lcvf-weak-lsc-integral {level=3}
Let $\mu$ be a finite measure and $\varphi_0 \in \Gamma_0(\mathbb{R})$. Show that $I_\varphi$ is weakly lower semicontinuous on $L^1(\mu)$. Then show that $u \mapsto -\int_0^1 u^2 \, d\omega$ is continuous on $L^2(0, 1)$ and not weakly lower semicontinuous.
:::

::: exercise exr:lcvf-both-strong {level=3}
Let $H \ne \{0\}$ be a real Hilbert space, let $f \in \Gamma_0(H)$ be $\mu$-strongly convex, and let $f^*$ be $\nu$-strongly convex. Show that $\mu \nu \le 1$. Show that $\mu \nu = 1$ holds only for $f(x) = \frac{\mu}{2} \lVert x \rVert^2 + \langle b, x \rangle + c$.
:::

::: exercise exr:lcvf-self-conjugate {level=3}
Let $H$ be a real Hilbert space and $f \colon H \to \overline{\mathbb{R}}$ with $f^* = f$. Show that $f = \frac12 \lVert \cdot \rVert^2$.
:::

::: exercise exr:lcvf-lean {level=2 lean=true}
In Lean with Mathlib, let `E` be a real inner product space, and define the conjugate of `f : E → EReal` by `conj f y = ⨆ x, ((⟪x, y⟫_ℝ : ℝ) : EReal) - f x`. Prove `conj (conj f) ≤ f`, fact 5 of @sec:lcvf-conjugate.
:::

## Talk about it

- The opening function and its conjugate carry the same information. Which properties of a function are easier to see on the conjugate, and which on the function?
- Find the step that uses completeness in @thm:lcvf-core, and the step that uses reflexivity in @cor:lcvf-minimizer. What breaks on $c_{00}$ and on $c_0$?
- The discrete conjugate is exact for the sampled data and approximate for the function. Discuss when a grid of slopes should be finer than the grid of points.
