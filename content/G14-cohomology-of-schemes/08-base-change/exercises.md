---
title: Exercises
---

In these exercises $k$ is a field, and $h^i(y)$ is the dimension of the cohomology of a fibre as in @eq:cohb-numbers.

::: exercise exr:cohb-sum {level=1}
Let $A$ be a Noetherian ring and $a, b \in \mathbb{Z}$. Find a complex $K^\bullet$ as in @thm:cohb-complex for $\mathcal{O}(a) \oplus \mathcal{O}(b)$ on $\mathbb{P}^1_A$, and its matrix $d^0$. For which $a, b$ are both $K^0$ and $K^1$ nonzero?
:::

::: exercise exr:cohb-constant {level=1}
Let $X_0$ be a proper scheme over $k$, $\mathcal{F}_0$ a coherent sheaf on $X_0$ and $Y$ a locally Noetherian scheme over $k$. Let $f : X_0 \times_k Y \to Y$ be the projection and $\mathcal{F}$ the pullback of $\mathcal{F}_0$. Find $R^if_\ast\mathcal{F}$ and the numbers $h^i(y)$.
:::

::: exercise exr:cohb-plane-normal {level=1}
Let $C \subset \mathbb{P}^2_k$ be a plane curve of degree $d$, not necessarily smooth. Find $\mathcal{N}_{C/\mathbb{P}^2}$ and $h^0(\mathcal{N}_{C/\mathbb{P}^2})$, and compare with the number of parameters of plane curves of degree $d$.
:::

::: exercise exr:cohb-projective-rigid {level=1}
Compute $h^i(\mathbb{P}^n_k, \mathcal{T}_{\mathbb{P}^n})$ for $n \geq 1$ and all $i$. What does the result say about deformations of $\mathbb{P}^n$?
:::

::: exercise exr:cohb-stein-finite {level=1}
Let $Y$ be a locally Noetherian scheme, $g : Z \to Y$ a finite morphism and $r \geq 1$. Find the Stein factorization of $\mathbb{P}^r_Z \to Z \to Y$.
:::

::: exercise exr:cohb-double-covers {level=2}
Let $k$ be algebraically closed of characteristic $\neq 2$, and let $C$ be the double cover $w^2 = q(t)$ of $\mathbb{P}^1$ as in @ex:cech-double-cover, for $g = 2$ and a polynomial $q$ of degree $5$ without multiple roots. Then $C$ is a smooth curve. It has one point $\infty$ over $t = \infty$. There $t$ has a pole of order $2$ and $w$ a pole of order $5$.

1. Find bases of $H^0(C, \mathcal{O}_C(m\infty))$ for $0 \leq m \leq 5$.
2. Show that $h^0(C, \mathcal{O}_C(Q + \infty))$ is $2$ for $Q = \infty$ and $1$ for every other closed point $Q$.
3. The sheaves $\mathcal{O}_C(Q + \infty)$ are the fibres of a line bundle on $C \times C$. What are $\chi$ and $h^1$ in this family?
:::

::: exercise exr:cohb-not-flat {level=2}
Let $b : X \to \mathbb{A}^2_k$ be the blow-up of the origin, with the line bundles $\mathcal{O}(m)$ of $X = \operatorname{Proj} \bigoplus_n (x, y)^n$. Compute $h^0(y)$ and $h^1(y)$ of $\mathcal{O}(m)$ for all $y \in \mathbb{A}^2_k$ and $m \in \mathbb{Z}$. For which $m$ is $h^0$ not semicontinuous? Which hypothesis of @thm:cohb-semicontinuity fails?
:::

::: exercise exr:cohb-plane-family {level=2}
Let $A$ be a Noetherian ring, $d \geq 1$, and let $F \in A[x, y, z]$ be homogeneous of degree $d$, such that its coefficients generate the ideal $A$. Let $X = V_+(F) \subset \mathbb{P}^2_A$. Show that $X$ is flat over $A$. Show that $H^1(X, \mathcal{O}_X)$ is a free $A$-module, give a basis, and show that it commutes with every base change.
:::

