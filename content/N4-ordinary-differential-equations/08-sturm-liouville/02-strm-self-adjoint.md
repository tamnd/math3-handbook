---
title: The self-adjoint form
---

A real symmetric matrix has real eigenvalues and orthogonal eigenvectors, by @thm:spectral-real. The operator $L y = -(p y')' + q y$ with the conditions @eq:strm-conditions is symmetric in the same sense, for an inner product that contains the weight $w$. This section proves that its eigenvalues are real, that eigenfunctions for different eigenvalues are orthogonal, and that each eigenvalue has only one eigenfunction up to a factor.

## The weighted inner product

::: definition def:strm-weighted (Weighted inner product)
Let $w$ be continuous with $w > 0$ on $[a, b]$. The **weighted inner product** of two continuous functions $f$ and $g$ on $[a, b]$ is
$$ \langle f, g \rangle_w = \int_a^b f(t) \, \overline{g(t)} \, w(t) \, dt , $$ {#eq:strm-weighted}
with the norm $\| f \|_w = \langle f, f \rangle_w^{1/2}$.
:::

::: lean def:strm-weighted
:::

It is an [[inner-product]] in the sense of A2: it is linear in $f$, it satisfies $\langle g, f \rangle_w = \overline{\langle f, g \rangle_w}$, and $\langle f, f \rangle_w = \int |f|^2 w \, dt > 0$ for a continuous $f \ne 0$, since the integrand is continuous, not negative and positive at some point. Since $w$ lies between two positive constants $m_w$ and $M_w$,
$$ m_w \int_a^b |f|^2 \, dt \le \| f \|_w^2 \le M_w \int_a^b |f|^2 \, dt , $$
so the weighted norm and the plain norm of the integral are comparable. For a string, $\| y \|_w^2 = \int y^2 \rho / T \, dt$ measures the kinetic energy of a mode. We allow complex values here because the first proof needs them. All coefficients are real, so the real and imaginary parts of a solution are solutions, and from the next section on we work with real functions only.

## Lagrange's identity

::: proposition prop:strm-lagrange (Lagrange's identity)
Let $y$ and $z$ be of class $C^2$ on $[a, b]$ and let $L y = -(p y')' + q y$ with real $p$ and $q$. Then
$$ z \, L y - y \, L z = -\big( p \, (y' z - y z') \big)' , $$ {#eq:strm-lagrange}
$$ \int_a^b \big( z \, L y - y \, L z \big) \, dt = \Big[ p \, (y z' - y' z) \Big]_a^b . $$ {#eq:strm-green}
If $y$ and $z$ both meet the conditions @eq:strm-conditions, the right side of @eq:strm-green is $0$.
:::

::: proof
The product rule gives $\big( p (y' z - y z') \big)' = (p y')' z + p y' z' - p y' z' - y (p z')' = (p y')' z - y (p z')'$. The terms with $q$ cancel in $z L y - y L z$, so $z L y - y L z = -(p y')' z + y (p z')'$, which is @eq:strm-lagrange. Integration over $[a, b]$ gives @eq:strm-green.

At the end $a$ the vectors $\big( y(a), p(a) y'(a) \big)$ and $\big( z(a), p(a) z'(a) \big)$ are both orthogonal to the nonzero vector $(\cos\alpha, -\sin\alpha)$. So they lie on one line through $0$ in the plane, and the determinant $y(a) \, p(a) z'(a) - p(a) y'(a) \, z(a)$ is $0$. The same holds at $b$.
:::

::: lean prop:strm-lagrange
:::

The identity @eq:strm-lagrange is **Lagrange's identity** for the operator $L$. The function $p (y' z - y z')$ is $p$ times the Wronskian of $z$ and $y$. Chapter 7 met the same identity as @eq:bvp-lagrange, for the operator $(P y')' + Q y$ there. The last statement of the proposition says that $L$ is symmetric for the plain inner product of the integral:
$$ \int_a^b (L y) \, z \, dt = \int_a^b y \, (L z) \, dt $$
for all $y$ and $z$ of class $C^2$ that meet the conditions. For complex $z$ we apply this to $\bar z$, which also meets the conditions since the angles are real.

## Real eigenvalues and orthogonal eigenfunctions

::: theorem thm:strm-real-orthogonal (Eigenvalues are real, eigenfunctions are orthogonal) {lean="none: this library has the orthogonality of the eigenfunctions, but not that every eigenvalue is real"}
For a regular Sturm-Liouville problem every eigenvalue is real. If $y$ and $z$ are eigenfunctions for eigenvalues $\lambda \ne \mu$, then $\langle y, z \rangle_w = 0$.
:::

