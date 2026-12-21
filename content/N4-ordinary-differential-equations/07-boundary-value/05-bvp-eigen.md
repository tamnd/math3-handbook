---
title: "The eigenvalue problem y'' + λy = 0"
---

A string of length $L$ with fixed ends vibrates in modes: shapes $y(t)$ that keep their form and only change their size in time. Each mode solves $y'' + \lambda y = 0$ with $y(0) = y(L) = 0$, where $\lambda$ is tied to the frequency. Such a nonzero solution exists only for special $\lambda$. This section finds them for three kinds of conditions.

## Eigenvalues and eigenfunctions

::: definition def:bvp-eigenvalue (Eigenvalue problem)
Let $L y = y'' + p y' + q y$ with homogeneous conditions $B_1 y = B_2 y = 0$ on $[a, b]$. The **eigenvalue problem** asks for the numbers $\lambda$ such that
$$ L y + \lambda y = 0 , \qquad B_1 y = B_2 y = 0 $$ {#eq:bvp-eigen-problem}
has a solution $y \ne 0$. Such a $\lambda$ is an eigenvalue of the problem, and such a $y$ is an eigenfunction for $\lambda$.
:::

::: lean def:bvp-eigenvalue
:::

With $L y = y''$ the problem is $-y'' = \lambda y$. The operator $y \mapsto -y''$ on the functions that meet the conditions plays the role of a matrix, and the definition is that of an [[eigenvalue]] in A1, with functions in place of vectors. By @thm:bvp-alternative, $\lambda$ is an eigenvalue exactly when the problem $L y + \lambda y = g$ with these conditions is in the second case. So the eigenvalues are the values of $\lambda$ for which solutions of the boundary value problem are not unique.

::: proposition prop:bvp-dirichlet-eigen (Eigenvalues of $-y'' = \lambda y$)
On $[0, L]$ the real eigenvalues and the eigenfunctions of $-y'' = \lambda y$ are the following.

1. Dirichlet conditions $y(0) = y(L) = 0$: $\lambda_n = \big( \frac{n\pi}{L} \big)^2$ for $n \ge 1$, with the eigenfunctions $\sin \frac{n\pi t}{L}$.
2. Neumann conditions $y'(0) = y'(L) = 0$: $\lambda_n = \big( \frac{n\pi}{L} \big)^2$ for $n \ge 0$, with the eigenfunctions $\cos \frac{n\pi t}{L}$.
3. Periodic conditions $y(0) = y(L)$, $y'(0) = y'(L)$: $\lambda_n = \big( \frac{2n\pi}{L} \big)^2$ for $n \ge 0$. For $n = 0$ the eigenfunctions are the constants, and for $n \ge 1$ they are all the functions $c_1 \cos \frac{2n\pi t}{L} + c_2 \sin \frac{2n\pi t}{L}$ with $(c_1, c_2) \ne (0, 0)$.

In each case the eigenfunctions are unique up to a constant factor, except in the periodic case with $n \ge 1$, where they form a space of dimension $2$ without the zero function.
:::

::: proof
First, $\lambda \ge 0$. Let $y \ne 0$ solve $-y'' = \lambda y$ with one of the three conditions. Multiply by $y$ and integrate by parts:
$$ \lambda \int_0^L y^2 \, dt = -\int_0^L y'' y \, dt = \int_0^L y'^2 \, dt - \big[ y' y \big]_0^L . $$
The boundary term is $0$ in each case: in the first $y$ vanishes at the ends, in the second $y'$ does, and in the third the values at $0$ and $L$ agree. So $\lambda = \int y'^2 / \int y^2 \ge 0$. If $\lambda = 0$, then $y' = 0$ and $y$ is a constant, which meets the Neumann and the periodic conditions but not the Dirichlet conditions unless it is $0$.

Now let $\lambda = \mu^2$ with $\mu > 0$, so $y = c_1 \cos \mu t + c_2 \sin \mu t$ and $y' = \mu (-c_1 \sin \mu t + c_2 \cos \mu t)$. For Dirichlet conditions $y(0) = 0$ gives $c_1 = 0$, and $y(L) = c_2 \sin \mu L = 0$ with $c_2 \ne 0$ needs $\mu L = n\pi$. For Neumann conditions $y'(0) = 0$ gives $c_2 = 0$, and $y'(L) = -c_1 \mu \sin \mu L = 0$ needs $\mu L = n \pi$. For periodic conditions the two equations are
$$ c_1 (\cos \mu L - 1) + c_2 \sin \mu L = 0 , \qquad -c_1 \sin \mu L + c_2 (\cos \mu L - 1) = 0 . $$
The determinant of this system is $(\cos \mu L - 1)^2 + \sin^2 \mu L = 2 - 2 \cos \mu L$. It is $0$ exactly when $\mu L = 2n\pi$, and then all four coefficients are $0$, so every pair $(c_1, c_2)$ is a solution.
:::

::: lean prop:bvp-dirichlet-eigen
:::

The same integration by parts with the complex conjugate $\bar y$ in place of $y$ shows that there are no other complex eigenvalues. For the Dirichlet problem the eigenfunction $\sin \frac{n\pi t}{L}$ has exactly $n - 1$ zeros inside the interval, as @fig:bvp-eigenfunctions shows for $L = 1$. Chapter 8 proves this count for general equations with Sturm's methods. For the string, $\lambda_n = (n\pi / L)^2$ gives the frequencies $n$ times the lowest one: the overtones of a string are whole multiples of the fundamental tone, unlike those of the drum in Chapter 6.

