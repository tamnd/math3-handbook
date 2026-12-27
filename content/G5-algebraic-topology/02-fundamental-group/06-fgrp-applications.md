---
title: First applications
---

The group $\pi_1(S^1) \cong \mathbb{Z}$ and the rules for induced homomorphisms already decide several old questions. This section proves that the disc has no retraction onto its boundary, the fixed point theorem of Brouwer in the plane, and the fundamental theorem of algebra. It shows that the spheres $S^n$ with $n \ge 2$ are simply connected, which tells the plane from space, and it proves the Borsuk-Ulam theorem for $S^2$.

## No retraction

::: corollary cor:fgrp-no-retraction (No retraction of the disc)
There is no retraction of $D^2$ onto its boundary circle $S^1$.
:::

::: proof
Let $i \colon S^1 \to D^2$ be the inclusion and suppose that $r \colon D^2 \to S^1$ is a retraction. Then $r_* i_* = \mathrm{id}$ on $\pi_1(S^1, (1, 0)) \cong \mathbb{Z}$, by @sec:fgrp-functor. But $i_*$ goes to $\pi_1(D^2, (1, 0))$, which is trivial by @ex:fgrp-convex. So $r_* i_*$ is trivial, and $\mathbb{Z}$ is not the trivial group.
:::

::: lean cor:fgrp-no-retraction
:::

This settles three claims of earlier volumes. G1 states after the Tietze theorem (@thm:ury-tietze) that the identity of $S^1$ has no extension to a map from $D^2$ onto $S^1$. F6 states that the inclusion $S^1 \to D^2$ is a monomorphism of $\mathsf{Top}$ that does not split. Chapter 1 states that $S^1$ is not a retract of $D^2$. By @prop:htpy-nullhomotopic-extends the identity of $S^1$ is not nullhomotopic, which @thm:fgrp-circle gave as well.

## Fixed points

::: theorem thm:fgrp-brouwer (Brouwer fixed point theorem in the plane) {lean="none: the proof needs the retraction of the disc onto its boundary along rays, and it is long"}
Each map $g \colon D^2 \to D^2$ has a fixed point, a point $x$ with $g(x) = x$.
:::

::: proof
Suppose that $g(x) \ne x$ for all $x$. For $x \in D^2$ let $u(x) = (x - g(x)) / |x - g(x)|$, and let $r(x)$ be the point where the ray from $g(x)$ through $x$ leaves the disc (@fig:fgrp-brouwer). So $r(x) = x + \lambda u(x)$, where $\lambda \ge 0$ solves $|x + \lambda u(x)|^2 = 1$, that is, $\lambda^2 + 2 \lambda \, x \cdot u(x) + |x|^2 - 1 = 0$. Since $|x| \le 1$, this quadratic has the root
$$ \lambda(x) = -x \cdot u(x) + \sqrt{(x \cdot u(x))^2 + 1 - |x|^2} \ \ge 0 , $$
which depends continuously on $x$. So $r \colon D^2 \to S^1$ is continuous. Let $|x| = 1$. Then $x \cdot (x - g(x)) = 1 - x \cdot g(x) \ge 0$, since $|g(x)| \le 1$, so $x \cdot u(x) \ge 0$ and $\lambda(x) = 0$. Thus $r(x) = x$ on $S^1$, and $r$ is a retraction, which contradicts @cor:fgrp-no-retraction.
:::

::: figure fig:fgrp-brouwer {fig=g5-fgrp-brouwer width=0.6}
The retraction built from a map $g$ of the disc with no fixed point. The ray from $g(x)$ through $x$ meets the boundary circle at $r(x)$. A point $y$ on the circle is its own image $r(y)$, so $r$ would retract the disc onto the circle.
:::

The theorem holds for each space homeomorphic to $D^2$. For the square $Q = [-1, 1]^2$, write $\mu(x) = \max(|x_1|, |x_2|)$ and put $\varphi(x) = (|x| / \mu(x)) \, x$ for $x \ne 0$, with $\varphi(0) = 0$. Then $\varphi$ maps $D^2$ onto $Q$, with the inverse $\psi(y) = (\mu(y) / |y|) \, y$. Both maps are continuous at $0$, since $|\varphi(x)| \le \sqrt{2} \, |x|$ and $|\psi(y)| \le |y|$. For a map $g \colon Q \to Q$, the map $\psi \circ g \circ \varphi$ of $D^2$ has a fixed point $x$, and then $\varphi(x)$ is a fixed point of $g$. Stir a cup of coffee and let it settle: if each point of the surface moves continuously to a point of the surface, some point is where it was. In dimension $1$ a map $g \colon [0, 1] \to [0, 1]$ has a fixed point by the intermediate value theorem, applied to $g(x) - x$, which is $\ge 0$ at $0$ and $\le 0$ at $1$. Chapter 7 proves the theorem for $D^n$ with homology.

