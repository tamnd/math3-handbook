---
title: Exercises
---

::: exercise exr:rphf-fourth-power {level=1}
Write $V^4$ as a sum in $R(S_3)$, with @eq:rphf-s3. Compare the dimensions.
:::

::: exercise exr:rphf-function-integrals {level=1}
Let $G$ be a finite group and $\lambda(h) = \sum_{g \in G} h(g)$ for $h \in K^G$. Check @eq:rphf-haar for $h = \delta_a$ with the coproduct $\Delta(\delta_a) = \sum_b \delta_b \otimes \delta_{b^{-1} a}$. For which fields is $\lambda(1) = 0$?
:::

::: exercise exr:rphf-laurent {level=1}
Let $C = K[x, x^{-1}]$ with $\Delta(x) = x \otimes x$. What is a comodule over $C$? List the comodules of dimension 2 up to isomorphism, and find $V \otimes V$ and $V^*$ for one of them.
:::

::: exercise exr:rphf-cyclic-ring {level=1}
Find the ring $R(\mathbb{Z}/3)$. Write down the matrix $N_i$ for a nontrivial irreducible representation, and find its eigenvectors with @prop:rphf-character-ring.
:::

::: exercise exr:rphf-sweedler-dual {level=2}
Let $P$ be the module of @ex:rphf-sweedler-modules and $K_-$ the line of @chk:rphf-modules. In Sweedler's algebra $S(g) = g$ and $S(x) = gx$.

1. Compute the action of $g$ and $x$ on the dual basis $e^0, e^1$ of $P^*$.
2. Show that $P^* \not\cong P$ and $P^* \cong P \otimes K_-$.
3. Find an isomorphism $P \to P^{**}$. Is the usual map $v \mapsto \hat{v}$ one?
:::

::: exercise exr:rphf-fusion-d4 {level=2}
Let $V$ be the irreducible representation of $D_4$ of dimension 2. Find the multiplicities in $V^n$ for each $n \ge 1$.
:::

::: exercise exr:rphf-subcomodule {level=2}
Let $V$ be a right comodule over $C$, and let $f \colon V \to K$ be linear.

1. Show that $\varphi_f(v) = \sum f(v_0) v_1$ is a map of comodules from $V$ to the regular comodule $C$, and that $\varepsilon \circ \varphi_f = f$.
2. Let $\dim V = n$. Show that $V$ is isomorphic to a subcomodule of $C^n$. If $V \neq 0$ has no subcomodules except 0 and $V$, show that it is isomorphic to a subcomodule of $C$.
:::

::: exercise exr:rphf-tensor-coefficients {level=2}
Let $A$ be a bialgebra, and let $C(V) \subseteq A$ be the span of the coefficients of a finite-dimensional comodule $V$. Show that $C(V)$ does not depend on the basis, that $C(V \oplus W) = C(V) + C(W)$, and that $C(V \otimes W)$ is the span of all products $ab$ with $a \in C(V)$ and $b \in C(W)$.
:::

::: exercise exr:rphf-modular {level=2}
Let $K$ have characteristic $p > 0$, let $g$ generate $\mathbb{Z}/p$, and let $t = \sum_{k = 0}^{p - 1} g^k \in K[\mathbb{Z}/p]$.

1. Show that $\varepsilon(t) = 0$, $t^2 = 0$ and $t = (g - 1)^{p - 1}$.
2. Show that each nonzero submodule of the regular module contains $t$. So the line of $t$ has no complement.
:::

::: exercise exr:rphf-z2-matrices {level=2}
Let the characteristic of $K$ be different from 2. In $K[\mathbb{Z}/2]$ put $p_0 = \frac{1}{2} (1 + g)$ and $p_1 = \frac{1}{2} (1 - g)$. Write $R = \sum_{i, j} r_{ij} \, p_i \otimes p_j$ and show that there are exactly two universal R-matrices.
:::

::: exercise exr:rphf-sweedler-r {level=3}
Let $H$ be Sweedler's algebra over a field of characteristic different from 2. Let $R_0 \in H \otimes H$ be the element @eq:rphf-super, and let $u = x \otimes gx$. For $b \in K$ put $R_b = R_0 (1 \otimes 1 + b u)$.

1. Show that $(1 \otimes x) R_0 = R_0 (g \otimes x)$ and $(x \otimes 1) R_0 = R_0 (x \otimes g)$.
2. Check @eq:rphf-r-intertwiner for $R_b$ and $a = g$, $a = x$. Why is this enough?
3. Check @eq:rphf-r-hexagons, and show that $(R_b)_{21} R_b = 1$.
:::

::: exercise exr:rphf-taft {level=3}
Let $H = H_{n, q}$ be Taft's algebra (@def:hpfm-taft) with $n \geq 2$.

1. Find a left integral, and conclude that $H$ is not semisimple.
2. Prove this again without integrals: show that $x$ acts by 0 on each simple module.
:::

::: exercise exr:rphf-faithful {level=3}
Let $V$ be a representation of a finite group $G$ on a complex space of finite dimension, such that only $1 \in G$ acts as the identity. Let its character $\chi$ take $m$ different values. Show that each irreducible representation of $G$ occurs in $V^{\otimes n}$ for some $n$ with $0 \leq n < m$.
:::

::: exercise exr:rphf-sub-hopf {level=4}
Let $G$ be a finite group, $K$ a field, and $A \subseteq K^G$ a subalgebra with $1 \in A$ and $\Delta(A) \subseteq A \otimes A$. Show that $A$ is the space of functions on a quotient group of $G$. So $\dim A$ divides $|G|$.
:::

::: exercise exr:rphf-lean {level=2 lean=true}
Define in Lean the action @eq:rphf-tensor-action of a bialgebra $A$ on $V \otimes W$ as a homomorphism of algebras. Mathlib has $\Delta$ as `Bialgebra.comulAlgHom`, the action on one module as `Algebra.lsmul`, and $f \otimes g$ as `Module.endTensorEndAlgHom`. Then show how a group-like element acts.

```lean
import Mathlib.RingTheory.Bialgebra.Basic
import Mathlib.RingTheory.Coalgebra.GroupLike
import Mathlib.RingTheory.TensorProduct.Maps
import Mathlib.Algebra.Algebra.Bilinear
open scoped TensorProduct

variable (K A V W : Type*) [Field K] [Ring A] [Bialgebra K A]
  [AddCommGroup V] [Module K V] [Module A V] [IsScalarTower K A V]
  [AddCommGroup W] [Module K W] [Module A W] [IsScalarTower K A W]

noncomputable def tensorAction : A →ₐ[K] Module.End K (V ⊗[K] W) :=
  sorry

example (g : A) (hg : IsGroupLikeElem K g) (v : V) (w : W) :
    tensorAction K A V W g (v ⊗ₜ w) = (g • v) ⊗ₜ (g • w) := by
  sorry
```
:::

## Talk about it

- Teach it: explain with the squares in @fig:rphf-d4-q8 why one table can belong to two groups, and what the flip adds.
- A group algebra and an algebra of functions are dual. For each part of a Hopf algebra, say what it does for modules and what it does for comodules.
- Project: extend the package `fusion` with the table of $S_4$. Which irreducible representations occur in $V^{\otimes 2}$ and $V^{\otimes 3}$ for the representation $V$ of dimension 3 by rotations of a cube?
