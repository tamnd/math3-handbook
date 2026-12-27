---
title: Toric manifolds and Delzant polytopes
---

A torus that acts effectively with a moment map has at most half the dimension of the manifold (@thm:momt-torus-dimension). We now study the case of equality.

::: definition def:delz-toric-manifold (Symplectic toric manifold) {lean="none: Mathlib has no symplectic manifolds"}
A **symplectic toric manifold** is a compact connected symplectic manifold $(M, \omega)$ of dimension $2n$ with an effective action of $T^n = \mathbb{R}^n/\mathbb{Z}^n$ and a chosen moment map $\mu \colon M \to \mathbb{R}^n$. The number $n$ is $\ge 1$.
:::

The projective space with the action of @ex:momt-cpn-simplex is a toric manifold, and so is a product of $n$ spheres.

::: proposition prop:delz-image (The image of a toric manifold) {lean="none: Mathlib has no moment maps"}
Let $(M, \omega, \mu)$ be a symplectic toric manifold with the image $\Delta$. Let $x \in M$, and let $m$ be the dimension of its stabilizer $H$.

1. $H$ is connected, and its $m$ weights at $x$ are a basis of the lattice of $\mathfrak{h}^*$. In @cor:delz-orbit-form the group $\Gamma$ is trivial, and $F$ is a diffeomorphism onto its image.
2. Each fiber of $\mu$ is one orbit, and $\mu$ gives a homeomorphism $M/T^n \to \Delta$.
3. There is a basis $u_1, \dots, u_n$ of $\mathbb{Z}^n$ such that near $\mu(x)$ the set $\Delta$ is equal to $\mu(x) + \{\sum_j s_ju_j : s_1, \dots, s_m \ge 0\}$.
:::

::: proof
*Part 1.* We use the map $F \colon K \times D \times B \to M$ of @cor:delz-orbit-form. Here $r = n - m$ and $B \subseteq \mathbb{C}^m$. Let $h = \gamma + h_0$ with $\gamma \in \Gamma$ and $h_0 \in H_0$ act as the identity on $\mathbb{C}^m$. By properties 2 and 4
$$ h \cdot F(q, a, z) = F(q + \gamma, a, h_0 \cdot z) = F(q, a, \gamma \cdot h_0 \cdot z) = F(q, a, z) . $$
So $h$ fixes an open set. An isometry of a connected manifold that fixes an open set is the identity, and $T$ keeps a metric. As the action is effective, $h = 0$. Hence $H$ is isomorphic to a closed subgroup of the group of the diagonal unitary $m \times m$ matrices. This group is a torus of dimension $m = \dim H$, so the subgroup is the whole torus. Thus $H$ is connected, and $\Gamma = K \cap H$ is trivial because $H = \Gamma \times H_0$. The isomorphism $h \mapsto (\langle w_1, h\rangle, \dots, \langle w_m, h\rangle)$ from $H$ to $(\mathbb{R}/\mathbb{Z})^m$ takes the lattice of $\mathfrak{h}$ to $\mathbb{Z}^m$. So $w_1, \dots, w_m$ is a basis of the dual lattice. By property 4, $F$ is injective.

*Part 2.* In the image of $F$ the value of $\mu$ determines $a$ and the numbers $\lvert z_j\rvert^2$, because the $w_j$ are linearly independent. The group $K$ moves $q$ to each value, and $H$ changes the arguments of the $z_j$ in all ways. So the part of the fiber of $\mu(x)$ that lies in the image of $F$ is one orbit. Therefore each orbit is open in its fiber. The fibers are connected by @thm:delz-convexity, so each is one orbit. The continuous bijection $M/T^n \to \Delta$ goes from a compact space to a Hausdorff space.

*Part 3.* By @lem:delz-subtorus the lattice $\mathbb{Z}^n$ in $\mathfrak{t}^*$ is the sum of the lattices of $\mathfrak{h}^*$ and $\mathfrak{k}^* = \mathfrak{h}^\circ$. Take $u_j = w_j$ for $j \le m$, and a basis of the lattice of $\mathfrak{h}^\circ$ for $j > m$. Then $C_x$ is the given cone, and @thm:delz-convexity gives the claim.
:::

## The condition on the polytope

::: definition def:delz-delzant-polytope (Delzant polytope) {lean="none: planned for a later Lean file of this chapter"}
A **Delzant polytope** is a nonempty compact convex set $\Delta \subset \mathbb{R}^n$ with this property. Each $a \in \Delta$ has a basis $u_1, \dots, u_n$ of $\mathbb{Z}^n$ and a number $m$ such that $\Delta$ is equal to $a + \{\sum_j s_ju_j : s_1, \dots, s_m \ge 0\}$ near $a$.
:::

