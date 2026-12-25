---
title: Exercises
---

::: exercise exr:ccls-su6 {level=1}
List the connected Lie groups with the Lie algebra $\mathfrak{su}(6)$, with their centers and fundamental groups.
:::

::: exercise exr:ccls-so3-u1 {level=1}
Draw $X_*(T)$ and the coroots of $SO(3) \times U(1)$, and find $\pi_1$.
:::

::: exercise exr:ccls-spin-centers {level=1}
Find the centers of $\mathrm{Spin}(5)$, $\mathrm{Spin}(6)$ and $\mathrm{Spin}(7)$.
:::

::: exercise exr:ccls-octonion-product {level=1}
Compute $(1 + e_1)(e_2 + e_4)$ with @fig:ccls-fano, and check the norm.
:::

::: exercise exr:ccls-u3-dual {level=2}
Write down the root datum of $U(3)$, and show that it is isomorphic to its dual. Check @prop:ccls-dual-invariants for it.
:::

::: exercise exr:ccls-psu3-dual {level=2}
Show that the root data of $SU(3)$ and $PSU(3) = SU(3)/Z(SU(3))$ are dual to each other.
:::

::: exercise exr:ccls-small {level=2}
Find all compact connected Lie groups of dimension at most $6$, and all simple ones of dimension at most $8$.
:::

::: exercise exr:ccls-su2-cubed {level=2}
Find, up to isomorphism, the quotients of $SU(2)^3$ by a subgroup that one central element generates.
:::

::: exercise exr:ccls-outer-sun {level=2}
Let $n \ge 3$. Show that $\operatorname{Aut}(SU(n))/\operatorname{Inn}(SU(n))$ has the order $2$, and that complex conjugation is not inner. What changes for $n = 2$?
:::

::: exercise exr:ccls-not-a-group {level=2}
Show that the unit octonions are closed under the product and have inverses, but are not a group. Show that no Lie group is homeomorphic to $S^7$.
:::

::: exercise exr:ccls-spin7-s7 {level=2}
For $u \in S^6$ let $L_u$ be the map $x \mapsto ux$ on $\mathbb{O}$. Let $H$ be the group that the products $L_uL_v$ generate. Show:

1. $L_uL_wL_u^{-1} = -L_{r_uw}$, where $r_u$ is the reflection of $\mathbb{R}^7$ with $r_uu = -u$. A map in $O(8)$ that commutes with all $L_w$ is $\pm1$.
2. $H \cong \mathrm{Spin}(7)$, and the subgroup of $H$ that fixes $1$ is $G_2$. So $\mathrm{Spin}(7)/G_2$ is diffeomorphic to $S^7$.
:::

::: exercise exr:ccls-trivial-center {level=2}
Show that a compact connected Lie group with the center $\{e\}$ is a product of simple compact Lie groups.
:::

::: exercise exr:ccls-weights {level=3}
Let $G$ be compact, connected and semisimple. Show that $G$ is simply connected exactly if each dominant weight in $P$ is the highest weight of an irreducible representation of $G$.
:::

::: exercise exr:ccls-aut-group {level=3}
Let $G$ be compact, connected and semisimple. Show that $\operatorname{Aut}(G)$ is a compact Lie group with finitely many components, and that its identity component is $G/Z(G)$. Is this true for a torus?
:::

::: exercise exr:ccls-commuting {level=4 source=borel1961}
Let $G$ be compact and simply connected, and let $x, y \in G$ commute. Show that $Z_G(x)$ is connected, and that some maximal torus contains $x$ and $y$. Is this true in $SO(3)$?
:::

::: exercise exr:ccls-triality {level=4 source=baez2002}
Show that $\mathrm{Spin}(8)$ has an automorphism of order $3$ whose fixed points form a group isomorphic to $G_2$.
:::

::: exercise exr:ccls-lattices {level=2 compute=true}
Compute $\pi_1$ and the center for each lattice between $\mathbb{Z}\Phi$ and $P$ for the types $A_5$, $D_4$ and $D_5$.
:::

::: exercise exr:ccls-lean {level=2 lean=true}
Show that the norm of quaternions is multiplicative. Conclude that a product of two sums of four squares of integers is such a sum. Prove the first statement in Lean.

```lean
import Mathlib.Algebra.Quaternion
import Mathlib.Basic.Real.Basic

open Quaternion

example (a b : ℍ[ℝ]) : normSq (a * b) = normSq a * normSq b := by
  sorry
```
:::

::: lean exr:ccls-lean
:::