::: proof
Let $L y = \lambda w y$ with $y \ne 0$. The function $\bar y$ meets the conditions and solves $L \bar y = \bar\lambda w \bar y$, since $p$, $q$ and $w$ are real. By @prop:strm-lagrange with $z = \bar y$,
$$ 0 = \int_a^b \big( \bar y \, L y - y \, L \bar y \big) \, dt = (\lambda - \bar\lambda) \int_a^b |y|^2 w \, dt . $$
The integral is positive, so $\lambda = \bar\lambda$.

Now let $L y = \lambda w y$ and $L z = \mu w z$ with real $\lambda \ne \mu$. We may take $y$ and $z$ real, since the real or the imaginary part of an eigenfunction is a real eigenfunction. Then @eq:strm-green gives $0 = \int (z L y - y L z) \, dt = (\lambda - \mu) \int y z w \, dt$, so $\langle y, z \rangle_w = 0$.
:::

The weight enters the orthogonality. For @ex:strm-euler the theorem says
$$ \int_0^1 \sin\Big( \frac{k\pi \ln(1 + t)}{\ln 2} \Big) \sin\Big( \frac{j\pi \ln(1 + t)}{\ln 2} \Big) \frac{dt}{1 + t} = 0 \qquad (j \ne k) , $$
since $y_j y_k w = \sin(\cdot) \sin(\cdot) / (1 + t)$. The substitution $s = \ln(1 + t) / \ln 2$ turns this into $\ln 2 \int_0^1 \sin k\pi s \, \sin j\pi s \, ds = 0$, which is @eq:bvp-sine-orthogonal. Without the weight the integral is not $0$: for $j = 1$ and $k = 2$ the plain integral $\int_0^1 y_1 y_2 \, dt$ is about $-0.18$.

## Simple eigenvalues

::: proposition prop:strm-simple (Eigenvalues are simple)
For a regular Sturm-Liouville problem the eigenfunctions of one eigenvalue $\lambda$ are the multiples $c \, y$, $c \ne 0$, of one real eigenfunction $y$. An eigenfunction does not vanish together with its derivative at any point.
:::

::: proof
Let $y$ and $z$ be eigenfunctions for $\lambda$. Both solve one linear equation of second order, and both meet the condition at $a$. As in the proof of @prop:strm-lagrange, their Wronskian vanishes at $a$, so by @prop:lvar-wronskian-zero they are linearly dependent. The real part of an eigenfunction or its imaginary part is not $0$, and it is a real eigenfunction $y$, so every eigenfunction is $c y$. If $y(t_0) = y'(t_0) = 0$ at some point, then $y = 0$ by the uniqueness of the initial value problem, which is false for an eigenfunction.
:::

The proof uses only one end. It fails for the periodic conditions $y(a) = y(b)$, $p(a) y'(a) = p(b) y'(b)$, which tie the two ends together. These conditions also make $L$ symmetric, since the boundary term of @eq:strm-green is then $p(b) W(b) - p(a) W(a) = 0$ when $p(a) = p(b)$. So @thm:strm-real-orthogonal holds for them, but the eigenvalues need not be simple: by @prop:bvp-dirichlet-eigen the periodic problem for $-y'' = \lambda y$ on $[0, 2\pi]$ has the two eigenfunctions $\cos nt$ and $\sin nt$ for $\lambda = n^2$. @exr:strm-periodic asks for the details.

Normalized eigenfunctions are $\varphi_k = y_k / \| y_k \|_w$. They form an orthonormal set for $\langle \cdot , \cdot \rangle_w$, real and determined up to sign. Two questions remain. Do eigenvalues exist at all, and how many? And can every function be expanded in the $\varphi_k$, as a vector in a finite space is expanded in an orthonormal basis of eigenvectors? @sec:strm-pruefer and @sec:strm-oscillation answer the first question with the angle of Prüfer, and @sec:strm-expansion answers the second with the Green's function.

::: check chk:strm-self-adjoint
1. Show that $\langle 1, t \rangle_w = 0$ on $[-1, 1]$ for $w = 1 + t^2$.
2. Compute $L y = -(t^2 y')'$ for $y = t$ and check @eq:strm-lagrange for $y = t$ and $z = 1$.
3. Can a regular problem have the eigenfunctions $\sin t$ and $\cos t$ for one eigenvalue?
:::