A retract needs no homeomorphism. Let $C \subseteq \mathbb{R}^2$ be compact, convex and not empty. Each $x \in \mathbb{R}^2$ has a nearest point $\nu(x)$ in $C$, since $C$ is compact. It is unique: if $y \ne y'$ in $C$ are both at the least distance $d$ from $x$, then their midpoint $m$ lies in $C$ and $|x - m|^2 = d^2 - \frac14 |y - y'|^2 < d^2$. For each $k \in C$ we have $(x - \nu(x)) \cdot (k - \nu(x)) \le 0$, since otherwise the points $\nu(x) + t (k - \nu(x))$ of $C$ with small $t > 0$ are nearer to $x$. Apply this to $x$ with $k = \nu(y)$ and to $y$ with $k = \nu(x)$, and add the two results. This gives $|\nu(x) - \nu(y)|^2 \le (x - y) \cdot (\nu(x) - \nu(y)) \le |x - y| \, |\nu(x) - \nu(y)|$, so $|\nu(x) - \nu(y)| \le |x - y|$ and $\nu$ is continuous. Now let $g \colon C \to C$ be a map, and let $D$ be a closed disc that contains $C$. The map $g \circ \nu \colon D \to D$ has a fixed point $x$ by the theorem, since $D$ is homeomorphic to $D^2$. The point $x = g(\nu(x))$ lies in $C$, so $\nu(x) = x$ and $g(x) = x$. So each map of a compact convex set in the plane to itself has a fixed point.

::: example ex:fgrp-positive-matrix (A positive eigenvector)
Let $M$ be a $3 \times 3$ matrix with positive entries. The triangle $\Delta = \{ x \in \mathbb{R}^3 : x_1, x_2, x_3 \ge 0, \ x_1 + x_2 + x_3 = 1 \}$ is compact and convex, and it lies in a plane, which is a copy of $\mathbb{R}^2$. For $x \in \Delta$ the vector $M x$ has positive entries. So $g(x) = M x / ((M x)_1 + (M x)_2 + (M x)_3)$ is a map from $\Delta$ to $\Delta$, and it has a fixed point $x$. Then $M x = \kappa x$ with $\kappa = (M x)_1 + (M x)_2 + (M x)_3 > 0$, and $x = M x / \kappa$ has positive entries. So $M$ has a positive eigenvalue with an eigenvector whose entries are all positive. This is a part of the theorem of Perron and Frobenius, which A2 proves for $n \times n$ matrices by linear algebra (@thm:man-perron-frobenius).
:::

::: example ex:fgrp-vector-field (A vector field that points outward)
Let $v \colon D^2 \to \mathbb{R}^2$ be a map with $x \cdot v(x) > 0$ for each $x \in S^1$, so that $v$ points outward on the boundary. Then $v(x) = 0$ for some $x \in D^2$. Suppose not. Then $u = v / |v|$ maps $D^2$ to $S^1$, so its restriction to $S^1$ extends to $D^2$, and it is nullhomotopic by @prop:htpy-nullhomotopic-extends. For $x \in S^1$ and $t \in I$ we have $x \cdot ((1 - t) x + t u(x)) = (1 - t) + t \, x \cdot u(x) > 0$, so $(1 - t) x + t u(x) \ne 0$. Thus
$$ H(x, t) = \frac{(1 - t) x + t u(x)}{|(1 - t) x + t u(x)|} $$
is a homotopy on $S^1$ from the identity to $u$. So the identity of $S^1$ is nullhomotopic, which @thm:fgrp-circle excludes. The same holds when $v$ points inward, applied to $-v$. Chapter 8 proves with the degree of maps of spheres that a sphere of even dimension has no field of nonzero tangent vectors.
:::

## The fundamental theorem of algebra

