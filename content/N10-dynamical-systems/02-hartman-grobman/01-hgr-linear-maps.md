---
title: Linear maps
---

A linear map $x \mapsto Ax$ of $\mathbb{R}^n$ is the simplest map with a fixed point, and its orbits $A^k x$ can be computed. This section sorts linear maps by the moduli of their eigenvalues, the way N4 sorted linear flows by the real parts. The orbits of a flow $e^{tA}$ grow or decay like $e^{t \operatorname{Re} \lambda}$. Those of a map grow or decay like $|\lambda|^k$, so the unit circle takes the place of the imaginary axis.

## Contracting, expanding and hyperbolic

::: definition def:hgr-hyperbolic-linear (Hyperbolic linear map)
Let $A$ be an invertible real $n \times n$ matrix. The linear map $x \mapsto Ax$ is *contracting* if every eigenvalue of $A$ has modulus less than $1$, and *expanding* if every eigenvalue has modulus greater than $1$. It is a **hyperbolic linear map** if no eigenvalue of $A$ has modulus $1$.
:::

The eigenvalues are the complex eigenvalues, so a rotation of the plane by an angle $\theta$, with eigenvalues $e^{\pm i\theta}$, is not hyperbolic, although it has no real eigenvalue. A contracting or an expanding map is hyperbolic.

Let $A$ be hyperbolic. The **stable subspace** $E^s$ of $A$ is the sum of the generalized eigenspaces (@def:jor-generalized-eigenspace) of the eigenvalues of modulus less than $1$. The **unstable subspace** $E^u$ is the sum of those of modulus greater than $1$. For a pair of complex eigenvalues we take the real and imaginary parts of the generalized eigenvectors, as in N4, so both are real subspaces.

::: proposition prop:hgr-splitting (The splitting)
Let $A$ be hyperbolic. Then $\mathbb{R}^n = E^s \oplus E^u$, both subspaces are invariant under $A$, and

1. $A^k x \to 0$ as $k \to \infty$ if and only if $x \in E^s$;
2. $A^{-k} x \to 0$ as $k \to \infty$ if and only if $x \in E^u$;
3. if $x \notin E^s \cup E^u$, then $|A^k x| \to \infty$ both as $k \to \infty$ and as $k \to -\infty$.
:::

::: proof
The sum and the invariance come from @thm:jor-decomposition, since every eigenvalue lies in one of the two groups. On $E^s$ the restriction $A_s$ of $A$ has spectral radius $\rho_s < 1$. By Gelfand's formula (@thm:man-gelfand), $\lVert A_s^k \rVert^{1/k} \to \rho_s$, so $\lVert A_s^k \rVert \le c^k$ for some $c < 1$ and all large $k$, and $A^k x \to 0$ for $x \in E^s$. In the same way $A^{-1}$ has spectral radius less than $1$ on $E^u$, and $A^{-k} x \to 0$ for $x \in E^u$. Write $x = x_s + x_u$. If $x_u \ne 0$, then $x_u = A^{-k}(A^k x_u)$ with $|A^{-k}(A^k x_u)| \le c^k |A^k x_u|$ for large $k$ and some $c < 1$, so $|A^k x_u| \to \infty$, while $A^k x_s \to 0$. So $A^k x \to 0$ only if $x_u = 0$, which proves 1, and 2 is the same statement for $A^{-1}$. If $x$ lies in neither subspace, both $x_s$ and $x_u$ are nonzero, and the argument gives 3.
:::

## An adapted norm

The Euclidean norm can hide a contraction. The matrix with rows $(0.5, 1)$ and $(0, 0.5)$ is contracting, but it sends $(0, 1)$ to $(1, 0.5)$, which is longer. Its powers shrink every vector only after a few steps. A different norm makes the contraction visible at the first step.

