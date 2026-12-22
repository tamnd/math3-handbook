---
title: Exercises
---

All modules are over $\mathfrak{sl}_2(\mathbb{C})$ and of finite dimension, unless the exercise says otherwise.

::: exercise exr:sltw-v3-matrices {level=1}
Write down the matrices of $e$, $h$ and $f$ on $V(3)$ in the standard basis. Check $[e, f] = h$ with them.
:::

::: exercise exr:sltw-weights-of-tensor {level=1}
Find the weights of $V(2) \otimes V(1)$ with their multiplicities. Which irreducible modules occur in it?
:::

::: exercise exr:sltw-adjoint {level=1}
Start from the primitive vector $v_0 = e$ of the adjoint module of $\mathfrak{sl}_2$. Compute $v_1$ and $v_2$ as in @thm:sltw-classification, and give an isomorphism from $V(2)$ to the adjoint module.
:::

::: exercise exr:sltw-read-multiplicities {level=1}
A module has the multiplicities $n_0 = 3$, $n_1 = 2$, $n_2 = 2$, $n_3 = 2$, $n_4 = 1$, and $n_\lambda = 0$ for $\lambda \ge 5$. Find its summands and its dimension.
:::

::: exercise exr:sltw-commutation {level=2}
This exercise mirrors @lem:sltw-commutation.

1. Prove $[h, e^k] = 2ke^k$ and $[f, e^k] = -ke^{k-1}(h + k - 1)$ for $k \ge 1$, on every module, by moving $f$ past one factor $e$ at a time.
2. Let $v$ be a primitive vector of weight $\lambda$. Find the scalar $s$ with $e^kf^kv = sv$.
:::

::: exercise exr:sltw-c-scalar {level=2}
Prove @prop:sltw-c-scalar without Schur's lemma: compute $cv_i$ for each vector of the standard basis from @eq:sltw-action. Then find the trace of $c$ on $V(m)$.
:::

::: exercise exr:sltw-count {level=2}
Let $V$ be a module. Give a second proof of @cor:sltw-count that counts primitive vectors.

1. Show that the number of irreducible summands of $V$ is $\dim \ker e$.
2. Show that $e : V_\lambda \to V_{\lambda+2}$ is surjective for every integer $\lambda \ge -1$.
3. Deduce that $\dim \ker e = \dim V_0 + \dim V_1$.
:::

::: exercise exr:sltw-square-of-v2 {level=2}
1. Show that $S^2V(2) \cong V(4) \oplus V(0)$ and $\Lambda^2V(2) \cong V(2)$.
2. Find a primitive vector of weight $0$ in $S^2V(2)$. Where have you seen this expression, if $v_0, v_1, v_2$ are read as the coefficients of a quadratic polynomial?
:::

::: exercise exr:sltw-sl3 {level=2}
Prove @prop:sltw-sl3-restrictions again, without Section 2.7.

1. Let $u_1, \dots, u_r$ be linearly independent primitive vectors in a module $V$. Show that the sum of the submodules that they generate is direct.
2. Find linearly independent primitive vectors in $\mathfrak{sl}_3$ for the two triples, and add the dimensions.
:::

::: exercise exr:sltw-dual {level=2}
Let $\varphi_0, \dots, \varphi_m$ be the dual basis of the standard basis of $V(m)$. Compute $e$, $h$ and $f$ on the $\varphi_i$ in $V(m)^*$. Then find an isomorphism $V(m) \to V(m)^*$.
:::

::: exercise exr:sltw-triple-product {level=2 compute=true}
Use @alg:sltw-decompose to split $V(4) \otimes V(3) \otimes V(2)$ into irreducible modules. Check the dimension, and check the count with @cor:sltw-count.
:::

::: exercise exr:sltw-lean {level=2 lean=true}
In Mathlib, `IsSl2Triple h e f` is an sl2-triple, and `t.HasPrimitiveVectorWith v μ` says that $v$ is a primitive vector of weight $\mu$. Prove that $\mu$ is a natural number.

```lean
import Mathlib.Algebra.Lie.Sl2

example (K L V : Type*) [Field K] [CharZero K] [LieRing L] [LieAlgebra K L]
    [AddCommGroup V] [Module K V] [LieRingModule L V] [LieModule K L V]
    [FiniteDimensional K V] {h e f : L} (t : IsSl2Triple h e f) (v : V) (μ : K)
    (P : t.HasPrimitiveVectorWith v μ) : ∃ n : ℕ, μ = n := by
  sorry
```
:::

