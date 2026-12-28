---
title: Reading a manifold from its polytope
---

The polytope knows the whole toric manifold. By @thm:delz-uniqueness we can use the charts and formulas of $M_\Delta$ for each toric manifold $M$ with the image $\Delta$. The normals $\nu_i$ and the functions $s_i$ are those of @lem:delz-facets.

## Volume

::: theorem thm:delz-volume (Volume) {lean="none: Mathlib has no symplectic manifolds"}
Let $(M, \omega, \mu)$ be a symplectic toric manifold of dimension $2n$ with the image $\Delta$, and let $g$ be a continuous function on $\Delta$. Then
$$ \int_M (g \circ \mu)\,\frac{\omega^n}{n!} = \int_\Delta g(a)\,da . $$ {#eq:delz-volume}
In particular the volume of $M$ is the Euclidean volume of $\Delta$.
:::

::: proof
In a corner chart $\mu^{-1}(\partial\Delta)$ is a union of the subspaces $z_j = 0$, so it has measure $0$. On the rest @cor:delz-angle-coordinates gives $\omega^n/n! = dt_1 \wedge da_1 \wedge \dots \wedge dt_n \wedge da_n$. The integral over $T^n$ is $1$, and @thm:fubini-box gives the claim.
:::

For $\mathbb{C}P^n$ with line area $c$ the image is a simplex with the volume $c^n/n!$, in agreement with @exr:darb-volume-cpn.

## Betti numbers

::: proposition prop:delz-euler (Euler characteristic) {lean="none: Mathlib has no de Rham cohomology of manifolds"}
For a symplectic toric manifold $M$ with the image $\Delta$ the Betti numbers are finite, $b_1(M) = 0$, and $\chi(M)$ is the number of the vertices of $\Delta$.
:::

::: proof
*Pieces.* For a vertex $v$ let $I_v$ be the set of the $i$ with $s_i(v) = 0$. For $J \subseteq I_v$ let $U_J = \{a \in \Delta : s_i(a) > 0 \text{ for } i \notin J\}$, and $M_J = \mu^{-1}(U_J)$. Let $k = n - \lvert J\rvert$. We claim that $M_J$ is smoothly homotopy equivalent to a torus $T^k$.

In the chart $\Psi_v$, the set $M_J$ consists of the $z \in B_v$ with $z_j \ne 0$ for $j \in I_v \setminus J$. Near $v$ there is a point $a_* \in U_J$ with $s_j(a_*) = 0$ for all $j \in J$. For $a \in U_J$ and $0 \le \tau \le 1$ let $a_\tau = (1 - \tau)^2a + (1 - (1 - \tau)^2)a_*$. It lies in $U_J$, and $s_j(a_\tau) = (1 - \tau)^2s_j(a)$ for $j \in J$. For $a = \mu(z)$ the maps
$$ z_j \mapsto (1 - \tau)z_j \quad (j \in J) , \qquad z_j \mapsto \sqrt{s_j(a_\tau)/\pi}\,\frac{z_j}{\lvert z_j\rvert} \quad (j \in I_v \setminus J) $$
are smooth in $z$ and $\tau$. They define a homotopy from the identity of $M_J$ to a map onto the torus over $a_*$, and all of them fix this torus. This proves the claim. We use @thm:drc-homotopy-invariance and the Künneth formula @eq:drc-kunneth, which G4 states without proof. They give $b_i(M_J) = \binom ki$ and $\chi(M_J) = \sum_i (-1)^i\binom ki$. So $\chi(M_J) = 0$ for $\lvert J\rvert < n$, and $\chi(M_J) = 1$ for $J = I_v$.

*Sums.* Let $J_1, \dots, J_m$ be sets of this kind, and let those with $n$ elements be different. We show that the union of the $M_{J_i}$ has finite Betti numbers. Its Euler characteristic is the number of the $J_i$ with $n$ elements. For $m = 1$ we know it. Let $A$ be the union for $J_1, \dots, J_{m - 1}$. Since $M_J \cap M_{J'} = M_{J \cap J'}$, the set $A \cap M_{J_m}$ is the union for the sets $J_i \cap J_m$ with $i < m$. All of them have less than $n$ elements. By induction its Betti numbers are finite and its Euler characteristic is $0$. In the exact sequence of @thm:drc-mayer-vietoris the alternating sum of the dimensions is $0$. So $\chi(A \cup M_{J_m}) = \chi(A) + \chi(M_{J_m})$, and all Betti numbers are finite.

Each $a \in \Delta$ lies in $U_{I_v}$ for some vertex $v$, by the proof of @lem:delz-facets. So $M$ is the union of the $M_{I_v}$. Different vertices have different sets $I_v$, and the second claim follows.

*The number $b_1$.* Let $\alpha$ be a closed $1$-form on $M$. On $M_{I_v}$ it has a primitive $h_v$. All sets $M_{I_v}$ contain $\mu^{-1}(\Delta^\circ)$. Choose the constants so that all $h_v$ are $0$ at one point of this set. The intersection of $M_{I_v}$ and $M_{I_{v'}}$ is connected, so $h_v = h_{v'}$ there. The $h_v$ form one function $h$ on $M$ with $dh = \alpha$.
:::

For $n = 2$, @exr:delz-second-betti derives that $b_2(M) = d - 2$ for a polygon with $d$ sides. A manifold with $b_1 \ne 0$, such as $T^4$, is never toric.

## Edges are spheres

::: proposition prop:delz-edges (Edges) {lean="none: Mathlib has no symplectic manifolds"}
Let $E$ be an edge of $\Delta$ with the end points $v$ and $v + \ell u$, where $u \in \mathbb{Z}^n$ is primitive and $\ell > 0$. Then $\mu^{-1}(E)$ is an embedded symplectic sphere of area $\ell$.
:::

We call $\ell$ the *lattice length* of $E$.

::: proof
In the chart at $v$ we number the weights such that $u_1 = u$. Then $\mu^{-1}(E)$ is given by $z_2 = \dots = z_n = 0$. The same holds at the other end. So $\mu^{-1}(E)$ is a compact embedded symplectic surface, and it is connected. The torus acts on it with the weight $u$ at $v$. So a circle $K \subseteq T^n$ with $T^n = K \times \ker u$ acts effectively. Its moment map is the coordinate on $E$ that is $0$ at $v$ and $\ell$ at the other end, up to a constant. So the surface is a toric manifold with the image $[0, \ell]$. By @thm:delz-uniqueness it is the sphere of area $\ell$.
:::

## Corners and blow-ups

::: proposition prop:delz-corner (Cutting a corner) {lean="none: Mathlib has no symplectic manifolds"}
Let $v$ be a vertex of $\Delta$ with the normals $\nu_1, \dots, \nu_n$, and let $c > 0$ be smaller than the lattice lengths of all edges at $v$. Then the chart $\Psi_v$ is defined near the closed ball $\pi\lvert z\rvert^2 \le c$. The blow-up of $M$ of size $c$ along this ball is a symplectic toric manifold with the image
$$ \Delta_c = \{ a \in \Delta : s_1(a) + \dots + s_n(a) \ge c \} . $$ {#eq:delz-cut-corner}
:::

::: proof
The ball lies over the simplex with the vertices $v, v + cu_1, \dots, v + cu_n$. These points lie in the convex set $U_v$, because $c$ is smaller than the lengths of the edges. So the simplex lies in $U_v$. As $U_v$ is open in $\Delta$, a slightly larger closed ball lies in $B_v$ too.

On the cut of the ball at $c$ the torus acts by its action on $z$, since this commutes with the circle. The function $v + \pi\sum_j \lvert z_j\rvert^2u_j$ is defined on the cut and is a moment map. The embedding @eq:redu-cut-map of the shell keeps the action and this function. So the blow-up has an action of $T^n$ with a moment map. The image is $\Delta$ without the points where $\sum_j s_j < c$. The blow-up is compact and connected, and the action is effective.
:::

So $\Delta_c$ is a Delzant polytope, by @prop:delz-image. The new facet has the normal $\nu_1 + \dots + \nu_n$. By @thm:delz-uniqueness the blow-up is $M_{\Delta_c}$. The polytope loses the volume $c^n/n!$, as in @prop:redu-blow-up-volume. For $n = 2$ the new edge has the lattice length $c$, and the two edges at $v$ lose the length $c$.

::: example ex:delz-hexagon (Three corners)
Cut the three corners of the triangle $(0, 0)$, $(3, 0)$, $(0, 3)$ with $c = 1$. The result is the hexagon with the corners $(1, 0)$, $(2, 0)$, $(2, 1)$, $(1, 2)$, $(0, 2)$, $(0, 1)$. Its area is $\frac92 - 3 \cdot \frac12 = 3$. The manifold is $\mathbb{C}P^2$ with three points blown up. It has $\chi = 6$ and $b_2 = 4$, and the six edges are spheres of area $1$.
:::

## Self-intersections

Let $n = 2$, and let $S$ be a compact oriented surface in $M$. We orient $M$ by $\omega^2$. By @prop:drc-poincare-duality there is a closed $2$-form $\tau$ with $\int_M \tau \wedge \beta = \int_S \beta$ for each closed $2$-form $\beta$, and its class is unique. G4 states this duality without proof. The *self-intersection* of $S$ is the number $S \cdot S = \int_S \tau$.

::: proposition prop:delz-self-intersection (Self-intersections of the edges) {lean="none: Mathlib has no de Rham cohomology of manifolds"}
Let $\nu_1, \dots, \nu_d$ be the normals of a Delzant polygon in counterclockwise order, with indices modulo $d$. Then $\nu_{i - 1} + \nu_{i + 1} = -e_i\nu_i$ with an integer $e_i$. The sphere $S_i$ over the side number $i$, with the orientation of $\omega$, has the self-intersection $e_i$.
:::

::: proof
The vectors $\nu_{i - 1}, \nu_i$ are a basis with the determinant $1$, and so are $\nu_i, \nu_{i + 1}$. Hence $\det(\nu_{i - 1} + \nu_{i + 1}, \nu_i) = 0$, and $e_i$ exists. By a map in $GL_2(\mathbb{Z})$ with determinant $1$ and a translation we get $\nu_i = (0, 1)$ and the side from $(0, 0)$ to $(\ell, 0)$. Then $\nu_{i - 1} = (1, p)$ and $\nu_{i + 1} = (-1, q)$ with $p + q = -e_i$.

Near the corner $(0, 0)$ write $t = \tau_{i - 1}\nu_{i - 1} + \tau_i\nu_i$. Then $d\tau_i = dt_2 - p\,dt_1$, and in the corner chart $\tau_i$ is the angle of $z_i$. So this form is smooth where $z_i \ne 0$. At the other corner $d\tau_i = dt_2 + q\,dt_1$. Let $w$ be a smooth function on $\mathbb{R}$ that is $-p$ near $(-\infty, 0]$ and $q$ near $[\ell, \infty)$. Let $\rho$ be a cutoff function that is $1$ near $0$ and is $0$ on $[\varepsilon, \infty)$ for a small $\varepsilon$. The form
$$ \gamma = \rho(a_2)\bigl( dt_2 + w(a_1)\,dt_1 \bigr) $$
is smooth on $M \setminus S_i$. Near $S_i$ we have $d\gamma = w'(a_1)\,da_1 \wedge dt_1$, and $w' = 0$ near the corners. So $\tau = d\gamma$ extends to a smooth closed form on $M$.

Let $\beta$ be a closed $2$-form. The orientation of $M$ is that of $dt_1 \wedge da_1 \wedge dt_2 \wedge da_2$. By Stokes on the set $a_2 \ge r$
$$ \int_M \tau \wedge \beta = \lim_{r \to 0} \int_{\{a_2 = r\}} \gamma \wedge \beta = \int_{S_i} \beta , $$
where the level $a_2 = r$ is oriented by $dt_1 \wedge da_1 \wedge dt_2$. In the limit the circles of $t_2$ shrink to points of $S_i$. Only the integral of $dt_2$ over these circles remains, and it is $1$. The orientation of $S_i$ is that of $dt_1 \wedge da_1$, which is $\omega$. So
$$ S_i \cdot S_i = \int_{S_i} w'(a_1)\,da_1 \wedge dt_1 = -\int_0^\ell w'(a_1)\,da_1 = -(q + p) = e_i . $$
:::

A line in $\mathbb{C}P^2$ has $e = 1$, since $(1, 0) + (-1, -1) = -(0, 1)$. An edge that comes from a cut has the normals $\nu_1$, $\nu_1 + \nu_2$, $\nu_2$ around it, so $e = -1$. If we cut an end of an edge, its $e$ falls by $1$. In the hexagon of @ex:delz-hexagon all six spheres have $e = 1 - 2 = -1$. For $100$ random polygons the program below confirms $\sum_i e_i = 12 - 3d$ (@exr:delz-twelve).

```go file=examples/G16/toric/toric.go region=selfint
// SelfIntersections returns the numbers e[i] with nu[i-1] + nu[i+1] = -e[i] nu[i].
func SelfIntersections(p []Vec) []int {
    nu, d := Normals(p), len(p)
    e := make([]int, d)
    for i := range nu {
        // det(nu[i-1], nu[i+1]) = -e[i] det(nu[i-1], nu[i]), and the last factor is 1
        e[i] = -Det(nu[(i+d-1)%d], nu[(i+1)%d])
    }
    return e
}
```

## The trapezoids of Hirzebruch

For $a, b > 0$ and an integer $k \ge 0$ let
$$ \Delta_{a, b, k} = \{ (x, y) : 0 \le x \le b , \ 0 \le y \le a + k(b - x) \} . $$ {#eq:delz-trapezoid}
This is a **Hirzebruch trapezoid**, and @fig:delz-trapezoids shows four of them. The upper side has the slope $-k$. The normals are $(0, 1)$, $(-1, 0)$, $(-k, -1)$, $(1, 0)$, and the condition holds at all corners. The manifold is the *Hirzebruch surface* of type $k$ with a symplectic form.

::: figure fig:delz-trapezoids {fig=g16-delz-trapezoids width=0.98}
The trapezoids $\Delta_{a, b, k}$ with $a = b = 1$. (a) $k = 0$. (b) $k = 1$. (c) $k = 2$. (d) $k = 3$. The numbers at the sides are the self-intersections.
:::

::: example ex:delz-trapezoid (The trapezoid with slope $-2$)
Let $k = 2$. The area is $ab + b^2$. The weights and the spheres are these.

| Corner | Weights | Side | Area of the sphere | Self-intersection |
| --- | --- | --- | --- | --- |
| $(0, 0)$ | $(1, 0)$, $(0, 1)$ | lower | $b$ | $0$ |
| $(b, 0)$ | $(-1, 0)$, $(0, 1)$ | right | $a$ | $-2$ |
| $(b, a)$ | $(-1, 2)$, $(0, -1)$ | upper | $b$ | $0$ |
| $(0, a + 2b)$ | $(1, -2)$, $(0, -1)$ | left | $a + 2b$ | $2$ |

For the right side the neighbors give $(0, 1) + (-2, -1) = (-2, 0) = 2 \cdot (-1, 0)$, so $e = -2$. The sum of the four numbers is $0 = 12 - 3 \cdot 4$. The upper side has the Euclidean length $b\sqrt5$, but its lattice length is $b$.
:::

For $k = 0$ the manifold is $S^2 \times S^2$. For $k = 1$ the trapezoid is the triangle $(0, 0)$, $(a + b, 0)$, $(0, a + b)$ with a corner cut by $a$. So the manifold is $\mathbb{C}P^2$ with one point blown up. We state without proof what happens for larger $k$. If $k \ge 2$, the manifolds of $\Delta_{a, b, k}$ and $\Delta_{a + b, b, k - 2}$ are symplectomorphic, but no symplectomorphism respects the actions, since the polygons are not translates of each other [@karshonkesslerpinsonnault2007]. So for even $k$ the manifold is diffeomorphic to $S^2 \times S^2$, and for odd $k$ to the blow-up of $\mathbb{C}P^2$. For circle actions on compact symplectic $4$-manifolds Karshon has given a classification [@karshon1999].

::: check chk:delz-reading
1. Find the volume, $\chi$ and $b_2$ of the manifold with the rectangle $[0, 1] \times [0, 2]$ as its image.
2. A sphere of self-intersection $1$ and area $3$ is the edge of a polygon. We cut one of its ends by $c = 1$. What are its new area and self-intersection?
3. Why does $T^4$ with the standard form have no effective action of $T^2$ with a moment map?
:::
