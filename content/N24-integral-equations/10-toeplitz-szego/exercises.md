---
title: Exercises
---

::: exercise exr:tplz-matrices {level=1}
1. Write down the first four rows and columns of the matrices of $T(z^2)$ and $T(z^{-1})$. What do the two operators do with the coefficients $f_0, f_1, f_2, \dots$ of a function?
2. Compute $T(z^{-1}) T(z^2)$ and $T(z^2) T(z^{-1})$. Which of the two products is a Toeplitz operator?
:::

::: exercise exr:tplz-triangular {level=1}
1. Compute $D_n(a)$ for $a(z) = 3 + z$, and compare it with the strong limit theorem.
2. Compute $D_n(a)$ for $a(z) = 1 + 3z$. The mean of $\log |a|$ is $\log 3$ here too. Why is this no contradiction to the theorem?
:::

::: exercise exr:tplz-self-adjoint {level=1}
Let $a \in L^\infty(\mathbb{T})$.

1. When is $T(a)$ self-adjoint?
2. Show that $\langle f, T(a) f \rangle \ge 0$ for all $f \in H^2$ exactly when $a \ge 0$ almost everywhere.
:::

::: exercise exr:tplz-hankel-polynomial {level=1}
1. Let $a$ be a polynomial in $z^{-1}$. Show that $H(a) = 0$.
2. For which $a \in L^\infty(\mathbb{T})$ is $H(a) = 0$?
3. Let $a = a_1 z + \dots + a_d z^d$ with $a_d \ne 0$. What is the rank of $H(a)$?
:::

::: exercise exr:tplz-zero {level=2}
Let $a \in L^\infty(\mathbb{T})$.

1. Show without @thm:tplz-brown-halmos that $T(a) = 0$ only for $a = 0$.
2. Show that $T(a) S = S \, T(a)$ exactly when $a \in H^\infty$. Use @prop:tplz-product.
:::

::: exercise exr:tplz-geometric {level=2}
Let $0 < |c| < 1$ and $a(z) = \frac{1}{|1 - cz|^2}$ on the circle.

1. Compute the Fourier coefficients $a_k$.
2. Subtract $c$ times row $j - 1$ from row $j$ in $T_n(a)$, and find $D_n(a)$.
3. Get the same number for large $n$ from both limit theorems.
:::

::: exercise exr:tplz-mean-polynomial {level=2}
Let $p(z) = c_d (z - w_1)(z - w_2) \cdots (z - w_d)$ with $c_d \ne 0$, and let $a = |p|^2$ on the circle.

1. Show that $G(a) = |c_d|^2 \prod_{j=1}^{d} \max(1, |w_j|)^2$.
2. Compute the limit of $D_{n+1}/D_n$ for $a = |2z^2 - 5z + 2|^2$.
3. When is $p$ an outer function?
4. Let $p$ have integer coefficients. Show that $G(a) \ge 1$.
:::

::: exercise exr:tplz-weight-one {level=2}
Take the weight $a = 1$.

1. Find the least value of $\int |p|^2 \, dm$ over the polynomials of degree $n$ with leading coefficient 1, and all $p$ that attain it.
2. Let $w \in \mathbb{C}$. Find the least value of $\int |q|^2 \, dm$ over the polynomials $q$ of degree at most $n$ with $q(w) = 1$. What is its limit for $n \to \infty$, depending on $|w|$?
:::

::: exercise exr:tplz-shifted-norm {level=2}
Let $a \in L^\infty(\mathbb{T})$ and $f \in H^2$. Show that $\lVert T(a) z^n f \rVert_2 \to \lVert a f \rVert_2$ for $n \to \infty$. What is the limit of $\lVert T(a) z^n \rVert_2$?
:::

::: exercise exr:tplz-two-factors {level=2}
Let $a(z) = (1 - \frac z2)(1 - \frac{1}{3z})$. The matrix $T_n(a)$ is not symmetric.

