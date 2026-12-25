---
title: Exercises
---

::: exercise exr:lcor-so3-groups {level=1}
Find all connected Lie groups with a Lie algebra isomorphic to $\mathfrak{so}(3)$, up to isomorphism.
:::

::: exercise exr:lcor-spin4-kernel {level=1}
In part 2 of @thm:lcor-low-rank find all pairs $(p, q)$ that give the map $x \mapsto -x$, and all pairs that give $x \mapsto \bar pxp$ for a fixed $p$. Which pairs fix the quaternion $1$?
:::

::: exercise exr:lcor-abelian-groups {level=1}
Find the simply connected Lie group with the algebra $\mathbb{R}^n$. Then find all connected abelian Lie groups of dimension $n$ up to isomorphism, with @cor:lcor-equivalence and @lem:gexp-discrete.
:::

::: exercise exr:lcor-not-product {level=1}
Find a connected closed Lie subgroup $K$ of $SU(2) \times SU(2)$ that is not $H_1 \times H_2$ for subgroups $H_1, H_2$ of $SU(2)$. Find its Lie algebra.
:::

::: exercise exr:lcor-so3-su2 {level=2}
Show that each homomorphism of Lie groups $SO(3) \to SU(2)$ is trivial.
:::

::: exercise exr:lcor-heisenberg-groups {level=2}
Find all connected Lie groups with the Lie algebra of the Heisenberg group, up to isomorphism.
:::

::: exercise exr:lcor-derivation {level=2}
Let $x, y, z$ be the basis of the algebra $\mathfrak{n}_3$ of $\mathrm{Heis}$ with $[x, y] = z$, and let $D$ be the derivation with $Dx = x$, $Dy = -y$, $Dz = 0$. Find the automorphisms $\alpha_t$ of $\mathrm{Heis}$ with $d(\alpha_t)_e = e^{tD}$ in the coordinates of @eq:gliea-heisenberg. Then find the center of $\mathrm{Heis} \rtimes \mathbb{R}$.
:::

::: exercise exr:lcor-light-cone {level=2}
Let $SL(2, \mathbb{C})$ act on the matrices of @eq:lcor-hermitian.

1. Show that the matrices with $\det X = 0$ and $\operatorname{tr} X > 0$ are the matrices $vv^*$ with $v \in \mathbb{C}^2$, $v \ne 0$. When is $vv^* = ww^*$?
2. Describe the action of $A$ on the light lines $\mathbb{R}X$ with $\det X = 0$, $X \ne 0$, by the number $\zeta = v_1/v_2 \in \mathbb{C} \cup \{\infty\}$.
3. Show again that the kernel of $SL(2, \mathbb{C}) \to SO(1, 3)_0$ is $\{I, -I\}$.
:::

::: exercise exr:lcor-wedge {level=2}
On $\Lambda^2\mathbb{C}^4$ let $\omega \wedge \eta = B(\omega, \eta) \, e_1 \wedge e_2 \wedge e_3 \wedge e_4$.

1. Show that $B$ is symmetric and nondegenerate, and that $SL(4, \mathbb{C})$ keeps it.
2. Show that $SL(4, \mathbb{R})$ has a homomorphism with the kernel $\{I, -I\}$ onto $SO(3, 3)_0$.
:::

::: exercise exr:lcor-un-characters {level=2}
Let $n \ge 1$. Find all homomorphisms of Lie algebras $\mathfrak{u}(n) \to \mathfrak{u}(1) = i\mathbb{R}$. Prove for them, without the universal covering group, that such a map integrates to $U(n) \to U(1)$ exactly if it does on the loop $t \mapsto \operatorname{diag}(e^{2\pi it}, 1, \dots, 1)$. Which homomorphisms do you get?
:::

::: exercise exr:lcor-su2-gl2r {level=2}
Show that each continuous homomorphism $SU(2) \to GL(2, \mathbb{R})$ is trivial.
:::

::: exercise exr:lcor-center-sl2 {level=3}
Let $p \colon \widetilde G \to SL(2, \mathbb{R})$ be the universal covering. Show that the center of $\widetilde G$ is infinite cyclic and that it contains $\ker p$ with index $2$.
:::

::: exercise exr:lcor-automorphisms {level=3}
Let $G$ be a simply connected Lie group. Show that $\operatorname{Aut}(G)$ has the structure of a Lie group with the Lie algebra $\operatorname{Der}(\mathfrak{g})$ for which $(f, g) \mapsto f(g)$ is smooth.
:::

::: exercise exr:lcor-ideal-closed {level=3}
Let $G$ be a simply connected Lie group and $\mathfrak{n}$ an ideal of $\mathfrak{g}$. Show that the connected Lie subgroup with the algebra $\mathfrak{n}$ is closed and normal. Show by an example that this can fail if $G$ is only connected.
:::

::: exercise exr:lcor-heisenberg-not-matrix {level=4 source=birkhoff1936}
Let $\Gamma$ be a nontrivial discrete subgroup of the center of $\mathrm{Heis}$. Show that $\mathrm{Heis}/\Gamma$ is not isomorphic to a subgroup of $GL(n, \mathbb{C})$ for any $n$, although $\mathrm{Heis}$ is a group of matrices.
:::

::: exercise exr:lcor-solvable-subgroups {level=4 source=witte2001}
Let $G$ be a simply connected Lie group whose algebra is solvable. Show that each connected Lie subgroup of $G$ is closed and simply connected.
:::

::: exercise exr:lcor-ten-paths {level=2 compute=true}
Let $D = \operatorname{diag}(3, \frac13)$ and $\gamma_j(t) = R(2\pi jt) \, D R(-2\pi j^2t)D^{-1}$ for $0 \le t \le 1$. Compute the winding numbers of $\gamma_1, \dots, \gamma_{10}$ with @alg:lcor-winding. Explain the result. What does the algorithm give for $\gamma_{10}$ with $100$ equal steps, and why?
:::

::: exercise exr:lcor-lean-kernel {level=2 lean=true}
Prove in Lean: a unit quaternion $q$ with $qx\bar q = x$ for all quaternions $x$ is $1$ or $-1$.

```lean
import Mathlib.Algebra.Quaternion
import Mathlib.Basic.Real.Basic

open Quaternion

theorem kernel_conj (q : ℍ[ℝ]) (hq : normSq q = 1)
    (h : ∀ x : ℍ[ℝ], q * x * star q = x) : q = 1 ∨ q = -1 := by
  sorry
```
:::

::: lean exr:lcor-lean-kernel
:::
