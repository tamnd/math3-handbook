---
title: Base change
---

## A new base

In the product $X \times_S Y$ the two factors have equal rights. Often we give them different roles. We keep $X$ as the object of interest and use the other factor to change the base.

::: definition def:fpr-base-change (Base change)
Let $X$ be an $S$-scheme and $S' \to S$ a morphism. The **base change of a scheme** $X$ to $S'$ is the $S'$-scheme $X_{S'} = X \times_S S'$, with the second projection as structure morphism. For $S' = \operatorname{Spec} A$ we write $X_A$. An $S$-morphism $u : X \to Y$ gives the $S'$-morphism $u_{S'} = u \times \mathrm{id}_{S'} : X_{S'} \to Y_{S'}$.
:::

::: lean def:fpr-base-change
:::

Let $T$ be an $S'$-scheme. An $S'$-morphism $T \to X_{S'}$ is a pair of an $S$-morphism $T \to X$ and the structure morphism $T \to S'$. So
$$ \operatorname{Hom}_{S'}(T, X_{S'}) = \operatorname{Hom}_S(T, X) . $$ {#eq:fpr-base-change}
The base change has the same points as $X$ with values in $S'$-schemes. For an $S$-scheme given by equations, $X_{S'}$ is given by the same equations. Indeed, for $X = \operatorname{Spec} R[x_1, \dots, x_n]/(F_1, \dots, F_r)$ and $R \to R'$ we have $X_{R'} = \operatorname{Spec} R'[x_1, \dots, x_n]/(F_1, \dots, F_r)$ by @thm:tnsm-right-exact.

::: example ex:fpr-three-changes (Three uses of base change)
1. *Reduction modulo $p$.* For a scheme $X$ over $\mathbb{Z}$ the base change $X_{\mathbb{F}_p}$ is the fibre over $p$. The ring $\mathbb{Z}/m$ for a composite $m$ gives a base change $X_{\mathbb{Z}/m}$ too, but this is not a fibre. For the circle $C$ the scheme $C_{\mathbb{Z}/6}$ is the disjoint union of $C_{\mathbb{F}_2}$ and $C_{\mathbb{F}_3}$. The scheme $C_{\mathbb{Z}/4}$ has the same points as $C_{\mathbb{F}_2}$ and more functions.
2. *Extension of the field.* For a scheme $X$ over a field $k$ and a field $K$ over $k$ we get $X_K$. For a finite Galois extension $K$ of $k$ the Galois group acts on $X_K$ through the second factor. The projection $X_K \to X$ forgets which conjugate a point is. For $k = \mathbb{R}$ a point of $\mathbb{A}^1_{\mathbb{R}}$ with the residue field $\mathbb{C}$ has two points above it, $z$ and $\bar z$.
3. *Two fibres.* Let $R$ be a discrete valuation ring with the maximal ideal $(\pi)$, the residue field $\kappa$ and the field of fractions $K$. The scheme $\operatorname{Spec} R$ has two points. So an $R$-scheme $X$ has two fibres: the *generic fibre* $X_K$, which is an open subscheme, and the *special fibre* $X_\kappa$.
:::

The special fibre can depend on the equations and not only on the generic fibre.

::: example ex:fpr-two-models (Two families with one generic fibre)
Let $R = \mathbb{Z}_{(5)}$, $X = \operatorname{Spec} R[x, y]/(xy - 1)$ and $X' = \operatorname{Spec} R[x, y]/(xy - 5)$. Over $\mathbb{Q}$ the substitution $y \mapsto 5y$ gives an isomorphism of the generic fibres. The special fibre of $X$ is the line over $\mathbb{F}_5$ without a point. The special fibre of $X'$ is the curve $xy = 0$, two lines. So a curve over $\mathbb{Q}$ does not have "the" reduction modulo $5$. First you must choose equations, that is, a scheme over $\mathbb{Z}_{(5)}$ with this generic fibre.
:::

## Properties kept under base change

We say that a property of morphisms is *kept under base change* if for each $X \to S$ with the property, and each $S' \to S$, the morphism $X_{S'} \to S'$ has the property. Such a property passes from $X \to S$ to all fibres. And if a universal object has it, then all objects that come from it have it. The table collects the answers for this volume.

| Property of $X \to S$ | Kept? | Where |
| --- | --- | --- |
| surjective | yes | @exr:fpr-surjective |
| injective | no | @exr:fpr-universally-injective |
| open immersion | yes | @ex:fpr-open-intersection |
| closed immersion | yes | @prop:fpr-immersions |
| quasi-compact, affine, finite type, finite | yes | Chapter 5 |
| separated, proper | yes | Chapter 6 |
| smooth | yes | Chapter 10 |
| flat | yes | Chapter 11 |
| all fibres reduced | no | @ex:fpr-fields |
| all fibres irreducible or connected | no | @sec:fpr-geometric |

The last two rows are not defects of the notion of base change. They show that "reduced" and "irreducible" are the wrong conditions for families. @sec:fpr-geometric gives the right ones.

A chain $S'' \to S' \to S$ gives $(X_{S'})_{S''} = X_{S''}$, since both have the points of $X$ with values in $S''$-schemes. This is the pasting of pullback squares (@prop:lim-pasting). In particular the fibre of $X_{S'}$ over $s' \in S'$ depends only on the fibre of $X$ over the image $s$ of $s'$ and on the extension $\kappa(s) \to \kappa(s')$ (@exr:fpr-pasting).

::: check chk:fpr-base-change
1. Let $X = \operatorname{Spec}\mathbb{Z}[x]/(x^2 - 5)$. Find $X_{\mathbb{F}_5}$, $X_{\mathbb{Z}/25}$ and $X_{\mathbb{Q}}$. Which of them are reduced?
2. Let $U \subseteq S$ be open and $S' \to S$ a morphism with image in $U$. Compare $X_{S'}$ with $(X_U)_{S'}$.
3. Give a third scheme over $\mathbb{Z}_{(5)}$ whose generic fibre is isomorphic to those in @ex:fpr-two-models and whose special fibre is not reduced.
:::
