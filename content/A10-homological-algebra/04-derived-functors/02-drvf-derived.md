---
title: Derived functors
---

## The recipe

Let $F\colon \mathcal{A} \to \mathcal{B}$ be an additive functor between abelian categories. Assume that $\mathcal{A}$ has [[enough-injectives|enough injectives]]. An injective resolution $A \to I$ replaces $A$ by a complex, and it loses nothing: $A \to I$ is a quasi-isomorphism. But $F$ need not keep it. The cohomology of $F(I)$ measures what $F$ does.

::: definition def:drvf-right (Right derived functor)
For each object $A$ of $\mathcal{A}$ choose an injective resolution $A \to I$. The **right derived functor** of $F$ of degree $i$ has the value
$$ R^iF(A) = H^i(F(I)) , $$ {#eq:drvf-right}
and it sends $a\colon A \to A'$ to $H^i(F(\tilde a))$, where $\tilde a\colon I \to I'$ is a lift of $a$ to the chosen resolutions.
:::

::: lean def:drvf-right
:::

So the first step is to forget $A$ and keep $I^0 \to I^1 \to I^2 \to \cdots$. @fig:drvf-recipe shows the three steps.

::: figure fig:drvf-recipe {fig=a10-drvf-recipe width=0.95}
The recipe for $F(M) = \{m \in M : 2m = 0\}$ and $M = \mathbb{Z}$. Top: the injective resolution $\mathbb{Q} \to \mathbb{Q}/\mathbb{Z}$ of $\mathbb{Z}$. Middle: $F$ keeps the elements $m$ with $2m = 0$ in each term. Bottom: the cohomology of the result is $0$ in degree $0$ and $\mathbb{Z}/2$ in degree $1$.
:::

::: definition def:drvf-left (Left derived functor)
Let $\mathcal{A}$ have enough projectives. The **left derived functor** of $F$ of degree $i$ has the value $L_iF(A) = H_i(F(P))$, where $P \to A$ is a chosen projective resolution, and it sends $a$ to $H_i(F(\tilde a))$ for a lift $\tilde a\colon P \to P'$.
:::

::: lean def:drvf-left
:::

This is the first definition in the opposite categories, so each theorem below has a dual. A contravariant functor on $\mathcal{A}$ is a functor on $\mathcal{A}^{\mathrm{op}}$. An injective resolution in $\mathcal{A}^{\mathrm{op}}$ is a projective resolution in $\mathcal{A}$. So the right derived functors of a contravariant left exact functor, such as $\operatorname{Hom}(-, N)$, are found with projective resolutions.

::: proposition prop:drvf-independent (Independence of the resolution) {lean="none: this library has not stated that the derived functors do not depend on the resolution yet"}
Let $F\colon \mathcal{A} \to \mathcal{B}$ be additive, and let $\mathcal{A}$ have enough injectives.

1. $R^iF$ is a well-defined additive functor. Another choice of resolutions gives an isomorphic functor, by the isomorphisms that come from the lifts of the identities $1_A$.
2. $R^iF = 0$ for $i < 0$. If $F$ is left exact, then $R^0F \cong F$.
3. If $A$ is injective, then $R^iF(A) = 0$ for all $i > 0$.
4. A natural transformation $F \to G$ induces natural transformations $R^iF \to R^iG$.
:::

::: proof
By @thm:resl-comparison a morphism $a\colon A \to A'$ has a lift $\tilde a\colon I \to I'$, and two lifts are homotopic. By @prop:chcx-additive-homotopy, $F$ keeps the homotopy, and by @prop:chcx-homotopy-cohomology the map on cohomology does not depend on the lift. Composites and sums of lifts are lifts of composites and sums. So $R^iF$ is an additive functor. For two resolutions $I$ and $J$ of $A$, a lift $I \to J$ of $1_A$ is a homotopy equivalence (@cor:resl-unique). So it gives an isomorphism $H^i(F(I)) \cong H^i(F(J))$, which does not depend on the lift. It is natural, since both paths around the square of $a$ come from lifts of $a$.

For part 2, $0 \to A \to I^0 \to I^1$ is exact. If $F$ is left exact, then $0 \to F(A) \to F(I^0) \to F(I^1)$ is exact, so $F(A) \cong H^0(F(I))$. For part 3 take the resolution $I = A$ in degree $0$. For part 4 the maps $F(I^n) \to G(I^n)$ form a morphism of complexes, and they commute with $F(\tilde a)$ and $G(\tilde a)$.
:::

## The long exact sequence

::: theorem thm:drvf-long-exact (Long exact sequence of derived functors) {lean="none: the proof is long and is left to a later pass"}
Let $\mathcal{A}$ have enough injectives, let $F\colon \mathcal{A} \to \mathcal{B}$ be left exact, and let $0 \to A \to B \to C \to 0$ be exact in $\mathcal{A}$. There is a long exact sequence
$$ 0 \to F(A) \to F(B) \to F(C) \xrightarrow{\ \delta\ } R^1F(A) \to R^1F(B) \to R^1F(C) \xrightarrow{\ \delta\ } R^2F(A) \to \cdots . $$ {#eq:drvf-long}
It is natural: a morphism of short exact sequences gives a morphism of long exact sequences, and the squares with $\delta$ commute.
:::

::: proof
*Exactness.* By @thm:resl-horseshoe there are injective resolutions $I$, $J$, $K$ of $A$, $B$, $C$ and an exact sequence $0 \to I \to J \to K \to 0$ of complexes that extends the given one. Each $0 \to I^n \to J^n \to K^n \to 0$ splits, because $I^n$ is injective. An additive functor keeps split exact sequences. So $0 \to F(I) \to F(J) \to F(K) \to 0$ is an exact sequence of complexes, and @thm:lexh-long-exact gives @eq:drvf-long. In degree $0$ use $R^0F \cong F$.

*Naturality.* Let $(a, b, c)$ be a morphism to a second sequence $0 \to A' \to B' \to C' \to 0$ with resolutions $I'$, $J'$, $K'$ of the same kind. Let $\tilde a\colon I \to I'$ be a lift of $a$. We build a lift $\tilde b\colon J \to J'$ of $b$ that restricts to $\tilde a$ on $I$. Let $Q$ be the pushout of $I^0$ and $B$ under $A$. We show that $Q \to J^0$ is mono. Since $I^0 \oplus B \to Q$ is epi, a morphism into $Q$ is, after a cover, a difference of some $x$ into $I^0$ and some $y$ into $B$. Suppose that $x$ and $y$ have the same image in $J^0$. Then $y$ goes to $0$ in $K^0$, and so in $C$, since $C \to K^0$ is mono. So $y$ comes from some $z$ into $A$, and $x$ is the image of $z$. So the difference is $0$ in $Q$. The morphisms $I^0 \to I'^0 \to J'^0$ and $B \to B' \to J'^0$ agree on $A$, so they define $Q \to J'^0$. Since $J'^0$ is injective, this extends to $\tilde b^0\colon J^0 \to J'^0$.

By @lem:chcx-three-by-three the cokernels form an exact sequence $0 \to I^0/A \to J^0/B \to K^0/C \to 0$. Its terms have the resolutions $I$, $J$, $K$ without the terms of degree $0$. The morphisms $\tilde a^0$ and $\tilde b^0$ induce a morphism from this sequence to the second one. So we may repeat the step, and we get $\tilde b$ degree by degree. Then $\tilde b$ induces $\tilde c\colon K \to K'$ on the quotients, and $\tilde c$ lifts $c$. We apply $F$ to the morphism $(\tilde a, \tilde b, \tilde c)$ of short exact sequences of complexes, and use @prop:lexh-natural. For the identity of one sequence with two choices of $I$, $J$, $K$ this also shows that $\delta$ does not depend on the choice.
:::

The sequence is drawn in @fig:drvf-long. Its dual says this. Let $F$ be right exact and let $\mathcal{A}$ have enough projectives. Then $L_0F \cong F$, $L_iF$ is $0$ on projective objects for $i > 0$, and there is a natural long exact sequence
$$ \cdots \to L_1F(B) \to L_1F(C) \xrightarrow{\ \delta\ } F(A) \to F(B) \to F(C) \to 0 . $$ {#eq:drvf-long-left}

::: figure fig:drvf-long {fig=a10-drvf-long width=0.95}
The long exact sequence as a staircase. Each row is one degree. The connecting morphism $\delta$ leaves the right end of a row and enters the left end of the next one. The first row begins with $0$, since $F$ is left exact.
:::

The derived functors measure exactness: a left exact $F$ is exact exactly when $R^1F = 0$. One direction is @eq:drvf-long. For the other one, let $F$ be exact. Then $F(I)$ is a resolution of $F(A)$, so all $R^iF$ with $i > 0$ are $0$.

::: example ex:drvf-two-torsion (Elements of order two)
On abelian groups let $F(M) = \{m \in M : 2m = 0\}$. Embed $M$ into an injective group $I$. The quotient $I/M$ is divisible, so it is injective, and $I \to I/M$ is an injective resolution of $M$. So $R^iF = 0$ for $i \geq 2$, and $R^1F(M)$ is the cokernel of $F(I) \to F(I/M)$. Multiplication by $2$ is a morphism from $0 \to M \to I \to I/M \to 0$ to itself. The snake lemma (@thm:chcx-snake) gives the exact sequence
$$ F(I) \to F(I/M) \to M/2M \to I/2I = 0 . $$
So $R^1F(M) \cong M/2M$. The sequence $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2 \to 0$ gives
$$ 0 \to 0 \to 0 \to \mathbb{Z}/2 \xrightarrow{\ \delta\ } \mathbb{Z}/2 \xrightarrow{\ 0\ } \mathbb{Z}/2 \to \mathbb{Z}/2 \to 0 , $$
where $\delta$ and the last map are isomorphisms.
:::

::: check chk:drvf-derived
1. Why is $R^1F(M) = 0$ for a divisible group $M$ and the functor $F$ of @ex:drvf-two-torsion?
2. Let $G(M) = M/2M$ on abelian groups. Find $L_1G$ and $L_iG$ for $i \geq 2$. (A subgroup of a free abelian group is free.)
3. Let $F$ be left exact and $R^1F(A) = 0$. What does this say about each short exact sequence that begins with $A$?
:::
