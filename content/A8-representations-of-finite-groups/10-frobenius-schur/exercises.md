---
title: Exercises
---

::: exercise exr:fsi-cyclic-three {level=1}
Compute $\nu(\chi)$ for the three characters of $C_3$ from @def:fsi-indicator, and give the type of each.
:::

::: exercise exr:fsi-s4-involutions {level=1}
Show that $S_4$ has $10$ elements $\sigma$ with $\sigma^2 = 1$, and compare with $\sum_\lambda f^\lambda$ and with the degrees of $S_4$.
:::

::: exercise exr:fsi-s3-plane {level=1}
Find the type of the character of degree $2$ of $S_3$ with $\nu$, and again with the symmetries of a triangle.
:::

::: exercise exr:fsi-a4-three {level=1}
Show that the character $\psi$ of degree $3$ of $A_4$ has real type, with $\nu(\psi)$ and again with the rotations of a regular tetrahedron.
:::

::: exercise exr:fsi-self-dual-matrices {level=2}
Let $\rho$ be a matrix representation with the dual $\rho^*(g) = \rho(g^{-1})^{\mathsf T}$. Show that $M$ is the matrix of an invariant form exactly when $M\rho(g) = \rho^*(g)M$ for all $g$. Deduce that parts 2 and 3 of @prop:fsi-self-dual are equivalent.
:::

::: exercise exr:fsi-form-matrices {level=2}
Let $M$ be the invertible matrix of an invariant form of an irreducible matrix representation $\rho$. Show that $M^{-1}M^{\mathsf T}$ commutes with every $\rho(g)$, and deduce $M^{\mathsf T} = \pm M$ (@prop:fsi-form-type).
:::

::: exercise exr:fsi-odd-squares {level=2}
Let $|G|$ be odd. Show that $x \mapsto x^2$ is a bijection of $G$, so that $\nu(\chi) = \langle \chi, 1 \rangle$, and deduce @cor:fsi-odd-order again.
:::

::: exercise exr:fsi-q8-alternating {level=2}
For $\psi$ of $Q_8$, compute $\nu(\psi) = -1$ element by element. Then solve $\sigma(g)^{\mathsf T} M \sigma(g) = M$ for $g = i, j$, and show that every invariant form is a multiple of $\delta$.
:::

::: exercise exr:fsi-a5 {level=2}
Show with @thm:ctab-a5 that all five characters of $A_5$ have $\nu = 1$. Deduce the number of elements of order $2$ in $A_5$, and check it by cycle types.
:::

::: exercise exr:fsi-young-real {level=2}
Show without Chapter 9 that each $\chi^\lambda$ has real type. Use the real span $W$ of the tabloids of shape $\lambda$, @prop:symr-triangular and @cor:symr-rational.
:::

::: exercise exr:fsi-every-table {level=2 compute=true}
Compute $\nu$ for each row of the table of each group of the book, and check @thm:fsi-square-roots at each class. Which groups have a row of quaternionic type? Explain the one of $\mathrm{SL}_2(\mathbb{F}_3)$ with $r(1)$.
:::

::: exercise exr:fsi-lean-quaternion {level=2 lean=true}
In Mathlib, `QuaternionGroup 2` is $Q_8$, with the elements `a i` and `xa i` for `i : ZMod 4`. Here `a 2` is $-1$, and the `xa i` are $\pm j$, $\pm k$. Show that each `xa i` has order $4$ and square $-1$.

```lean
import Mathlib.GroupTheory.SpecificGroups.Quaternion

open QuaternionGroup

example (i : ZMod (2 * 2)) :
    orderOf (xa (n := 2) i) = 4 ∧ xa (n := 2) i ^ 2 = a 2 := by
  sorry
```
:::

::: lean exr:fsi-lean-quaternion
:::

::: exercise exr:fsi-indicator-trace {level=3}
Show that $T \mapsto A^{\mathsf T} T A$ has the trace $\operatorname{tr}(A)^2$ on all $n \times n$ matrices and $\frac{1}{2}(\operatorname{tr}(A)^2 + \operatorname{tr}(A^2))$ on the symmetric ones. Average over $A = \rho(g)$ to prove @thm:fsi-indicator again.
:::

::: exercise exr:fsi-roots-center {level=3}
Show that $z = \sum_{x \in G} x^2$ is central in $\mathbb{C}[G]$ and acts on an irreducible representation with the character $\chi$ as $|G|\nu(\chi)/\chi(1)$. Write $z$ with the $e_\chi$ to prove @thm:fsi-square-roots again.
:::

::: exercise exr:fsi-real-count-trace {level=3}
Prove @prop:fsi-real-count with the trace of $Tf(g) = f(g^{-1})$ on class functions, in two bases.
:::

::: exercise exr:fsi-quaternionic-even {level=3}
Let $V$ be irreducible of quaternionic type and degree $n$.

1. Show that $n$ is even, with $\mathbb{H}$ and again with A2, @thm:form-symplectic-basis.
2. Let $V_{\mathbb{R}}$ be $V$ as a real representation. Show that $\operatorname{End}_{\mathbb{R}G}(V_{\mathbb{R}}) \cong \mathbb{H}$ and that $V_{\mathbb{R}}$ is simple.
:::

::: exercise exr:fsi-frobenius-schur1906 {level=4 source=frobeniusschur1906}
Frobenius and Schur proved that a finite group of matrices that keeps a nondegenerate symmetric form is equivalent to a group of real matrices. Let $G$ be a finite group of unitary matrices with $g^{\mathsf T}Sg = S$, where $S$ is symmetric and invertible.

1. Show that $H = \overline{S}S$ is Hermitian and positive definite, that it commutes with $G$, and that $S H = \overline{H} S$.
2. Show that $S_1 = SH^{-1/2}$ is symmetric, is kept by $G$, and satisfies $\overline{S_1}S_1 = I$.
3. Show that a symmetric unitary matrix is $W^{\mathsf T}W$ for a unitary $W$.
4. With $S_1 = W^{\mathsf T}W$, show that the matrices $WgW^{-1}$ are real.
:::

::: exercise exr:fsi-schur-index-q8 {level=4 source=isaacs1976}
Let $\psi$ be the character of degree $2$ of $Q_8$, and $F \subseteq \mathbb{C}$ a field.

1. If $a^2 + b^2 = -1$ in $F$, find matrices over $F$ for $i$ and $j$ that give $\psi$.
2. Deduce $m_F(\psi) = 1$ for $F = \mathbb{Q}(i)$ and $F = \mathbb{Q}(\sqrt{-2})$.
3. Show that $m_F(\psi) = 2$ for $F \subseteq \mathbb{R}$.
:::
