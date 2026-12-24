---
title: What else is flexible
---

Convex integration needs an ample relation. This section names other theorems of the same kind. The large theorems are only stated, with their sources, but we show what they say on examples.

## Open manifolds

A manifold is *open* if it has no boundary and no compact component. On an open manifold there is room to push a difficulty out to infinity, and this replaces ampleness.

Call a relation $\mathcal{R} \subseteq J^1(M, N)$ *invariant* if it does not depend on coordinates of $M$: for each diffeomorphism $\varphi$ between open subsets of $M$ and each $(x, y, L) \in \mathcal{R}$ with $x$ in its domain, $(\varphi(x), y, L \circ d\varphi_x^{-1}) \in \mathcal{R}$. A condition on the rank of $L$ is invariant.

::: theorem thm:hpri-open-manifolds (Gromov, stated) {lean="none: Mathlib has no relations as sets of jets and no spaces of formal solutions"}
Let $M$ be an open manifold, $N$ a manifold without boundary, and $\mathcal{R} \subseteq J^1(M, N)$ an open invariant relation. Then each formal solution of $\mathcal{R}$ is homotopic through formal solutions to a holonomic one. Moreover the map from the space of solutions to the space of formal solutions is a weak homotopy equivalence.
:::

We do not prove it [@gromov1986; @eliashberg2002]. Two cases are older. Hirsch and Poénaru proved that an open manifold of dimension $n$ with a trivial tangent bundle has an immersion in $\mathbb{R}^n$ [@hirsch1961; @poenaru1962]. For the relation "$L$ is surjective", with $m \geq n$, it is the theorem of Phillips: on an open manifold each surjective bundle homomorphism $TM \to TN$ is homotopic to the differential of a [[submersion|submersion]] [@phillips1967]. A closed manifold shows that openness is needed. The torus $T^2$ is parallelizable, so $\mathbb{R}$ is the target of a formal submersion of $T^2$. But a function on $T^2$ has a maximum, and there it is not a submersion.

The case $m = n$ is not a case of @thm:hpri-ample. If $L$ is invertible on $\mathbb{R}^n$, the values of $L'(v)$ that keep it invertible fill two open half spaces, and each half space is convex. This is the third slice of @fig:hpri-ample.

::: example ex:hpri-torus-point (The torus without a point in the plane)
Let $T = \mathbb{R}^2 / \mathbb{Z}^2$ and let $q$ be the class of $(\frac{1}{2}, \frac{1}{2})$. The tangent bundle of $T$ is trivial, so $T \setminus \{q\}$ has a formal immersion in $\mathbb{R}^2$. By @thm:hpri-open-manifolds it has an immersion. We can find one by hand.

*Make the hole larger.* Let $\overline{D}$ be the closed disc around $q$ with the radius $0.4$. A diffeomorphism $(0, 0.5) \to (0.4, 0.5)$ that is the identity near $0.5$, applied to the distance from $q$, gives a diffeomorphism from $T \setminus \{q\}$ to $T \setminus \overline{D}$. Take the coordinates $x, y \in [-\frac{1}{2}, \frac{1}{2}]$. The points with $|x| \geq \frac{1}{4}$ and $|y| \geq \frac{1}{4}$ have at most the distance $\sqrt{2}/4 < 0.4$ from $q$. So $T \setminus \overline{D}$ lies in the union $W$ of the two bands $|y| < \frac{1}{4}$ and $|x| < \frac{1}{4}$.

*Lay the bands into the plane.* Let $c_1 \colon \mathbb{R}/\mathbb{Z} \to \mathbb{R}^2$ be a regular closed curve with $c_1(x) = (x, 0)$ for $|x| \leq \frac{1}{4}$ whose curvature has absolute value less than $4$: a large rounded rectangle. Let $c_2$ be such a curve with $c_2(y) = (0, y)$ for $|y| \leq \frac{1}{4}$. With the unit normal vectors $n_1$ and $n_2$ on the left side put
$$ g(x, y) = c_1(x) + y \, n_1(x) \ \text{on the band } |y| < \tfrac{1}{4}, \qquad g(x, y) = c_2(y) - x \, n_2(y) \ \text{on the band } |x| < \tfrac{1}{4} . $$
On the square where the bands cross, both formulas give $g(x, y) = (x, y)$. The derivative of $c_1(x) + y n_1(x)$ in $x$ is $(1 - y \kappa_1(x)) c_1'(x)$, where $\kappa_1$ is the curvature. It is a positive multiple of $c_1'(x)$, and the derivative in $y$ is orthogonal to it. So $g$ is an immersion of $W$, and it restricts to $T \setminus \overline{D}$.

