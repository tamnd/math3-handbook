---
title: The degree of a map of spheres
---

By @thm:exc-spheres, $H_n(S^n) \cong \mathbb{Z}$ for $n \ge 1$. A homomorphism $\mathbb{Z} \to \mathbb{Z}$ is multiplication by an integer, and the integer does not depend on the choice of a generator, since $-1$ times a generator is the only other generator. So each map $S^n \to S^n$ comes with an integer.

::: definition def:cell-degree (Degree) {lean="none: the definition uses the homology of spheres, which Mathlib does not have"}
1. Let $n \ge 1$, and let $f \colon S^n \to S^n$ be a map. The **degree of a map of spheres** $f$ is the integer $\deg f$ with $f_*(\alpha) = (\deg f) \, \alpha$ for all $\alpha \in H_n(S^n)$.
2. Let $X$ and $Y$ be spaces with $H_n(X) \cong H_n(Y) \cong \mathbb{Z}$, and choose generators $[X]$ of $H_n(X)$ and $[Y]$ of $H_n(Y)$. The degree of a map $f \colon X \to Y$ is the integer $\deg f$ with $f_*[X] = (\deg f) [Y]$.
:::

In part 2 the degree changes sign when one of the two generators changes sign, and it does not change when both do. Part 2 applies to maps between two spheres of the same dimension that are not literally the same set, such as the boundary $\partial D^{n+1}$ and a quotient $D^n / \partial D^n$, once a generator is fixed on each. It also applies to the closed orientable surfaces. By @thm:exc-spheres and the Mayer-Vietoris sequence of @sec:exc-mayer-vietoris, $H_2(S^2) \cong \mathbb{Z}$ and $H_2(M_g) \cong \mathbb{Z}$ for the surface $M_g$ of the word $a_1 b_1 a_1^{-1} b_1^{-1} \cdots a_g b_g a_g^{-1} b_g^{-1}$. A choice of the generator plays the part of an orientation of the surface, and $\deg f$ counts how many times $f$ covers the target surface, with signs.

For $n = 1$ the degree is the degree of a loop of Chapter 2. Let $f(1) = 1$, and let $\omega(t) = e^{2 \pi i t}$ be the loop that generates $\pi_1(S^1, 1)$ (@thm:fgrp-circle). Then $f_*[\omega] = [f \circ \omega] = d [\omega]$ in $\pi_1$, with $d$ the degree of the loop $f \circ \omega$ in the sense of @def:fgrp-loop-degree. The Hurewicz map $h$ of @thm:shom-hurewicz commutes with $f_*$. It is an isomorphism, since $\pi_1(S^1)$ is abelian. So $f_*$ is multiplication by $d$ on $H_1(S^1)$ too, and $\deg f = d$. If $f(1) \neq 1$, compose $f$ with a rotation, which is homotopic to the identity.

## Properties

The *suspension* of a map $f \colon S^n \to S^n$ is the map $S f$ of $S(S^n) \cong S^{n+1}$ that sends the point $(x, t)$ to $(f(x), t)$. On the sphere it keeps the last coordinate and applies $f$ to each horizontal slice, rescaled to a unit sphere.

::: theorem thm:cell-degree-properties (Properties of the degree) {lean="none: the statement uses the degree of a map of spheres, which this library has not defined yet"}
Let $n \ge 1$, and let $f, g \colon S^n \to S^n$ be maps.

1. $\deg \mathrm{id} = 1$ and $\deg (g \circ f) = \deg g \cdot \deg f$.
2. If $f$ and $g$ are homotopic, then $\deg f = \deg g$.
3. If $f$ is not onto, then $\deg f = 0$.
4. If $f$ is a homotopy equivalence, then $\deg f = \pm 1$.
5. The suspension $S f \colon S^{n+1} \to S^{n+1}$ has $\deg S f = \deg f$.
6. Each reflection of $S^n$ in a hyperplane through $0$ has degree $-1$.
:::

::: proof
Part 1 holds because $\mathrm{id}_* = \mathrm{id}$ and $(g \circ f)_* = g_* f_*$. Part 2 is homotopy invariance (@thm:shom-homotopy-invariance). For part 3, let $p$ be a point that $f$ misses. Then $f$ factors through $S^n \setminus \{ p \}$, which is homeomorphic to $\mathbb{R}^n$ by stereographic projection and so is contractible. Its group $H_n$ is $0$ since $n \ge 1$, so $f_* = 0$. For part 4, a homotopy inverse $g$ gives $\deg g \cdot \deg f = \deg \mathrm{id} = 1$ by parts 1 and 2, and the only integers with this property are $\pm 1$.

