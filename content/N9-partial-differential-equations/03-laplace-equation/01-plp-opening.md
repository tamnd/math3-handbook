---
title: Steady states
---

## From heat to the Laplace equation

The temperature $u$ of a body satisfies the heat equation $u_t = k \Delta u$. When it no longer depends on the time, $u_t = 0$ and so
$$ \Delta u = \sum_{j=1}^n \frac{\partial^2 u}{\partial x_j^2} = 0 . $$ {#eq:plp-laplace}
A real function $u$ of class $C^2$ on $U$ with $\Delta u = 0$ is a [[harmonic-function]] on $U$. With a source of heat inside the body, the steady equation is $-\Delta u = f$. The same equation holds for the electric potential of charges and for the height of a membrane with a small slope.

Can a steady temperature have a hot spot, a point inside that is hotter than all points near it? Heat would flow away from the spot, and it would cool. So the state would not be steady. This chapter turns the argument into proofs.

At a maximum inside $U$ each second derivative $u_{x_j x_j}$ is at most $0$. If $\Delta u > 0$, there is no local maximum (@prop:hder-no-interior-max). For $\Delta u = 0$ this argument fails by a little: all second derivatives can be $0$ at the point. The mean value property of @sec:plp-mean-values closes the gap.

## Harmonic polynomials

Each affine function is harmonic. In the plane the real and imaginary parts of $(x + iy)^k$ are harmonic. In $\mathbb{R}^3$ there are more.

::: example ex:plp-degree-two (Harmonic polynomials of degree $2$ in space)
Let $p = a x^2 + b y^2 + c z^2 + d xy + e yz + f zx$. Then $\Delta p = 2(a + b + c)$. So $p$ is harmonic exactly when $a + b + c = 0$. The space of these polynomials has the dimension $6 - 1 = 5$, and a basis is
$$ x^2 - y^2 , \quad 2z^2 - x^2 - y^2 , \quad xy , \quad yz , \quad zx . $$
For example, $x^2 + y^2 + z^2$ is not harmonic: its Laplacian is $6$.
:::

A polynomial $p$ is homogeneous of degree $k$ if $p(tx) = t^k p(x)$. The values of such a polynomial on the unit sphere determine it. @fig:plp-polynomials shows where three harmonic polynomials vanish on the sphere. On each sphere they take both signs, and the mean over the sphere is $0$. This is the first case of the mean value property.

::: figure fig:plp-polynomials {fig=n9-plp-polynomials width=0.95}
The zero sets on the unit sphere of three harmonic polynomials. (a) $x^2 - y^2$: two great circles through the poles. (b) $2z^2 - x^2 - y^2$: two circles of latitude. (c) $xyz$: three great circles. Lines on the back of the sphere are dashed.
:::

## Radial harmonic functions

Which harmonic functions depend only on the distance from the origin? Let $u(x) = \varphi(r)$ with $r = |x|$ and $\varphi$ of class $C^2$. From $r^2 = \sum x_j^2$ we get $\partial r/\partial x_j = x_j/r$, and two applications of the chain rule give
$$ \Delta u = \varphi''(r) + \frac{n - 1}{r} \, \varphi'(r) , \qquad r > 0 . $$ {#eq:plp-radial-laplacian}

::: proposition prop:plp-radial (Radial harmonic functions) {lean="none: Mathlib has no Laplacian of a radial function in R^n in terms of r"}
Let $0 \le a < b \le \infty$ and let $\varphi$ be of class $C^2$ on $(a, b)$. The function $u(x) = \varphi(|x|)$ is harmonic on the shell $a < |x| < b$ if and only if there are constants $A$ and $B$ with
$$ \varphi(r) = A \log r + B \ \ (n = 2) , \qquad \varphi(r) = A r^{2 - n} + B \ \ (n \ge 3) . $$ {#eq:plp-radial}
:::

By @eq:plp-radial-laplacian the claim is one about an ordinary equation of order $1$ for $\varphi'$. @exr:plp-radial asks for the proof. In $\mathbb{R}^3$ the function $1/|x|$ is the potential of a point charge. A radial function that is harmonic near the origin too has $A = 0$, since it is bounded there. So it is constant.

## Motions

The Laplacian does not see the choice of orthogonal axes. This is the reason why spheres are the natural sets for means.

::: proposition prop:plp-rotation (Invariance under rigid motions and scaling) {lean="none: this library has it only for a function on the whole space, not on an open set"}
Let $R$ be an orthogonal $n \times n$ matrix, $b \in \mathbb{R}^n$, $\lambda > 0$, and let $u$ be of class $C^2$ on $U$. Put $v(x) = u(\lambda R x + b)$ on the open set of the $x$ with $\lambda R x + b \in U$. Then
$$ \Delta v(x) = \lambda^2 (\Delta u)(\lambda R x + b) . $$ {#eq:plp-rotation}
In particular, if $u$ is harmonic, then $v$ is harmonic.
:::

::: proof
Let $H$ be the matrix of second derivatives of $u$ at the point $\lambda R x + b$. By the chain rule (@thm:chain-rule-rn), used twice, the matrix of second derivatives of $v$ at $x$ is $\lambda^2 R^{\mathsf T} H R$. Its trace is $\Delta v(x)$. The trace of $R^{\mathsf T} H R$ is the trace of $H R R^{\mathsf T} = H$, which is $(\Delta u)(\lambda R x + b)$.
:::

So we can move a point to the origin and turn a direction into the first axis. Not each linear change of variables is allowed. For $u = x^2 - y^2$ the function $u(2x, y) = 4x^2 - y^2$ has the Laplacian $6$.

::: check chk:plp-opening
1. For which $c$ is $x^2 + cxy - y^2 + z$ harmonic in $\mathbb{R}^3$?
2. Find the function of $|x|$ that is harmonic for $1 < |x| < 2$ in $\mathbb{R}^3$, is $1$ for $|x| = 1$ and is $0$ for $|x| = 2$. What is its value for $|x| = \frac32$?
3. Let $u$ be harmonic on $\mathbb{R}^n$. Is $x \mapsto u(-x)$ harmonic? Is $x \mapsto u(x)^2$?
:::
