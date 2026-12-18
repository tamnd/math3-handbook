---
title: Exercises
---

::: exercise exr:tnsm-cyclic-pairs {level=1}
1. Find $\mathbb{Z}/8 \otimes \mathbb{Z}/12$, $\mathbb{Z}/9 \otimes \mathbb{Z}/10$ and $\mathbb{Z}/15 \otimes \mathbb{Z}/25$.
2. Find the order of $3 \otimes 5$ in $\mathbb{Z}/8 \otimes \mathbb{Z}/12$.
3. How many of the $96$ pure tensors $a \otimes b$ in $\mathbb{Z}/8 \otimes \mathbb{Z}/12$ are $0$?
:::

::: exercise exr:tnsm-q-qz {level=1}
1. Show that $\mathbb{Q} \otimes \mathbb{Q}/\mathbb{Z} = 0$, although $\mathbb{Q}/\mathbb{Z}$ is infinite.
2. Find $\mathbb{Q} \otimes (\mathbb{Z}^2 \oplus \mathbb{Z}/7)$ and $\mathbb{Q}/\mathbb{Z} \otimes \mathbb{Z}/7$.
:::

::: exercise exr:tnsm-reals {level=1}
Let $\mathbb{R}$ act on $\mathbb{R} \otimes_{\mathbb{Q}} \mathbb{R}$ through the right factor, $c(a \otimes b) = a \otimes cb$.

1. Show that $\mathbb{R} \otimes_{\mathbb{Q}} \mathbb{R}$ is not of finite dimension over $\mathbb{R}$. Use that $\mathbb{R}$ has infinite dimension over $\mathbb{Q}$, since $\mathbb{Q}$ is countable and $\mathbb{R}$ is not.
2. Show that $\sqrt 2 \otimes 1 \neq 1 \otimes \sqrt 2$, while $2 \otimes 1 = 1 \otimes 2$.
:::

::: exercise exr:tnsm-pure-tensor {level=1}
In $\mathbb{Z}^2 \otimes \mathbb{Z}^2$, with the basis $e_i \otimes f_j$ of @thm:tnsm-free:

1. Write $2\, e_1 \otimes f_1 + 3\, e_1 \otimes f_2 + 4\, e_2 \otimes f_1 + 6\, e_2 \otimes f_2$ as a pure tensor $x \otimes y$ with $x, y \in \mathbb{Z}^2$.
2. Show that $e_1 \otimes f_2 + e_2 \otimes f_1$ is not a pure tensor.
3. Show that $2\, e_1 \otimes f_1 + 2\, e_2 \otimes f_2$ is not a pure tensor in $\mathbb{Z}^2 \otimes \mathbb{Z}^2$, but that its image in $(\mathbb{Z}/2)^2 \otimes (\mathbb{Z}/2)^2$ is.
:::

::: exercise exr:tnsm-base-change-group {level=1}
Let $M = \mathbb{Z}/4 \oplus \mathbb{Z}/6 \oplus \mathbb{Z}^2$. Find the dimension of the base change of $M$ to $\mathbb{Q}$, to $\mathbb{F}_2$, to $\mathbb{F}_3$ and to $\mathbb{F}_5$.
:::

::: exercise exr:tnsm-poly-mod-n {level=2}
1. Show that $\mathbb{Z}[x] \otimes_{\mathbb{Z}} \mathbb{Z}/n \cong (\mathbb{Z}/n)[x]$ as rings.
2. Let $A = \mathbb{Z}[x]/(x^2 + x + 1)$. Describe the ring $A \otimes_{\mathbb{Z}} \mathbb{F}_p$ for $p = 2$, $3$ and $7$, as in @ex:tnsm-gaussian-mod-p. For $p = 7$, give the two idempotents.
:::

::: exercise exr:tnsm-groups-two {level=2}
1. Use @alg:tnsm-groups to find the invariant factors of $(\mathbb{Z}/6 \oplus \mathbb{Z}/36) \otimes (\mathbb{Z}/4 \oplus \mathbb{Z}/24)$, and its order.
2. Let $A$ and $B$ be finite abelian groups. Show that $A \otimes B = 0$ exactly when $|A|$ and $|B|$ are coprime.
3. Show that $A \otimes A \cong A$ for a finite cyclic group $A$, and find a finite abelian group $A$ with $A \otimes A \not\cong A$.
:::