::: corollary cor:fgrp-algebra (Fundamental theorem of algebra)
Each polynomial $g(z) = z^n + c_{n-1} z^{n-1} + \dots + c_1 z + c_0$ with complex coefficients and $n \ge 1$ has a root in $\mathbb{C}$.
:::

::: proof
Suppose that $g$ has no root. For $\rho \ge 0$ let $\gamma_\rho(s) = g(\rho e^{2\pi i s})$, a loop in $\mathbb{C} \setminus \{ 0 \}$. Let $R > 1$ and $R > |c_0| + \dots + |c_{n-1}|$. The map $(s, t) \mapsto \gamma_{tR}(s) / |\gamma_{tR}(s)|$ satisfies the condition of @lem:fgrp-degree-homotopy, so $\deg \gamma_R = \deg \gamma_0 = 0$, since $\gamma_0$ is constant. Now put $g_t(z) = z^n + t (c_{n-1} z^{n-1} + \dots + c_0)$ for $t \in I$. For $|z| = R$,
$$ |c_{n-1} z^{n-1} + \dots + c_0| \le (|c_{n-1}| + \dots + |c_0|) R^{n-1} < R^n = |z^n| , $$
so $g_t$ has no root on the circle $|z| = R$. By @lem:fgrp-degree-homotopy again, the loop $\gamma_R = g_1(R e^{2\pi i s})$ has the degree of $g_0(R e^{2\pi i s}) = R^n e^{2\pi i n s}$, which is $\deg \omega_n = n$. So $n = 0$, a contradiction.
:::

::: lean cor:fgrp-algebra
:::

The proof counts how often the image of a large circle winds round $0$. S23 explains the theorem in the same way, but it does not prove all the steps (@thm:fta-fundamental). N5 proves it with Liouville's theorem.

## Spheres and the dimension of space

::: proposition prop:fgrp-sphere (Spheres are simply connected) {lean="none: this library has not stated it yet"}
For $n \ge 2$ the sphere $S^n$ is simply connected.
:::

The proof is @exr:fgrp-sphere. A loop that misses a point $N$ of $S^n$ lies in $S^n \setminus \{ N \}$, which is homeomorphic to $\mathbb{R}^n$ by the stereographic projection of the proof of @prop:tcpt-sphere. So it is path homotopic to a constant by @ex:fgrp-convex. But there are loops that pass through each point of $S^2$, the space filling curves, which we do not build here. So the loop must first be pushed off a point. Cut $I$ by @thm:cpt-lebesgue-number into pieces that each map into an open hemisphere. In a hemisphere, replace each piece by the arc of a great circle with the same ends. The central projection of the hemisphere onto a tangent plane maps these arcs to segments, so each replacement is a path homotopy. The new loop lies on finitely many great circles. For $n \ge 2$ these do not cover $S^n$, so the new loop misses a point (@fig:fgrp-sphere-loop). With the proposition, the sphere $S^2$, the torus and the circle have the groups $1$, $\mathbb{Z}^2$ and $\mathbb{Z}$, so no two of them are homotopy equivalent, by @thm:fgrp-homotopy-invariance.

::: figure fig:fgrp-sphere-loop {fig=g5-fgrp-sphere-loop width=0.85}
A loop on $S^2$ pushed off a point. (a) A loop at $x_0$ that passes through the point $N$. (b) The loop after each short piece is replaced by an arc of a great circle. The new loop misses $N$, and it shrinks to $x_0$ in $S^2 \setminus \{ N \}$, which is homeomorphic to the plane.
:::

::: corollary cor:fgrp-plane-not-space (The plane is not space) {lean="none: the proof needs that the spheres are simply connected, which this library has not stated yet"}
For $n \ge 3$ the plane $\mathbb{R}^2$ is not homeomorphic to $\mathbb{R}^n$.
:::

::: proof
Let $h \colon \mathbb{R}^2 \to \mathbb{R}^n$ be a homeomorphism, and put $y = h(0)$. Then $h$ restricts to a homeomorphism from $\mathbb{R}^2 \setminus \{ 0 \}$ onto $\mathbb{R}^n \setminus \{ y \}$. By @prop:htpy-punctured-space and @thm:fgrp-homotopy-invariance, the first space has the group $\pi_1(S^1) \cong \mathbb{Z}$ and the second has the group $\pi_1(S^{n-1})$, which is trivial by @prop:fgrp-sphere, since $n - 1 \ge 2$. Homeomorphic spaces have isomorphic groups, by @sec:fgrp-functor, so this is impossible.
:::

