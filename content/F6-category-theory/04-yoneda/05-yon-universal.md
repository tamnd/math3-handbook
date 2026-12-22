---
title: Universal properties
---

Earlier volumes defined several objects by what maps out of them or into them do. The free group, the polynomial ring and the tensor product are examples. Each definition was followed by a proof that the object is unique up to isomorphism, and each proof was the same argument. This section writes these definitions as representations, and proves the uniqueness once.

## Universal elements

By the Yoneda lemma, a natural transformation $\operatorname{Hom}(-, A) \Rightarrow F$ is one element $a \in F(A)$. The transformation $\alpha^a$ sends $f \colon Y \to A$ to $F(f)(a)$. It is an isomorphism exactly when each of its maps is a bijection, and this is a property of the pair $(A, a)$.

::: definition def:yon-universal-element (Universal element)
Let $\mathcal{C}$ be a locally small category, and let $F$ be a presheaf on $\mathcal{C}$. A **universal element** of $F$ is a pair $(A, a)$ of an object $A$ and an element $a \in F(A)$ such that for each object $Y$ and each $y \in F(Y)$ there is exactly one morphism $f \colon Y \to A$ with $F(f)(a) = y$. For a functor $G \colon \mathcal{C} \to \mathsf{Set}$, a universal element is a pair $(A, a)$ with $a \in G(A)$ such that for each $Y$ and $y \in G(Y)$ there is exactly one $f \colon A \to Y$ with $G(f)(a) = y$.
:::

::: lean def:yon-universal-element
:::

::: proposition prop:yon-universal (Universal elements are representations)
Let $F$ be a presheaf on a locally small category. A pair $(A, a)$ is a universal element of $F$ exactly when $\alpha^a \colon \operatorname{Hom}(-, A) \Rightarrow F$ is a natural isomorphism. So the representations $(A, \alpha)$ of $F$ match the universal elements, by $\alpha \mapsto (A, \alpha_A(1_A))$. The same holds for a functor $\mathcal{C} \to \mathsf{Set}$, with $\operatorname{Hom}(A, -)$.
:::

::: proof
The map $\alpha^a_Y$ sends $f$ to $F(f)(a)$. So $(A, a)$ is universal exactly when each $\alpha^a_Y$ is a bijection, which is when the natural transformation $\alpha^a$ is an isomorphism, by @thm:fnt-componentwise-iso. By @thm:yon-lemma, every $\alpha \colon \operatorname{Hom}(-, A) \Rightarrow F$ is $\alpha^a$ for exactly one $a$, namely $a = \alpha_A(1_A)$. The covariant case follows in the same way from @cor:yon-covariant.
:::

::: lean prop:yon-universal
:::

When a theorem says that $(A, a)$ is a universal element of some functor, we say that $A$, with $a$, has a **universal property**. The examples of @sec:yon-representable are universal properties. For the power set, $(\{0, 1\}, \{1\})$ is a universal element of $\mathcal{P}$: each subset $T \subseteq Y$ is $f^{-1}(\{1\})$ for exactly one map $f \colon Y \to \{0, 1\}$. For groups, $(\mathbb{Z}, 1)$ is a universal element of the forgetful functor.

## Universal properties from earlier volumes

Each theorem below was proved in its own volume. Here it is read as a universal element.

::: example ex:yon-universal (Universal properties as representations)
1. *Free groups.* Let $S$ be a set. The functor $\mathsf{Grp} \to \mathsf{Set}$ that sends $G$ to the set of maps $S \to G$, and $\psi$ to $f \mapsto \psi \circ f$, has the universal element $(F(S), \iota)$, with $\iota \colon S \to F(S)$ the inclusion of the generators. This is A3, @thm:pres-universal: for each map $f \colon S \to G$, there is exactly one homomorphism $\varphi$ with $\varphi \circ \iota = f$.
2. *Polynomial rings.* Let $R$ be a commutative ring. The functor $\mathsf{CRing} \to \mathsf{Set}$, $S \mapsto \operatorname{Hom}(R, S) \times S$, has the universal element $(R[x], (\iota, x))$, with $\iota \colon R \to R[x]$ the inclusion of the constants. This is A4, @prop:pring-universal.
3. *Fields of fractions.* Let $R$ be an integral domain, and let $\mathcal{F}$ be the category of fields and ring homomorphisms. The functor $\mathcal{F} \to \mathsf{Set}$ that sends $K$ to the set of the injective homomorphisms $R \to K$ has the universal element $(\operatorname{Frac} R, a \mapsto a/1)$. This is A4, @thm:idom-universal. A homomorphism of fields is injective, so the functor sends a morphism to a map of the right sets.
4. *Quotient rings.* Let $I$ be an ideal of a ring $R$. The functor $\mathsf{Ring} \to \mathsf{Set}$ that sends $S$ to the set of the homomorphisms $\varphi \colon R \to S$ with $I \subseteq \ker \varphi$ has the universal element $(R/I, \pi)$, with $\pi(a) = a + I$. This is A4, @prop:rquo-universal.
5. *Tensor products.* Let $V$ and $W$ be vector spaces over $K$. The functor $\mathsf{Vect}_K \to \mathsf{Set}$ that sends $U$ to the set of the bilinear maps $V \times W \to U$ has the universal element $(V \otimes W, \otimes)$. This is the definition of the tensor product (A2, @def:tp-tensor-product).
6. *Products of spaces.* Let $X$ and $Y$ be spaces. The presheaf $Z \mapsto \operatorname{Hom}(Z, X) \times \operatorname{Hom}(Z, Y)$ on $\mathsf{Top}$ has the universal element $(X \times Y, (p_1, p_2))$. A map of sets $Z \to X \times Y$ is determined by its two coordinates, and it is continuous exactly when they are, by G1, @thm:spq-product-universal.
7. *Quotient spaces.* Let $q \colon X \to Y$ be a quotient map. The functor $\mathsf{Top} \to \mathsf{Set}$ that sends $Z$ to the set of the continuous maps $g \colon X \to Z$ that are constant on each set $q^{-1}(y)$ has the universal element $(Y, q)$. This is G1, @thm:spq-quotient-universal.
:::