::: exercise exr:tnsm-qi-qi {level=2}
1. Show that $\mathbb{Q}(i) \otimes_{\mathbb{Q}} \mathbb{Q}(i) \cong \mathbb{Q}(i) \times \mathbb{Q}(i)$, and find the two idempotents in terms of $1 \otimes 1$ and $i \otimes i$.
2. Show that $\mathbb{Q}(i) \otimes_{\mathbb{Q}} \mathbb{Q}(\sqrt 2)$ is a field of degree $4$ over $\mathbb{Q}$.
3. Find $\mathbb{Q}(i) \otimes_{\mathbb{Q}} \mathbb{R}$ and $\mathbb{Q}(i) \otimes_{\mathbb{Q}} \mathbb{C}$.
:::

::: exercise exr:tnsm-presentation {level=2}
Let $M = \mathbb{Z}^2/A\mathbb{Z}^2$ with $A = \begin{pmatrix} 3 & 6 \\ 9 & 12 \end{pmatrix}$.

1. Find $M \otimes \mathbb{Z}/2$, $M \otimes \mathbb{Z}/3$ and $M \otimes \mathbb{Z}/4$ from $A$ with its entries read modulo $2$, $3$ and $4$, as at the end of @sec:tnsm-right-exact.
2. Find the Smith normal form of $A$, and check the three answers with @eq:tnsm-groups.
:::

::: exercise exr:tnsm-ranks {level=2}
Let $A$ be a finitely generated abelian group of rank $r$ whose torsion part has the invariant factors $a_1 \mid \dots \mid a_s$.

1. Show that $\dim_{\mathbb{Q}} (\mathbb{Q} \otimes A) = r$.
2. Show that $\dim_{\mathbb{F}_p} (\mathbb{F}_p \otimes A) = r + {}$ the number of $a_i$ that $p$ divides.
3. Find two abelian groups $A \not\cong B$ with $\mathbb{Q} \otimes A \cong \mathbb{Q} \otimes B$ and $\mathbb{F}_p \otimes A \cong \mathbb{F}_p \otimes B$ for every prime $p$.
:::

::: exercise exr:tnsm-compute {level=2 compute=true}
With `FieldFactors` of `examples/A6/tensor`, or with a program of your own that follows @alg:tnsm-fields, write each tensor product as a product of fields, and give the shift $s$ and the factors $h_i$.

1. $K \otimes_{\mathbb{Q}} K$ for $K = \mathbb{Q}(\sqrt[4]{2}) = \mathbb{Q}[x]/(x^4 - 2)$.
2. $K \otimes_{\mathbb{Q}} K$ for $K = \mathbb{Q}[x]/(x^4 + 1)$.
3. $\mathbb{Q}(\sqrt[3]{2}) \otimes_{\mathbb{Q}} \mathbb{Q}(\sqrt{-3})$ and $\mathbb{Q}(i) \otimes_{\mathbb{Q}} \mathbb{Q}(\sqrt[4]{2})$.
4. In which of the four cases is the tensor product a field, and in which is it a product of copies of one field?
:::

::: exercise exr:tnsm-lean {level=2 lean=true}
In Mathlib, `TensorProduct.lid R M : R ⊗[R] M ≃ₗ[R] M` is the isomorphism of @prop:tnsm-unit, and `TensorProduct.lid_tmul` says that it sends `r ⊗ₜ m` to `r • m`. An abelian group is a $\mathbb{Z}$-module in Mathlib, by the instance `AddCommGroup.toIntModule`. Prove that $\mathbb{Z} \otimes_{\mathbb{Z}} M \cong M$ for each abelian group $M$, and that the isomorphism sends $3 \otimes m$ to $3m$.

```lean
open scoped TensorProduct

example (M : Type*) [AddCommGroup M] : ℤ ⊗[ℤ] M ≃ₗ[ℤ] M :=
  sorry

example (M : Type*) [AddCommGroup M] (m : M) :
    TensorProduct.lid ℤ M ((3 : ℤ) ⊗ₜ m) = (3 : ℤ) • m :=
  sorry
```
:::

::: exercise exr:tnsm-quaternions {level=3}
Let $\mathbb{H}$ be the quaternions, an $\mathbb{R}$-algebra with basis $1, i, j, k$. Let $\rho : \mathbb{H} \to M_2(\mathbb{C})$ be the $\mathbb{R}$-linear map with
$$ \rho(1) = I_2, \quad \rho(i) = \begin{pmatrix} i & 0 \\ 0 & -i \end{pmatrix}, \quad \rho(j) = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}, \quad \rho(k) = \rho(i)\rho(j) . $$

