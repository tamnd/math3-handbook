---
title: Rauch's theorem
---

The Hessian comparison is a statement about one manifold and a constant. Rauch's theorem compares two manifolds. We write $K(\sigma)$ for the curvature of a plane $\sigma$, and mark the second manifold with a tilde.

## The comparison of Jacobi fields

::: theorem thm:rtop-rauch (Rauch)
Let $M$ and $\tilde{M}$ be Riemannian manifolds of dimensions $n, \tilde{n} \ge 2$, which may be different. Let $\gamma \colon [0, b) \to M$ and $\tilde\gamma \colon [0, b) \to \tilde{M}$ be geodesics of unit speed with
$$ K(\sigma) \le K(\tilde\sigma) \qquad \text{for all planes } \sigma \ni \gamma'(t) , \ \tilde\sigma \ni \tilde\gamma'(t) \text{ and all } t . $$ {#eq:rtop-order}
Suppose that $\tilde\gamma$ has no conjugate point of $\tilde\gamma(0)$ for $0 < t < b$. Let $J \ne 0$ and $\tilde{J}$ be normal Jacobi fields along $\gamma$ and $\tilde\gamma$ with $J(0) = 0$, $\tilde{J}(0) = 0$ and $|J'(0)| = |\tilde{J}'(0)|$. Then on $(0, b)$
$$ |J| \ge |\tilde{J}| > 0 , \qquad \frac{|J|}{|\tilde{J}|} \text{ is increasing} . $$ {#eq:rtop-rauch}
In particular $\gamma$ has no conjugate point of $\gamma(0)$ for $0 < t < b$.
:::

This is the **Rauch comparison theorem**: in the manifold with the smaller curvature geodesics spread faster. The tangential part of a Jacobi field with $J(0) = 0$ is $t \langle J'(0), \gamma' \rangle \gamma'$ in every manifold (@eq:jac-tangential). So the first inequality holds also for fields that are not normal, if their tangential parts at $t = 0$ agree.

::: proof
*Plan: put the largest curvature along $\gamma$ between the two manifolds, and use both parts of the proof of @thm:rtop-hessian.*

We may assume that $|J'(0)| = 1$. The planes that contain $\gamma'(t)$ belong to the unit vectors $e \perp \gamma'(0)$, by parallel transport along $\gamma$. So the largest curvature $\kappa(t)$ of these planes is the maximum of a continuous function over a compact set that does not depend on $t$, and $\kappa$ is continuous. By @eq:rtop-order $\kappa(t) \le K(\tilde\sigma)$ for all $\tilde\sigma \ni \tilde\gamma'(t)$. As in @eq:rtop-length
$$ |J|'' + \kappa |J| \ge 0 \qquad \text{where } J \ne 0 . $$
Let $0 < t_0 < b$, and let $E$ be the parallel field along $\tilde\gamma$ with $E(t_0) = \tilde{J}(t_0) / |\tilde{J}(t_0)|$. Since $\tilde\gamma$ has no conjugate points, $\tilde{U}$ is defined on $(0, b)$. Let $u = \langle \tilde{U} E, E \rangle$. By @eq:rtop-riccati $u' + u^2 \le -\kappa$. So $f = t \exp \int_0^t (u - \frac1s) \, ds$ is positive with $f'' + \kappa f \le 0$ and $f'(0) = 1$. By @lem:rtop-sturm, with $\kappa$ for both functions $K$ and $\kappa$, we get $|J| \ge f > 0$ on $(0, b)$. At $t_0$
$$ \frac{|\tilde{J}|'}{|\tilde{J}|} = \langle \tilde{U} E, E \rangle = \frac{f'}{f} \le \frac{|J|'}{|J|} . $$
This holds for each $t_0$. So the derivative of $\log \frac{|J|}{|\tilde{J}|}$ is not negative. Since $\frac{|J|}{|\tilde{J}|} \to 1$ as $t \to 0$, the claim follows.
:::

::: corollary cor:rtop-conjugate-distance (The first conjugate point)
Let $n \ge 2$, and let $\gamma \colon [0, T] \to M$ be a geodesic of unit speed.

1. If $K \le b$ with $b > 0$, then there is no conjugate point of $\gamma(0)$ on $\gamma$ for $0 < t < \frac{\pi}{\sqrt{b}}$.
2. If $K \ge a > 0$ and $T \ge \frac{\pi}{\sqrt{a}}$, then there is one with $0 < t \le \frac{\pi}{\sqrt{a}}$.
:::

::: proof
1. Compare $\gamma$ with a geodesic of the sphere of curvature $b$. There $|\tilde{J}| = \mathrm{sn}_b > 0$ on $(0, D_b)$.

2. Suppose that there is no conjugate point for $0 < t < D_a$. Compare a geodesic of the sphere of curvature $a$, in the role of the first manifold, with $\gamma$. A normal Jacobi field $\tilde{J}$ along $\gamma$ with $|\tilde{J}'(0)| = 1$ satisfies $|\tilde{J}| \le \mathrm{sn}_a$ on $(0, D_a)$. So $\tilde{J}(D_a) = 0$.
:::

In dimension $1$ there are no normal fields and no conjugate points, so part 2 needs $n \ge 2$. On the ellipsoid with the half axes $1$, $1.2$, $1.5$ we have $0.30864 \le K \le 1.5625$. So each first conjugate point has a distance between $\frac{\pi}{1.25} = 2.5133$ and $1.8 \, \pi = 5.6549$.

## Lengths of curves

A Jacobi field with $J(0) = 0$ is the derivative of $\exp_p$ (@prop:jac-dexp). So Rauch's theorem compares the exponential maps of two manifolds (@fig:rtop-rauch).

::: corollary cor:rtop-ball (Comparison with a model on a ball)
Let $M$ be complete and connected, $n \ge 2$, $K \le k$ and $0 < \rho \le \min(\operatorname{inj}(p), D_k)$. Let $M_k^n$ be the model space of curvature $k$, $o \in M_k^n$, and $I \colon T_pM \to T_oM_k^n$ a linear isometry. Then $\Phi = \exp_o \circ I \circ \exp_p^{-1}$ is a diffeomorphism from $B_\rho(p)$ to $B_\rho(o)$ with
$$ |d\Phi(X)| \le |X| \qquad \text{for all } X . $$ {#eq:rtop-short}
If a hinge at $p$ has sides $a, b < \rho$, the angle $\alpha$ and an end distance $d$ with $a + b + d < 2\rho$, then $d \ge \operatorname{side}_k(a, b, \alpha)$.
:::

::: proof
Let $x = \exp_p v \ne p$ and $X \in T_xM$. By the lemma of Gauss both exponential maps keep the radial part of a vector and its orthogonality to the rest. So let $X$ be orthogonal to $\gamma'$, where $\gamma$ is the geodesic of unit speed from $p$ to $x$. Then $X = J(|v|)$ for a normal Jacobi field $J$ with $J(0) = 0$, and $d\Phi(X) = \tilde{J}(|v|)$ with $\tilde{J}(0) = 0$ and $\tilde{J}'(0) = I J'(0)$. Now use @thm:rtop-rauch.

A point $x$ on a shortest curve between the ends of the hinge has $d(p, x) \le \frac12 (a + b + d) < \rho$, by the triangle inequality for both parts of the curve. So $\Phi$ maps this curve to a curve that is not longer than $d$. It joins the ends of a hinge in $M_k^n$ with the same sides and the same angle. This hinge lies in a copy of $M_k^2$ that is totally geodesic, so the distance of its ends is $\operatorname{side}_k(a, b, \alpha)$.
:::

::: figure fig:rtop-rauch {fig=g8-rtop-rauch width=1.0}
The arc $|v| = 1.2$ with the angle $1.2$ in the tangent plane, and its images under the exponential maps of two surfaces. (a) The paraboloid $z = \frac12 (x^2 + y^2)$ at its lowest point, where $0 < K \le 1$. The arc has the length $1.2439$. (b) The unit sphere. The arc has the length $1.1184$, and in the tangent plane it has $1.44$.
:::

For $K \ge k$ the same argument gives $|d\Phi(X)| \ge |X|$. But then we get an upper bound for $d$ only if the shortest curve in the model comes from a curve in the ball. Toponogov's theorem has no such restriction.

## Berger's variant

Rauch's theorem treats geodesics from one point. For geodesics that start parallel to each other, the other initial data of @lem:rtop-sturm are needed.

::: proposition prop:rtop-berger (Berger)
Let $\gamma$ and $\tilde\gamma$ satisfy @eq:rtop-order. Let $J \ne 0$ and $\tilde{J}$ be normal Jacobi fields along them with $J'(0) = 0$, $\tilde{J}'(0) = 0$ and $|J(0)| = |\tilde{J}(0)|$. Suppose that no normal Jacobi field $\tilde{V} \ne 0$ along $\tilde\gamma$ with $\tilde{V}'(0) = 0$ has a zero in $(0, b)$. Then $|J| \ge |\tilde{J}| > 0$ on $(0, b)$, and $\frac{|J|}{|\tilde{J}|}$ is increasing.
:::

The last hypothesis says that the hypersurface of all $\exp(v)$ with small $v \perp \tilde\gamma'(0)$ has no focal point on $\tilde\gamma$ before $b$ (@def:jac-focal). Its second fundamental form is $0$ at $\tilde\gamma(0)$.

::: proof
In a parallel orthonormal frame let $B$ be the matrix of the normal Jacobi fields along $\tilde\gamma$ with $B(0) = 1$ and $B'(0) = 0$. It is invertible on $[0, b)$. The constant $B'^{\mathsf{T}} B - B^{\mathsf{T}} B'$ of @lem:jac-wronskian is $0$. So $\tilde{U} = B' B^{-1}$ is symmetric with $\tilde{U}(0) = 0$, and it satisfies @eq:jac-radial with the curvature along $\tilde\gamma$, by the same computation. Now repeat the proof of @thm:rtop-rauch with this $\tilde{U}$ and $f = \exp \int_0^t u \, ds$, for which $f(0) = 1$ and $f'(0) = 0$.
:::

::: example ex:rtop-parallel (Curves at a constant distance)
Let $c \colon [0, L] \to M$ be a geodesic of unit speed and $E \perp c'$ a parallel unit field along it. Consider the curves $c_t(s) = \exp(tE(s))$. For fixed $s$ the field $J = \partial_s c_t(s)$ along $t \mapsto c_t(s)$ has $J(0) = c'(s)$ and $J'(0) = \nabla_{c'} E = 0$, and it is normal. In $M_k^2$ its length is $\mathrm{cs}_k(t)$. So for $K \le k$ we get $L(c_t) \ge \mathrm{cs}_k(t) L$ for $t < \frac12 D_k$. For $K \ge k$ we get $L(c_t) \le \mathrm{cs}_k(t) L$, but only up to the first focal point.

On the spheroid of @fig:svar-synge we have $0.36 \le K \le \frac{1}{0.36}$. Its equator has the length $2\pi$, and the curve at the distance $0.4$ has the length $5.153$. This is between $2\pi \cos\frac{0.4}{0.6} = 4.938$ and $2\pi \cos(0.6 \cdot 0.4) = 6.103$.
:::

::: check chk:rtop-rauch
1. Let $K \le 0$. What does @thm:rtop-rauch say about $|J|$, compared with $\mathbb{R}^n$?
2. Which manifold in the theorem must have no conjugate points? Compare $S^2$ with $\mathbb{R}^2$ to see that the other choice would not be enough.
3. In @cor:rtop-conjugate-distance, find both bounds for $\mathbb{C}P^n$, $n \ge 2$. Which distances occur?
:::