In parts 1 to 5 and 7 the functor is covariant, and the morphisms $f$ go out of $A$. In part 6 it is a presheaf, and the morphisms $f$ go into $A$. @fig:yon-universal draws four of these properties as one triangle: a given map $a$, a test map $y$, and the one morphism $f$ with $F(f)(a) = y$, dashed.

::: figure fig:yon-universal {fig=f6-yon-universal width=1.0}
Four universal properties in one shape. In each triangle the top arrow is the universal element $a$, the slanted arrow is a test element $y$, and the dashed arrow is the one morphism that carries $a$ to $y$. Each panel uses the letters of its own volume. From left to right: the free group on $S$ (A3), the quotient ring $R/I$ (A4), the tensor product $V \otimes W$ (A2), and a quotient space $Y$ of $X$ (G1). The program checks each property on small data. In the free group on $s$ and $t$, with $s \mapsto (1\,2)$ and $t \mapsto (1\,2\,3)$ in $S_3$, the map on reduced words of length at most $3$ respects products. For each $n \le 6$, a map $\mathbb{Z}/6 \to \mathbb{Z}/n$ that respects $1$, sums and products exists exactly when $n$ divides $6$. Of the $2^{16}$ maps $\mathbb{F}_2^2 \times \mathbb{F}_2^2 \to \mathbb{F}_2$, exactly $16$ are bilinear, one for each linear form on $\mathbb{F}_2^4$. For each of the $355$ topologies on a set $X$ with four points, let $q \colon X \to Y$ be the quotient that glues two points. Then $g \mapsto g \circ q$ matches the continuous maps from $Y$ to the Sierpiński space with the continuous maps from $X$ that are constant on the glued pair.
:::

## Uniqueness, once

Each of the earlier volumes proved that its object is unique up to isomorphism. The Yoneda lemma gives all these proofs at once.

::: theorem thm:yon-unique (Universal elements are unique)
Let $F$ be a presheaf on a locally small category, and let $(A, a)$ and $(B, b)$ be universal elements of $F$. There is exactly one morphism $h \colon A \to B$ with $F(h)(b) = a$, and $h$ is an isomorphism. For a functor $G \colon \mathcal{C} \to \mathsf{Set}$, there is exactly one $h \colon A \to B$ with $G(h)(a) = b$, and it is an isomorphism.
:::

::: proof
By @prop:yon-universal, $\alpha^a \colon \operatorname{Hom}(-, A) \Rightarrow F$ and $\alpha^b \colon \operatorname{Hom}(-, B) \Rightarrow F$ are natural isomorphisms. So $\gamma = (\alpha^b)^{-1} \circ \alpha^a$ is a natural isomorphism from $\operatorname{Hom}(-, A)$ to $\operatorname{Hom}(-, B)$. By @cor:yon-iso, $\gamma = \operatorname{Hom}(-, h)$ for an isomorphism $h \colon A \to B$, with $h = \gamma_A(1_A)$. Then $\alpha^b_A(h) = \alpha^a_A(1_A)$, which says $F(h)(b) = a$. If $h' \colon A \to B$ also has $F(h')(b) = a$, then $\alpha^b_A(h') = \alpha^b_A(h)$, and $h' = h$ since $\alpha^b_A$ is injective. The covariant case is the same with @cor:yon-covariant, or it follows by applying the first case to $\mathcal{C}^{\mathrm{op}}$.
:::

::: lean thm:yon-unique
:::

Applied to @ex:yon-universal, the theorem says the following. Two free groups on $S$ are isomorphic by exactly one isomorphism that fixes $S$. Two tensor products of $V$ and $W$ are isomorphic by exactly one linear map that sends $v \otimes w$ to $v \otimes' w$, which is part 2 of A2, @thm:tp-universal. Two products of $X$ and $Y$ are homeomorphic by exactly one map that respects the projections. Each of these was a separate proof before, and now each is one line.

The theorem also explains why "the" free group or "the" tensor product is a fair name. The object is not unique, but any two choices are linked by one preferred isomorphism, and every construction made from one choice moves to the other along it.

::: check chk:yon-universal
1. Write the polynomial ring $R[x, y]$ in two variables as a universal element of a functor $\mathsf{CRing} \to \mathsf{Set}$.
2. Is $(\{0, 1\}, \{0\})$ also a universal element of $\mathcal{P}$? If so, what is the isomorphism $h$ of @thm:yon-unique between it and $(\{0, 1\}, \{1\})$?
3. Let $X$ and $Y$ be sets. Which universal element of which presheaf on $\mathsf{Set}$ is the product $X \times Y$ with its two projections?
:::