1. Compute $D_n(a)$ by a recursion, and find its limit.
2. Find the same limit by the strong limit theorem.
3. Show that $D_n = \frac{1 - (cd)^{n+1}}{1 - cd}$ for the symbol $(1 - cz)(1 - \frac dz)$ with $cd \ne 1$. For $c = 2$ and $d = \frac13$ the limit of $D_n$ is 3. Why does the strong limit theorem say nothing here?
:::

::: exercise exr:tplz-second-difference {level=2}
Let $a = 2 - z - \frac1z$.

1. Let $\lambda = 2 - 2\cos\varphi$ with $0 < \varphi < \pi$. Show that $D_n(a - \lambda) = \frac{\sin (n+1)\varphi}{\sin \varphi}$, and find the eigenvalues of $T_n(a)$ from this formula.
2. Deduce that $\prod_{j=1}^{n} 4 \sin^2 \frac{j\pi}{2(n+1)} = n + 1$.
3. Show that $T_n(c)$ for $c(z) = 2 - 4z - \frac{1}{4z}$ has the same eigenvalues. Are they near the curve $c(\mathbb{T})$?
:::

::: exercise exr:tplz-no-compact {level=2}
1. Let $a \in L^\infty(\mathbb{T})$, and let $T(a)$ be compact. Show that $a = 0$.
2. Show more: $\lVert T(a) + K \rVert \ge \lVert a \rVert_\infty$ for each compact operator $K$ on $H^2$.
:::

::: exercise exr:tplz-analytic-inverse {level=3}
Let $a \in H^\infty$.

1. Show that $T(a)$ is invertible exactly when $\frac1a \in H^\infty$.
2. Show that the spectrum of $T(a)$ is the closure of $a(\mathbb{D})$, where $\mathbb{D}$ is the open disc.
3. Let $a(z) = z + \frac14 z^4$ as in @fig:tplz-hull. Show that $-1$ is in the convex hull of $a(\mathbb{T})$, but not in the spectrum of $T(a)$.
:::

::: exercise exr:tplz-hilbert-norm {level=3}
Let $H$ be the matrix of Hilbert with the entries $\frac{1}{j + k + 1}$, $j, k \ge 0$, and let $f_n$ be the vector with the entries $(j + 1)^{-1/2}$ for $0 \le j < n$ and 0 for $j \ge n$. Let $h_n = 1 + \frac12 + \dots + \frac1n$.

1. Show for $j \ge 1$ that
$$ \sum_{k=1}^{n} \frac{1}{\sqrt k \, (j + k)} \ge \frac{1}{\sqrt j} \Big( \pi - 2 \sqrt{\frac{j}{n+1}} - \frac{2}{\sqrt j} \Big) . $$
2. Show that $\langle f_n, H f_n \rangle \ge \pi h_n - 10$. Conclude that $\lVert H \rVert = \pi$.
3. Show that $\lVert b \rVert_\infty \ge \pi$ for each $b \in L^\infty(\mathbb{T})$ with $b_k = \frac1k$ for all $k \ge 1$. Do not use Nehari's theorem.
:::

::: exercise exr:tplz-winding-one {level=3}
Let $c \in L^1(\mathbb{T})$ and $a = zc$.

1. Show that $D_n(a)$ is the determinant of the matrix that we get from $T_{n+1}(c)$ without its first column and its last row. Conclude that $D_n(a) = (-1)^n \, D_{n+1}(c) \, \big( T_{n+1}(c)^{-1} \big)_{0, n}$ if $T_{n+1}(c)$ is invertible.
2. Compute $D_n(a)$ for $a = z \big( \frac52 - z - \frac1z \big)$.
3. Let $c = e^b$ with $b$ as in @thm:tplz-strong-szego, and $G = e^{b_0}$. Show that $D_n(a) / G^n \to 0$. Use the operator $A$ of @eq:tplz-four and its corners.
:::

::: exercise exr:tplz-arc {level=3}
Let $a \ge 0$ be in $L^1(\mathbb{T})$ with $a > 0$ on a set of positive measure, and let $a = 0$ on the arc $|\theta| < \delta$, where $0 < \delta < \pi$. By the first limit theorem $D_{n+1}/D_n \to 0$. In this exercise you prove more.

