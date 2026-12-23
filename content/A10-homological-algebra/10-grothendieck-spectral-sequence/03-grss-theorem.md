---
title: The derived functors of a composite
---

## The theorem

::: theorem thm:grss-grothendieck (Grothendieck spectral sequence) {lean="none: Mathlib has no the Grothendieck spectral sequence"}
Let $F\colon \mathcal{A} \to \mathcal{B}$ and $G\colon \mathcal{B} \to \mathcal{C}$ be left exact functors between abelian categories, and let $\mathcal{A}$ and $\mathcal{B}$ have enough injectives. Suppose that $F$ sends injective objects to $G$-acyclic objects. For each object $A$ of $\mathcal{A}$ there is a first quadrant spectral sequence
$$ E_2^{p,q} = (R^pG)(R^qF(A)) \Rightarrow R^{p+q}(GF)(A) , $$ {#eq:grss-grothendieck}
which is natural in $A$ from page $2$ on.
:::

::: proof
Let $A \to I$ be an injective resolution. We apply @thm:grss-hyperderived to the functor $G$ and the complex $C = F(I)$ in $\mathcal{B}$, which has $C^p = 0$ for $p < 0$.

*The first spectral sequence.* Here ${}^{I}E_2^{p,q} = H^p(R^qG(F(I)))$. Each $F(I^p)$ is $G$-acyclic, so this is $0$ for $q > 0$. For $q = 0$ it is $H^p(GF(I)) = R^p(GF)(A)$. Only one row is left, so $R^nG(F(I)) \cong R^n(GF)(A)$.

*The second spectral sequence.* Here ${}^{II}E_2^{p,q} = (R^pG)(H^q(F(I))) = (R^pG)(R^qF(A))$. Its limit is $R^{p+q}G(F(I))$, which is $R^{p+q}(GF)(A)$ by the first step.

A morphism $A \to A'$ lifts to a morphism $I \to I'$, which is unique up to homotopy. So $F(I) \to F(I')$ is unique up to homotopy, and the naturality follows from that in @thm:grss-hyperderived.
:::

This is the **Grothendieck spectral sequence** [@grothendieck1957]. @fig:grss-two-pages shows the proof. One page is known to be small, and the other one is the page that we want. Both have the same limit.

::: figure fig:grss-two-pages {fig=a10-grss-two-pages width=0.95}
The two second pages for the complex $F(I)$. Left: the functor $G$ has no higher derived functors on $F(I^p)$, so only the row $q = 0$ is there, and it is the limit. Right: the objects $(R^pG)(R^qF(A))$ fill the quadrant.
:::

How does one check the hypothesis? If $F$ has an exact left adjoint, then $F$ sends injective objects to injective objects by @prop:resl-adjoint. This will be our reason in all applications.

If $F$ is exact, only the row $q = 0$ is there, and $R^n(GF)(A) \cong (R^nG)(F(A))$. If $G$ is exact, only the column $p = 0$ is there, and $R^n(GF)(A) \cong G(R^nF(A))$. This is @prop:drvf-exact-composite again. For instance, $\operatorname{Coind}_H^G$ is exact, and its left adjoint, the restriction to $H$, is exact too. Since $(\operatorname{Coind}_H^GB)^G = B^H$, we get Shapiro's lemma.

## Edges and five terms

::: proposition prop:grss-edges (The low corner) {lean="none: the statement uses the Grothendieck spectral sequence, which Mathlib does not have"}
In the situation of @thm:grss-grothendieck let $F$ send injective objects to injective objects.

1. The edge morphism $R^n(GF)(A) \to G(R^nF(A))$ is the map $H^n(GF(I)) \to G(H^n(F(I)))$ that sends the class of a cocycle $z \in G(Z^n(F(I)))$ to its image under $Z^n(F(I)) \to H^n(F(I))$.
2. Let $F(A) \to J$ be an injective resolution, and let $\varphi\colon J \to F(I)$ be a morphism of complexes that extends the identity of $F(A)$. The edge morphism $(R^nG)(FA) \to R^n(GF)(A)$ is $H^n(G(\varphi))$.
3. The sequence
$$ 0 \to (R^1G)(FA) \to R^1(GF)(A) \to G(R^1F(A)) \xrightarrow{\ d_2\ } (R^2G)(FA) \to R^2(GF)(A) $$ {#eq:grss-five-term}
is exact. Here $d_2$ is the composite of the two connecting morphisms of the exact sequences $0 \to B^1 \to Z^1 \to R^1F(A) \to 0$ and $0 \to FA \to F(I^0) \to B^1 \to 0$, where $B^1$ and $Z^1$ are the coboundaries and the cocycles of $F(I)$.
:::

::: proof
Let $K$ be a Cartan-Eilenberg resolution of $F(I)$, with the pieces $J_B$, $J_Z$ and $J_H$. We write elements for objects of $\mathcal{C}$. An element of $G(K^{p',q'})$ belongs to the layer $q'$ of the second filtration.

*Part 1.* The element $\eta(z)$ of $G(K^{n,0})$ represents the class of $z$ in $H^n(\operatorname{Tot}(G(K)))$. It is in the layer $0$. Its class in ${}^{II}E_2^{0,n}$ is its image in $G(J_H^{n,0})$. By the definition of $\eta$ this is the image of $z$ in $G(H^n(F(I)))$.

*Part 2.* Since $B^0(F(I)) = 0$, the complex $J = J_H^{0,\bullet}$ is an injective resolution of $F(A)$ inside the column $K^{0,\bullet}$. On it $d_I = 0$, so the inclusion $J \to \operatorname{Tot}(K)$ is a morphism of complexes. The functor $G$ makes the edge morphism from it. The composite of $\varphi$ and $\eta\colon F(I) \to \operatorname{Tot}(K)$ is another morphism $J \to \operatorname{Tot}(K)$. Both agree on $F(A)$, so they are homotopic by @prop:resl-qis-hom.

*Part 3.* The sequence is @eq:spsq-five-term. Let $x \in G(R^1F(A))$, seen as an element of $G(J_H^{1,0})$ with $d_{II}x = 0$. Take $z \in G(J_Z^{1,0})$ over $x$. Then $d_{II}z \in G(J_B^{1,1})$, and it represents the first connecting morphism at $x$. Take $w \in G(K^{0,1})$ with $d_Iw = d_{II}z$. Then $d_{II}w \in G(J_Z^{0,2})$, and it represents the second connecting morphism. In the total complex
$$ D(z + w) = d_Iz - d_{II}z + d_Iw + d_{II}w = d_{II}w . $$
The element $z + w$ is in the layer $0$ with the class $x$, and its differential is in the layer $2$. So $d_2x$ is the class of $d_{II}w$.
:::

The proofs of Parts 1 and 3 use only that $F$ sends injective objects to $G$-acyclic objects. In Part 2 the stronger hypothesis is needed for the existence of $\varphi$.

## Left derived functors

For right exact functors we pass to the opposite categories. Let $F$ and $G$ be right exact, let $\mathcal{A}$ and $\mathcal{B}$ have enough projectives, and let $F$ send projective objects to $G$-acyclic objects. Then
$$ E^2_{p,q} = (L_pG)(L_qF(A)) \Rightarrow L_{p+q}(GF)(A) , \qquad d^r\colon E^r_{p,q} \to E^r_{p-r,\,q+r-1} , $$ {#eq:grss-left}
and the five terms of low degree are the exact sequence
$$ L_2(GF)(A) \to (L_2G)(FA) \xrightarrow{\ d^2\ } G(L_1F(A)) \to L_1(GF)(A) \to (L_1G)(FA) \to 0 . $$ {#eq:grss-left-five}

::: check chk:grss-theorem
1. Let $R^qF(A) = 0$ for $q \geq 2$. Which long exact sequence do you get?
2. Let $A$ be $F$-acyclic. Show that $R^n(GF)(A) \cong (R^nG)(FA)$.
3. Let $\mathcal{B}$ be the category of vector spaces over a field. Why is the spectral sequence of no use for a functor $G$ on $\mathcal{B}$?
:::
