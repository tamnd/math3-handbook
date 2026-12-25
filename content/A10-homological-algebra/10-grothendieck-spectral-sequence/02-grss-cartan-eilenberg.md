---
title: Resolving a complex twice
---

Let $F$ and $G$ be two functors that we apply one after the other. The derived functors of $F$ at $A$ are the cohomology of a complex $F(I)$. The second functor has to be applied to a complex then, and not to one object. So we first extend derived functors to complexes. In this section $\mathcal{A}$ and $\mathcal{B}$ are abelian categories, $\mathcal{A}$ has enough injectives, $F\colon \mathcal{A} \to \mathcal{B}$ is additive, and complexes are bounded below.

## Derived functors of a complex

By @thm:resl-complex-injective there is a quasi-isomorphism $u\colon C \to I$ to a complex of injective objects that is bounded below.

::: definition def:grss-hyperderived (Hyperderived functor) {lean="none: Mathlib has no hyperderived functors"}
The **hyperderived functor** of $F$ of degree $n$ at a complex $C$ is $R^nF(C) = H^n(F(I))$, where $C \to I$ is a quasi-isomorphism to a complex $I$ of injective objects that is bounded below.
:::

Let $u'\colon C' \to I'$ be a second one, and let $f\colon C \to C'$ be a morphism. By @prop:resl-qis-hom there is a morphism $\varphi\colon I \to I'$ with $\varphi u \simeq u'f$, and it is unique up to homotopy. So $R^nF(f) = H^n(F(\varphi))$ is well defined, and $R^nF$ is a functor. For $f = 1$ it is an isomorphism, so $R^nF(C)$ does not depend on $I$. If $f$ is a quasi-isomorphism, then so is $\varphi$. By @thm:resl-injective-qis, $\varphi$ is then a homotopy equivalence, and $R^nF(f)$ is an isomorphism. If $C$ is an object $A$ in degree $0$, then $R^nF(C) = R^nF(A)$. In Chapter 13 the complex $F(I)$ itself will be the derived functor.

## A resolution of all pieces

To compute $R^nF(C)$ we want a resolution $I$ that also contains resolutions of the cohomology of $C$. We write $B^p$, $Z^p$ and $H^p$ for the coboundaries, the cocycles and the cohomology of $C$.

::: definition def:grss-cartan-eilenberg (Cartan-Eilenberg resolution) {lean="none: Mathlib has no Cartan Eilenberg resolutions"}
A **Cartan-Eilenberg resolution** of $C$ is a double complex $I$ of injective objects such that $I^{p,q} = 0$ if $q < 0$ or $C^p = 0$, with a morphism of complexes $\eta\colon C \to I^{\bullet,0}$ such that $d_{II}\eta = 0$. For each $p$ the coboundaries, the cocycles and the cohomology of the rows of $I$ at the place $p$ form complexes in the direction $q$. We ask that these three complexes, and the column $I^{p,\bullet}$, are injective resolutions of $B^p$, $Z^p$, $H^p$ and $C^p$ by the maps that $\eta$ induces.
:::

::: theorem thm:grss-cartan-eilenberg (Cartan-Eilenberg resolutions exist) {lean="none: the statement uses Cartan Eilenberg resolutions, which Mathlib does not have"}
1. Every complex $C$ that is bounded below has a Cartan-Eilenberg resolution $I$.
2. The map $\eta\colon C \to \operatorname{Tot}(I)$ is a quasi-isomorphism. So $R^nF(C) \cong H^n(\operatorname{Tot}(F(I)))$.
3. Let $I'$ be a Cartan-Eilenberg resolution of $C'$. Every morphism $C \to C'$ extends to a morphism of double complexes $I \to I'$.
:::