1. Let $h(z) = 2 \sum_{k=1}^{N} \big( 1 - \frac{k}{N+1} \big) z^k$. Show that $\operatorname{Re} h = F_N - 1$ on the circle, where $F_N$ is the Fejér kernel, and that $\operatorname{Re} h \le - \frac12$ outside the arc if $N$ is large enough.
2. Find a polynomial $q$ with $q(0) = 1$ and a number $\rho < 1$ such that $|q| \le \rho$ outside the arc.
3. Show that there are numbers $C$ and $\kappa < 1$ with $D_{n+1}/D_n \le C \kappa^n$ for all $n$. How fast does $D_n$ tend to 0?
:::

::: exercise exr:tplz-largest-eigenvalue {level=4 source=kacmurdockszego1953}
Let $a$ be a real function on $\mathbb{T}$ with a continuous second derivative in $\theta$. Let it have its maximum $M$ at exactly one point $\theta_0$, and let $a''(\theta_0) < 0$. Let $\lambda_n$ be the largest eigenvalue of $T_n(a)$.

1. Let $s(\theta) = 2 - 2\cos(\theta - \theta_0)$. Show that there are constants $c_1, c_2 > 0$ with $c_1 s \le M - a \le c_2 s$.
2. Show that $4 c_1 \sin^2 \frac{\pi}{2(n+1)} \le M - \lambda_n \le 4 c_2 \sin^2 \frac{\pi}{2(n+1)}$. So the distance is of the order $\frac{1}{n^2}$.
3. Show that $\limsup_{n \to \infty} n^2 (M - \lambda_n) \le \frac{\pi^2}{2} |a''(\theta_0)|$. Use the eigenvector of @ex:tplz-second-difference.
4. Show that $\lim_{n \to \infty} n^2 (M - \lambda_n) = \frac{\pi^2}{2} |a''(\theta_0)|$.
:::

::: exercise exr:tplz-jump-power {level=3 compute=true}
Let $\beta \in \mathbb{C}$ not be an integer, and let $a(e^{i\theta}) = e^{i\beta(\theta - \pi)}$ for $0 < \theta < 2\pi$.

1. Show that $a_k = \frac{\sin \pi\beta}{\pi(\beta - k)}$.
2. For numbers $x_j$ and $y_k$ with $x_j + y_k \ne 0$ let $C_n$ be the determinant of the matrix $\big( \frac{1}{x_j + y_k} \big)_{0 \le j, k \le n-1}$. Show that
$$ \frac{C_{n+1}}{C_n} = \frac{1}{x_n + y_n} \prod_{j=0}^{n-1} \frac{(x_n - x_j)(y_n - y_j)}{(x_n + y_j)(x_j + y_n)} . $$
3. Show that $\frac{D_{n+1}(a)}{D_n(a)} = \prod_{m=n+1}^{\infty} \big( 1 - \frac{\beta^2}{m^2} \big)$. Conclude that $D_n(a) \, n^{\beta^2}$ has a limit that is not 0.
4. Compute $D_n(a)$ for $\beta = \frac14$, $\frac12$, $\frac34$ and $\frac i2$ and for $n = 4, 16, 64, 256$, and check the powers of $n$. What kind of function is $a$ for $\beta = \frac i2$?
:::

::: exercise exr:tplz-lean-tridiagonal {level=2 lean=true}
Let $A_n$ be the matrix of size $n$ with 2 on the diagonal, $-1$ on the two neighboring diagonals and 0 elsewhere. Prove in Lean that $\det A_n = n + 1$ for each $n \ge 0$.
:::

## Talk about it

1. The first limit theorem finds the exponential growth of $D_n$, and the strong one finds the constant factor. Which of the two would you use to compute $D_{1000}$ to three digits, and what do you have to check first?
2. The corners $T_n(z)$ have only the eigenvalue 0, but the spectrum of $T(z)$ is the closed disc. What does this say about the plan to compute the spectrum of an operator from its finite sections?
3. A colleague says: "The error of $T(ab) = T(a) T(b)$ is small for continuous symbols, so I can ignore it." In which computations of this chapter is the error the whole answer?
