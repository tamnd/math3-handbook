---
title: Exercises
---

::: exercise exr:hadj-z6-z4 {level=1}
1. Find $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}/6, \mathbb{Z}/4)$ and list its maps.
2. Find the order of $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}/12, \mathbb{Z}/18)$ and a map that generates it.
3. Give a generator of $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}/6, \mathbb{Q}/\mathbb{Z})$.
:::

::: exercise exr:hadj-q-q {level=1}
1. Show that each additive map $f: \mathbb{Q} \to \mathbb{Q}$ is $x \mapsto qx$ with $q = f(1)$, so that $\operatorname{End}_{\mathbb{Z}}(\mathbb{Q}) \cong \mathbb{Q}$ as rings.
2. Show that $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}/n, \mathbb{Q}) = 0$ for $n \geq 1$, but $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Q}, \mathbb{Q}/\mathbb{Z}) \neq 0$.
:::

::: exercise exr:hadj-dual-z3 {level=1}
Let $A = \mathbb{Z}^2 \oplus \mathbb{Z}/3$.

1. Give a basis of $A^*$, and find $\operatorname{Hom}_{\mathbb{Z}}(A, \mathbb{Q}/\mathbb{Z})$. Which of the two groups sees the summand $\mathbb{Z}/3$?
2. Find the order of $\operatorname{Hom}_{\mathbb{Z}}(A, \mathbb{Z}/3)$ and of $\operatorname{Hom}_{\mathbb{Z}}(A, \mathbb{Z}/2)$.
:::

::: exercise exr:hadj-end-zn {level=2}
1. Show that $\operatorname{End}_{\mathbb{Z}}(\mathbb{Z}/n \oplus \mathbb{Z}/n) \cong M_2(\mathbb{Z}/n)$ as rings.
2. Find the number of automorphisms of $\mathbb{Z}/2 \oplus \mathbb{Z}/2$ and of $\mathbb{Z}/4 \oplus \mathbb{Z}/4$.
:::

::: exercise exr:hadj-diag-112 {level=2}
Let $A = \operatorname{diag}(1, 1, 2)$ over a field $k$.

1. Find the invariant factors of $A$, and the dimension of the space of matrices that commute with $A$, by @eq:hadj-commutant.
2. Describe these matrices directly, and check the dimension.
3. Which of them are polynomials in $A$?
:::

::: exercise exr:hadj-nilpotent {level=2}
Let $A$ be nilpotent with Jordan blocks of sizes $p_1 \geq \dots \geq p_s$.

1. Prove that the matrices that commute with $A$ form a space of dimension $\sum_{i, j} \min(p_i, p_j)$.
2. Let $q_l$ be the number of $i$ with $p_i \geq l$. Show that this dimension is $\sum_l q_l^2$.
3. Find the dimension for the blocks $(3, 2, 1)$ in both ways.
:::

::: exercise exr:hadj-compute {level=2 compute=true}
Use `EliminationDim` and `GcdDim` of `examples/A6/hom`, or a program of your own that follows @alg:hadj-commutant-dimension.

1. Show that the commutant of a $6 \times 6$ matrix whose characteristic polynomial has $6$ distinct roots has dimension $6$. Check this on random integer matrices.
2. Let $J = J_2(1) \oplus J_1(1) \oplus J_2(2) \oplus J_1(2)$, and let $A = PJP^{-1}$ for an integer matrix $P$ of determinant $1$ of your choice. Find the dimension of the commutant of $A$ in both ways.
3. For $A$ as in part 2 and $B = \operatorname{diag}(1, 1, 1, 2, 2, 2)$, find $\dim \{X : XA = BX\}$ in both ways.
:::

::: exercise exr:hadj-lean {level=2 lean=true}
In Mathlib, `TensorProduct.lift.equiv σ M N P` is the isomorphism between the bilinear maps `M →ₗ[R] N →ₗ[R] P` and the linear maps `M ⊗[R] N →ₗ[R] P`, for a ring homomorphism `σ`. Its value on `m ⊗ₜ n` is given by `TensorProduct.lift.equiv_apply`. Prove that the linear maps out of $M \otimes_R N$ are the bilinear maps, and that the map that $f$ gives sends $m \otimes n$ to $f(m)(n)$.