::: exercise exr:cohb-projective-fibres {level=2}
Let $Y$ be a locally Noetherian scheme, $\mathcal{E}$ a locally free sheaf of rank $r \geq 2$ and $\pi : \mathbb{P}(\mathcal{E}) \to Y$. Use only the cohomology of projective spaces over fields and Section 8.4 to show that $\operatorname{Sym}^m\mathcal{E} \to \pi_\ast\mathcal{O}(m)$ is an isomorphism for $m \geq 0$.
:::

::: exercise exr:cohb-curve-line {level=2}
Let $C$ be a smooth integral projective curve over $k$, with the projections $p : C \times_k \mathbb{P}^1_k \to C$ and $q$ to $\mathbb{P}^1_k$. Show that each line bundle on $C \times_k \mathbb{P}^1_k$ is $p^\ast\mathcal{M} \otimes q^\ast\mathcal{O}(m)$ with unique $\mathcal{M} \in \operatorname{Pic} C$ and $m$, and find its $h^0$. Which $\mathcal{M}$ and $m$ belong to the diagonal for $C = \mathbb{P}^1_k$, and to the graph of a morphism $\varphi : C \to \mathbb{P}^1_k$?
:::

::: exercise exr:cohb-conic {level=2}
Let $C \subset \mathbb{P}^3_k$ be a conic in a plane, $C = V_+(l, q)$ with a linear form $l$ and a quadratic form $q$ that is not a multiple of $l$. Show $\mathcal{N}_{C/\mathbb{P}^3} \cong \mathcal{O}_C(1) \oplus \mathcal{O}_C(2)$ and $h^0(\mathcal{N}_{C/\mathbb{P}^3}) = 8$. Count the parameters of the conics in space.
:::

::: exercise exr:cohb-quartic-surface {level=2}
Let $X \subset \mathbb{P}^3_k$ be a smooth quartic surface. Show $h^0(\mathcal{N}_{X/\mathbb{P}^3}) = 34$. The sequence $0 \to \mathcal{T}_X \to \mathcal{T}_{\mathbb{P}^3}|_X \to \mathcal{N}_{X/\mathbb{P}^3} \to 0$ gives a map $H^0(\mathcal{N}_{X/\mathbb{P}^3}) \to H^1(X, \mathcal{T}_X)$. Show that its image has the dimension $19 + h^0(\mathcal{T}_X)$, and that its cokernel has dimension at most $1$. What does the map mean for deformations?
:::

::: exercise exr:cohb-torsion {level=2 compute=true}
Let $E$ be the cubic $y^2z = x^3 - xz^2$ over $\mathbb{F}_7$ with the point $O = (0 : 1 : 0)$. Write a program that finds all points $P \in E(\mathbb{F}_7)$ and computes $h^0$ of $\mathcal{O}_E(nP - nO)$ for $n = 1, 2, 3, 4$ by linear algebra. Explain the result by the group law. Show first that these sections are the functions in $H^0(E, \mathcal{O}_E(nO))$ that vanish to order at least $n$ at $-P$, for $P \neq O$.
:::

::: exercise exr:cohb-complex-flat {level=3}
Let $A$ be a Noetherian ring and $M$ a finitely generated $A$-module, as a sheaf $\mathcal{F}$ on $X = \operatorname{Spec} A$.

1. Let $A = k[t]$ and $M = k[t]/(t)$. Show that no bounded complex of finitely generated projective modules satisfies @eq:cohb-universal for all $A \to B$.
2. Let $A$ and $M$ be arbitrary. Suppose that a bounded complex $K^\bullet$ of finitely generated projective $A$-modules satisfies @eq:cohb-universal for all $i \in \mathbb{Z}$ and all $A \to B$, where also negative degrees are allowed. Show that $M$ is flat.
:::

::: exercise exr:cohb-node {level=3}
Let $\operatorname{char} k \neq 2$, let $C$ be the affine curve $y^2 = x^2(x + 1)$ with the node $p = (0, 0)$, and let $\nu : \mathbb{A}^1_k \to C$, $s \mapsto (s^2 - 1, s(s^2 - 1))$, be its normalization.