This keeps the promise of G1 after @prop:tcon-r-r2 and of N3 after @ex:mcon-line-plane: cut points tell $\mathbb{R}$ from $\mathbb{R}^2$, and the fundamental group of the punctured space tells $\mathbb{R}^2$ from $\mathbb{R}^n$. Removing a point from $\mathbb{R}^m$ and $\mathbb{R}^n$ with $3 \le m < n$ leaves simply connected spaces in both cases. Chapter 7 tells them apart with homology.

## Borsuk-Ulam for the sphere

A map $h \colon S^1 \to S^1$ is odd when $h(-z) = -h(z)$ for all $z$.

::: lemma lem:fgrp-odd-degree (Odd maps of the circle) {lean="none: the statement uses the degree of a map of the circle, which this library has not defined yet"}
An odd map $h \colon S^1 \to S^1$ has odd degree.
:::

::: proof
Let $\tilde{f}$ be a lift of $h \circ \omega_1$. For $s \in [0, \frac12]$ we have $\omega_1(s + \frac12) = -\omega_1(s)$, so $p(\tilde{f}(s + \frac12)) = h(-\omega_1(s)) = -h(\omega_1(s)) = p(\tilde{f}(s) + \frac12)$. Thus $\tilde{f}(s + \frac12) - \tilde{f}(s) - \frac12$ is an integer for each $s \in [0, \frac12]$. It depends continuously on $s$, so it is a constant $k$, by the argument in the proof of @lem:fgrp-unique-lift. Then
$$ \deg h = \bigl( \tilde{f}(1) - \tilde{f}(\tfrac12) \bigr) + \bigl( \tilde{f}(\tfrac12) - \tilde{f}(0) \bigr) = (k + \tfrac12) + (k + \tfrac12) = 2k + 1 . $$
:::

::: theorem thm:fgrp-borsuk-ulam-two (Borsuk-Ulam theorem for the sphere) {lean="none: the proof needs that an odd map of the circle has odd degree, which this library has not stated yet"}
For each map $f \colon S^2 \to \mathbb{R}^2$ there is a point $x$ with $f(x) = f(-x)$.
:::

::: proof
Suppose that $f(x) \ne f(-x)$ for all $x$. Then $g(x) = (f(x) - f(-x)) / |f(x) - f(-x)|$ is a map $S^2 \to S^1$ with $g(-x) = -g(x)$. Its restriction $h$ to the equator $\{ (x_1, x_2, 0) \}$, a copy of $S^1$, is odd, so $\deg h$ is odd by @lem:fgrp-odd-degree. But $h$ extends to the upper hemisphere, which the projection $(x_1, x_2, x_3) \mapsto (x_1, x_2)$ maps homeomorphically onto $D^2$. So $h$ is nullhomotopic by @prop:htpy-nullhomotopic-extends, and its degree is $0$ by @lem:fgrp-degree-homotopy. Zero is even, a contradiction.
:::

Let the temperature and the air pressure on the surface of the earth depend continuously on the point. Then the map $x \mapsto (\text{temperature}, \text{pressure})$ goes from $S^2$ to $\mathbb{R}^2$, so there are two antipodal points with the same temperature and the same pressure. In dimension $1$ the same holds with the intermediate value theorem. For a map $f \colon S^1 \to \mathbb{R}$, the function $d(z) = f(z) - f(-z)$ has $d(-z) = -d(z)$. So it changes sign or is $0$ on a half circle, and it has a zero there. So on the equator there are two antipodal points with the same temperature. The theorem also shows that no subset of the plane is homeomorphic to $S^2$: an injective map $S^2 \to \mathbb{R}^2$ would have $f(x) \ne f(-x)$ for all $x$.

::: check chk:fgrp-applications
1. Does each map from the annulus $1 \le |x| \le 2$ to itself have a fixed point?
2. In the proof of @cor:fgrp-algebra for $g(z) = z^2 + 1$, which value of $R$ works?
3. Which step in the proof of @cor:fgrp-plane-not-space fails for $\mathbb{R}^3$ and $\mathbb{R}^4$?
:::
