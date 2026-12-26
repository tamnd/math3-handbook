---
title: Adjoint equivalences
---

An equivalence of categories (@def:eqv-equivalence) has two natural isomorphisms $\eta \colon 1 \Rightarrow G \circ F$ and $\varepsilon \colon F \circ G \Rightarrow 1$, with no condition that links them. They have the shape of the unit and the counit of an adjunction. This section shows that we can always change $\varepsilon$ so that the triangle identities hold, and that each adjunction contains an equivalence.

::: definition def:adj-adjoint-equivalence (Adjoint equivalence)
An **adjoint equivalence** between $\mathcal{C}$ and $\mathcal{D}$ is an adjunction $F \dashv G$, with $F \colon \mathcal{C} \to \mathcal{D}$, whose unit $\eta$ and counit $\varepsilon$ are natural isomorphisms.
:::

::: lean def:adj-adjoint-equivalence
:::

An adjoint equivalence is an equivalence of categories, with the triangle identities as an extra condition. Inverting the triangle identities gives $F(\eta_X)^{-1} \circ \varepsilon_{F(X)}^{-1} = 1$ and $\eta_{G(Y)}^{-1} \circ G(\varepsilon_Y)^{-1} = 1$. These are the triangle identities for the unit $\varepsilon^{-1} \colon 1 \Rightarrow F \circ G$ and the counit $\eta^{-1} \colon G \circ F \Rightarrow 1$, so in an adjoint equivalence $G \dashv F$ as well.

::: theorem thm:adj-adjoint-equivalence (Every equivalence is an adjoint equivalence)
Let $F \colon \mathcal{C} \to \mathcal{D}$ and $G \colon \mathcal{D} \to \mathcal{C}$ be an equivalence of categories, with the natural isomorphisms $\eta \colon 1 \Rightarrow G \circ F$ and $\varepsilon \colon F \circ G \Rightarrow 1$. Then there is exactly one natural transformation $\varepsilon' \colon F \circ G \Rightarrow 1$ such that $\eta$ and $\varepsilon'$ are the unit and the counit of an adjunction $F \dashv G$. This $\varepsilon'$ is a natural isomorphism, so $F \dashv G$ is an adjoint equivalence, and $G \dashv F$ too.
:::

::: proof
The functor $G$ is part of an equivalence, with the inverse equivalence $F$ and the natural isomorphisms $\varepsilon^{-1}$ and $\eta^{-1}$. So $G$ is fully faithful by @thm:eqv-criterion.

Let $X$ be an object of $\mathcal{C}$. We show that $(F(X), \eta_X)$ is a universal arrow from $X$ to $G$. Let $f \colon X \to G(Y)$. A morphism $h \colon F(X) \to Y$ satisfies $G(h) \circ \eta_X = f$ exactly when $G(h) = f \circ \eta_X^{-1}$. Since $G$ is fully faithful, exactly one $h$ has this property.

By @thm:adj-universal-arrows, the universal arrows $\eta_X$ give a left adjoint of $G$ with the unit $\eta$, and its functor is the only one that makes $\eta$ natural. The given $F$ makes $\eta$ natural, so the left adjoint is $F$. Let $\varepsilon'$ be the counit of this adjunction. By @thm:adj-unit-counit the counit is fixed by the bijection $\varphi(h) = G(h) \circ \eta_X$, so it is unique. Since $G$ is fully faithful, $\varepsilon'$ is a natural isomorphism by @thm:adj-reflective. By the remark before the theorem, $G \dashv F$.
:::

::: lean thm:adj-adjoint-equivalence
:::

In particular, an inverse equivalence of $F$ is both a left adjoint and a right adjoint of $F$. By @thm:adj-unique, it is unique up to a natural isomorphism. Here are three instances.

1. *Matrices.* In @thm:eqv-mat-vect, $G(V) = \dim V$, and $\varepsilon_V \colon K^n \to V$ sends the standard basis to the chosen basis of $V$. Here $G \circ M = 1$, and with $\eta = 1$ the triangle identities hold. The chosen basis of $K^n$ is the standard one, so $\varepsilon_{K^n} = 1$, which is the first identity. For the second, $G(\varepsilon_V)$ is the matrix of $\varepsilon_V$ in the standard basis and the chosen basis, which is the identity matrix. So this equivalence is already an adjoint equivalence.
2. *Preorders.* In @ex:eqv-preorder, the categories are preorders, every diagram commutes, and the triangle identities hold for every choice. So each equivalence of preorders is an adjoint equivalence, as for Galois connections in @sec:adj-galois.
3. *Finite sets.* Let $\mathsf{FinOrd}$ be the full subcategory of $\mathsf{FinSet}$ of the sets $\{1, \dots, n\}$. The inclusion $I$ is an equivalence. For each finite set $X$ with $n$ elements, choose a bijection $\beta_X \colon X \to \{1, \dots, n\}$, with $\beta_X = 1$ for $X$ in $\mathsf{FinOrd}$. Then $R(X) = \{1, \dots, n\}$, with $R(f) = \beta_Y \circ f \circ \beta_X^{-1}$, is an inverse equivalence, and $\beta$ is the unit of an adjoint equivalence $R \dashv I$ with the identity as counit.

## Each adjunction contains an equivalence

An adjunction whose unit and counit are not isomorphisms still contains an equivalence. The objects on which the unit and the counit are isomorphisms form two equivalent categories.

