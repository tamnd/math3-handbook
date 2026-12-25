---
title: Exercises
---

::: exercise exr:gsub-slopes {level=1}
Find the closures in $T^2 = \mathbb{R}^2/\mathbb{Z}^2$ of the lines through $(0, 0)$ of slope $1/2$ and of slope $\pi$. Which of them is a circle, and what is its length?
:::

::: exercise exr:gsub-stiefel-dimensions {level=1}
Find the dimensions of $V_2(\mathbb{R}^4)$ and $V_2(\mathbb{C}^3)$, once from @eq:gsub-stiefel and once by counting the equations $A^*A = I$.
:::

::: exercise exr:gsub-su3-so3 {level=1}
Show that $SU(3)/SO(3)$ is a compact manifold of dimension $5$. What is its tangent space at the base point?
:::

::: exercise exr:gsub-stabilizers-so3 {level=1}
Let $SO(3)$ act on $\mathbb{R}^3$. Find the stabilizer of the vector $e_3$ and the stabilizer of the line $\mathbb{R}e_3$. Which manifolds are the two quotients?
:::

::: exercise exr:gsub-hausdorff {level=2}
Let $H$ be any subgroup of a Lie group $G$. Show that $G/H$ with the quotient topology is a Hausdorff space if and only if $H$ is closed.
:::

::: exercise exr:gsub-connected-quotient {level=2}
Let $H$ be a closed subgroup of $G$. Show that $G$ is connected if $H$ and $G/H$ are connected. Is the converse true?
:::

::: exercise exr:gsub-complex-structures {level=2}
A complex structure on $\mathbb{R}^4$ is a linear map $J$ with $J^2 = -I$. We ask that $J$ is orthogonal. For each such $J$ there is a basis $v, Jv, w, Jw$ of $\mathbb{R}^4$, and it fixes an orientation. Show that the space of the $J$ with the orientation of $\mathbb{R}^4$ is diffeomorphic to $S^2$. What is the space of all orthogonal $J$? Hint: consider $J \mapsto Je_1$.
:::

::: exercise exr:gsub-opq-compact {level=2}
Show that $O(p) \times O(q)$ is a maximal compact subgroup of $O(p, q)$, without @thm:gsub-polar. Hint: a compact subgroup $L \supseteq O(p) \times O(q)$ that contains $A$ also contains the matrix $R = \operatorname{diag}(-I_p, I_q)$, and so $B = RA^{-1}RA$. Find the eigenvalues of $B$.
:::

::: exercise exr:gsub-gl-pi1 {level=2}
Find the fundamental group of the identity component of $GL(n, \mathbb{R})$ for each $n \ge 1$.
:::

::: exercise exr:gsub-frames {level=2}
Let $T^1S^2$ be the set of the pairs $(p, v)$ with $p \in S^2$ and $v$ a unit tangent vector at $p$. Show that it is a manifold diffeomorphic to $SO(3)$, and that the map $(p, v) \mapsto p$ has no continuous right inverse. What does this say about vector fields on $S^2$?
:::

::: exercise exr:gsub-so12 {level=2}
Find the orbits of $SO(1, 2)$ on $\mathbb{R}^{1,2}$, with the form $x_0^2 - x_1^2 - x_2^2$, and the stabilizer of one point in each orbit. Compare with the orbits of the identity component.
:::

::: exercise exr:gsub-sp-u {level=3}
Show that $U(n)$, seen as a group of real $2n \times 2n$ matrices, is a maximal compact subgroup of $Sp(2n, \mathbb{R})$. Conclude that $Sp(2n, \mathbb{R})$ is connected, and that $\pi_1(Sp(2n, \mathbb{R})) \cong \mathbb{Z}$. Find $\dim \mathfrak{p}$.
:::

::: exercise exr:gsub-lagrangian {level=3}
A Lagrangian subspace of $\mathbb{R}^{2n} = \mathbb{C}^n$ is a real subspace $L$ of dimension $n$ with $\operatorname{Im}(v^*w) = 0$ for all $v, w \in L$. Show that the set $\Lambda(n)$ of these subspaces is $U(n)/O(n)$, and that its fundamental group is $\mathbb{Z}$. Hint: $SU(n)/SO(n)$ is simply connected, and $\det^2$ is defined on $\Lambda(n)$.
:::

::: exercise exr:gsub-transitive-subgroup {level=3}
Let $H$ and $L$ be closed subgroups of a compact group $G$, such that $L$ meets each coset $gH$. Show that $L/(L \cap H)$ is diffeomorphic to $G/H$. Give three examples in which $G/H$ is a sphere and $L \ne G$.
:::

::: exercise exr:gsub-sphere-groups {level=4 source=montgomerysamelson1943}
Which of the groups $SO(n)$, $SU(n)$ and $Sp(n)$ act transitively on which spheres?

1. Let them act by matrices on $\mathbb{R}^n$, $\mathbb{C}^n$ and $\mathbb{H}^n$. For which $n \ge 1$ is the action on the unit sphere transitive, and what are the stabilizers?
2. Find a transitive action of $Sp(2)$ on $S^4$, and its stabilizer. Hint: for a unit vector $v \in \mathbb{H}^2$ consider the matrix $2vv^* - I$.
3. Let a compact connected Lie group $G$ act transitively on $S^m$ with $m \ge 3$, and let $H$ be a stabilizer. Show that $H$ is connected and that $\pi_1(H) \cong \pi_1(G)$. Conclude that a torus does not act transitively on such a sphere.
:::

::: exercise exr:gsub-arcwise {level=4 source=yamabe1950}
Let $H$ be a subgroup of a Lie group $G$ such that each $h \in H$ is $c(1)$ for a smooth curve $c \colon [0, 1] \to G$ with $c(0) = e$ and values in $H$. Show that $H$ is a connected Lie subgroup of $G$. Hint: let $\mathfrak{h}$ be the set of the vectors $c'(0)$ of all such curves. Show that it is a subalgebra, and use @prop:lgp-subalgebra.
:::

::: exercise exr:gsub-cubic-orbits {level=2 compute=true}
$SL(3, \mathbb{R})$ acts on the cubic forms in $x, y, z$, a space of dimension $10$. Compute the orbit dimensions of these ten forms: $0$, $x^3$, $x^2y$, $x^3 + y^3$, $xyz$, $x(x^2 + yz)$, $y(x^2 - yz)$, $y^2z - x^3 - x^2z$, $y^2z - x^3$ and $x^3 + y^3 + z^3$. What is the largest dimension that you find, and why can it not be larger?
:::

::: exercise exr:gsub-lean {level=1 lean=true}
Prove in Lean that an open subgroup of a topological group is closed.

```lean
import Mathlib.Topology.Algebra.Group.Basic

example {G : Type*} [Group G] [TopologicalSpace G] [IsTopologicalGroup G]
    (H : Subgroup G) (h : IsOpen (H : Set G)) : IsClosed (H : Set G) := by
  sorry
```
:::

::: lean exr:gsub-lean
:::