::: proof
*Part 1.* Choose injective resolutions $J_B^p$ of $B^p$ and $J_H^p$ of $H^p$, and take $0$ for the object $0$. By @thm:resl-horseshoe the exact sequences
$$ 0 \to B^p \to Z^p \to H^p \to 0 , \qquad 0 \to Z^p \to C^p \to B^{p+1} \to 0 $$ {#eq:grss-pieces}
have injective resolutions $0 \to J_B^p \to J_Z^p \to J_H^p \to 0$ and $0 \to J_Z^p \to I^{p,\bullet} \to J_B^{p+1} \to 0$. Let $d_I$ be the composite
$$ I^{p,\bullet} \to J_B^{p+1} \to J_Z^{p+1} \to I^{p+1,\bullet} . $$ {#eq:grss-horizontal}
All these maps are morphisms of complexes, so $d_I$ commutes with $d_{II}$. The composite $J_Z^{p+1} \to I^{p+1,\bullet} \to J_B^{p+2}$ is $0$, so $d_I^2 = 0$. The first map in @eq:grss-horizontal is epi and the others are mono. So the cocycles of a row are $J_Z^{p,q}$, the coboundaries at $p + 1$ are $J_B^{p+1,q}$, and the cohomology is $J_H^{p,q}$. The augmentations $\eta$ fit together to a morphism $C \to I^{\bullet,0}$.

*Part 2.* View $C$ as a double complex in the row $q = 0$. The morphism $\eta$ is a quasi-isomorphism on every column. By @cor:chcx-rows-qis, $C \to \operatorname{Tot}(I)$ is a quasi-isomorphism. The objects of $\operatorname{Tot}(I)$ are finite sums of injective objects, so @def:grss-hyperderived applies to it. An additive functor commutes with finite sums, so $F(\operatorname{Tot}(I)) = \operatorname{Tot}(F(I))$.

*Part 3.* First let $f$ be a morphism from an exact sequence $0 \to A' \to A \to A'' \to 0$ to a second one $0 \to D' \to D \to D'' \to 0$. Let $0 \to J' \to J \to J'' \to 0$ and $0 \to K' \to K \to K'' \to 0$ be exact sequences of injective resolutions of them, and let $\varphi'\colon J' \to K'$ be a lift of $f'$. We claim that $\varphi'$ extends to a lift $\varphi\colon J \to K$ of $f$. The sum $A + J'$ inside $J$ is a subcomplex, and $A \cap J' = A'$. So $f$ and $\varphi'$ define a morphism $g\colon A + J' \to K$. The quotient $J/(A + J') = J''/A''$ is acyclic, so $A + J' \to J$ is a quasi-isomorphism. By @prop:resl-qis-hom there is $\varphi_0\colon J \to K$ whose restriction to $A + J'$ is $g + ds + sd$ for some $s$. Since $K$ consists of injective objects, $s$ extends to $J$, and $\varphi = \varphi_0 - ds - sd$ is the morphism that we want.

Now go through the sequences @eq:grss-pieces from left to right, and start where both complexes are $0$. A lift on $J_B^p$ extends to $J_Z^p$, and then to $I^{p,\bullet}$, and this induces a lift on $J_B^{p+1}$. The lifts commute with @eq:grss-horizontal by construction.
:::

@fig:grss-resolution shows the pieces. An exact sequence of injective objects splits. So $I^{p,q}$ is the sum of the injective objects $J_B^{p,q}$, $J_H^{p,q}$ and $J_B^{p+1,q}$, and $d_I$ is the identity from the last piece to the first piece of the next object.

::: figure fig:grss-resolution {fig=a10-grss-resolution width=0.95}
A row of a Cartan-Eilenberg resolution. Each box is an object $I^{p,q}$ with its three pieces. The differential $d_I$ carries the upper piece of one box to the lower piece of the next one. The middle pieces are the cohomology of the row.
:::

## Two spectral sequences

::: theorem thm:grss-hyperderived (Two spectral sequences of a complex) {lean="none: the statement uses hyperderived functors, which Mathlib does not have"}
Let $F$ be additive and let $C$ be bounded below. There are two convergent spectral sequences
$$ {}^{I}E_2^{p,q} = H^p(R^qF(C)) \Rightarrow R^{p+q}F(C) , \qquad {}^{II}E_2^{p,q} = (R^pF)(H^q(C)) \Rightarrow R^{p+q}F(C) . $$ {#eq:grss-two}
Here $R^qF(C)$ on the left is the complex of the objects $R^qF(C^p)$. From page $2$ on both are functors of $C$.
:::

::: proof
Let $I$ be a Cartan-Eilenberg resolution of $C$. The two spectral sequences are those of the double complex $F(I)$ in @thm:dbcx-double. Both converge to $H^{p+q}(\operatorname{Tot}(F(I))) = R^{p+q}F(C)$, since $C$ is bounded below.

For the first one we take the cohomology of the columns first. The column $I^{p,\bullet}$ is an injective resolution of $C^p$, so this gives $R^qF(C^p)$. The cohomology in the direction $p$ is $H^p(R^qF(C))$.

For the second one we take the cohomology of the rows first. The sequences $0 \to J_Z \to I \to J_B \to 0$ and $0 \to J_B \to J_Z \to J_H \to 0$ split at each place, so $F$ keeps them exact. So the cohomology of the row $F(I^{\bullet,q'})$ at the place $p'$ is $F(J_H^{p',q'})$. The complex $J_H^{p',\bullet}$ is an injective resolution of $H^{p'}(C)$. So its cohomology in the direction $q'$ is $(R^{q'}F)(H^{p'}(C))$. In the second spectral sequence the direction $q'$ is counted by $p$, and $p'$ by $q$.

A morphism $C \to C'$ gives a morphism of double complexes by @thm:grss-cartan-eilenberg, and so morphisms of both spectral sequences and of the limits. On page $2$ and on the limit they are the morphisms that the functors in @eq:grss-two induce. So they do not depend on the choice, and neither do the later pages.
:::

::: example ex:grss-two-terms (A complex with two terms)
Let $C$ be the complex $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$ in the degrees $0$ and $1$, and $F = \operatorname{Hom}(M, -)$ for an abelian group $M$. The cohomology of $C$ is $\mathbb{Z}/2$ in degree $1$. So ${}^{II}E_2$ has one row, $q = 1$, and $R^nF(C) \cong \operatorname{Ext}^{n-1}(M, \mathbb{Z}/2)$. The first spectral sequence has the columns $0$ and $1$ and the rows $0$ and $1$. With $\operatorname{Ext}^q$ for $\operatorname{Ext}^q(M, \mathbb{Z})$ it says by @prop:spsq-two-columns that
$$ 0 \to \operatorname{Ext}^{q}/2\operatorname{Ext}^{q} \to \operatorname{Ext}^q(M, \mathbb{Z}/2) \to {}_2\operatorname{Ext}^{q+1} \to 0 $$
is exact, where ${}_2\operatorname{Ext}^{q+1}$ is the kernel of the multiplication by $2$. This is a part of the long exact sequence of $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2 \to 0$.
:::

::: check chk:grss-cartan-eilenberg
1. Let all differentials of $C$ be $0$. Describe a Cartan-Eilenberg resolution of $C$ and $R^nF(C)$.
2. Let $C$ be acyclic. Which of the two spectral sequences shows at once that $R^nF(C) = 0$ for all $n$?
3. Let every $C^p$ be $F$-acyclic, with $F$ left exact. What does ${}^{I}E_2$ say about $R^nF(C)$?
:::