For part 5, the isomorphism $\tilde{H}_{n+1}(S X) \cong \tilde{H}_n(X)$ of @prop:exc-suspension is natural. Its proof uses the boundary map of the pair $(C X, X)$ and the quotient map $C X \to S X$, and a map $f \colon X \to X$ induces maps of the cone and of the suspension that commute with both. So under the isomorphism, $(S f)_*$ on $H_{n+1}(S^{n+1})$ corresponds to $f_*$ on $H_n(S^n)$, and both are multiplication by the same integer.

For part 6, first let $n = 1$ and let $r(x_0, x_1) = (-x_0, x_1)$. In complex notation $r(z) = -\bar{z}$, and the loop $r \circ \omega$ is $t \mapsto -e^{-2 \pi i t} = e^{i \pi (1 - 2 t)}$. It lifts to $t \mapsto \frac{1}{2} - t$, so it has degree $-1$. For $n \ge 2$, the reflection $r(x_0, \ldots, x_n) = (-x_0, x_1, \ldots, x_n)$ is the suspension of the same reflection of $S^{n-1}$, and part 5 gives the degree $-1$ by induction. Let $r_u$ be the reflection in the hyperplane orthogonal to a unit vector $u$, and let $R_\theta$ be the rotation by the angle $\theta$ in a plane that contains $\nu = (1, 0, \ldots, 0)$ and $u$, with $R_\theta \nu = u$. Then $r_u = R_\theta \, r \, R_\theta^{-1}$. The rotations $R_{s \theta}$ for $0 \le s \le 1$ form a homotopy from the identity to $R_\theta$, so $\deg r_u = \deg r = -1$ by parts 1 and 2.
:::

A reflection reverses the direction in which small circles turn. @fig:cell-reflection shows a small circle on $S^2$ that turns counterclockwise when seen from outside, and its image under the reflection in a plane, which turns clockwise. The degree $-1$ is the homological form of this reversal.

::: figure fig:cell-reflection {fig=g5-cell-reflection width=0.75}
The reflection $r$ of $S^2$ in the vertical plane through the centre. A small circle $c$ on the right of the plane, oriented counterclockwise as seen from outside, goes to the circle $r(c)$ on the left, oriented clockwise. The map $r$ has degree $-1$.
:::

The antipodal map $a(x) = -x$ is the composite of the $n + 1$ reflections in the coordinate hyperplanes. This gives its degree, and the degree then controls each map without fixed points.

::: proposition prop:cell-antipodal (The antipodal map) {lean="none: the statement uses the degree of a map of spheres, which this library has not defined yet"}
Let $n \ge 1$, and let $a \colon S^n \to S^n$ be the antipodal map.

1. $\deg a = (-1)^{n+1}$.
2. If $f \colon S^n \to S^n$ has no fixed point, then $f$ is homotopic to $a$, and $\deg f = (-1)^{n+1}$.
3. If $f(x) \neq -x$ for all $x$, then $f$ is homotopic to the identity, and $\deg f = 1$.
:::

::: proof
Part 1 follows from part 6 and part 1 of @thm:cell-degree-properties. For part 2, the segment from $f(x)$ to $-x$ does not pass through $0$. Indeed, if $(1 - t) f(x) - t x = 0$, then taking lengths gives $1 - t = t$, so $t = \frac{1}{2}$ and $f(x) = x$. So
$$ h_t(x) = \frac{(1 - t) f(x) - t x}{| (1 - t) f(x) - t x |} $$
is a homotopy from $f$ to $a$. Part 3 is the same argument with the segment from $f(x)$ to $x$.
:::

For $n$ even, $a$ has degree $-1$, so $a$ is not homotopic to the identity. For $n$ odd it is: in complex coordinates on $S^{2k-1} \subseteq \mathbb{C}^k$, the maps $x \mapsto e^{i \pi t} x$ for $0 \le t \le 1$ form a homotopy from the identity to $a$. The same coordinates give a tangent field on each sphere of odd dimension.

