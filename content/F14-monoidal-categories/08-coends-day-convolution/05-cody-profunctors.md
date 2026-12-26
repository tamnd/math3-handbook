---
title: Profunctors
---

A relation from a set $A$ to a set $B$ is a table of truth values, and relations can be composed. What do we get if $A$ and $B$ are categories and the entries are sets?

## Composition through the middle

::: definition def:cody-profunctor (Profunctor)
Let $\mathcal{A}$ and $\mathcal{B}$ be categories. A **profunctor** $P$ from $\mathcal{A}$ to $\mathcal{B}$ is a functor $P \colon \mathcal{B}^{\mathrm{op}} \times \mathcal{A} \to \mathsf{Set}$. A morphism of profunctors is a natural transformation. Let $Q$ be a profunctor from $\mathcal{B}$ to $\mathcal{C}$, and let $\mathcal{B}$ be small. The composite $Q \circ P$ is the profunctor from $\mathcal{A}$ to $\mathcal{C}$ with
$$ (Q \circ P)(c, a) = \int^b Q(c, b) \times P(b, a) . $$ {#eq:cody-profunctor}
For a locally small $\mathcal{A}$ the profunctor $H_{\mathcal{A}}(a', a) = \mathcal{A}(a', a)$ from $\mathcal{A}$ to $\mathcal{A}$ is the unit.
:::

Think of $p \in P(b, a)$ as an arrow from $b$ to $a$. For $g \colon b' \to b$ and $f \colon a \to a'$ there are $p g \in P(b', a)$ and $f p \in P(b, a')$. A composite has the elements $q \otimes p$, two arrows $q \in Q(c, b)$ and $p \in P(b, a)$ that meet at $b$. The rule is
$$ g q \otimes p = q \otimes p g \qquad \text{for } g \colon b \to b' , \; q \in Q(c, b) , \; p \in P(b', a) . $$ {#eq:cody-profunctor-rule}
So a morphism of $\mathcal{B}$ in the middle can go to either side (@fig:cody-profunctor). The middle category must be small, because the coend of a large family of sets need not be a set.

::: figure fig:cody-profunctor {fig=f14-cody-profunctor width=0.9}
Composition of two profunctors. A morphism $g \colon b \to b'$ connects $q$ and $p$. The way through $b$ and the way through $b'$ are the same element of the composite.
:::

::: example ex:cody-relations (Relations and matrices)
Let $A = \{1, 2\}$, $B = \{u, v, w\}$ and $C = \{x, y\}$ be sets, seen as categories with identity morphisms only. Let the sets of $P$ and $Q$ have the sizes
$$ P = \begin{pmatrix} 1 & 0 \\ 1 & 1 \\ 0 & 1 \end{pmatrix} \begin{matrix} u \\ v \\ w \end{matrix} \, , \qquad Q = \begin{pmatrix} 1 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix} \begin{matrix} x \\ y \end{matrix} \, , $$
where $P$ has the columns $1, 2$ and $Q$ has the columns $u, v, w$. The middle category has no morphisms to glue with, so @eq:cody-profunctor is a disjoint union over $b$, and the sizes multiply as matrices. The product $Q P$ has the rows $2, 1$ and $0, 1$. The entry $2$ counts the ways from $x$ to $1$, through $u$ and through $v$.

A relation knows only whether there is a way. With truth values for sets, "and" for the product and "or" for the coproduct, the coend becomes $\bigvee_b ( Q(c, b) \wedge P(b, a) )$, the usual composite of relations. Here it has the rows $1, 1$ and $0, 1$.
:::

Bimodules are the additive version. For rings $R$ and $S$, seen as categories with one object, an additive profunctor from $R$ to $S$ is a group with commuting actions of $R$ from the left and $S$ from the right. Composition is the tensor product over the ring in the middle.

::: proposition prop:cody-composition (Composition of profunctors)
Let $\mathcal{A}$, $\mathcal{B}$, $\mathcal{C}$ and $\mathcal{D}$ be small, and let $P$, $Q$, $R$ be profunctors from $\mathcal{A}$ to $\mathcal{B}$, from $\mathcal{B}$ to $\mathcal{C}$ and from $\mathcal{C}$ to $\mathcal{D}$. The rules $(r \otimes q) \otimes p \mapsto r \otimes (q \otimes p)$, $g \otimes p \mapsto p g$ and $p \otimes f \mapsto f p$ define isomorphisms $\alpha \colon (R \circ Q) \circ P \to R \circ (Q \circ P)$, $\lambda \colon H_{\mathcal{B}} \circ P \to P$ and $\rho \colon P \circ H_{\mathcal{A}} \to P$, natural in $P$, $Q$ and $R$. They satisfy the pentagon and the triangle. In particular the profunctors from $\mathcal{A}$ to $\mathcal{A}$ form a monoidal category with the product $\circ$ and the unit $H_{\mathcal{A}}$.
:::