```lean
open scoped TensorProduct

example (R M N P : Type*) [CommRing R] [AddCommGroup M] [AddCommGroup N] [AddCommGroup P]
    [Module R M] [Module R N] [Module R P] :
    (M →ₗ[R] N →ₗ[R] P) ≃ₗ[R] (M ⊗[R] N →ₗ[R] P) :=
  sorry

example (R M N P : Type*) [CommRing R] [AddCommGroup M] [AddCommGroup N] [AddCommGroup P]
    [Module R M] [Module R N] [Module R P] (f : M →ₗ[R] N →ₗ[R] P) (m : M) (n : N) :
    TensorProduct.lift.equiv (RingHom.id R) M N P f (m ⊗ₜ n) = f m n :=
  sorry
```
:::

::: exercise exr:hadj-finite-rank {level=3}
Let $V$ and $W$ be vector spaces over a field $k$, of any dimension.

1. Show that $\theta: V^* \otimes W \to \operatorname{Hom}(V, W)$ of @thm:hadj-dual-tensor is one to one, and that its image is the set of maps of finite rank.
2. Show that $\theta$ is onto exactly when $V$ or $W$ has finite dimension.
:::

::: exercise exr:hadj-right-adjunction {level=3}
Let $M$ be a right $R$-module, $N$ an $(R, S)$-bimodule and $P$ a right $S$-module (@def:lmod-right-module).

1. Show that $\operatorname{Hom}_S(N, P)$ is a right $R$-module with $(gr)(n) = g(rn)$.
2. Show that $f \mapsto \bigl(m \mapsto (n \mapsto f(m \otimes n))\bigr)$ is an isomorphism $\operatorname{Hom}_S(M \otimes_R N, P) \cong \operatorname{Hom}_R(M, \operatorname{Hom}_S(N, P))$.
3. Deduce that $- \otimes_R N$ turns exact sequences $M' \to M \to M'' \to 0$ of right $R$-modules into exact sequences, and keeps direct sums.
:::

::: exercise exr:hadj-pontryagin {level=3}
For a finite abelian group $A$, put $\widehat{A} = \operatorname{Hom}_{\mathbb{Z}}(A, \mathbb{Q}/\mathbb{Z})$.

1. Show that $\widehat{A} \cong A$.
2. Show that for each $a \neq 0$ in $A$ there is $\chi \in \widehat{A}$ with $\chi(a) \neq 0$.
3. Show that $\mathrm{ev}: A \to \widehat{\widehat{A}}$, $\mathrm{ev}(a)(\chi) = \chi(a)$, is an isomorphism. For a homomorphism $f: A \to B$, let $\widehat{f}: \widehat{B} \to \widehat{A}$ be $\chi \mapsto \chi f$. Show that $\mathrm{ev}_B(f(a)) = \mathrm{ev}_A(a)\, \widehat{f}$, as in part 1 of @prop:hadj-double-dual.
:::

::: exercise exr:hadj-frobenius1910 {level=4 source=frobenius1910}
Frobenius counted the matrices that commute with a given matrix [@frobenius1910]. Let $A$ be an $n \times n$ matrix over a field $k$, with invariant factors $d_1 \mid \dots \mid d_s$.

1. Show that the commutant of $A$ has dimension $n$ exactly when $s = 1$.
2. Let $k$ be algebraically closed, and for each eigenvalue $\lambda$ let $A$ have Jordan blocks of sizes $p_1(\lambda), p_2(\lambda), \dots$. Show that the commutant has dimension $\sum_{\lambda} \sum_{i, j} \min\bigl(p_i(\lambda), p_j(\lambda)\bigr)$.
3. Let $Y$ commute with every matrix that commutes with $A$. Show that $Y$ is a polynomial in $A$.
:::

::: exercise exr:hadj-kan1958 {level=4 source=kan1958}
Kan showed that a left adjoint is unique up to isomorphism [@kan1958]. This exercise proves it for the adjunction of @thm:hadj-adjunction.

1. Let $X$ and $Y$ be left $S$-modules, and let $\beta_P: \operatorname{Hom}_S(X, P) \to \operatorname{Hom}_S(Y, P)$ be bijections, one for each left $S$-module $P$, with $\beta_{P'}(vf) = v\,\beta_P(f)$ for each $v: P \to P'$. Show that $\beta_P = u^*$ for $u = \beta_X(1_X)$, and that $u: Y \to X$ is an isomorphism.
2. Let $M$ be an $(S, R)$-bimodule and $N$ a left $R$-module. Let $T$ be a left $S$-module with bijections $\alpha_P: \operatorname{Hom}_S(T, P) \to \operatorname{Hom}_R(N, \operatorname{Hom}_S(M, P))$ such that $\alpha_{P'}(vf) = v_*\, \alpha_P(f)$. Show that $T \cong M \otimes_R N$.
:::