The two bands also cross at another place of the plane. There $g$ is not injective, but it is an immersion. The closed torus has no immersion in the plane, since its image would be open and compact.
:::

## Maps that keep lengths

Let $M$ be a manifold with a [[riemannian-metric|Riemannian metric]]. A $C^1$ map $f \colon M \to \mathbb{R}^q$ is *isometric* if $|df_x(v)| = |v|$ for all tangent vectors $v$. It is *strictly short* if $|df_x(v)| < |v|$ for all $v \neq 0$.

::: theorem thm:hpri-nash-kuiper (Nash and Kuiper, stated) {lean="none: Mathlib does not have the theorem of Nash and Kuiper"}
Let $M$ be a compact Riemannian manifold without boundary, and let $f \colon M \to \mathbb{R}^q$ be a strictly short smooth embedding with $q \geq m + 1$. Then for each $\varepsilon > 0$ there is an isometric embedding $g \colon M \to \mathbb{R}^q$ of class $C^1$ with $|g(x) - f(x)| < \varepsilon$ for all $x$.
:::

Nash proved this for $q \geq m + 2$ [@nash1954], and Kuiper for $q = m + 1$ [@kuiper1955]. So a round sphere of radius $1$ has a $C^1$ isometric embedding into an arbitrarily small ball: start with $f(x) = \varepsilon x$. For maps of class $C^2$ this is false. A compact surface in $\mathbb{R}^3$ of class $C^2$ touches its smallest enclosing sphere, of radius $r$, from inside. At this point its curvature is at least $1/r^2$, and an isometric map of class $C^2$ keeps the curvature. For smooth maps this is a theorem of Gauss, and it stays true for class $C^2$.

The relation of isometric maps is not open. The slices are spheres or circles, and their convex hulls are balls and not the whole space. So @thm:hpri-ample does not apply, but the corrugations do. If $f$ is short, the vector $\partial_jf$ lies *inside* the sphere of the allowed values, so it is a mean of a loop on this sphere. One corrugation makes the lengths in one direction nearly right. The error is not $0$, so one starts with lengths a little too small and repeats the process. The maps converge in $C^1$, and the second derivatives do not stay bounded.

::: example ex:hpri-flat-torus (A flat torus in space)
The torus $T = \mathbb{R}^2 / \mathbb{Z}^2$ has the metric $dx^2 + dy^2$ with curvature $0$. By the argument above it has no isometric embedding of class $C^2$ in $\mathbb{R}^3$. The torus of revolution
$$ f(x, y) = \bigl( (R + r \cos 2\pi y) \cos 2\pi x, \ (R + r \cos 2\pi y) \sin 2\pi x, \ r \sin 2\pi y \bigr) $$
with $R = 0.1$ and $r = 0.045$ is strictly short: $|\partial_yf| = 2\pi r \approx 0.283$ and $|\partial_xf| \leq 2\pi (R + r) \approx 0.911$, and the two vectors are orthogonal.

The first step corrugates $f$ in the direction $y$ with the loops of @eq:hpri-bessel-loop, where $\ell = 1$, $T$ is the direction of $\partial_yf$ and $n$ is the unit normal vector of the surface. The result $f_1$ is a surface of revolution whose meridians are waves. With $20$ waves we have $|\partial_xf_1| < 0.98$, so $f_1$ is still short in the direction $x$. The second step corrugates $f_1$ in this direction and gives $f_2$. @fig:hpri-torus shows both surfaces. A program computes the derivatives of $f_2$ for $2000$ waves in the second step. It finds $|\partial_xf_2|$ between $0.999$ and $1.001$ and $|\partial_yf_2|$ between $0.91$ and $1.09$. The cosine of the angle between the two vectors is less than $0.0003$. So $f_2$ is nearly isometric.

In 2012 Borrelli, Jabrane, Lazarus and Thibert computed a flat torus in this way, with a sequence of corrugations in three directions [@borrelli2012]. The limit is a surface of class $C^1$ that looks like a fractal, but it has a tangent plane at each point.
:::

::: figure fig:hpri-torus {fig=g9-hpri-torus width=1.0}
(a) The torus of revolution after one step: waves in the direction of the meridian. (b) A part of the torus after two steps: smaller waves in the other direction run over the first ones. To make them visible, the second step has only $120$ waves here.
:::

## Spheres of other dimensions

