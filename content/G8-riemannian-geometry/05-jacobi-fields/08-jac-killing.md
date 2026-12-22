---
title: Fields from symmetry, and focal points
---

## Killing fields

::: proposition prop:jac-killing (Killing fields are Jacobi fields)
Let $X$ be a Killing field on $M$ and $\gamma \colon I \to M$ a geodesic. Then $J(t) = X_{\gamma(t)}$ is a Jacobi field along $\gamma$, with $J' = \nabla_{\gamma'} X$.
:::

::: proof
Let $[a, b] \subseteq I$, and let $\psi_s$ be the flow of $X$. Its domain is open (@thm:vff-fundamental-flows) and contains the compact set $\{0\} \times \gamma([a, b])$. So $f(s, t) = \psi_s(\gamma(t))$ is defined and smooth for $t \in [a, b]$ and small $|s|$. The maps $\psi_s$ are local isometries, since $\mathcal{L}_X g = 0$. So each curve $t \mapsto f(s, t)$ is a geodesic. By @thm:jac-equation $\partial_s f(0, t) = X_{\gamma(t)}$ is a Jacobi field on $[a, b]$. Its derivative is $\nabla_{\gamma'} X$ by @thm:lcc-along-curve.
:::

So symmetry solves the differential equation. If you know enough isometries, then you find all Jacobi fields without any curvature.

::: example ex:jac-cpn (Conjugate points in $\mathbb{C}P^n$)
Take the metric of @def:rmet-fubini-study, with $K$ from $1$ to $4$. Let $\pi \colon S^{2n+1} \to \mathbb{C}P^n$ be the projection and
$$ \gamma(t) = \pi(c(t)) , \qquad c(t) = \cos t \, z + \sin t \, w , \qquad |z| = |w| = 1 , \quad \langle z, w \rangle_{\mathbb{C}} = 0 , $$
a geodesic of unit speed (@ex:rgeo-cpn). Unitary maps of $\mathbb{C}^{n+1}$ act on $\mathbb{C}P^n$ by isometries. We use those that fix $z$.

*Turn $w$ by a phase.* The map with $w \mapsto e^{is} w$ that fixes $w^\perp$ carries $c$ to $\cos t \, z + \sin t \, e^{is} w$. The derivative at $s = 0$ is $\sin t \, iw$. We need its horizontal part, so we subtract the part along the unit vector $ic = \cos t \, iz + \sin t \, iw$ of the fibre:
$$ \sin t \, iw - \sin^2 t \, (\cos t \, iz + \sin t \, iw) = \sin t \cos t \, (\cos t \, iw - \sin t \, iz) . $$ {#eq:jac-cpn-phase}
The last bracket is a unit vector. So this Jacobi field has the length $|\sin t \cos t| = \frac{1}{2} |\sin 2t|$.

*Turn $w$ towards $u$.* Let $u$ be a unit vector with $\langle z, u \rangle_{\mathbb{C}} = \langle w, u \rangle_{\mathbb{C}} = 0$. The map that turns the pair $(w, u)$ by the angle $s$ gives $\cos t \, z + \sin t (\cos s \, w + \sin s \, u)$. The derivative is $\sin t \, u$, which is horizontal, of length $|\sin t|$. The vectors $u$ fill a real space of dimension $2(n + 1) - 4 = 2n - 2$.

*These are all.* Both kinds vanish at $t = 0$. Their derivatives there are $iw$ and $u$. The horizontal space at $z$ has the real dimension $2n$, and the vectors orthogonal to $w$ in it are spanned by $iw$ and the $u$. So we have a basis of the $2n - 1$ dimensional space of all Jacobi fields with $J(0) = 0$ and $J \perp \gamma'$. For $J'(0) = a \, iw + b \, u$ with $|u| = 1$
$$ |J(t)|^2 = \tfrac{1}{4} a^2 \sin^2 2t + b^2 \sin^2 t , \qquad \theta(t) = \tfrac{1}{2} \sin 2t \, \sin^{2n-2} t = \sin^{2n-1} t \cos t . $$ {#eq:jac-cpn}
A field with $b \ne 0$ vanishes only at multiples of $\pi$. So the conjugate points for $0 < t \le \pi$ are $\gamma(\frac{\pi}{2}) = [w]$ with multiplicity $1$ and $\gamma(\pi) = [z]$ with multiplicity $2n - 1$. For $\mathbb{C}P^2$ there is one direction with $\frac{1}{2} \sin 2t$ and there are two with $\sin t$.

This agrees with @cor:rcur-cpn: $K = 4$ for the plane of $w, iw$, and $\mathrm{sn}_4(t) = \frac{1}{2} \sin 2t$, while $K = 1$ for the planes of $w, u$. For $n = 1$ there is no $u$, and both conjugate points have multiplicity $1$. This is the sphere of radius $\frac{1}{2}$.
:::

::: figure fig:jac-cpn {fig=g8-jac-cpn width=1.0}
Spheres of radius $r$ in $\mathbb{C}P^2$. (a) The factors by which the map $\xi \mapsto \exp_p(r\xi)$ stretches the direction $iw$ of the phase, $\frac{1}{2} |\sin 2r|$, and the directions $u$, $\sin r$. (b) The image of a small circle in the plane of $u$ (across) and $iw$ (up), for $r = \frac{\pi}{8}, \frac{\pi}{4}, \frac{3\pi}{8}, \frac{\pi}{2}$. At $\frac{\pi}{2}$ it is a segment.
:::

At $r = \frac{\pi}{2}$ the sphere has shrunk along the circles of the phase to the set of all $[w]$ with $w \perp z$, a $\mathbb{C}P^{n-1}$. This is the conjugate locus of $[z]$. It has dimension $2n - 2$, not $2n - 1$ as an envelope of hypersurfaces would suggest.

## Focal points

Now replace the first point by a submanifold $S \subset M$, and take the geodesics that start orthogonally to $S$. Let $p \in S$, let $\nu$ be a normal vector of $S$ at $p$ with $\nu \ne 0$, and let $\gamma(t) = \exp_p(t\nu)$ for $0 \le t \le b$. Let $S_\nu$ be the symmetric map of $T_pS$ with $\langle S_\nu X, Y \rangle = \langle \mathrm{II}(X, Y), \nu \rangle$.

::: definition def:jac-focal (Focal point)
An $S$-Jacobi field along $\gamma$ is a Jacobi field $J$ with
$$ J(0) \in T_pS , \qquad J'(0) + S_\nu J(0) \perp T_pS . $$ {#eq:jac-focal}
For $0 < t_0 \le b$ the point $\gamma(t_0)$ is a **focal point of a submanifold** $S$ along $\gamma$ if some $S$-Jacobi field $J \ne 0$ has $J(t_0) = 0$. The dimension of the space of these fields is its multiplicity.
:::

::: proposition prop:jac-focal (Families of normal geodesics)
The $S$-Jacobi fields along $\gamma$ are the fields $\partial_s f(0, t)$ of the families $f(s, t) = \exp(t \, \nu(s))$, where $\nu(s)$ is a smooth normal field of $S$ along a curve $\sigma(s)$ in $S$ with $\sigma(0) = p$ and $\nu(0) = \nu$. They form a space of dimension $n$.
:::

::: proof
Let $f$ be such a family. Then $J(0) = \sigma'(0) \in T_pS$ and $J'(0) = D_s \nu(0)$. For a tangent field $Y(s)$ of $S$ along $\sigma$ we have $\langle \nu, Y \rangle = 0$. So $\langle D_s \nu, Y \rangle = -\langle \nu, D_s Y \rangle = -\langle \nu, \mathrm{II}(\sigma', Y) \rangle = -\langle S_\nu \sigma', Y \rangle$ at $s = 0$. This is @eq:jac-focal.

Conversely, let $J$ satisfy @eq:jac-focal. Take a curve $\sigma$ in $S$ with $\sigma'(0) = J(0)$. Let $W(s)$ be the parallel transport in $M$ of $\nu + sJ'(0)$ along $\sigma$, and let $\nu(s)$ be the part of $W(s)$ normal to $S$. For a normal field $\eta(s)$ along $\sigma$, $\langle W - \nu(s), \eta \rangle = 0$. The derivative at $s = 0$, where $W - \nu(s) = 0$, is $\langle J'(0) - D_s \nu(0), \eta \rangle = 0$. So $D_s \nu(0)$ and $J'(0)$ have the same normal part. By the first part of the proof and @eq:jac-focal they have the same tangential part $-S_\nu J(0)$. So the family of $\nu(s)$ has the field $J$.

An $S$-Jacobi field is given by $J(0) \in T_pS$ and the normal part of $J'(0)$, in any choice. The dimensions add to $n$.
:::

If $S$ is a point, then the condition is $J(0) = 0$, and a focal point is a conjugate point. In general $t\gamma'$ is an $S$-Jacobi field without zero for $t > 0$, so the multiplicity is at most $n - 1$.

::: example ex:jac-centres (Centres of curvature)
Let $S \subset \mathbb{R}^n$ be a hypersurface with the unit normal $\nu$ at $p$, and let $e_i$ be the eigenvectors of $S_\nu$ with the eigenvalues $\kappa_i$. In $\mathbb{R}^n$ Jacobi fields are linear in $t$. So the $S$-Jacobi fields are sums of $t\nu$ and
$$ J_i(t) = (1 - t\kappa_i) \, e_i . $$ {#eq:jac-centres}
The focal points along $p + t\nu$ are the points $p + \frac{1}{\kappa_i} \nu$ with $\kappa_i > 0$. They are the centres of curvature on this side. A positive $\kappa_i$ means that $S$ bends towards $\nu$.

For the circle of radius $r$ in the plane and the inner normal $\nu = -x/r$ we have $\kappa = \frac{1}{r}$ (compare @ex:rcur-hypersurface, where $\nu$ points out). So the centre is the only focal point. For the outer normal $\kappa = -\frac{1}{r}$, and there is no focal point.
:::

::: figure fig:jac-focal {fig=g8-jac-focal width=0.8}
The normals of the ellipse with the half axes $2$ and $1.4$, drawn on the inner side up to the focal point. The focal points form the thick curve, the evolute of the ellipse. It has four cusps, which belong to the four vertices.
:::

For a plane curve the focal points form its evolute (@prop:scv-evolute-centres), which is the envelope of the normals. The formula @eq:jac-envelope has an analogue here: with $\rho = \frac{1}{\kappa}$ the evolute has the velocity $\rho' \nu$ and cusps where $\rho'$ changes its sign.

::: check chk:jac-killing
1. Which Jacobi field along the equator of $S^2$ comes from the rotation about the axis through the poles? Which one comes from a rotation about a point of the equator?
2. Find the conjugate points on a geodesic of $\mathbb{C}P^3$ of length $2\pi$, with their multiplicities.
3. Find the focal points of a circle of radius $r$ in $\mathbb{R}^3$, for a unit normal $\nu$ at the angle $\beta$ to the direction of the centre.
:::