1. Show that $\rho$ is a homomorphism of $\mathbb{R}$-algebras.
2. Show that there is a homomorphism of $\mathbb{R}$-algebras $h : \mathbb{C} \otimes_{\mathbb{R}} \mathbb{H} \to M_2(\mathbb{C})$ with $h(z \otimes q) = z\rho(q)$. Part 3 of @thm:tnsm-algebra does not apply, since $M_2(\mathbb{C})$ is not commutative, so check the product directly.
3. Show that $h$ is an isomorphism, so that $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{H} \cong M_2(\mathbb{C})$.
:::

::: exercise exr:tnsm-associative {level=3}
Let $R$ be a commutative ring and $M$, $N$, $P$ be $R$-modules.

1. Show that there is exactly one $R$-linear map $\alpha : (M \otimes N) \otimes P \to M \otimes (N \otimes P)$ with $\alpha((m \otimes n) \otimes p) = m \otimes (n \otimes p)$. Fix $p$ first.
2. Show that $\alpha$ is an isomorphism.
3. Show that $M \otimes N \cong N \otimes M$ by $m \otimes n \mapsto n \otimes m$.
:::

::: exercise exr:tnsm-hom {level=3}
Let $R$ be a commutative ring and $M$, $N$, $P$ be $R$-modules.

1. Show that $\operatorname{Hom}_R(M \otimes_R N, P) \cong \operatorname{Hom}_R(M, \operatorname{Hom}_R(N, P))$, by $f \mapsto (m \mapsto (n \mapsto f(m \otimes n)))$.
2. Use part 1 to find $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}/4 \otimes \mathbb{Z}/6, \mathbb{Q}/\mathbb{Z})$, and check the answer with @prop:tnsm-cyclic-groups.
:::

::: exercise exr:tnsm-number-fields-reals {level=3}
Let $f \in \mathbb{Q}[x]$ be monic and irreducible of degree $n$, with $r$ real roots and $2c$ roots that are not real, and let $K = \mathbb{Q}[x]/(f)$.

1. Show that $K \otimes_{\mathbb{Q}} \mathbb{R} \cong \mathbb{R}^r \times \mathbb{C}^c$ as rings.
2. Find $r$ and $c$ for $x^3 - 2$, $x^4 - 2$ and $x^4 + 1$.
3. Show that $\mathbb{R} \otimes_{\mathbb{Q}} \mathbb{R}$ is not a field: find two nonzero elements whose product is $0$.
:::

::: exercise exr:tnsm-whitney1938 {level=4 source=whitney1938}
Whitney defined the tensor product of two abelian groups by generators and relations, as in @def:tnsm-tensor-product. An abelian group is torsion-free when its only element of finite order is $0$.

1. Let $A$ and $B$ be finitely generated abelian groups with ranks $r$ and $s$ and torsion parts $A_t$ and $B_t$. Show that $A \otimes B \cong \mathbb{Z}^{rs} \oplus B_t^r \oplus A_t^s \oplus (A_t \otimes B_t)$.
2. Let $x \in A \otimes B$ for any abelian groups $A$ and $B$. Show that there are finitely generated subgroups $A' \subseteq A$ and $B' \subseteq B$ and an element $x' \in A' \otimes B'$ that goes to $x$. Show also that if $x' \in A' \otimes B'$ goes to $0$ in $A \otimes B$, then $x'$ goes to $0$ in $A'' \otimes B''$ for some finitely generated subgroups $A' \subseteq A'' \subseteq A$ and $B' \subseteq B'' \subseteq B$.
3. Use part 2 to show that $A \otimes B$ is torsion-free when $A$ and $B$ are torsion-free.
:::

::: exercise exr:tnsm-lam1999 {level=4 source=lam1999}
The example of @sec:tnsm-right-exact shows that $\mathbb{Z}/2$ is not flat: tensoring with it does not keep one to one maps one to one. This exercise shows that $\mathbb{Q}$ is flat over $\mathbb{Z}$.

1. Show that each element of $\mathbb{Q} \otimes N$ is $\frac1n \otimes y$ for some $n \geq 1$ and $y \in N$.
2. Show that $\frac1n \otimes y = 0$ in $\mathbb{Q} \otimes N$ exactly when $ky = 0$ for some $k \geq 1$. For one direction use @prop:tnsm-q-torsion; for the other, build the group $N_{\mathbb{Q}}$ of fractions $y/n$, as $\mathbb{Q}$ is built from $\mathbb{Z}$, and a balanced map $\mathbb{Q} \times N \to N_{\mathbb{Q}}$.
3. Let $f : M \to N$ be a one to one homomorphism of abelian groups. Show that $1 \otimes f : \mathbb{Q} \otimes M \to \mathbb{Q} \otimes N$ is one to one.
:::
