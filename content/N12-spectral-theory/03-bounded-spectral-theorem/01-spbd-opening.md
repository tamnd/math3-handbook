---
title: Diagonal without eigenvectors
---

The multiplication operator $M_x$, with $(M_x f)(x) = x f(x)$ on $L^2[0, 1]$, is bounded and self-adjoint, and its spectrum is $[0, 1]$ (@prop:sptr-multiplication). It has no eigenvector: if $x f(x) = \lambda f(x)$ almost everywhere, then $f = 0$ outside the null set $\{ x = \lambda \}$, so $f = 0$ in $L^2$. Yet $M_x$ is the model of a diagonal operator. Its "diagonal entries" are the numbers $x \in [0, 1]$, one for each point, and the "basis" is the continuum of points, none of which carries a nonzero function of $L^2$.

The second example is a discrete one. On $\ell^2(\mathbb{Z})$ let
$$ (\Delta u)(n) = u(n + 1) + u(n - 1) - 2 u(n) , \qquad A = -\Delta . $$ {#eq:spbd-laplacian}
The shifts $u(n) \mapsto u(n \pm 1)$ are unitary, so $\lVert A \rVert \le 4$, and $\langle u, A v \rangle = \langle A u, v \rangle$ by a shift of the summation index, so $A$ is self-adjoint. The functions $e^{in\theta}$ form a complete orthonormal system of $L^2(\mathbb{T})$ with the measure $d\theta / 2\pi$, so by Parseval's identity (@thm:hilb-parseval) the Fourier series
$$ (U u)(\theta) = \sum_{n \in \mathbb{Z}} u(n) e^{in\theta} $$
is a unitary map of $\ell^2(\mathbb{Z})$ onto $L^2(\mathbb{T}, d\theta / 2\pi)$. Since $\sum_n u(n + 1) e^{in\theta} = e^{-i\theta} (U u)(\theta)$,
$$ (U A u)(\theta) = (2 - e^{-i\theta} - e^{i\theta}) (U u)(\theta) = (2 - 2 \cos \theta) (U u)(\theta) . $$ {#eq:spbd-laplacian-symbol}
So $U A U^{-1}$ is the multiplication by $g(\theta) = 2 - 2 \cos \theta$. Its spectrum is the essential range $[0, 4]$ of $g$ (@thm:ubd-multiplication-spectrum), and it has no eigenvalue, since each level set $\{ g = \lambda \}$ has at most two points.

What replaces the eigenvalues? Take the unit vector $\delta_0$, with $U \delta_0 = 1$. For every polynomial $p$,
$$ \langle \delta_0, p(A) \delta_0 \rangle = \int_{-\pi}^{\pi} p(2 - 2 \cos \theta) \, \frac{d\theta}{2\pi} = \int_0^4 p(\lambda) \, \frac{d\lambda}{\pi \sqrt{\lambda (4 - \lambda)}} . $$ {#eq:spbd-arcsine}
For the second equality put $\lambda = 2 - 2 \cos \theta$ on $(0, \pi)$. Then $d\lambda = 2 \sin \theta \, d\theta$ and $\sin \theta = \frac12 \sqrt{\lambda (4 - \lambda)}$, and the half $(-\pi, 0)$ gives the same integral. The density is the arcsine law (@fig:spbd-opening). It plays the role of the weights $|\langle e_j, x \rangle|^2$ of a vector on the eigenvalues of a matrix, and it is the spectral measure of $\delta_0$ in the sense of @sec:spbd-borel.

So "diagonal" will mean two things. First, $A$ is unitarily equivalent to a multiplication operator, as in @eq:spbd-laplacian-symbol (@sec:spbd-multiplication). Second, $A = \int \lambda \, dE(\lambda)$ for a measure $E$ whose values are orthogonal projections, the continuous analogue of $\sum_j \lambda_j P_j$ (@sec:spbd-theorem). Both come from the measures of @eq:spbd-arcsine.

::: check chk:spbd-opening
1. Compute $\langle \delta_0, A^2 \delta_0 \rangle$ from $A \delta_0$, and again from the first integral of @eq:spbd-arcsine.
2. Find $U \delta_1$. Is the measure of @eq:spbd-arcsine for $\delta_1$ the same as for $\delta_0$?
:::