::: proposition prop:cell-hairy-ball (Tangent fields on spheres) {lean="none: the proof needs the degree of the antipodal map, which this library has not stated yet"}
Let $n \ge 1$. The sphere $S^n$ has a continuous tangent vector field with no zero, that is, a map $v \colon S^n \to \mathbb{R}^{n+1}$ with $v(x) \perp x$ and $v(x) \neq 0$ for all $x$, exactly when $n$ is odd.
:::

::: proof
For $n = 2k - 1$, put $v(x_0, x_1, \ldots, x_{2k-2}, x_{2k-1}) = (-x_1, x_0, \ldots, -x_{2k-1}, x_{2k-2})$. Then $v(x) \cdot x = 0$ and $|v(x)| = |x| = 1$. Conversely, let $v$ be such a field, and divide it by its length, so that $|v(x)| = 1$. Then
$$ h_t(x) = \cos(\pi t) \, x + \sin(\pi t) \, v(x) $$
has length $1$, since $x \perp v(x)$. It is a homotopy from the identity to $a$. So $1 = \deg a = (-1)^{n+1}$ by @prop:cell-antipodal, and $n$ is odd.
:::

For $n = 2$ this is the hairy ball theorem: a ball covered with hair cannot be combed flat without a cowlick. G3 proves it for smooth fields on surfaces with $\chi \neq 0$. Here the field is only continuous, and the dimension is any even number. One zero is enough. The field of @fig:cell-hairy-ball comes from the constant field $(1, 0)$ on the plane by stereographic projection from the north pole $N$, and $N$ is its only zero.

::: figure fig:cell-hairy-ball {fig=g5-cell-hairy-ball width=0.8}
A tangent field on $S^2$ with one zero, at the north pole $N$. (a) The field near $N$ in the chart $w = 1 / \bar{z}$ of the stereographic projection, where it is $-w^2$. (b) Along a small circle round $N$ the direction of the field turns twice, so the loop of directions has degree $2$.
:::

Near $N$ the constant field of the plane becomes a field that turns twice round a small circle. The loop of its directions has degree $2 = 1 + (-1)^2$, and @exr:cell-hopf1927 shows that a field on $S^n$ with one zero always turns $1 + (-1)^n$ times round it.

## Local degrees

A map that covers a point several times has a degree that adds up the contributions of the preimages. Let $f \colon S^n \to S^n$ with $n \ge 1$, and let $y$ be a point whose preimage is a finite set $\{ x_1, \ldots, x_m \}$. Choose an open set $V$ that contains $y$, and disjoint open sets $U_i$ with $x_i \in U_i$ and $f(U_i) \subseteq V$. Then $f$ maps the pair $(U_i, U_i \setminus x_i)$ into $(V, V \setminus y)$.