::: theorem thm:hgr-adapted-norm (Adapted norm)
Let $A$ be hyperbolic, let $\rho_s < 1$ be the spectral radius of $A$ on $E^s$, and let $\rho_u < 1$ be that of $A^{-1}$ on $E^u$. For every $\lambda$ with $\max(\rho_s, \rho_u) < \lambda < 1$ there are norms on $E^s$ and $E^u$ such that
$$ \lVert A x \rVert \le \lambda \lVert x \rVert \ (x \in E^s), \qquad \lVert A^{-1} x \rVert \le \lambda \lVert x \rVert \ (x \in E^u) . $$ {#eq:hgr-adapted}
With $\lVert x \rVert = \max(\lVert x_s \rVert, \lVert x_u \rVert)$ for $x = x_s + x_u$, this is a norm on $\mathbb{R}^n$.
:::

::: proof
Choose a basis of $E^s$ and view $A_s$ as a real $k \times k$ matrix. By @lem:man-norm-near-rho, applied with $\varepsilon = \lambda - \rho_s$, there is a norm on $\mathbb{C}^k$ whose operator norm gives $\lVert A_s \rVert \le \lambda$. Its restriction to $\mathbb{R}^k$ is a norm, and $\lVert A_s x \rVert \le \lambda \lVert x \rVert$ for real $x$ too. The same argument with $A^{-1}$ on $E^u$ gives the second inequality. The maximum of two norms on the two parts of a direct sum is a norm.
:::

A norm with @eq:hgr-adapted is an *adapted norm* for $A$. In it the projections $x \mapsto x_s$ and $x \mapsto x_u$ have norm at most $1$. All norms on $\mathbb{R}^n$ are equivalent, so a statement about convergence or boundedness does not depend on the norm, while a statement about one step does. @fig:hgr-adapted-norm shows the unit balls of the two norms for a matrix with a Jordan block. N4 built an adapted inner product for flows in @lem:lzn-adapted; here a norm is enough, and the maximum of the two parts is easier to work with than an inner product.

::: figure fig:hgr-adapted-norm {fig=n10-hgr-adapted-norm panels=2 width=1.0}
The contracting matrix with rows $(0.5, 1)$ and $(0, 0.5)$. (a) The Euclidean unit disc and its image, an ellipse that sticks out of the disc. (b) The unit ball of the norm $\max(|x|/4, |y|)$, the rectangle $|x| \le 4$, $|y| \le 1$, and its image, a parallelogram that lies inside the rectangle shrunk by the factor $\lambda = 0.75$ (dashed).
:::

## Planar linear maps

In the plane the eigenvalues decide the picture. Let $A$ have real eigenvalues $\lambda_1$ and $\lambda_2$ with eigenvectors $v_1$ and $v_2$. In the coordinates $x = a v_1 + b v_2$ the map is $(a, b) \mapsto (\lambda_1 a, \lambda_2 b)$. Its orbits lie on the curves
$$ |b| = C \, |a|^{\gamma}, \qquad \gamma = \frac{\log |\lambda_2|}{\log |\lambda_1|} , $$ {#eq:hgr-invariant-curves}
since $|\lambda_2 b| = |\lambda_1|^{\gamma} |b|$. If both moduli are less than $1$, the origin is a *sink*, and the curves are parabolas through it. If both are greater than $1$ it is a *source*, and if one is less than $1$ and the other greater it is a *saddle*, with $\gamma < 0$ and hyperbolas as curves. A negative eigenvalue adds a reflection: the orbit jumps from one side of the axis to the other at each step, and its points lie alternately on two branches of the curve. A pair of complex eigenvalues $r e^{\pm i\theta}$ gives a rotation by $\theta$ combined with a scaling by $r$ in suitable coordinates, and the orbits lie on spirals. @fig:hgr-linear-types shows six cases.

::: figure fig:hgr-linear-types {fig=n10-hgr-linear-types panels=6 width=1.0}
Orbits of six planar linear maps, with an arrow from each point to its image and the curves of @eq:hgr-invariant-curves (a spiral in (f)) dashed. (a) A sink, $\operatorname{diag}(0.8, 0.5)$. (b) A source, $\operatorname{diag}(1.25, 2)$. (c) A saddle, $\operatorname{diag}(0.6, 1.5)$, with the orbits on hyperbolas. (d) A sink with a reflection, $\operatorname{diag}(-0.8, 0.5)$, where the orbits hop from side to side. (e) A saddle with a reflection, $\operatorname{diag}(0.6, -1.5)$. (f) A spiral sink, $0.9$ times the rotation by $\pi/6$.
:::

The picture of a map is a set of dots, not of curves, and the curves of @eq:hgr-invariant-curves are only a guide for the eye. When $A = e^{B}$ is the time-one map of a linear flow, the orbit of the map is the set of points that the solution of $x' = Bx$ passes at the integer times. A map with a negative eigenvalue is not such a time-one map in general, since $e^{B}$ has no negative real eigenvalue of odd multiplicity. This is the linear form of the argument in @sec:orb-systems.

::: check chk:hgr-linear-maps
1. Which of the matrices $\operatorname{diag}(2, 1)$, $\operatorname{diag}(3, \frac13)$ and the matrix with rows $(1, 1)$ and $(1, 0)$ are hyperbolic? Find $E^s$ and $E^u$ for those that are.
2. For $A = \operatorname{diag}(\frac12, 4)$, find the exponent $\gamma$ in @eq:hgr-invariant-curves and the curve through $(1, 1)$.
3. Why is the map $(x, y) \mapsto (y, -x/4)$ a sink? Describe its orbits.
:::
