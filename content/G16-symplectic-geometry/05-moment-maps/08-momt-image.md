---
title: First facts on the image
---

We now have moment maps, and we ask what they tell us. They give constants of motion, their rank is known from the stabilizers, and for a torus they bound the dimension of the group. In this section $\mu$ is a moment map of a symplectic action of $G$ on $(M, \omega)$ with $\dim M = 2n$.

## Constants of motion

::: theorem thm:momt-noether (Noether's theorem) {lean="none: Mathlib has no Hamiltonian fields"}
Let $H$ be a smooth function on $M$. If $H(g \cdot x) = H(x)$ for all $g$ and $x$, then $\mu$ is constant along each orbit of the field $X_H$. If $G$ is connected, the converse holds too.
:::

::: proof
The derivative of a function $f$ along the flow of $X_g$ is $\omega(X_f, X_g) = \{f, g\}$. So the derivative of $\mu_\xi$ along the flow of $X_H$ is $\{\mu_\xi, H\}$. The derivative of $H$ along the flow of $\xi_M = X_{\mu_\xi}$ is $\{H, \mu_\xi\} = -\{\mu_\xi, H\}$. So one derivative is $0$ exactly if the other one is. If $H$ is invariant, the second derivative is $0$ for each $\xi$, and $\mu$ is constant along the flow of $X_H$. Conversely, if $\mu$ is constant along the flow, then $H(\exp(t\xi) \cdot x) = H(x)$ for all $\xi$ and $t$. These elements generate a connected $G$ (@lem:lgp-generated).
:::

The proof is short because both statements say $\{H, \mu_\xi\} = 0$. In C8 the theorem starts from a Lagrangian (@thm:symn-momentum-map), and it needs a configuration space. Here it holds on the sphere and on each coadjoint orbit as well. In the two-body problem of @ex:momt-two-body it gives six constants, the components of $P$ and of $L$.

## The differential

::: proposition prop:momt-differential (Kernel and image of the differential) {lean="none: Mathlib has no moment maps"}
Let $x \in M$, let $G \cdot x$ be its orbit and $\mathfrak{g}_x = \{ \xi : \xi_M(x) = 0 \}$ the Lie algebra of its stabilizer. Then
$$ \ker d\mu_x = \bigl( T_x(G \cdot x) \bigr)^\omega , \qquad \operatorname{im} d\mu_x = \{ \eta \in \mathfrak{g}^* : \eta(\xi) = 0 \text{ for all } \xi \in \mathfrak{g}_x \} . $$ {#eq:momt-differential}
In particular $\mu$ is a submersion at $x$ exactly if the stabilizer of $x$ is discrete.
:::

::: proof
For $v \in T_xM$ we have $\langle d\mu_x(v), \xi\rangle = \omega(\xi_M(x), v)$. By @lem:momt-orbit the vectors $\xi_M(x)$ are the tangent space of the orbit. So $d\mu_x(v) = 0$ exactly if $v$ lies in its symplectic complement. The same formula shows that the image lies in the set on the right. The dimension of the image is
$$ 2n - \dim\bigl( T_x(G \cdot x) \bigr)^\omega = \dim T_x(G \cdot x) = \dim\mathfrak{g} - \dim\mathfrak{g}_x $$
by @prop:slin-complement, and this is the dimension of the set on the right. The map $d\mu_x$ is onto exactly if $\mathfrak{g}_x = 0$, that is, if the Lie subgroup $G_x$ is discrete.
:::

@fig:momt-differential shows the proposition for the circle that turns $z_1$ in $\mathbb{C}^2$, so $\mu = \pi\lvert z_1\rvert^2$. For a circle action, if the orbit is a curve, the level set of $\mu$ through $x$ is a hypersurface. It contains the orbit, and the orbit has the direction in which $\omega$ vanishes on the hypersurface.

::: figure fig:momt-differential {fig=g16-momt-differential width=0.95}
(a) The level set of $\mu = \pi\lvert z_1\rvert^2$ through $x$, in the space $p_2 = 0$ with the coordinates $(q_1, p_1, q_2)$. It is a cylinder that contains the orbit of $x$. A vector $v$ across the level set changes $\mu$. (b) The dual space of the Lie algebra, a line, with the image of $v$.
:::

If the stabilizer of $x$ is discrete, $\mu$ covers a neighborhood of $\mu(x)$. So a boundary point of the image can only come from points with a stabilizer of positive dimension. In @fig:momt-simplex these are the points over the edges and the corners.

## Tori

::: proposition prop:momt-torus-orbits (Orbits of a torus) {lean="none: Mathlib has no moment maps"}
Let a torus $T$ act symplectically on $(M, \omega)$ with a moment map $\mu$. Then $\mu$ is constant on each orbit, and each orbit is an isotropic submanifold.
:::

::: proof
The bracket of the Lie algebra is $0$, so the fields $\xi_M$ commute. The function $f = \omega(\xi_M, \zeta_M)$ is constant along the flow of $\zeta_M$, because this flow keeps $\omega$, $\xi_M$ and $\zeta_M$. It is the derivative of $\mu_\xi$ in the direction $\zeta_M$. So $\mu_\xi(\exp(t\zeta) \cdot x) = \mu_\xi(x) + tf(x)$ for all $t \in \mathbb{R}$. The orbit of $x$ is compact, so the left side is bounded, and $f(x) = 0$. So $\mu_\xi$ is constant on the orbits, and $\omega$ is $0$ on their tangent spaces.
:::

Compactness is needed. The translations of the plane are a commutative group with a moment map, and their orbit is the whole plane (@prop:momt-heisenberg).

::: theorem thm:momt-torus-dimension (The dimension of a torus that acts) {lean="none: Mathlib has no moment maps"}
Let a torus $T$ act symplectically and effectively on a connected symplectic manifold $M$ of dimension $2n$, with a moment map. Then $\dim T \le n$.
:::

*Effective* means that only the neutral element acts as the identity.

::: proof
Let $k = \dim T$, $T = \mathbb{R}^k/\mathbb{Z}^k$. If the stabilizer of some $x$ is discrete, then the orbit of $x$ has the dimension $k$. It is isotropic by @prop:momt-torus-orbits, so $k \le n$ (@prop:slin-complement). We show that such a point exists. Suppose that each stabilizer has a positive dimension.

*Step 1: each stabilizer contains a circle.* Let $V \ne 0$ be the Lie algebra of $T_x$. The preimage $\Gamma$ of $T_x$ in $\mathbb{R}^k$ is a closed subgroup that contains $\mathbb{Z}^k$ and $V$, and near $0$ it is equal to $V$. So the image of $\Gamma$ in $\mathbb{R}^k/V$ is a discrete subgroup, and it contains the image of $\mathbb{Z}^k$. Suppose that $\mathbb{Z}^k \to \mathbb{R}^k/V$ is injective. Then the points of $\mathbb{Z}^k$ with norm at most $R$ have at least $cR^k$ different images, $c > 0$. They lie in a ball of the radius $R$ in a space of dimension at most $k - 1$. But a discrete subgroup has at most $CR^{k - 1}$ points in this ball for $R \ge 1$, a contradiction for large $R$. So $V$ contains some $v \in \mathbb{Z}^k$, $v \ne 0$, and the circle $S_v = \{ \exp(tv) \}$ lies in $T_x$.

*Step 2: one circle fixes an open set.* The set $M^v$ of the points that $S_v$ fixes is closed. By Step 1 the countably many sets $M^v$, $v \in \mathbb{Z}^k \setminus \{0\}$, cover $M$. By the theorem of Baire (@thm:cplt-baire-lch) one of them has an interior point.

*Step 3: this circle fixes $M$.* Let $W \ne \emptyset$ be the interior of $M^v$, and let $y$ be in its closure. Then $S_v$ fixes $y$, and by continuity $d(\theta_g)_y = \mathrm{id}$ for each $g \in S_v$, since this holds on $W$. Take a metric that $S_v$ keeps, a mean as in @eq:darb-mean. Its exponential map @eq:darb-exp at $y$ satisfies $\theta_g \circ \exp_y = \exp_y \circ\, d(\theta_g)_y$. So $\theta_g$ is the identity near $y$, and $y \in W$. So $W$ is open and closed, and $W = M$. Then $S_v$ acts as the identity, and the action is not effective.
:::

In @ex:momt-torus and @ex:momt-cpn-simplex the bound is reached. Then the orbits over the inner points of the image are Lagrangian tori. Chapter 7 studies this case. The moment map is needed: $T^2$ acts effectively on the surface $T^2$ by translations.

## A cloud of diagonals

Let $\mathcal{O}$ be the orbit of $\operatorname{diag}(3, 1, 0)$, a manifold of dimension $6$. Its matrices are $A = U\operatorname{diag}(3, 1, 0)\,U^*$ with $U \in U(3)$. The entry $a_{jj} = \sum_k \lvert u_{jk}\rvert^2\lambda_k$ is a mean of the eigenvalues, with weights from the row $j$ of $U$. This Go function computes the diagonal:

```go file=examples/G16/moment/moment.go region=diagonal
// Diagonal returns the diagonal of u diag(spec) u* for a unitary matrix u.
func Diagonal(u [][]complex128, spec []float64) []float64 {
    d := make([]float64, len(u))
    for j, row := range u {
        for k, z := range row {
            d[j] += (real(z)*real(z) + imag(z)*imag(z)) * spec[k]
        }
    }
    return d
}
```

By @prop:momt-diagonal the diagonal is $\frac1\pi$ times the moment map of a torus. It lies in the plane $a_{11} + a_{22} + a_{33} = 4$. @fig:momt-cloud shows the diagonals of 2000 random matrices. The six fixed points have as diagonals the permutations of $(3, 1, 0)$, and these are the corners of a hexagon.

::: figure fig:momt-cloud {fig=g16-momt-cloud width=0.6}
The diagonals of 2000 random Hermitian matrices with the eigenvalues $3$, $1$ and $0$, in the plane where the sum of the coordinates is $4$. The six marked corners are the permutations of $(3, 1, 0)$.
:::

No point of the picture lies outside the hexagon, and the points seem to fill it. By @prop:momt-differential the diagonals cover a neighborhood in this plane if only the multiples of $I$ in the torus fix the matrix. So the image has inner points. But why is the image convex, and why does it end exactly at the lines between the corners? The square of @ex:momt-two-spheres and the simplex of @ex:momt-cpn-simplex have the same form: the convex hull of the values at the fixed points. Chapter 7 proves this for each torus action with a moment map on a closed connected symplectic manifold.

::: check chk:momt-image
1. $SO(3)$ acts on $S^2$. What are the kernel and the image of $d\mu_u$ in @prop:momt-differential?
2. Can the torus $T^3$ act effectively on $S^2 \times S^2$ with a moment map?
:::
