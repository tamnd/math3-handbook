---
title: General position at work
---

A curve in space can walk around a thread, but not around a wall. A film that spans a loop can avoid a point, but not a thread. This section proves such facts for submanifolds. Then it removes the double points of a surface when there is enough room.

## Complements

::: proposition prop:trnv-complement (Complements of submanifolds) {lean="none: Mathlib has no transversality of maps to a submanifold"}
Let $M$ be a connected manifold without boundary, let $Z \subseteq M$ be a submanifold of codimension $k$ that is a closed subset, and let $x_0 \in M \setminus Z$. The submanifold $Z$ may have infinitely many components.

1. If $k \geq 2$, then $M \setminus Z$ is connected, and the inclusion gives an onto homomorphism $\pi_1(M \setminus Z, x_0) \to \pi_1(M, x_0)$.
2. If $k \geq 3$, then this homomorphism is an isomorphism.
:::

::: proof
*Paths.* Let $k \geq 2$, and let $a \colon [0, 1] \to M$ be a path between two points of $M \setminus Z$. The path $a_1(t) = a(h(3t - 1))$ is path homotopic to $a$, and it is constant near $0$ and near $1$, so it is smooth there. By @thm:trnv-whitney-approximation with $A = \{0, 1\}$ there is a smooth path $a_2$, path homotopic to $a_1$. At the points of $C = \{0, 1\}$ the map $a_2$ and its boundary map miss $Z$. So @thm:trnv-extension gives a path $a_3 \pitchfork Z$, path homotopic to $a_2$. Since $1 < k$, the path $a_3$ misses $Z$.

A connected manifold is path-connected. So any two points of $M \setminus Z$ are joined by a path in $M$, and then by one in $M \setminus Z$. For a loop at $x_0$ the result says that its class comes from $\pi_1(M \setminus Z, x_0)$. This proves statement 1.

*Discs.* Let $k \geq 3$, and let $a$ be a loop in $M \setminus Z$ at $x_0$ that is trivial in $\pi_1(M, x_0)$. By the first step, used in the manifold $M \setminus Z$, we may take $a$ to be smooth and constant near $0$ and $1$. Then $\varphi(e^{2\pi i t}) = a(t)$ is a smooth map $\varphi \colon S^1 \to M \setminus Z$. Since $a$ is trivial, $\varphi$ extends to a continuous map $u \colon D^2 \to M$ (@prop:htpy-nullhomotopic-extends). The map
$$ u_1(x) = \begin{cases} u(2x) & \text{if } |x| \leq 1/2, \\ \varphi(x/|x|) & \text{if } |x| \geq 1/2 \end{cases} $$
is continuous on $D^2$ and smooth for $|x| > 1/2$. By @thm:trnv-whitney-approximation with $A = \{ |x| \geq 3/4 \}$ there is a smooth $u_2 \colon D^2 \to M$ that equals $\varphi$ on $S^1$. On $C = S^1$ the maps $u_2$ and $\partial u_2$ miss $Z$. So @thm:trnv-extension gives $u_3 \pitchfork Z$ with $u_3 = \varphi$ on $S^1$. Since $2 < k$, the map $u_3$ misses $Z$. So $\varphi$ extends to a map $D^2 \to M \setminus Z$. The loop $a$ is the image under $u_3$ of the loop $t \mapsto e^{2\pi i t}$ in $D^2$, which is trivial. So $a$ is trivial in $\pi_1(M \setminus Z, x_0)$.
:::

Both bounds are sharp. A sphere $S^{n-1}$ in $\mathbb{R}^n$ has codimension $1$ and disconnects. For statement 2, let $Z$ be a round circle in $S^3 = \mathbb{R}^3 \cup \{\infty\}$, which has codimension $2$. In $\mathbb{R}^3$ its complement has the group $\mathbb{Z}$ (@prop:svk-circle-complement). This space is $S^3 \setminus Z$ without the point $\infty$. A point has codimension $3$, so by statement 2 the group of $S^3 \setminus Z$ is $\mathbb{Z}$ too. But $\pi_1(S^3)$ is trivial (@prop:fgrp-sphere).

## Double points of curves