::: proposition prop:adj-fixed (The fixed objects of an adjunction) {lean="none: this library has only one step of the proof, not the equivalence of the two full subcategories"}
Let $F \dashv G$ be an adjunction with $F \colon \mathcal{C} \to \mathcal{D}$, the unit $\eta$ and the counit $\varepsilon$. Let $\mathcal{C}_1$ be the full subcategory of $\mathcal{C}$ of the objects $X$ with $\eta_X$ an isomorphism, and let $\mathcal{D}_1$ be the full subcategory of $\mathcal{D}$ of the objects $Y$ with $\varepsilon_Y$ an isomorphism. Then $F$ sends $\mathcal{C}_1$ into $\mathcal{D}_1$, $G$ sends $\mathcal{D}_1$ into $\mathcal{C}_1$, and the restrictions of $F$ and $G$ form an adjoint equivalence $\mathcal{C}_1 \simeq \mathcal{D}_1$.
:::

::: proof
Let $X$ be in $\mathcal{C}_1$. The first triangle identity says $\varepsilon_{F(X)} \circ F(\eta_X) = 1_{F(X)}$. Since $F(\eta_X)$ is an isomorphism, $\varepsilon_{F(X)} = F(\eta_X)^{-1}$ is an isomorphism too, so $F(X)$ is in $\mathcal{D}_1$. In the same way the second triangle identity gives $\eta_{G(Y)} = G(\varepsilon_Y)^{-1}$ for $Y$ in $\mathcal{D}_1$, so $G(Y)$ is in $\mathcal{C}_1$. The restrictions of $\eta$ and $\varepsilon$ are natural isomorphisms between the restricted functors, and they satisfy the triangle identities, since these hold in $\mathcal{C}$ and $\mathcal{D}$. So they form an adjoint equivalence.
:::

For a Galois connection, @prop:adj-galois-closure says more: every element $f(x)$ is in $\mathcal{D}_1$ and every $g(y)$ is in $\mathcal{C}_1$. For the images of a map, $\mathcal{C}_1$ is the set of the unions of fibres and $\mathcal{D}_1$ is the set of the subsets of the image, as in @fig:adj-galois. For the zero sets and the vanishing ideals of polynomials over an algebraically closed field, $\mathcal{C}_1$ consists of the zero sets of sets of polynomials. Hilbert's Nullstellensatz says that $\mathcal{D}_1$ consists of the radical ideals. For a reflective subcategory, $\varepsilon$ is an isomorphism everywhere, and $\mathcal{C}_1$ is the full subcategory of the objects isomorphic to objects of $\mathcal{A}$. For the abelianization, $\mathcal{C}_1$ holds the abelian groups.

## Extension and restriction of scalars {#sec:adj-link-a6 link=A6}

This section links the chapter to A6, and the rest of the book does not depend on it. Let $\varphi \colon R \to S$ be a homomorphism of commutative rings. An $S$-module $N$ is an $R$-module by $r n = \varphi(r) n$, its [[restriction-of-scalars|restriction of scalars]] $\varphi^\ast N$, and an $S$-linear map is $R$-linear. So $\varphi^\ast$ is a functor from $S$-modules to $R$-modules. Its left adjoint is the [[extension-of-scalars|extension of scalars]] $M \mapsto S \otimes_R M$ of A6, @def:tnsm-extension-of-scalars.

For an $R$-module $M$ and an $S$-module $N$, the bijection is
$$ \operatorname{Hom}_S(S \otimes_R M, N) \to \operatorname{Hom}_R(M, \varphi^\ast N) , \qquad h \mapsto (m \mapsto h(1 \otimes m)) . $$
Its inverse sends an $R$-linear $g$ to the map $s \otimes m \mapsto s g(m)$. This map exists by @thm:tnsm-universal, since $(s, m) \mapsto s g(m)$ is $R$-bilinear, and it is $S$-linear. The two maps are inverse, since the pure tensors $s \otimes m = s (1 \otimes m)$ generate $S \otimes_R M$ (@sec:tnsm-construction). The unit is $m \mapsto 1 \otimes m$, and the counit $S \otimes_R N \to N$ is $s \otimes n \mapsto s n$. For $R = S$ and $\varphi = 1$, the counit is the isomorphism $R \otimes_R N \cong N$ of @prop:tnsm-unit.

For $\varphi \colon \mathbb{Z} \to \mathbb{Q}$, the unit $M \to \mathbb{Q} \otimes_{\mathbb{Z}} M$ kills the torsion of $M$. A $\mathbb{Q}$-vector space has no torsion, so this agrees with the reflection into the torsion-free groups of @sec:adj-reflective, followed by a second step that makes the multiplication by each $n \ne 0$ invertible. The counit $\mathbb{Q} \otimes_{\mathbb{Z}} N \to N$ is an isomorphism for each $\mathbb{Q}$-vector space $N$, so the restriction of scalars along $\mathbb{Z} \to \mathbb{Q}$ is fully faithful by @thm:adj-reflective. The $\mathbb{Q}$-vector spaces form a reflective subcategory of $\mathsf{Ab}$. Base change is a left adjoint, so it preserves colimits by @thm:adj-preserves-limits, such as direct sums and cokernels. This gives a second proof that base change keeps cokernels (A6, @thm:tnsm-right-exact).

::: check chk:adj-equivalence
1. Let $F \dashv G$ be the adjunction $f_\ast \dashv f^\ast$ for $f \colon \{1, 2, 3\} \to \{a, b, c\}$ as in @fig:adj-galois. List the objects of $\mathcal{C}_1$ and $\mathcal{D}_1$ of @prop:adj-fixed.
2. For the adjunction $D \dashv U$ between sets and spaces, what are $\mathcal{C}_1$ and $\mathcal{D}_1$?
3. Let $X$ be a set with $2$ elements that is not in $\mathsf{FinOrd}$. In instance 3 above, how many choices of $\beta_X$ are there, and does each give an adjoint equivalence?
:::