For each point $x$ of an open set $U$ of $S^n$ the maps
$$ H_n(S^n) \xrightarrow{j} H_n(S^n, S^n \setminus x) \xleftarrow{k} H_n(U, U \setminus x) $$ {#eq:cell-local-groups}
are isomorphisms. The map $j$ is one by the sequence of the pair (@prop:exc-pair-sequence), since $S^n \setminus x \cong \mathbb{R}^n$ is contractible. The map $k$ is one by excision (@thm:exc-excision), with the closed set $S^n \setminus U$ excised from the open set $S^n \setminus x$. So the chosen generator of $H_n(S^n)$ gives a generator of each local group $H_n(U, U \setminus x)$.

::: definition def:cell-local-degree (Local degree) {lean="none: the definition uses relative homology, which Mathlib does not have"}
In this situation, the **local degree** $\deg f |_{x_i}$ of $f$ at $x_i$ is the integer $d$ with $f_*(\alpha_i) = d \, \beta$, where $\alpha_i$ and $\beta$ are the generators of $H_n(U_i, U_i \setminus x_i)$ and $H_n(V, V \setminus y)$ given by @eq:cell-local-groups.
:::

Smaller sets $U_i$ and $V$ give the same integer, since the inclusions of the smaller pairs commute with the maps of @eq:cell-local-groups. So the local degree depends only on the behaviour of $f$ near $x_i$. If $f$ agrees near $x_i$ with a homeomorphism $h$ of $S^n$, then $\deg f |_{x_i}$ is the local degree of $h$ at $x_i$. By the next lemma, this is $\deg h = \pm 1$, since $h$ covers each point once.

::: lemma lem:cell-local-sum (The degree is a sum of local degrees) {lean="none: the statement uses the local degree, which this library has not defined yet"}
In this situation, $\deg f = \sum_{i=1}^{m} \deg f |_{x_i}$.
:::

::: proof
Let $U = U_1 \cup \cdots \cup U_m$ and $F = \{ x_1, \ldots, x_m \}$. Consider the diagram
$$ \begin{array}{ccc} H_n(S^n) & \xrightarrow{f_*} & H_n(S^n) \\ \downarrow & & \downarrow \\ H_n(S^n, S^n \setminus F) & \xrightarrow{f_*} & H_n(S^n, S^n \setminus y) \\ \uparrow & & \uparrow \\ \bigoplus_i H_n(U_i, U_i \setminus x_i) & \xrightarrow{\oplus f_*} & H_n(V, V \setminus y) \end{array} $$
in which the vertical maps come from inclusions of pairs. It commutes. The lower left map is an isomorphism by excision of $S^n \setminus U$, since the chains of the disjoint union $U$ split over the $U_i$. The right vertical maps are the isomorphisms of @eq:cell-local-groups.

Let $\gamma$ be the chosen generator of $H_n(S^n)$. The inclusion of $(S^n, S^n \setminus F)$ in $(S^n, S^n \setminus x_i)$ kills the summands with index $\ne i$ and maps the $i$-th summand by $k$. So the image of $\gamma$ in the bottom left group is $\alpha_1 + \cdots + \alpha_m$, by the definition of the $\alpha_i$. Its image in $H_n(V, V \setminus y)$ is $\sum_i (\deg f |_{x_i}) \, \beta$ along the bottom row and $(\deg f) \, \beta$ along the top row.
:::

The map $f(z) = z^k$ of the circle, with $k \ge 1$, shows how this works. The point $1$ has the $k$ preimages $e^{2 \pi i j / k}$ (@fig:cell-local-degree). Near each of them $f$ maps a small arc onto an arc round $1$ and keeps the counterclockwise direction. It agrees there with a homeomorphism of the circle that keeps the direction. Such a homeomorphism has a lift that increases by $2 \pi$, so its degree is $1$. So each local degree is $1$, and $\deg f = k$, as in Chapter 2.

::: figure fig:cell-local-degree {fig=g5-cell-local-degree width=0.8}
The map $f(z) = z^3$ of the circle. The three preimages of the point $1$ are the cube roots of unity. A small arc round each of them goes once onto a small arc round $1$, in the counterclockwise direction, so each local degree is $1$, and $\deg f = 1 + 1 + 1 = 3$.
:::

The map $z \mapsto \bar{z}^k$ has the degree $-k$, and the constant map has the degree $0$. By part 5 of @thm:cell-degree-properties, the suspensions of these maps have the same degrees in each dimension. So for each $n \ge 1$ and each integer $k$ there is a map $S^n \to S^n$ of degree $k$. A theorem of Hopf, not proved in this volume, says that the degree classifies these maps: two maps $S^n \to S^n$ are homotopic exactly when their degrees are equal.

## Maps of surfaces

Part 2 of @def:cell-degree gives the degree of a map between two closed surfaces with $H_2 \cong \mathbb{Z}$, once generators are chosen. A map $f \colon S^2 \to T^2$ has degree $0$. Indeed, the plane $\mathbb{R}^2$ covers $T^2$, and $S^2$ is simply connected, so $f$ lifts to a map $S^2 \to \mathbb{R}^2$ (@cor:covr-simply-connected-lift). Thus $f$ factors through a contractible space, and $f_* = 0$ on $H_2$. In the other direction, collapsing the $1$-skeleton of $T^2$ to a point gives a map $T^2 \to T^2 / T^1 \cong S^2$ of degree $\pm 1$. @sec:cell-computations proves this, with the generator of $H_2$ given by the $2$-cell.

::: check chk:cell-degree
1. Find the degree of the antipodal map of $S^1$, $S^2$ and $S^3$. Which of the three is homotopic to the identity?
2. Let $f(x_0, x_1, x_2) = (x_0, x_1, |x_2|)$ on $S^2$. Find the preimages of the north pole $(0, 0, 1)$ and their local degrees, and check @lem:cell-local-sum.
3. Show that a map $S^2 \to S^2$ of degree $0$ has a fixed point and a point $x$ with $f(x) = -x$.
:::