Let $f \colon S^1 \to \mathbb{R}^n$ be smooth. A double point is a pair $x \neq y$ with $f(x) = f(y)$. Change $f$ by a small linear map $L \colon \mathbb{R}^2 \to \mathbb{R}^n$ to $f_L(x) = f(x) + Lx$, for $x \in S^1 \subset \mathbb{R}^2$. On the pairs $(x, y)$ with $x \neq y$, a manifold of dimension $2$, consider $d(x, y, L) = f(x) - f(y) + L(x - y)$. For fixed $x \neq y$ the map $L \mapsto L(x - y)$ is onto $\mathbb{R}^n$. So $d$ is a submersion, and by @prop:pou-parametric the map $d(\cdot, \cdot, L)$ has the regular value $\mathbf{0}$ for almost every $L$. For $n \geq 3$ this means that it misses $\mathbf{0}$, since $2 < n$. So $f_L$ is injective, and two arcs in $\mathbb{R}^3$ that meet can be separated by a small change, as in @fig:trnv-double-point. For $n = 2$ the double points are isolated pairs, and a small change does not remove them. For example, the figure eight $(\sin t, \sin 2t)$ passes through $\mathbf{0}$ at $t = 0$ and at $t = \pi$, with the velocities $(1, 2)$ and $(-1, 2)$. So $(x, y) \mapsto f(x) - f(y)$ has an invertible derivative there. By the implicit function theorem $f_L$ has a double point nearby for every small $L$.

::: figure fig:trnv-double-point {fig=g9-trnv-double-point width=0.95}
Two pictures in $\mathbb{R}^3$. (a) Two sheets of a surface cross along a curve. A small change moves the curve but does not remove it, since $2 + 2 > 3$. (b) Two arcs of a curve meet at a point. A small change of one arc, drawn dashed, separates them, since $1 + 1 < 3$.
:::

The pairs of points of a manifold of dimension $s$ have the dimension $2s$. For surfaces in $\mathbb{R}^3$ the double points form curves, and in dimension $4$ they are isolated. From dimension $5$ on, they go away.

## Surfaces become embedded

::: proposition prop:trnv-discs (Surfaces in dimension 5 or more) {lean="none: Mathlib has no transversality of maps to a submanifold"}
Let $S$ be a compact surface with or without boundary, let $N$ be a manifold without boundary of dimension $n \geq 5$, and let $f \colon S \to N$ be continuous. Suppose that $f$ is a smooth injective immersion on an open neighbourhood $V$ of $\partial S$. Let $\delta > 0$. Then $f$ is homotopic to a smooth embedding $g$ by a homotopy that is constant on a neighbourhood of $\partial S$ and stays within $\delta$ of $f$.

Let also $Z_1, \dots, Z_r$ be submanifolds of $N$ of codimension at least $3$, and suppose that $f(V \setminus \partial S)$ misses them. Then we can choose $g$ such that $g(S \setminus \partial S)$ misses them too.
:::

Chapter 9 needs the second part. There $S$ is a disc whose boundary lies on given submanifolds, and the rest of the disc must stay away from them.

::: proof
*Plan.* We push $f$ by a family that can move two different points independently and turn the tangent plane at each point. The unit tangent vectors of $S$ form a set of dimension $3$, and the pairs of points one of dimension $4$. Both numbers are less than $5$.

