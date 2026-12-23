---
title: The first eigenvalue
---

The method also works for functions: we integrate @eq:boch-functions for an eigenfunction. A number $\lambda$ is an *eigenvalue* of $-\Delta$ on a compact connected $M$ if there is a smooth $f \ne 0$ with $-\Delta f = \lambda f$. By @prop:boch-adjoint
$$ \lambda \int_M f^2 \, dV_g = (\delta \, df, f) = \int_M |\nabla f|^2 \, dV_g . $$ {#eq:boch-rayleigh}
So $\lambda \ge 0$, and $\lambda = 0$ holds only for the constants. The least positive eigenvalue is $\lambda_1$. It exists on each compact $M$, but we do not prove this. In each example below we find it.

## The estimate

::: theorem thm:boch-lichnerowicz (Lichnerowicz)
Let $M$ be a compact connected Riemannian manifold of dimension $n \ge 2$ with $\operatorname{Ric} \ge (n-1)k \, g$ for a number $k > 0$. Then each eigenvalue $\lambda > 0$ of $-\Delta$ satisfies $\lambda \ge nk$. If $\lambda = nk$, then each eigenfunction $f$ of $\lambda$ satisfies $\operatorname{Hess} f = -k f \, g$.
:::

This is the **Lichnerowicz estimate**.

::: proof
Let $h_1, \dots, h_n$ be the eigenvalues of the symmetric form $\operatorname{Hess} f$ at a point. Then $(\Delta f)^2 = (h_1 + \dots + h_n)^2 \le n(h_1^2 + \dots + h_n^2)$, that is,
$$ |\operatorname{Hess} f|^2 \ge \tfrac1n (\Delta f)^2 = \tfrac{\lambda^2}{n} f^2 , $$ {#eq:boch-trace}
with equality only if $\operatorname{Hess} f = \frac1n \Delta f \, g$. Integrate @eq:boch-functions with $\Delta f = -\lambda f$, and use @eq:boch-trace, @eq:boch-rayleigh and the bound of $\operatorname{Ric}$:
$$ 0 \ge \Big( \frac{\lambda}{n} - \lambda + (n-1)k \Big) \int_M |\nabla f|^2 \, dV_g = (n-1) \Big( k - \frac{\lambda}{n} \Big) \int_M |\nabla f|^2 \, dV_g . $$ {#eq:boch-lichnerowicz}
Since $\lambda > 0$, $f$ is not constant and the last integral is positive. Hence $\lambda \ge nk$. If $\lambda = nk$, then equality holds in @eq:boch-trace at each point, and $\frac1n \Delta f = -kf$.
:::

On the unit sphere $S^n$ the height $z$ satisfies $\operatorname{Hess} z = -z g$. So $-\Delta z = nz$, and with $k = 1$ the bound is reached. Is there another manifold with equality?

## Equality

::: theorem thm:boch-obata (Obata)
Let $M$ be a complete connected Riemannian manifold of dimension $n \ge 2$, and $k > 0$. Suppose that a function $f$ on $M$, not constant, satisfies
$$ \operatorname{Hess} f = -k f \, g . $$ {#eq:boch-obata}
Then $M$ is isometric to the sphere $S^n(1/\sqrt{k})$. So equality in @thm:boch-lichnerowicz holds only for this sphere.
:::

This is **Obata's theorem**. The plan of the proof: along geodesics $f$ is a cosine. So the geodesics from a maximum $p$ of $f$ separate as on the sphere, and they all meet again at the distance $\rho = \pi/\sqrt{k}$ (@fig:boch-obata). This gives an isometry, first away from the last point and then everywhere.

::: proof
*1. A maximum.* Let $\gamma$ be a geodesic of unit speed and $u = f \circ \gamma$. By @eq:boch-obata $u'' = -ku$. So $u$ is a combination of $\cos \sqrt{k} t$ and $\sin \sqrt{k} t$. Start at a point $x$ with $\nabla f(x) \ne 0$ in the direction of $\nabla f$. Then $u(t) = a \cos \sqrt{k}(t - t_0)$ with $a^2 = f(x)^2 + \frac1k |\nabla f(x)|^2$, $a > 0$ and $0 < t_0 < \rho$. Let $p = \gamma(t_0)$, so $f(p) = a$. The function $|\nabla f|^2 + kf^2$ has the derivative $2 \operatorname{Hess} f(\nabla f, Y) + 2kf \, Yf = 0$ in each direction $Y$. So it is the constant $ka^2$, and $\nabla f(p) = 0$. Divide $f$ by $a$. Then $f(p) = 1$ and
$$ |\nabla f|^2 = k(1 - f^2) , \qquad f(\exp_p(t\xi)) = \cos \sqrt{k} t \qquad (|\xi| = 1) . $$ {#eq:boch-cosine}
Let $\gamma(t) = \exp_p(t\xi)$ and $0 < t < \rho$. Then $\langle \nabla f, \gamma' \rangle = -\sqrt{k} \sin \sqrt{k} t$, and $|\nabla f|$ is the absolute value of this number. So
$$ \nabla f = -\sqrt{k} \, \sin(\sqrt{k} t) \, \gamma'(t) . $$ {#eq:boch-gradient}

*2. The ball of radius $\rho$.* The map $\exp_p$ is injective on $B_\rho(0) \subset T_pM$. For $q = \exp_p(t\xi)$ with $0 \le t < \rho$ the value $f(q)$ gives $t$, and for $t > 0$ the vector $\nabla f(q)$ gives $\gamma'(t)$ and so $\xi$. Now let $\xi_s$ be a curve of unit vectors with $\xi_0 = \xi$ and derivative $w \perp \xi$ at $s = 0$. The Jacobi field of the family $\exp_p(t\xi_s)$ has $J(0) = 0$ and $J'(0) = w$. Differentiate @eq:boch-gradient in $s$. On the left we get $\nabla_J \nabla f = -kfJ$, and on the right $\gamma'$ becomes $J'$ by the symmetry @eq:lcc-symmetry. So for $0 < t < \rho$
$$ J' = \sqrt{k} \cot(\sqrt{k} t) \, J , \qquad J(t) = \mathrm{sn}_k(t) \, E(t) , $$ {#eq:boch-jacobi}
where $\mathrm{sn}_k(t) = \frac{1}{\sqrt{k}} \sin \sqrt{k} t$ and $E$ is the parallel field with $E(0) = w$. By @prop:jac-dexp and @thm:rgeo-gauss-lemma $d\exp_p$ is bijective at $t\xi$, and in the coordinates $(r, \xi)$ the metric is $dr^2 + \mathrm{sn}_k(r)^2 \, ds^2$. So $\exp_p$ is a diffeomorphism from $B_\rho(0)$ onto an open set $U$.

*3. One more point.* By @eq:boch-jacobi $J(\rho) = 0$. So the map $\xi \mapsto \exp_p(\rho\xi)$ has the derivative $0$. The unit sphere of $T_pM$ is connected, since $n \ge 2$, and the map is constant. Let $q$ be its value. Then $f(q) = -1$ and $q \notin U$. We show that $M = U \cup \{q\}$. For $x \in M$ let $\gamma(t) = \exp_p(t\xi)$, $0 \le t \le \ell$, be a shortest geodesic from $p$ to $x$ (@thm:hori-hopf-rinow). If $\ell > \rho$, it goes through $q$. Replace its part up to $q$ by $\exp_p(t\xi')$ with $\xi' \ne \xi$. The new curve has the same length and a corner at $q$. By @cor:rgeo-shortest-is-geodesic it is not a shortest curve, a contradiction. So $\ell \le \rho$, and $x \in U$ or $x = q$.

*4. The sphere.* Let $\bar{p} \in S = S^n(1/\sqrt{k})$, and let $I \colon T_pM \to T_{\bar{p}}S$ be a linear isometry. On $S$ step 2 holds for the function $\sqrt{k} \, z$, with $\bar{p}$ as the north pole. So $\Phi = \exp_{\bar{p}} \circ \, I \circ \exp_p^{-1}$ is an isometry from $U$ to $S$ without $-\bar{p}$. Put $\Phi(q) = -\bar{p}$. The points $\exp_p(r\xi)$ and $\exp_{\bar{p}}(rI\xi)$ have distances at most $\rho - r$ from $q$ and $-\bar{p}$. By @eq:boch-cosine $r \to \rho$ if a point goes to $q$, since $f \to -1$. So $\Phi$ and $\Phi^{-1}$ are continuous. A shortest geodesic $c$ of $M$ from $x$ to $y$ meets $q$ at most once. The one or two parts of $\Phi \circ c$ have the lengths of the parts of $c$. So $d_S(\Phi(x), \Phi(y)) \le d(x, y)$, and in the same way for $\Phi^{-1}$. Hence $\Phi$ keeps distances, and by @thm:hori-myers-steenrod it is an isometry.

If equality holds in @thm:boch-lichnerowicz, then an eigenfunction satisfies @eq:boch-obata, and a compact $M$ is complete.
:::

::: figure fig:boch-obata {fig=g8-boch-obata width=0.95}
(a) The function $f = z$ on the unit sphere has $\operatorname{Hess} f = -f g$. The level lines are drawn at the distances $\frac{\pi}{8}, \frac{2\pi}{8}, \dots, \frac{7\pi}{8}$ from $p$. The geodesics from $p$ are orthogonal to them and meet again at $q$. (b) Along each of these geodesics $f = \cos t$, and the field $J$ has the length $\sin t$.
:::

Why is $\mathbb{R}P^n$ with $K = k$ excluded? There a geodesic from $p$ returns to $p$ after the length $\rho$. So $f(p)$ would be $1$ and $-1$.

## Five spaces

To know $\lambda_1$ we must be sure that we have found all eigenvalues.

::: lemma lem:boch-spectrum (A complete list)
Let $M$ be compact, and let $V_1, V_2, \dots$ be linear spaces of smooth functions with $-\Delta f = \mu_j f$ for $f \in V_j$. Suppose that the finite sums of functions of the $V_j$ are dense in $C(M)$ for the maximum norm. Then each eigenvalue of $-\Delta$ is one of the $\mu_j$.
:::

::: proof
Let $-\Delta f = \lambda f$ with $\lambda \ne \mu_j$ for all $j$. For $h \in V_j$ we have $\lambda(f, h) = (\delta \, df, h) = (f, \delta \, dh) = \mu_j(f, h)$, so $(f, h) = 0$. Hence $(f, h) = 0$ for all $h \in C(M)$. For $h = f$ this gives $f = 0$.
:::

::: example ex:boch-sphere-spectrum (The eigenvalues of $S^n$)
Let $P$ be a homogeneous polynomial of degree $l$ on $\mathbb{R}^{n+1}$ with $\sum \partial_i^2 P = 0$. For a unit vector $v \perp x$ the second derivative of $P(\cos t \, x + \sin t \, v)$ at $t = 0$ is $\operatorname{Hess} P(v, v) - lP(x)$. The second derivative of $P$ in the direction $x$ is $l(l-1)P(x)$. Sum over an orthonormal basis of $T_xS^n$:
$$ \Delta P = -l(l-1)P - nlP = -l(l+n-1)P \qquad \text{on } S^n . $$ {#eq:boch-sphere-spectrum}
These functions suffice. On the homogeneous polynomials of degree $d$ let $\langle P, Q \rangle$ be the number that results if the operator $P(\partial_0, \dots, \partial_n)$ acts on $Q$. Different monomials are orthogonal, and $\langle P, P \rangle > 0$ for $P \ne 0$. We have $\langle |x|^2 P, Q \rangle = \langle P, \sum \partial_i^2 Q \rangle$. So each $Q$ is a sum of a harmonic polynomial and $|x|^2 P$ with $P$ of degree $d - 2$. On $S^n$ $|x|^2 = 1$, and by induction each polynomial is a sum of harmonic ones there. The polynomials are dense in $C(S^n)$ by @thm:sw-stone-weierstrass. For each $l$ the real part of $(x_0 + ix_1)^l$ is harmonic and not $0$. So by @lem:boch-spectrum the eigenvalues are $l(l+n-1)$, $l = 0, 1, 2, \dots$, and $\lambda_1 = n$.
:::

::: example ex:boch-five (Five spaces)
In each case $nk$ is the bound of @thm:boch-lichnerowicz with the best $k$ (@fig:boch-ratio).

- $S^2$ has $\lambda_1 = 2$ and $nk = 2$.
- Functions on $\mathbb{R}P^n$ are the even functions on $S^n$. The mean of $P(x)$ and $P(-x)$ is $0$ for odd $l$, so exactly the even $l$ remain, and $\lambda_1 = 2(n+1)$. For $\mathbb{R}P^2$ this is $6$ against $2$, for $\mathbb{R}P^3$ it is $8$ against $3$.
- On $S^2 \times S^2$ the sums of products $P(x)Q(y)$ are dense. The eigenvalues are $l(l+1) + m(m+1)$, so $\lambda_1 = 2$. Here $\operatorname{Ric} = g$, $k = \frac13$ and $nk = \frac43$.
- $\mathbb{C}P^2$ with $1 \le K \le 4$ has $\operatorname{Ric} = 6g$ (@cor:rcur-cpn), $k = 2$ and $nk = 8$. Let $\pi \colon S^{2n+1} \to \mathbb{C}P^n$ be the submersion of @def:rmet-fubini-study. By part 2 of @lem:rcur-lifts $\operatorname{Hess}(f \circ \pi)(\bar{X}, \bar{X}) = \operatorname{Hess} f(X, X) \circ \pi$. The fibres are great circles, so there the second derivative of $f \circ \pi$ is $0$. Hence $\Delta(f \circ \pi) = (\Delta f) \circ \pi$. The mean over the circle action takes a polynomial that is harmonic of degree $l$ to an invariant one, and it is $0$ for odd $l$, since $-1$ acts. With $l = 2j$ in dimension $2n + 1$ the eigenvalues are $2j(2j + 2n) = 4j(j + n)$. For $j = 1$ the function $|z_0|^2 - |z_1|^2$ exists. So $\lambda_1 = 4(n+1)$, which is $12$ for $n = 2$.
:::

::: figure fig:boch-ratio {fig=g8-boch-ratio width=0.85}
The first eigenvalue $\lambda_1$ (full circles) and the bound $nk$ (open circles) for five spaces. They agree only for the round sphere.
:::

::: check chk:boch-eigenvalue
1. Where does the proof of @thm:boch-lichnerowicz use $n \ge 2$? What happens on a circle?
2. Let $M = S^1(R) \times S^2$, where the circle has radius $R$. Find $\lambda_1$. Why is there no positive lower bound for all $R$?
3. Which functions on $S^n$ satisfy $\operatorname{Hess} f = -f g$?
:::