::: proof
By @eq:cody-product-rule and the dual of @thm:cody-fubini, both $((R \circ Q) \circ P)(d, a)$ and $(R \circ (Q \circ P))(d, a)$ are the coend of $R(d, c) \times Q(c, b) \times P(b, a)$ over $\mathcal{C} \times \mathcal{B}$, with the classes $(r \otimes q) \otimes p$ and $r \otimes (q \otimes p)$ of the triple $(r, q, p)$. This gives $\alpha$. The maps $\lambda$ and $\rho$ are the isomorphisms of @eq:cody-co-yoneda-presheaf and @eq:cody-co-yoneda.

Each element of a composite of four profunctors has the form $((s \otimes r) \otimes q) \otimes p$. Both ways around the pentagon send it to $s \otimes (r \otimes (q \otimes p))$. For the triangle, take $(q \otimes g) \otimes p \in (Q \circ H_{\mathcal{B}}) \circ P$. The map $\rho$ gives $g q \otimes p$. The map $\alpha$, followed by $\lambda$, gives $q \otimes p g$. The two are equal by @eq:cody-profunctor-rule.
:::

## Functors as profunctors

As a map of sets is a special relation, a functor $F \colon \mathcal{A} \to \mathcal{B}$ gives a profunctor $F_*(b, a) = \mathcal{B}(b, F(a))$ from $\mathcal{A}$ to $\mathcal{B}$, and one back, $F^*(a, b) = \mathcal{B}(F(a), b)$.

A profunctor $L$ from $\mathcal{A}$ to $\mathcal{B}$ is *left adjoint* to a profunctor $R$ from $\mathcal{B}$ to $\mathcal{A}$ if there are morphisms $\eta \colon H_{\mathcal{A}} \to R \circ L$ and $\varepsilon \colon L \circ R \to H_{\mathcal{B}}$ such that the composites
$$ L \to L \circ (R \circ L) \to (L \circ R) \circ L \to L , \qquad R \to (R \circ L) \circ R \to R \circ (L \circ R) \to R $$ {#eq:cody-profunctor-triangles}
are identities. The first composite is $\lambda \circ (\varepsilon \circ 1) \circ \alpha^{-1} \circ (1 \circ \eta) \circ \rho^{-1}$, and the second is $\rho \circ (1 \circ \varepsilon) \circ \alpha \circ (\eta \circ 1) \circ \lambda^{-1}$. Compare @def:adj-unit-counit.

::: proposition prop:cody-representable (The adjoint pair of a functor)
Let $F \colon \mathcal{A} \to \mathcal{B}$ be a functor between small categories. Then $F_*$ is left adjoint to $F^*$. For a functor $G \colon \mathcal{B} \to \mathcal{C}$ to a small category, $G_* \circ F_* \cong (G \circ F)_*$.
:::

::: proof
The co-Yoneda lemma gives $(F^* \circ F_*)(a', a) = \int^b \mathcal{B}(F(a'), b) \times \mathcal{B}(b, F(a)) \cong \mathcal{B}(F(a'), F(a))$. Here $q \otimes p$ goes to $p \circ q$. Let $\eta$ send $f \in \mathcal{A}(a', a)$ to $F(f)$, that is, to $F(f) \otimes 1$. Let $\varepsilon$ send $p \otimes q$, with $p \in \mathcal{B}(b', F(a))$ and $q \in \mathcal{B}(F(a), b)$, to $q \circ p \in \mathcal{B}(b', b)$. This is well defined, because $(q \circ F(f)) \circ p = q \circ (F(f) \circ p)$.

Let $p \in F_*(b, a)$. The first composite sends it to $p \otimes 1_a$, to $p \otimes (1_{F(a)} \otimes 1_{F(a)})$, to $(p \otimes 1_{F(a)}) \otimes 1_{F(a)}$, to $p \otimes 1_{F(a)}$ and to $p$. For $q \in F^*(a, b)$ the second composite gives $1_a \otimes q$, then $(1_{F(a)} \otimes 1_{F(a)}) \otimes q$, $1_{F(a)} \otimes (1_{F(a)} \otimes q)$, $1_{F(a)} \otimes q$ and $q$.

For the last claim, $\int^b \mathcal{C}(c, G(b)) \times \mathcal{B}(b, F(a)) \cong \mathcal{C}(c, G(F(a)))$ by @thm:cody-co-yoneda for the functor $\mathcal{C}(c, G(-))$.
:::

For sets, $F_*$ is the graph of the map $F$, and $F^*$ is the graph read backwards. Is each profunctor with a right adjoint of the form $F_*$? This depends on the idempotents (@sec:cody-karoubi).

::: check chk:cody-profunctors
1. What is a profunctor from the category $\mathsf{1}$ with one object and one morphism to $\mathcal{C}$? What is a profunctor from $\mathcal{C}$ to $\mathsf{1}$, and what is the composite of the two from $\mathsf{1}$ to $\mathsf{1}$?
2. Let $G$ and $H$ be groups. What is a profunctor from $\mathsf{B}G$ to $\mathsf{B}H$?
3. In @ex:cody-relations, add a morphism $u \to v$ to $B$. Suppose that it sends the element of $Q(x, u)$ to that of $Q(x, v)$, and the element of $P(v, 1)$ to that of $P(u, 1)$. What is the size of $(Q \circ P)(x, 1)$ now?
:::
