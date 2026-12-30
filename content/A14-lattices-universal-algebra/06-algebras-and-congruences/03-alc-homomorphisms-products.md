---
title: Homomorphisms and products
---

In this section $A$, $B$ and $C$ are algebras of one language $\mathcal{L}$.

::: definition def:alc-homomorphism (Homomorphism) {lean="none: Mathlib has FirstOrder.Language.Hom at commit fc4f59e577f; the tie waits for Math3/A14/Ch06Congruences.lean"}
A **homomorphism of algebras** $h \colon A \to B$ is a map with
$$ h(F^A(a_1, \dots, a_n)) = F^B(h(a_1), \dots, h(a_n)) $$ {#eq:alc-hom}
for each $n$-ary operation symbol $F$ and all $a_1, \dots, a_n \in A$. For a constant this says $h(c^A) = c^B$. An injective homomorphism is an *embedding*, and a bijective one is an *isomorphism*.
:::

The inverse of a bijective homomorphism is a homomorphism: apply $h^{-1}$ to @eq:alc-hom with $a_i = h^{-1}(b_i)$. So an isomorphism of algebras is an isomorphism of structures (@def:fol-isomorphism). A composite of homomorphisms is a homomorphism. The image $h(A)$ is a nonempty subuniverse of $B$, so it is a subalgebra: $F(h(a_1), \dots, h(a_n)) = h(F(a_1, \dots, a_n))$.

::: definition def:alc-kernel (Kernel) {lean="none: Mathlib has Con.ker for homomorphisms of monoids at commit fc4f59e577f; the tie waits for Math3/A14/Ch06Congruences.lean"}
The *kernel* of a homomorphism $h \colon A \to B$ is the relation
$$ \ker h = \{ (a, a') \in A^2 : h(a) = h(a') \} . $$
:::

For a group homomorphism, A3 calls the class of $1$ the kernel. In this chapter $\ker h$ is always the relation.

::: definition def:alc-product (Direct product) {lean="none: Mathlib puts the structures of groups, rings and modules on Pi types at commit fc4f59e577f; the tie waits for Math3/A14/Ch06Congruences.lean"}
Let $(A_i)_{i \in I}$ be a family of algebras of $\mathcal{L}$. The **direct product of algebras** of this family is the set $\prod_{i \in I} A_i$ of the families $a = (a_i)_{i \in I}$ with $a_i \in A_i$ for each $i$. The operations act in each coordinate:
$$ F(a^1, \dots, a^n)_i = F^{A_i}(a^1_i, \dots, a^n_i) . $$
The *projection* $\pi_i \colon \prod_{j \in I} A_j \to A_i$ sends $a$ to $a_i$.
:::

For finitely many algebras we write $A_1 \times \cdots \times A_k$ and use tuples. For $I = \varnothing$ the product has one element, the empty family. An algebra must be nonempty. For infinite $I$ the product is nonempty by the [[axiom-of-choice|axiom of choice]], which picks one element of each $A_i$. Once the product is nonempty, each $\pi_i$ is onto: take any $a$ in the product and change its coordinate $i$.

::: proposition prop:alc-product-universal (Maps into a product) {lean="none: Mathlib has MonoidHom.pi for monoids at commit fc4f59e577f; the tie waits for Math3/A14/Ch06Congruences.lean"}
Let $f_i \colon C \to A_i$ be homomorphisms for $i \in I$. Then there is exactly one homomorphism $f \colon C \to \prod_{i \in I} A_i$ with $\pi_i \circ f = f_i$ for all $i$. Its kernel is $\bigcap_{i \in I} \ker f_i$.
:::

::: proof
The condition $\pi_i \circ f = f_i$ says $f(c)_i = f_i(c)$, so $f$ is unique. This $f$ is a homomorphism, since in coordinate $i$ the equation @eq:alc-hom for $f$ is the one for $f_i$. Finally, $f(c) = f(c')$ exactly when $f_i(c) = f_i(c')$ for all $i$.
:::

Here $C$ is nonempty, so the product contains $f(C)$ and needs no choice. For $I = \varnothing$ the intersection of no relations is $C^2$.

::: check chk:alc-homomorphisms-products

1. Is the map $x \mapsto 2x$ a homomorphism of the ring $\mathbb{Z}$ to itself? Is it a homomorphism of the group $(\mathbb{Z}, +, -, 0)$?
2. Let $\mathbf{2}$ be the lattice $0 < 1$. Find the kernel of the map $\mathbf{2} \times \mathbf{2} \to \mathbf{2}$, $(x, y) \mapsto x \wedge y$. Is the map a lattice homomorphism?
:::
