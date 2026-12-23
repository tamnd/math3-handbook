---
title: Least squares and orthogonal polynomials
---

Fit $f$ on $[0, 1]$ in the 2-norm by $p(x) = c_0 + c_1 x + \dots + c_{n - 1} x^{n - 1}$. By @prop:bap-unique-2-norm the error must be orthogonal to each $x^{i}$, which gives the [[normal-equations|normal equations]] of A1 (@def:normal-equations):
$$ \sum_{j = 0}^{n - 1} \Bigl( \int_0^1 x^{i + j} \, dx \Bigr) c_j = \int_0^1 x^{i} f(x) \, dx \qquad (i = 0, \dots, n - 1) . $$ {#eq:bap-normal}
The matrix has a famous name.

::: definition def:bap-hilbert (Hilbert matrix)
The **Hilbert matrix** of order $n$ is the $n \times n$ matrix $H_n$ with the entries $(H_n)_{ij} = 1/(i + j + 1)$, $i, j = 0, \dots, n - 1$. It is the Gram matrix $\int_0^1 x^{i} x^{j} \, dx$ of the monomials on $[0, 1]$.
:::

::: lean def:bap-hilbert
:::

$H_n$ is symmetric and positive definite, since $c^{\mathsf T} H_n c = \int_0^1 p(x)^2 \, dx > 0$ for $c \ne 0$. But its condition number grows fast, as @fig:bap-hilbert shows. For $n = 12$ it passes $10^{16}$, so the normal equations of degree 11 in double precision can lose all digits. The reason is that $x^{10}$ and $x^{11}$ are nearly parallel in the 2-norm: the angle between them is about $0.045$ radians, less than 3 degrees.

::: figure fig:bap-hilbert {fig=c1-bap-hilbert width=0.75}
The condition number $\kappa_2(H_n)$ of the Hilbert matrix against $n$, on a scale of powers of ten. It is $19.3$ for $n = 2$, $1.6 \cdot 10^{13}$ for $n = 10$ and passes $1/u \approx 10^{16}$ (dashed) at $n = 12$. Each new row multiplies it by a factor between 25 and 34.
:::

The cure is a better basis. If the basis is orthogonal, the matrix of the normal equations is diagonal and each coefficient is one inner product.

## Orthogonal polynomials

Let $w$ be a weight function on $(a, b)$: continuous, positive on $(a, b)$, and with $\int_a^b \lvert x \rvert^{k} w(x) \, dx$ finite for all $k$. It gives the [[inner-product|inner product]]
$$ \langle f, g \rangle = \int_a^b f(x) g(x) w(x) \, dx . $$ {#eq:bap-weighted}

::: definition def:bap-orthogonal-polynomials (Orthogonal polynomials)
A sequence $p_0, p_1, p_2, \dots$ of polynomials with $\deg p_k = k$ and $\langle p_j, p_k \rangle = 0$ for $j \ne k$ is a sequence of **orthogonal polynomials** for the weight $w$. It is monic if each $p_k$ has leading coefficient 1.
:::

::: lean def:bap-orthogonal-polynomials
:::

The [[gram-schmidt|Gram-Schmidt process]] (@thm:gram-schmidt) applied to $1, x, x^2, \dots$ gives such a sequence. It is unique up to a factor in each $p_k$: the polynomials of degree at most $k$ orthogonal to $\mathcal{P}_{k - 1}$ form a space of dimension 1. Since $p_0, \dots, p_n$ is an orthogonal basis of $\mathcal{P}_n$, the best approximation of degree $n$ in the weighted 2-norm is
$$ p^*(x) = \sum_{k = 0}^{n} \frac{\langle f, p_k \rangle}{\langle p_k, p_k \rangle} \, p_k(x) . $$ {#eq:bap-ls-orth}
No matrix is solved, and raising the degree adds one term without changing the others.

Gram-Schmidt costs $O(n^2)$ inner products and can lose orthogonality in floating point. A much shorter route exists.

::: theorem thm:bap-three-term (Three-term recurrence) {lean="none: Mathlib has no orthogonal polynomials for a general weight"}
The monic orthogonal polynomials for a weight $w$ satisfy $p_0 = 1$, $p_1 = x - \alpha_0$ and the **three-term recurrence**
$$ p_{k + 1}(x) = (x - \alpha_k) \, p_k(x) - \beta_k \, p_{k - 1}(x) \qquad (k \ge 1) , $$ {#eq:bap-three-term}
with
$$ \alpha_k = \frac{\langle x p_k, p_k \rangle}{\langle p_k, p_k \rangle} , \qquad \beta_k = \frac{\langle p_k, p_k \rangle}{\langle p_{k - 1}, p_{k - 1} \rangle} > 0 . $$
:::

::: proof
The polynomial $x p_k - p_{k + 1}$ has degree at most $k$, so it is a combination $\sum_{j \le k} c_j p_j$ with $c_j = \langle x p_k - p_{k + 1}, p_j \rangle/\langle p_j, p_j \rangle = \langle p_k, x p_j \rangle/\langle p_j, p_j \rangle$. Here we used $\langle p_{k + 1}, p_j \rangle = 0$ and $\langle x p_k, p_j \rangle = \langle p_k, x p_j \rangle$, which holds because $x$ is real. For $j \le k - 2$ the polynomial $x p_j$ has degree less than $k$, so it is orthogonal to $p_k$ and $c_j = 0$. For $j = k$ we get $c_k = \alpha_k$. For $j = k - 1$, $x p_{k - 1} = p_k + q$ with $\deg q < k$, so $c_{k - 1} = \langle p_k, p_k \rangle/\langle p_{k - 1}, p_{k - 1} \rangle = \beta_k$. The case $k = 0$ is the same with no $p_{-1}$.
:::

So each new polynomial needs two inner products, and evaluating $p_0(x), \dots, p_n(x)$ at one point costs $O(n)$ operations. A non-example shows that the recurrence depends on the symmetry $\langle x f, g \rangle = \langle f, x g \rangle$. For the inner product $\langle f, g \rangle + f'(0) g'(0)$ the multiplication by $x$ is not symmetric, and the orthogonal polynomials need all earlier terms.

## Legendre polynomials

For $w = 1$ on $[-1, 1]$ the orthogonal polynomials normalized by $P_k(1) = 1$ are the **Legendre polynomials**. They satisfy $P_0 = 1$, $P_1 = x$ and
$$ (k + 1) P_{k + 1}(x) = (2k + 1) \, x P_k(x) - k P_{k - 1}(x) , $$ {#eq:bap-legendre}
an exercise derives this from @thm:bap-three-term. So $P_2 = \frac{1}{2}(3x^2 - 1)$ and $P_3 = \frac{1}{2}(5x^3 - 3x)$, and $\langle P_k, P_k \rangle = 2/(2k + 1)$. @fig:bap-legendre shows the first six.

::: figure fig:bap-legendre {fig=c1-bap-legendre width=0.75}
The Legendre polynomials $P_0, \dots, P_5$ on $[-1, 1]$, with $P_5$ in the accent colour. All are $1$ at $x = 1$, and $P_k$ has $k$ zeros inside the interval.
:::

The Go function computes them by the recurrence:

```go file=examples/C1/approx/approx.go region=legendre
p := make([]float64, n+1)
p[0] = 1
if n > 0 {
    p[1] = x
}
for k := 1; k < n; k++ {
    p[k+1] = (float64(2*k+1)*x*p[k] - float64(k)*p[k-1]) / float64(k+1)
}
return p
```

For $e^{x}$ on $[-1, 1]$, @eq:bap-ls-orth with $\langle e^{x}, 1 \rangle = e - e^{-1}$ and $\langle e^{x}, x \rangle = 2 e^{-1}$ gives again the line $\sinh 1 + (3/e) x$ of @sec:bap-normed. With the Legendre basis the least squares fit of degree 30 is no harder than the fit of degree 1, while the monomial basis fails at degree 11.

## The zeros

The zeros of $P_k$ in @fig:bap-legendre are real, simple and inside the interval. This holds for every weight, and Chapter 6 uses these zeros as the nodes of Gauss quadrature.

::: proposition prop:bap-zeros-real (Zeros of orthogonal polynomials) {lean="none: Mathlib has no orthogonal polynomials for a general weight"}
For $k \ge 1$ the orthogonal polynomial $p_k$ for a weight $w$ on $(a, b)$ has $k$ distinct real zeros, all in $(a, b)$.
:::

::: proof
Let $z_1 < \dots < z_m$ be the points of $(a, b)$ where $p_k$ changes sign, and put $q(x) = (x - z_1) \cdots (x - z_m)$, with $q = 1$ if $m = 0$. Then $p_k q$ does not change sign on $(a, b)$ and is not identically zero, so $\langle p_k, q \rangle \ne 0$. If $m < k$ then $\deg q < k$ and $\langle p_k, q \rangle = 0$, which is false. So $m \ge k$, and since $p_k$ has degree $k$, its zeros are exactly $z_1, \dots, z_k$, each simple.
:::

::: pitfall pit:bap-monomial-normal
Do not set up least squares polynomial fits with the monomial basis. The normal equations @eq:bap-normal have the Hilbert matrix on $[0, 1]$, and on other intervals a matrix of the same kind, which is as badly conditioned. Use an orthogonal basis, or the QR factorization of Chapter 7 on a discrete set of points.
:::

::: check chk:bap-least-squares
1. Write the normal equations for the best line for $f(x) = x^2$ on $[0, 1]$ and solve them.
2. Find the monic orthogonal polynomials $p_0$, $p_1$, $p_2$ for $w = 1$ on $[0, 1]$.
3. Check that $P_2$ from @eq:bap-legendre is orthogonal to $1$ on $[-1, 1]$.
:::