::: figure fig:bvp-eigenfunctions {fig=n4-bvp-eigenfunctions width=1.0}
The eigenfunctions $\sin n\pi t$ of $-y'' = \lambda y$ on $[0, 1]$ with $y(0) = y(1) = 0$, for $n = 1$ (solid), $2$ (dashed), $3$ (dotted) and $4$ (dash-dotted). The eigenvalues are $\pi^2$, $4\pi^2$, $9\pi^2$ and $16\pi^2$. The $n$-th function has $n - 1$ zeros inside the interval.
:::

## Orthogonality

Eigenfunctions for different eigenvalues are orthogonal. Let $-y'' = \lambda y$ and $-z'' = \mu z$ with Dirichlet conditions. By @eq:bvp-green-identity with $L y = y''$,
$$ (\lambda - \mu) \int_0^L y z \, dt = \int_0^L \big( -y'' z + y z'' \big) \, dt = 0 , $$
so $\int_0^L y z \, dt = 0$ when $\lambda \ne \mu$. The same holds for the Neumann and the periodic conditions, where the boundary term of @eq:bvp-lagrange vanishes as well. For $L = 1$ this gives
$$ \int_0^1 \sin (n\pi t) \sin (m\pi t) \, dt = \begin{cases} 0 , & n \ne m , \\ \frac12 , & n = m , \end{cases} $$ {#eq:bvp-sine-orthogonal}
where the case $n = m$ follows from $\sin^2 x = \frac12 (1 - \cos 2x)$. The functions $\sqrt{2} \sin n\pi t$ form an orthonormal set for the inner product $\langle f, g \rangle = \int_0^1 f g \, dt$ of A2.

## A first look at Fourier series

If a function $f$ on $[0, 1]$ is a sum $f(t) = \sum_{n \ge 1} b_n \sin n\pi t$ that converges uniformly, then multiplication by $\sin m\pi t$, integration term by term and @eq:bvp-sine-orthogonal give
$$ b_n = 2 \int_0^1 f(t) \sin n\pi t \, dt . $$ {#eq:bvp-sine-coefficient}
This is the Fourier sine series of $f$, the expansion of $f$ in the eigenfunctions of the Dirichlet problem. The Neumann problem gives the cosine series, and the periodic problem on $[0, 2\pi]$ gives the full series $\frac{a_0}{2} + \sum_n (a_n \cos nt + b_n \sin nt)$.

::: example ex:bvp-sine-series (The sine series of the parabola)
Let $f(t) = t (1 - t)$. Two integrations by parts in @eq:bvp-sine-coefficient give
$$ b_n = \frac{4 \big( 1 - (-1)^n \big)}{n^3 \pi^3} , $$
which is $\frac{8}{n^3 \pi^3}$ for odd $n$ and $0$ for even $n$. So the series is
$$ \frac{8}{\pi^3} \Big( \sin \pi t + \frac{\sin 3\pi t}{27} + \frac{\sin 5\pi t}{125} + \cdots \Big) . $$
Its terms are at most $\frac{8}{\pi^3 n^3}$ in size, so it converges uniformly on $[0, 1]$. Already the first term $\frac{8}{\pi^3} \sin \pi t$ differs from $f$ by less than $0.011$.
:::

That the series converges to $f$, and not to another function, is a statement of completeness: no nonzero continuous function is orthogonal to all the $\sin n\pi t$. Chapter 8 proves it for the eigenfunctions of each regular Sturm-Liouville problem. @exr:bvp-fourier-tent uses it at $t = \frac12$.

The eigenfunctions solve boundary value problems. If $g = \sum_n g_n \sin n\pi t$, then $-y'' = g$ with $y(0) = y(1) = 0$ has the solution $y = \sum_n \frac{g_n}{n^2 \pi^2} \sin n\pi t$, since $-y''$ multiplies the $n$-th term by $n^2 \pi^2$. In the language of @sec:bvp-green, the operator $\mathcal{G}$ with the kernel @eq:bvp-green-tent satisfies
$$ \int_0^1 G_0(t, s) \sin (n\pi s) \, ds = \frac{1}{n^2 \pi^2} \sin n\pi t . $$ {#eq:bvp-green-eigen}
So $\sin n\pi t$ is an eigenfunction of the compact symmetric operator $\mathcal{G}$ with the eigenvalue $1 / \lambda_n$. The eigenvalues $\lambda_n$ grow to infinity, while the eigenvalues $1/\lambda_n$ of $\mathcal{G}$ tend to $0$, as those of a compact operator must. Chapter 8 derives the existence of eigenvalues and the completeness of the eigenfunctions from this operator.

::: check chk:bvp-eigen
1. Find the eigenvalues and eigenfunctions of $-y'' = \lambda y$ on $[0, 2]$ with $y(0) = y(2) = 0$.
2. Find the eigenvalues and eigenfunctions of $-y'' = \lambda y$ on $[0, 1]$ with $y(0) = 0$ and $y'(1) = 0$.
3. Compute the coefficient $b_1$ of the sine series of $f = 1$ on $[0, 1]$.
:::