So the image of a toric manifold is a Delzant polytope. At a vertex $m = n$, and $n$ edges leave the vertex in the directions $u_1, \dots, u_n$. An integer vector is *primitive* if it is not a multiple $pv$ of an integer vector $v$ with $p \ge 2$. In the plane the condition says that the primitive edge vectors at each vertex have the determinant $\pm 1$. @fig:delz-delzant shows polygons with and without this property.

::: figure fig:delz-delzant {fig=g16-delz-delzant width=0.98}
Polygons with integer corners. The arrows are the primitive edge vectors. (a), (b) and (c) are Delzant polygons. (d) At the marked corner the two vectors have the determinant $2$. (e) A corner with the determinant $3$.
:::

::: lemma lem:delz-facets (Inequalities) {lean="none: planned for a later Lean file of this chapter"}
1. Let $\Delta$ be a Delzant polytope. There are different primitive vectors $\nu_1, \dots, \nu_d \in \mathbb{Z}^n$ and numbers $c_1, \dots, c_d$ with
$$ \Delta = \{ a \in \mathbb{R}^n : s_i(a) \ge 0 \text{ for } i = 1, \dots, d \} , \qquad s_i(a) = \langle a, \nu_i\rangle - c_i . $$ {#eq:delz-facets}
For each $a \in \Delta$ the $\nu_i$ with $s_i(a) = 0$ are a part of a basis of $\mathbb{Z}^n$.
2. Let $\Delta$ be a nonempty compact set of the form @eq:delz-facets with integer vectors $\nu_i$. If at each vertex the $\nu_i$ with $s_i = 0$ are a part of a basis of $\mathbb{Z}^n$, then $\Delta$ is a Delzant polytope.
:::

::: proof
*Part 1.* Let $a \in \Delta$ with the basis $u_1, \dots, u_n$, and let $\nu^a_1, \dots, \nu^a_n$ be the dual basis of $\mathbb{Z}^n$. In a ball $B_a$ around $a$ the set $\Delta$ is given by $\langle b - a, \nu^a_j\rangle \ge 0$ for $j \le m$. Because $\Delta$ is convex, these inequalities hold on all of $\Delta$. Finitely many balls $B_a$ cover $\Delta$. We take all inequalities that belong to their centers. Let $\Delta'$ be the set where all of them hold, so $\Delta \subseteq \Delta'$. Suppose that $p \in \Delta'$ is not in $\Delta$. On a segment from a point of $\Delta$ to $p$ let $b$ be the last point in $\Delta$. It lies in one of the balls $B_a$. The points that follow $b$ are in $B_a$ and satisfy its inequalities, so they lie in $\Delta$, a contradiction. Hence $\Delta = \Delta'$.

Now let $a \in \Delta$ be any point, and let $\langle\,\cdot\,, \nu\rangle \ge c$ be one of the chosen inequalities with $\langle a, \nu\rangle = c$. Then $\langle u_j, \nu\rangle \ge 0$ for $j \le m$ and $\langle u_j, \nu\rangle = 0$ for $j > m$. So $\nu = \sum_{j \le m} \lambda_j\nu^a_j$ with $\lambda_j \ge 0$. The set $\Delta \cap \{\langle\,\cdot\,, \nu\rangle = c\}$ contains an open piece of the hyperplane, by the choice of $\nu$. On this piece $\sum_j \lambda_j\langle b - a, \nu^a_j\rangle = 0$ with all terms $\ge 0$. So $\langle b - a, \nu^a_j\rangle = 0$ if $\lambda_j > 0$. The $\nu^a_j$ are independent, hence only one $\lambda_j$ is positive. Both vectors are primitive, so $\nu = \nu^a_j$. This proves the last claim. It also follows that for different inequalities the vectors differ. Indeed for equal vectors only the larger $c$ can give points of $\Delta$ on the hyperplane.

*Part 2.* Let $a \in \Delta$, and let $I$ be the set of the $i$ with $s_i(a) = 0$. The set of the $b \in \Delta$ with $s_i(b) = 0$ for all $i \in I$ is compact. Its largest point $v$ in the lexicographic order is a vertex of $\Delta$. For if $v$ is the midpoint of two points of $\Delta$, then $s_i \ge 0$ gives $s_i = 0$ at both for $i \in I$, and one of them is larger. So the $\nu_i$ with $i \in I$ are a part of a basis of $\mathbb{Z}^n$. Near $a$ the other inequalities are strict. The dual of this basis gives the form of the definition.
:::

The $\nu_i$ are the primitive *inward normals* of the sides, and $s_i$ measures how far $a$ is from the side number $i$. A set $\{s_i = 0\} \cap \Delta$ is called a *facet*. In the plane it is an edge.

::: example ex:delz-not-delzant (Two triangles)
The triangle with the corners $(0, 0)$, $(a, 0)$, $(0, a)$ has the normals $(1, 0)$, $(0, 1)$ and $(-1, -1)$. Any two of them are a basis of $\mathbb{Z}^2$, so it is a Delzant polytope for each real $a > 0$. The triangle with the corners $(0, 0)$, $(2, 0)$, $(0, 1)$ has the edge vectors $(0, -1)$ and $(2, -1)$ at the corner $(0, 1)$. Their determinant is $2$. By @prop:delz-image no toric manifold has this triangle as its image.
:::

The condition is on integers, so a program can test it exactly. The function goes around a polygon with integer corners in counterclockwise order.

```go file=examples/G16/toric/toric.go region=delzant
// IsDelzant tests a convex polygon with integer corners in counterclockwise order.
func IsDelzant(p []Vec) bool {
    d := len(p)
    for i := range p {
        in, _ := Primitive(p[(i+d-1)%d], p[i])
        out, _ := Primitive(p[i], p[(i+1)%d])
        if Det(in, out) != 1 {
            return false
        }
    }
    return true
}
```

## Delzant's construction

::: theorem thm:delz-construction (Delzant) {lean="none: Mathlib has no symplectic quotients"}
Let $\Delta \subset \mathbb{R}^n$ be a Delzant polytope. Then there is a symplectic toric manifold $(M_\Delta, \omega_\Delta, \mu_\Delta)$ with $\mu_\Delta(M_\Delta) = \Delta$.
:::

The idea is in @fig:delz-reduction. The map $a \mapsto (s_1(a), \dots, s_d(a))$ embeds $\mathbb{R}^n$ in $\mathbb{R}^d$ as an affine subspace, and $\Delta$ is the part in the orthant $[0, \infty)^d$. The orthant is the image of $\mathbb{C}^d$ under the moment map of $T^d$. An affine subspace of $\mathbb{R}^d$ with rational directions is the set on which the moment map of a subtorus $N$ has a fixed value. So we reduce $\mathbb{C}^d$ by $N$.

::: figure fig:delz-reduction {fig=g16-delz-reduction width=0.95}
The case of the triangle. (a) The triangle in the plane with the coordinates $a_1$ and $a_2$ and the inward normals. (b) The plane $s_1 + s_2 + s_3 = c$ meets the orthant of $\mathbb{R}^3$ in the same triangle. The arrow is the direction of the diagonal circle $N$.
:::

::: proof
*Step 1. The torus $N$.* We use @eq:delz-facets. The largest point of $\Delta$ in the lexicographic order is a vertex. We number the sides so that $\nu_1, \dots, \nu_n$ are the normals there. They are a basis of $\mathbb{Z}^n$. The linear map $\beta \colon \mathbb{R}^d \to \mathbb{R}^n$ with $\beta(e_i) = \nu_i$ takes $\mathbb{Z}^d$ onto $\mathbb{Z}^n$. It defines a homomorphism $\beta \colon T^d \to T^n$, which is onto. Let $N$ be its kernel,
$$ N = \Bigl\{ t \in T^d : \sum_{i = 1}^d t_i\nu_i \in \mathbb{Z}^n \Bigr\} . $$ {#eq:delz-kernel}
The coordinates $t_{n + 1}, \dots, t_d$ of a point of $N$ can be chosen freely, and they determine the others. So $N$ is a torus of dimension $d - n$ with the Lie algebra $\mathfrak{n} = \ker\beta$.

*Step 2. The level.* By @ex:momt-torus, $T^d$ acts on $\mathbb{C}^d$ with the moment map $\pi(\lvert z_1\rvert^2, \dots, \lvert z_d\rvert^2)$. Its restriction to $\mathfrak{n}$ is a moment map $\mu_N$ of $N$. The transposed map $\beta^* \colon \mathbb{R}^n \to \mathbb{R}^d$ is $\beta^*a = (\langle a, \nu_i\rangle)_i$. It is injective, and its image is $\mathfrak{n}^\circ$ because it lies in $\mathfrak{n}^\circ$ and has the same dimension $n$. Let $c = (c_1, \dots, c_d)$, and let $Z$ be the level of $\mu_N$ for the value $-c|_{\mathfrak{n}}$. A point $z$ lies in $Z$ exactly if the vector with the coordinates $\pi\lvert z_i\rvert^2 + c_i$ is in $\mathfrak{n}^\circ$. So
$$ Z = \{ z \in \mathbb{C}^d : \text{there is an } a \in \mathbb{R}^n \text{ with } \pi\lvert z_i\rvert^2 = s_i(a) \text{ for all } i \} . $$ {#eq:delz-level}
The point $a = a(z)$ is unique and depends continuously on $z$. All $s_i(a)$ are $\ge 0$, so $a \in \Delta$. Each $a \in \Delta$ occurs. The set $Z$ is closed, and it is bounded because $\Delta$ is compact. It is connected, since it is the image of $\Delta \times \mathbb{R}^d$ under $(a, \theta) \mapsto (\sqrt{s_i(a)/\pi}\,e^{i\theta_i})_i$.

*Step 3. The action of $N$ on $Z$ is free.* Let $t \in N$ and $t \cdot z = z$. Then $t_i = 0$ for all $i$ with $z_i \ne 0$. Let $I$ be the set of the other $i$. For these $s_i(a(z)) = 0$, so the $\nu_i$ with $i \in I$ are a part of a basis of $\mathbb{Z}^n$. Since $\sum_{i \in I} t_i\nu_i \in \mathbb{Z}^n$, all $t_i$ are integers. So $t = 0$ in $T^d$.

By @thm:redu-mwm, for the level @eq:redu-central-level, $Z$ is a submanifold and $M_\Delta = Z/N$ is a symplectic manifold. Its form $\omega_\Delta$ satisfies $p^*\omega_\Delta = \iota^*\omega_0$ for the projection $p \colon Z \to M_\Delta$ and the inclusion $\iota$. It is compact and connected, and its dimension is $2d - 2(d - n) = 2n$.

*Step 4. The action of $T^n$.* The torus $T^d$ acts on $Z$, commutes with $N$ and keeps $\iota^*\omega_0$. So $T^d/N = T^n$ acts on $M_\Delta$ and keeps $\omega_\Delta$. Explicitly let $\lambda \colon \mathbb{R}^n \to \mathbb{R}^d$ be the linear map with $\lambda(\nu_i) = e_i$ for $i \le n$. Then $\beta\lambda = 1$, and $t \in T^n$ acts by $t \cdot p(z) = p(\lambda(t) \cdot z)$. The map $z \mapsto a(z)$ is invariant under $T^d$. It gives $\mu_\Delta \colon M_\Delta \to \mathbb{R}^n$ with the image $\Delta$. For $\xi \in \mathbb{R}^n$ and $z \in Z$
$$ \langle a(z), \xi\rangle = \langle\beta^*a(z), \lambda(\xi)\rangle = \pi\sum_{i = 1}^d \lambda(\xi)_i\lvert z_i\rvert^2 + \langle c, \lambda(\xi)\rangle . $$
Up to a constant, this is the Hamilton function of $\lambda(\xi)$ on $\mathbb{C}^d$. The field of $\lambda(\xi)$ on $Z$ projects to the field of $\xi$ on $M_\Delta$. So $\mu_\Delta$ is a moment map.

*Step 5. Effective.* Let $t \in T^n$ act as the identity. Take $z \in Z$ over an inner point of $\Delta$, so all $z_i \ne 0$. Then $\lambda(t) \cdot z = t' \cdot z$ with $t' \in N$. Hence $\lambda(t) = t'$, and $t = \beta(\lambda(t)) = 0$.
:::

::: example ex:delz-triangle (The triangle and the interval)
For the triangle with the corners $(0, 0)$, $(c, 0)$, $(0, c)$ we have $s = (a_1, a_2, c - a_1 - a_2)$. The condition in @eq:delz-kernel is $t_1 = t_3 = t_2$ in $\mathbb{R}/\mathbb{Z}$, so $N$ is the diagonal circle. The level is the sphere $\pi\lvert z\rvert^2 = c$, and $M_\Delta$ is $\mathbb{C}P^2$ with line area $c$ (@ex:redu-cpn). The moment map is $\pi(\lvert z_1\rvert^2, \lvert z_2\rvert^2)$ on the sphere. In the same way an interval of length $c$ gives $\mathbb{C}P^1$, a sphere of area $c$. A product of polytopes gives the product of the manifolds, so a rectangle with the sides $a$ and $b$ gives $S^2 \times S^2$ with the areas $a$ and $b$.
:::

## Charts at the corners

The construction gives coordinates at once. Let $v$ be a vertex of $\Delta$, let $\nu_1, \dots, \nu_n$ be the normals with $s_i(v) = 0$, and let $u_1, \dots, u_n$ be the dual basis of $\mathbb{Z}^n$. Let $U_v$ be the set of the $a \in \Delta$ with $s_i(a) > 0$ for $i > n$.

::: proposition prop:delz-corner-chart (Corner charts) {lean="none: Mathlib has no symplectic quotients"}
Let $B_v \subseteq \mathbb{C}^n$ be the set of the $z$ with $a := v + \pi\sum_{j \le n} \lvert z_j\rvert^2u_j \in U_v$. Then
$$ \Psi_v \colon B_v \to M_\Delta , \qquad \Psi_v(z) = p\Bigl(z_1, \dots, z_n, \sqrt{s_{n + 1}(a)/\pi}, \dots, \sqrt{s_d(a)/\pi}\Bigr) $$ {#eq:delz-corner-chart}
is a symplectic diffeomorphism from $(B_v, \omega_0)$ onto $\mu_\Delta^{-1}(U_v)$. It is equivariant for the action with the weights $u_1, \dots, u_n$ on $\mathbb{C}^n$, and $\mu_\Delta(\Psi_v(z)) = a$.
:::

::: proof
For $j \le n$ we have $s_j(a) = \pi\lvert z_j\rvert^2$. So the point $\hat\Psi(z)$ in the brackets lies in $Z$ over $a$, and $\hat\Psi$ is smooth because the roots are roots of positive functions. The last $d - n$ coordinates are real, so they contribute $0$ to $\hat\Psi^*\omega_0$. Hence $\Psi_v^*\omega_\Delta = \omega_0$, and $\Psi_v$ is a local diffeomorphism.

If $\hat\Psi(z') = t \cdot \hat\Psi(z)$ with $t \in N$, then $t_i = 0$ for $i > n$, because these coordinates are positive. By Step 1 of the last proof $t = 0$. So $\Psi_v$ is injective. If $z \in Z$ lies over a point of $U_v$, then $z_i \ne 0$ for $i > n$. By Step 1 there is a $t \in N$ that makes these coordinates positive. So $\Psi_v$ is onto. Each lift of $t \in T^n$ to $T^d$ gives the same map on $M_\Delta$, so we can use the $\lambda$ of the vertex $v$. For $t = \sum_j \tau_j\nu_j$ we have $\lambda(t) = (\tau_1, \dots, \tau_n, 0, \dots, 0)$ and $\tau_j = \langle u_j, t\rangle$, which gives the weights.
:::

So $M_\Delta$ is covered by one chart for each vertex. For $\mathbb{C}P^n$ these are the charts of @prop:darb-ball-in-cpn. Over the inner points there are even simpler coordinates. Let $\Delta^\circ$ be the interior of $\Delta$, and
$$ R(a) = p\Bigl(\sqrt{s_1(a)/\pi}, \dots, \sqrt{s_d(a)/\pi}\Bigr) , \qquad a \in \Delta . $$ {#eq:delz-real-part}

::: corollary cor:delz-angle-coordinates (Angles over the interior) {lean="none: Mathlib has no symplectic quotients"}
The map $T^n \times \Delta^\circ \to \mu_\Delta^{-1}(\Delta^\circ)$, $(t, a) \mapsto t \cdot R(a)$, is a diffeomorphism. It pulls $\omega_\Delta$ back to $\sum_{k = 1}^n dt_k \wedge da_k$.
:::

::: proof
In a corner chart $t \cdot R(a)$ has the coordinates $z_j = \sqrt{s_j/\pi}\,e^{-2\pi i\tau_j}$ with $t = \sum_j \tau_j\nu_j$ and $s_j = \langle a - v, \nu_j\rangle$. All $s_j$ are positive. So the map is a diffeomorphism, and $\omega_0 = \sum_j d\tau_j \wedge ds_j$. Now $\sum_k dt_k \wedge da_k = \sum_{j, k} (\nu_j)_k\,d\tau_j \wedge da_k = \sum_j d\tau_j \wedge ds_j$.
:::

::: check chk:delz-construction
1. Is the triangle with the corners $(0, 0)$, $(3, 0)$, $(0, 3)$ a Delzant polytope? What is $M_\Delta$?
2. For the triangle $(0, 0)$, $(2, 0)$, $(0, 1)$ the normals are $(1, 0)$, $(0, 1)$ and $(-1, -2)$. Find $N$, and find a point of $Z$ with a stabilizer in $N$ that is not trivial.
3. What is $N$ for the rectangle $[0, a] \times [0, b]$?
:::