For which $n$ can $S^n \subset \mathbb{R}^{n+1}$ be turned inside out? By @pit:hpri-antipodal the question is whether $\iota$ and $r \circ \iota$ are regularly homotopic, where $r$ is the reflection in a hyperplane.

::: theorem thm:hpri-which-spheres (Which spheres can be turned inside out) {lean="none: Mathlib has no regular homotopies and no theorem on parallelizable spheres"}
The inclusion $\iota \colon S^n \to \mathbb{R}^{n + 1}$ is regularly homotopic to $r \circ \iota$ if and only if $n = 0$, $n = 2$ or $n = 6$.
:::

::: proof
*Plan.* We show that for $n \geq 1$ the sphere $S^n$ can be turned inside out exactly if $S^{n+1}$ is parallelizable. Then we use a theorem that we do not prove: Bott and Milnor [@bottmilnor1958] and Kervaire [@kervaire1958] showed that $S^1$, $S^3$ and $S^7$ are the only parallelizable spheres of positive dimension.

*The case $n = 0$.* The sphere $S^0$ consists of the points $1$ and $-1$ of the line. In dimension $0$ each map is an immersion, so the points may pass through each other.

*From immersions to matrices.* Let $n \geq 1$. For $x \in S^n$ let $r_x$ be the reflection of $\mathbb{R}^{n+1}$ with $r_x(x) = -x$ and $r_x(v) = v$ for $v$ orthogonal to $x$. As in the proof of @cor:hpri-smale-sphere we extend each formal immersion $A$ by a normal vector to a map $B \colon S^n \to GL_{n+1}^+$, and homotopies correspond to homotopies. For $d\iota$ we get $B_x = I$. For $d(r \circ \iota)$ the normal vector must be $-r(x)$, since $r$ has the determinant $-1$. So $B'_x = r \circ r_x$. By @thm:hpri-smale-hirsch the sphere can be turned inside out if and only if $x \mapsto r \circ r_x$ is homotopic to the constant map $I$ in $GL_{n+1}^+$. This holds if and only if $x \mapsto r_x$ is homotopic to a constant map in $GL_{n+1}(\mathbb{R})$.

*From matrices to the tangent bundle.* Write $\mathbb{R}^{n+2} = \mathbb{R} e_0 \oplus \mathbb{R}^{n+1}$. For a point $y \neq -e_0$ of $S^{n+1}$ let $P_y$ be the rotation along the great circle from $e_0$ to $y$, which is the identity on the vectors orthogonal to $e_0$ and $y$. It maps $\mathbb{R}^{n+1} = T_{e_0}S^{n+1}$ to $T_yS^{n+1}$. Define $Q_y$ for $y \neq e_0$ in the same way with the start $-e_0$. At a point $x \in S^n$ of the equator $P_x(x) = -e_0$ and $Q_x(x) = e_0$, and both are the identity on the vectors of $\mathbb{R}^{n+1}$ orthogonal to $x$. So $Q_x^{-1} P_x = r_x$.

A trivialization of $TS^{n+1}$ consists of continuous maps $a, b$ from the two closed half spheres to $GL_{n+1}(\mathbb{R})$ with $P_x a(x) = Q_x b(x)$ on the equator, that is $r_x = b(x) a(x)^{-1}$. The half spheres can be contracted, so in this case $x \mapsto r_x$ is homotopic to a constant map. Conversely, a homotopy from a constant map to $x \mapsto r_x$ is an extension $b$ over the lower half sphere, and with $a = I$ we get a trivialization. It is continuous. Smooth vector fields near its $n + 1$ fields are still linearly independent at each point, so there is a smooth trivialization too.

So for $n \geq 1$ the sphere $S^n$ can be turned inside out if and only if $n + 1$ is $3$ or $7$, or $n + 1 = 1$, which is excluded here.
:::

For $n = 1$ this gives once more that the circle cannot be turned inside out, and the reason is now that $S^2$ is not parallelizable (@thm:vbd-ts2-nontrivial).

::: check chk:hpri-flexible
1. Let $f \colon M \to N$ be a submersion with $M$ compact, nonempty and without boundary, and let $N$ be connected. Show that $f$ is onto and that $N$ is compact. Why does this give many formal submersions that are not homotopic to a holonomic one?
2. Why is $f(x) = \varepsilon x$ on $S^2$ with $\varepsilon < 1$ strictly short, and $f(x) = -x$ not?
3. In @ex:hpri-torus-point, where do we use that the curvature of $c_1$ is less than $4$?
:::
