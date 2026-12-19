---
title: Exercises
---

::: exercise exr:cvar-three-matrices {level=1}
Find the area of the image of $[0, 1]^2$ under the matrices $\begin{pmatrix} 3 & 1 \\ 1 & 2 \end{pmatrix}$, $\begin{pmatrix} 1 & 2 \\ 2 & 4 \end{pmatrix}$ and $\begin{pmatrix} 0 & 2 \\ -3 & 0 \end{pmatrix}$.
:::

::: exercise exr:cvar-polar-jacobian {level=1}
Find $\det DP$ for $P(r, \theta) = (r \cos\theta, r \sin\theta)$, and for the spherical map $(r, \theta, \phi) \mapsto (r \sin\phi \cos\theta, r \sin\phi \sin\theta, r \cos\phi)$ of $\mathbb{R}^3$.
:::

::: exercise exr:cvar-gaussian-disc {level=1}
Find $\int e^{-(x^2 + y^2)} \, dm$ over the disc $\{ x^2 + y^2 < R^2 \}$, and its limit as $R \to \infty$.
:::

::: exercise exr:cvar-ellipsoid {level=2}
Find the volume of the ellipsoid $\{ x^2 / a^2 + y^2 / b^2 + z^2 / c^2 \le 1 \}$ with $a, b, c > 0$.
:::

::: exercise exr:cvar-power-ball3 {level=2}
For which $a$ is $|x|^{-a}$ integrable on the unit ball of $\mathbb{R}^3$? Find the integral.
:::

::: exercise exr:cvar-normal-ratio {level=2}
Let $X$ and $Y$ be independent and standard normal. Find the density of $X / Y$.
:::

::: exercise exr:cvar-ball-four {level=2}
Find the volume of the unit ball of $\mathbb{R}^4$ from @eq:cvar-radial and @prop:cvar-gaussian, with no gamma function.
:::

::: exercise exr:cvar-cantor-image {level=2}
Let $c$ be the Cantor function and $K$ the Cantor set (@prop:ldiff-cantor). Show that $c(K) = [0, 1]$. Why does this not contradict @thm:cvar-lipschitz-null?
:::

::: exercise exr:cvar-gaussian-matrix {level=2}
Let $A$ be a symmetric positive definite $n \times n$ matrix. Show that $\int_{\mathbb{R}^n} e^{-x \cdot Ax} \, dm(x) = \pi^{n/2} / \sqrt{\det A}$.
:::

::: exercise exr:cvar-lower-dimension {level=2}
Let $k < n$ and let $\psi : \mathbb{R}^k \to \mathbb{R}^n$ be $C^1$. Show that $m(\psi(\mathbb{R}^k)) = 0$.
:::

::: exercise exr:cvar-compute {level=2 compute=true}
With the Go package `jacobian`, which implements @alg:cvar-image-area, find `ImageArea(k)` and `Quadrature(k)` for $k = 10$, $100$ and $1000$, and compare them with $\frac{17}{3}$.
:::

::: exercise exr:cvar-lean {level=2 lean=true}
In Lean with Mathlib, prove $\int f(2x) \, dx = \frac12 \int f(x) \, dx$ for $f : \mathbb{R} \to \mathbb{R}$. Then find the statement of @thm:cvar-change-of-variables.
:::

::: exercise exr:cvar-fold {level=3}
Let $\varphi(x, y) = (x, y^2)$ and $E = [0, 1] \times [-1, 1]$. Find the critical values of $\varphi$, and compare $m(\varphi(E))$ with $\int_E |\det D\varphi| \, dm$. Explain the factor.
:::

::: exercise exr:cvar-injective {level=3}
Let $\varphi : U \to \mathbb{R}^n$ be $C^1$ and one-to-one on an open set $U$. Show that @eq:cvar-cov holds for every measurable $f \ge 0$ on $\varphi(U)$, even if $\det D\varphi$ has zeros.
:::

::: exercise exr:cvar-sphere-uniform {level=3}
Let $X$ have the density $(2\pi)^{-n/2} e^{-|x|^2/2}$ on $\mathbb{R}^n$. Show that $\mathbb{P}(X / |X| \in A) = \sigma(A) / \sigma(S^{n-1})$ for Borel sets $A \subseteq S^{n-1}$, and that $|X|$ and $X / |X|$ are independent.
:::

::: exercise exr:cvar-ball-recursion {level=3}
Show by Tonelli's theorem that $\omega_n = \omega_{n-1} \int_{-1}^{1} (1 - t^2)^{(n-1)/2} \, dt$. Find $\omega_3$ from $\omega_2$.
:::

::: exercise exr:cvar-jacobi1841 {level=4 source=jacobi1841}
Jacobi studied the determinant of the partial derivatives of $n$ functions of $n$ variables. Prove his product rule $\det D(\varphi \circ \psi)(x) = \det D\varphi(\psi(x)) \det D\psi(x)$. Then assume @eq:cvar-cov for $n = 1$, and prove it by Tonelli's theorem for a diffeomorphism that changes one coordinate, $\varphi(x) = (x_1, \dots, x_{n-1}, h(x))$.
:::

::: exercise exr:cvar-lax1999 {level=4 source=lax1999}
Lax proved the formula for maps that equal the identity outside a bounded set, with $\det$ in place of $|\det|$. Let $\varphi : \mathbb{R} \to \mathbb{R}$ be $C^1$ with $\varphi(x) = x$ for $|x| \ge R$. Show that $\int f(\varphi(x)) \varphi'(x) \, dx = \int f(y) \, dy$ for every continuous $f$ that is $0$ outside a bounded set. For $\varphi(x) = x - 3x(1 - x^2)^2$ on $[-1, 1]$ and $\varphi(x) = x$ elsewhere, find the points with $\varphi(x) = 0$ and the signs of $\varphi'$ there.
:::
