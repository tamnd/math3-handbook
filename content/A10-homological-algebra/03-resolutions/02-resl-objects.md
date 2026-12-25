---
title: Projective and injective objects
---

## The definitions

Projective and injective modules have a definition with arrows only (@def:proj-projective, @def:injf-injective), so we can copy it.

::: definition def:resl-projective-injective (Projective and injective objects)
Let $\mathcal{A}$ be an abelian category. An object $P$ is a **projective object** when for each epi $g\colon B \to C$ and each $x\colon P \to C$ there is a $y\colon P \to B$ with $gy = x$. An object $I$ is an **injective object** when for each mono $f\colon A \to B$ and each $x\colon A \to I$ there is a $y\colon B \to I$ with $yf = x$.
:::

::: lean def:resl-projective-injective
:::

An injective object of $\mathcal{A}$ is a projective object of the abelian category $\mathcal{A}^{\mathrm{op}}$. So each statement on projective objects has a dual. The object $P$ is projective exactly when the left exact functor $\operatorname{Hom}(P, -)$ is exact, and $I$ is injective exactly when $\operatorname{Hom}(-, I)$ sends short exact sequences to short exact sequences (@thm:abc-hom-left-exact). A direct sum of projective objects is projective, and so is a direct summand of one. A product of injective objects is injective (@exr:resl-product). A mono $I \to B$ from an injective object splits, since $1_I$ extends to $B$, and an epi onto a projective object splits.

::: definition def:resl-enough (Enough projectives, enough injectives)
The category $\mathcal{A}$ has **enough projectives** when every object $A$ has an epi $P \to A$ from a projective object. It has **enough injectives** when every object $A$ has a mono $A \to I$ into an injective object.
:::

::: lean def:resl-enough
:::

Modules over a ring have both: every module is a quotient of a free one, and it embeds in an injective one (@thm:injf-enough-injectives). In the category of finite abelian groups only $0$ is projective (@exr:resl-finite-groups), and by the duality $\operatorname{Hom}(-, \mathbb{Q}/\mathbb{Z})$ only $0$ is injective. @sec:resl-enough-injectives finds a category with enough injectives and too few projectives.

## Resolutions

::: definition def:resl-resolution (Resolutions in an abelian category)
Let $M$ be an object of $\mathcal{A}$, read as a complex with $M$ in degree $0$.

1. A *projective resolution* of $M$ is a complex $P$ of projective objects with $P^i = 0$ for $i > 0$, and a quasi-isomorphism $\varepsilon\colon P \to M$.
2. An **injective resolution** of $M$ is a complex $I$ of injective objects with $I^i = 0$ for $i < 0$, and a quasi-isomorphism $\eta\colon M \to I$.

A resolution has *length* at most $n$ when its terms $P^{-i}$, or $I^i$, are $0$ for $i > n$.
:::

::: lean def:resl-resolution
:::

We write $P_n = P^{-n}$ for the terms of a projective resolution, as A6 does, and $d_n\colon P_n \to P_{n-1}$ for its maps. The morphism $\varepsilon$ is a quasi-isomorphism exactly when the sequence
$$ \cdots \to P_2 \xrightarrow{d_2} P_1 \xrightarrow{d_1} P_0 \xrightarrow{\varepsilon} M \to 0 $$ {#eq:resl-projective-row}
is exact. In the same way $0 \to M \to I^0 \to I^1 \to \cdots$ is exact for an injective resolution. For modules this is @def:proj-resolution of A6.

If $\mathcal{A}$ has enough projectives, every $M$ has a projective resolution. Choose an epi $\varepsilon\colon P_0 \to M$, then an epi $P_1 \to \ker \varepsilon$, then an epi $P_2 \to \ker d_1$, and so on. The image of each $P_{n+1} \to P_n$ is $\ker d_n$, so the row is exact. If $\mathcal{A}$ has enough injectives, every $M$ has an injective resolution, by the dual steps: $I^0 \supseteq M$, then $I^1 \supseteq I^0/M$, and so on.

::: example ex:resl-z-injective (The integers)
The group $\mathbb{Q}$ is divisible, so it is injective (@thm:injf-pid-divisible), and $\mathbb{Z} \subseteq \mathbb{Q}$. The quotient $\mathbb{Q}/\mathbb{Z}$ is divisible, so it is already injective. Hence $0 \to \mathbb{Z} \to \mathbb{Q} \to \mathbb{Q}/\mathbb{Z} \to 0$ is an injective resolution of $\mathbb{Z}$ of length $1$. In the same way $0 \to \mathbb{Z}/n \to \mathbb{Q}/\mathbb{Z} \xrightarrow{n} \mathbb{Q}/\mathbb{Z} \to 0$ is an injective resolution of $\mathbb{Z}/n$ for $n \geq 1$, with $1 \mapsto 1/n$.
:::

## Adjoint functors

In A6 the first injective modules are $\operatorname{Hom}_{\mathbb{Z}}(R, D)$ with $D$ divisible. The functor $\operatorname{Hom}_{\mathbb{Z}}(R, -)$ is right adjoint to the exact functor that forgets the action of $R$. This is the general reason.

::: proposition prop:resl-adjoint (Adjoints of exact functors)
Let $F\colon \mathcal{A} \to \mathcal{B}$ and $G\colon \mathcal{B} \to \mathcal{A}$ be additive functors between abelian categories, with $F$ left adjoint to $G$.

1. If $F$ is exact, $G$ sends injective objects to injective objects.
2. If $G$ is exact, $F$ sends projective objects to projective objects.
:::

::: proof
Let $F$ be exact, let $J$ be injective in $\mathcal{B}$, let $f\colon A \to A'$ be mono and $x\colon A \to G(J)$. By the adjunction $x$ belongs to a morphism $x'\colon F(A) \to J$. The morphism $F(f)$ is mono, so $x' = y'F(f)$ for some $y'\colon F(A') \to J$. Let $y\colon A' \to G(J)$ belong to $y'$. The adjunction is natural in $A$, so $yf$ belongs to $y'F(f) = x'$. Hence $yf = x$. Part 2 is the dual statement.
:::

::: lean prop:resl-adjoint
:::

::: example ex:resl-adjoints (Three uses)
1. Let $R \to S$ be a ring map. The restriction from $S$-modules to $R$-modules is exact, and it has the left adjoint $S \otimes_R -$ and the right adjoint $\operatorname{Hom}_R(S, -)$ (@thm:hadj-scalars, @thm:hadj-adjunction). So $S \otimes_R -$ keeps projective modules, and $\operatorname{Hom}_R(S, -)$ keeps injective ones.
2. If $S$ is flat as a right $R$-module, $S \otimes_R -$ is exact. So an injective $S$-module is injective over $R$.
3. Let $x$ be a point of a space $X$. The stalk at $x$ is an exact functor from sheaves of abelian groups to abelian groups (@thm:shv-abelian). Its right adjoint is the skyscraper functor $x_\ast$ (@sec:resl-enough-injectives). So $x_\ast D$ is an injective sheaf for each divisible group $D$.
:::

Exactness is needed. The restriction along $\mathbb{Z} \to \mathbb{Z}/2$ is right adjoint to $- \otimes \mathbb{Z}/2$, which is not exact, and it sends the injective $\mathbb{Z}/2$-module $\mathbb{Z}/2$ to a group that is not divisible.

::: check chk:resl-objects
1. Is $0$ projective and injective in every abelian category?
2. Every vector space over a field is projective and injective. What is the shortest projective resolution of a vector space?
3. Let $f\colon P \to M$ be epi with $P$ projective, and let $M$ be projective. Why is $\ker f$ projective?
:::