*Preparation.* By @thm:trnv-whitney-approximation, with a closed neighbourhood of $\partial S$ in $V$ as the set $A$ and with $\delta/2$, a first homotopy makes $f$ smooth. We make $V$ smaller so that $f$ is unchanged there. Let $\gamma \colon S \to [0, 1]$ be smooth, $0$ on a neighbourhood of $\partial S$, and $1$ on $S \setminus V$. Let $j \colon S \to \mathbb{R}^q$ be an injective immersion. The map of @eq:pou-compact-embedding is one, also for a surface with boundary. The parameters are the affine maps $\sigma(\mathbf{u}) = \mathbf{a} + L\mathbf{u}$ from $\mathbb{R}^q$ to $\mathbb{R}^K$ with $|\sigma(j(x))| < 1$ on $S$. They form an open set $\Pi$ of a vector space. With $\rho$ and $\eta$ as in @eq:trnv-family, for the new $f$ and $\delta/2$, let
$$ f_\sigma(x) = \rho\bigl( f(x) + \eta(x) \gamma(x)^2 \sigma(j(x)) \bigr) . $$ {#eq:trnv-affine-family}
Let $S' = \{ x \in S : \gamma(x) > 0 \}$, an open set without boundary points. For $x \notin S'$ we have $x \in V$, $f_\sigma(x) = f(x)$ and $d(f_\sigma)_x = df_x$, since $\gamma^2$ has the derivative $0$ at $x$.

*Immersion.* Let $T$ be the manifold of the pairs $(x, v)$ with $x \in S'$, $v \in T_xS$ and $|v| = 1$, for the length of $dj_x(v)$. Its dimension is $3$. Consider the map $T \times \Pi \to TN$ that sends $(x, v, \sigma)$ to $d(f_\sigma)_x(v)$. Suppose that this vector is $0$ at some $(x, v, \sigma)$, and let $y = f_\sigma(x)$. Change $\sigma$ by an affine map $\tau$ with $\tau(j(x)) = \mathbf{0}$ and linear part $\Lambda$. Then $f_\sigma(x)$ does not change, and the point at which we take $d\rho$ stays the same. The term with the derivative of $\eta \gamma^2$ has the factor $\tau(j(x)) = \mathbf{0}$. So $d(f_\sigma)_x(v)$ changes by $\eta(x) \gamma(x)^2 \, d\rho( \Lambda \, dj_x(v) )$. Since $dj_x(v) \neq \mathbf{0}$ and $d\rho$ is onto $T_yN$, these changes fill $T_yN$. So the image of the differential contains all vectors along the fibre $T_yN$ of $TN$. Together with the tangent space of the zero section they span the tangent space of $TN$. Hence the map is transverse to the zero section, whose codimension in $TN$ is $n$. By @prop:pou-parametric, for almost every $\sigma$ the map $T \to TN$ is transverse to the zero section. Since $3 < n$, it misses it. So $f_\sigma$ is an immersion on $S'$, and on the rest of $S$ it is one since $f$ is.

*Injectivity.* Let $Q$ be the set of the pairs $(x, y)$ of different points of $S$ with $x \in S'$. Its part $Q_1$ with $y \notin \partial S$ is a manifold of dimension $4$, and its part $Q_2$ with $y \in \partial S$ is one of dimension $3$. We show that $(x, y, \sigma) \mapsto (f_\sigma(x), f_\sigma(y))$ is transverse to the diagonal $\Delta$ of $N \times N$ on $Q_1 \times \Pi$ and on $Q_2 \times \Pi$. Let $f_\sigma(x) = f_\sigma(y) = w$. Since $j(x) \neq j(y)$, there is an affine map $\tau$ with $\tau(j(y)) = \mathbf{0}$ and any given value at $j(x)$. A change of $\sigma$ by such maps keeps $f_\sigma(y)$, and it moves $f_\sigma(x)$ in every direction of $T_wN$. So the image of the differential contains $T_wN \times \{\mathbf{0}\}$, which spans $T_wN \times T_wN$ together with $T\Delta$. The codimension of $\Delta$ is $n > 4$. So for almost every $\sigma$ there is no pair in $Q$ with $f_\sigma(x) = f_\sigma(y)$. For two points outside $S'$ we have $f_\sigma = f$ and both points are in $V$, where $f$ is injective.

*End.* On $S' \times \Pi$ the map $(x, \sigma) \mapsto f_\sigma(x)$ is a submersion. So for almost every $\sigma$ it is transverse to each $Z_i$ on $S'$, and it misses $Z_i$ since $2 < 3$. The points of $S \setminus S'$ that are not on $\partial S$ lie in $V \setminus \partial S$, and $f$ misses $Z_i$ there. Choose $\sigma$ that is good for all conditions, and let $g = f_\sigma$. Since $S$ is compact, the injective immersion $g$ is a homeomorphism onto its image, so it is an embedding. G4 states this for manifolds without boundary (@thm:sie-proper-embedding), and the proof is the same here. The homotopy is first the one of the preparation and then $f_{h(t)\sigma}$. Each part moves points by less than $\delta/2$.
:::

The proof works for a compact $S$ of any dimension $s$ if $n \geq 2s + 1$ and the codimension of each $Z_i$ is greater than $s$. For $n = 4$ it still gives an immersion of a surface with isolated double points, and then it stops. Chapter 9 removes double points in pairs, under strong hypotheses.

::: check chk:trnv-complement
1. Let $L$ be a line in $\mathbb{R}^n$. For which $n$ is $\mathbb{R}^n \setminus L$ connected? For which $n$ is it simply connected?
2. Where does the proof of @prop:trnv-complement use that $Z$ is closed?
3. In the proof of @prop:trnv-discs, why are the translates $\sigma = \mathbf{a}$ not enough to separate two points?
:::