::: exercise exr:sltw-clebsch-gordan-vectors {level=3}
Prove @thm:sltw-clebsch-gordan again, by primitive vectors and without Section 2.7. Let $m \ge n \ge 0$, and let $v_i$ and $w_j$ be the standard bases.

1. For $0 \le s \le n$, find all $u_s = \sum_{i=0}^{s} c_i\, v_i \otimes w_{s-i}$ with $eu_s = 0$.
2. Show that $u_0, \dots, u_n$ generate submodules whose sum is direct and is all of $V(m) \otimes V(n)$.
3. Write out $u_1$ for $V(3) \otimes V(2)$.
:::

::: exercise exr:sltw-second-proof {level=3}
Prove @prop:sltw-complete-reducibility by the method that Chapter 5 uses. Let $W$ be a submodule of $V$.

1. Let $W$ be irreducible with $\dim V = \dim W + 1$. Show that $W$ has a complement. Hint: if $W \not\cong V(0)$, use $c$.
2. Show the same for every submodule $W$ with $\dim V = \dim W + 1$, by induction on $\dim W$.
3. For any $W \ne 0$, let $\mathfrak{sl}_2$ act on the linear maps $V \to W$ by $(z\varphi)(v) = z\varphi(v) - \varphi(zv)$. Apply part 2 to the maps that are a scalar on $W$, and find a complement of $W$.
:::

::: exercise exr:sltw-char-three {level=3}
Let $K$ be a field of characteristic $3$, and let $V$ be the module of cubic polynomials in $x$ and $y$ over $\mathfrak{sl}_2(K)$.

1. Show that $T = \langle x^3, y^3 \rangle$ has no complement that is a submodule. So $V$ is not semisimple.
2. Find all submodules of $V$.
:::

::: exercise exr:sltw-verma {level=3}
Let $M_\lambda$ be the module of @prop:sltw-infinite for $\lambda \in \mathbb{C}$.

1. Show that $c$ is the scalar $\lambda(\lambda + 2)/2$ on $M_\lambda$.
2. Let $m \ge 0$ be an integer. Show that $N = \langle v_{m+1}, v_{m+2}, \dots \rangle$ is the only submodule of $M_m$ other than $0$ and $M_m$, and that $N \cong M_{-m-2}$.
3. Show that $M_\lambda$ and $M_\mu$ are not isomorphic for $\lambda \ne \mu$. Which of them have the same scalar $c$?
:::

::: exercise exr:sltw-partitions-in-a-box {level=4 source=stanley1980}
Let $f$ act on the products $v_\pi$ in $S^aV(b)$, where $\pi$ runs through the partitions with at most $a$ parts, each at most $b$. Let $P_s$ be the set of those of size $s$, and $p(s)$ its number of elements.

1. Show that $fv_\pi$ is a sum of the $v_{\pi'}$ with positive integer coefficients, over the $\pi'$ whose diagram is that of $\pi$ with one more cell. Find the coefficients.
2. Let $2s < ab$. Show that $f$ is injective on the span of the $v_\pi$ with $\pi \in P_s$. So $p(s) \le p(s + 1)$.
3. Deduce that for $2s < ab$ there is an injective map $P_s \to P_{s+1}$ that adds one cell to each partition.
4. Show that an antichain of partitions in the box has at most $p(\lfloor ab/2 \rfloor)$ elements.
:::

::: exercise exr:sltw-spin {level=4 source=hall2015}
Let $\mathfrak{su}_2$ be the real Lie algebra of the complex $2 \times 2$ matrices $z$ with $z^* = -z$ and trace $0$, with the basis $u_1, u_2, u_3$ of @exr:lalg-su2. Physics uses $J_k = iu_k$.

1. Show that a complex vector space with an action of $\mathfrak{su}_2$ by complex linear maps is the same as a module over $\mathfrak{sl}_2(\mathbb{C})$. Deduce that $\mathfrak{su}_2$ has one irreducible complex module of each dimension $2j + 1$ with $j = 0, \tfrac12, 1, \tfrac32, \dots$. The number $j$ is the spin.
2. Show that $J_3 = \tfrac12 h$ and $J_1^2 + J_2^2 + J_3^2 = \tfrac12 c$. Find their eigenvalues for spin $j$.
3. Two particles of spin $\tfrac12$ have the state space $V(1) \otimes V(1)$. Which total spins occur?
4. Show that $e^{2\pi u_3}$ acts on $V(m)$ as $(-1)^m$. What does a full turn do to a particle of spin $\tfrac12$?
:::