1. Find the fibre $\nu^{-1}(p)$ and a polynomial $e_2(s)$ that is an idempotent modulo $(s^2 - 1)^2$ and separates the two points.
2. Which hypothesis of @thm:cohb-connected fails? Why does $e_2$ not come from the completion of $\mathcal{O}_{C,p}$?
3. For the cusp $y^2 = x^3$ and $s \mapsto (s^2, s^3)$ show that all fibres are geometrically connected, but $\mathcal{O} \to \nu_\ast\mathcal{O}$ is no isomorphism.
:::

::: exercise exr:cohb-birational {level=3}
Let $Y$ be a normal integral Noetherian scheme, $X$ an integral scheme, and let $f : X \to Y$ be quasi-projective with finite fibres. Suppose that $f$ maps the generic point to the generic point and that $K(Y) \to K(X)$ is an isomorphism. Show that $f$ is an open immersion. In particular $f$ is an isomorphism if it is finite.
:::

::: exercise exr:cohb-reduced-fibres {level=3}
Let $Y$ be a locally Noetherian scheme and $f : X \to Y$ a proper flat morphism whose fibres are nonempty, geometrically connected and geometrically reduced.

1. Show $h^0(X_y, \mathcal{O}_{X_y}) = 1$ for all $y \in Y$.
2. Show that $\mathcal{O}_Y \to f_\ast\mathcal{O}_X$ is an isomorphism, and that this stays true after each base change.
3. Show by an example that part 1 fails if only one fibre is not reduced.
:::

::: exercise exr:cohb-obstructed {level=4}
Let $Z \subset \mathbb{P}^3_k$ be the subscheme with the ideal $I = (xy, xz, yz, z^2)$ in $k[w, x, y, z]$. It is the limit of the pairs of skew lines in Section 8.8.

1. Show that $xy \mapsto -wz$, $xz \mapsto -wx$, $yz \mapsto 0$, $z^2 \mapsto -wz$ defines a global section of $\mathcal{N}_{Z/\mathbb{P}^3}$.
2. Show that the corresponding family over $k[t]/(t^2)$ is not the restriction of a flat family of closed subschemes over $k[t]/(t^3)$.
3. Show that this section is the sum of two sections that come from flat families over $\mathbb{A}^1_k$. The general member of one is a pair of skew lines, and that of the other one is a conic and a point outside of its plane.
4. Compute $h^0(\mathcal{N}_{Z/\mathbb{P}^3})$, and compare it with the number of parameters of both kinds of schemes.
:::

::: exercise exr:cohb-lean {level=2 lean=true}
Prove in Lean 4 the algebraic core of semicontinuity on a line: for a matrix over $k[t]$ the rank of the values at $t = 0$ is at most the rank over $k(t)$. The first statement helps.

```lean
import Mathlib.LinearAlgebra.Matrix.Rank
import Mathlib.FieldTheory.RatFunc.Basic

open Polynomial

variable {k : Type*} [Field k] {m n : Type*}

theorem linearIndependent_of_eval_zero {ι : Type*} [Fintype ι] (v : ι → m → k[X])
    (h : LinearIndependent k fun i a => (v i a).eval 0) : LinearIndependent k[X] v := by
  sorry

theorem rank_eval_zero_le [Fintype m] [Fintype n] (M : Matrix m n k[X]) :
    (M.map (eval 0)).rank ≤ (M.map (algebraMap k[X] (RatFunc k))).rank := by
  sorry
```
:::

## Talk about it

1. A section over a fibre can fail to extend to a neighbourhood. Which results of this chapter guarantee that it extends, and what do they ask for?
2. The groups $H^0$, $H^1$ and $H^2$ of one sheaf count automorphisms, deformations and obstructions. Compare this with extensions of modules or of groups.
3. Which results need a flat family, which need a reduced base, and which need neither?

Project: extend the program with extensions of $\mathcal{O}(b)$ by $\mathcal{O}(a)$ whose class depends on two parameters. Draw the curves in the plane of the parameters where $h^0$ jumps, and find the bundles with the largest jump.
