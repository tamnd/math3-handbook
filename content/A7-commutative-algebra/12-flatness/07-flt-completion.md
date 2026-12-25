---
title: Completion is flat
---

Let $\hat{A}$ be the $I$-adic completion of a ring $A$ (@def:acmp-completion). For a finitely generated module $M$ over a Noetherian ring, Chapter 8 proved two facts. Completion keeps short exact sequences of finitely generated modules exact (@thm:acmp-exact), and $\alpha_M : \hat{A} \otimes_A M \to \hat{M}$ is an isomorphism (@prop:acmp-tensor). Neither fact extends to all modules. For example, take $A = \mathbb{Z}$ and $I = (p)$. Then $\hat{A} \otimes \mathbb{Q} = \mathbb{Z}_p \otimes \mathbb{Q} \ne 0$, while $\hat{\mathbb{Q}} = 0$ because $p^n\mathbb{Q} = \mathbb{Q}$. Still, $\hat{A} \otimes_A -$ is exact on all modules, because flatness needs to be tested only on ideals.

::: proposition prop:flt-completion (Completion is flat)
Let $A$ be a Noetherian ring, $I$ an ideal and $\hat{A}$ the $I$-adic completion of $A$.

1. $\hat{A}$ is flat over $A$.
2. $\hat{A}$ is faithfully flat over $A$ exactly when $I$ lies in the Jacobson radical of $A$, that is, in every maximal ideal.
:::

::: proof
1. Let $J$ be an ideal of $A$. It is finitely generated, since $A$ is Noetherian. By part 2 of @thm:acmp-exact for $0 \to J \to A \to A/J \to 0$, the map $\hat{J} \to \hat{A}$ is injective. The square
$$ \begin{array}{ccc} \hat{A} \otimes_A J & \longrightarrow & \hat{A} \otimes_A A \\ \downarrow & & \downarrow \\ \hat{J} & \longrightarrow & \hat{A} \end{array} $$ {#eq:flt-completion-square}
commutes, and its vertical maps $\alpha_J$ and $\alpha_A$ are isomorphisms by @prop:acmp-tensor. So $\hat{A} \otimes_A J \to \hat{A}$ is injective, and $\hat{A}$ is flat by @thm:flt-ideal-criterion.
2. Let $\mathfrak{m}$ be a maximal ideal. By @thm:tnsm-quotient of A6 and @prop:acmp-tensor, $\hat{A}/\mathfrak{m}\hat{A}$ is the $I$-adic completion of $A/\mathfrak{m}$. If $I \subseteq \mathfrak{m}$, then $I^n(A/\mathfrak{m}) = 0$ for $n \ge 1$, and the completion is $A/\mathfrak{m} \neq 0$. If $I \not\subseteq \mathfrak{m}$, then $I(A/\mathfrak{m}) = A/\mathfrak{m}$, and the completion is $0$. So $\mathfrak{m}\hat{A} \ne \hat{A}$ holds for all $\mathfrak{m}$ exactly when $I$ lies in all of them. Apply @thm:flt-faithful.
:::

::: lean prop:flt-completion
:::

The two parts look as follows for $A = \mathbb{Z}$ and $I = (p)$. The ring $\mathbb{Z}_p$ of $p$-adic integers is flat over $\mathbb{Z}$, which also follows from its having no torsion. It is not faithfully flat, since $\ell\mathbb{Z}_p = \mathbb{Z}_p$ for every prime $\ell \neq p$. The map $\mathbb{Z}_{(p)} \to \mathbb{Z}_p$ is faithfully flat. So a linear system over $\mathbb{Z}_{(p)}$ with a solution in $\mathbb{Z}_p$ has one in $\mathbb{Z}_{(p)}$, by the remark after @eq:flt-contract. Nonlinear equations behave differently: $x^2 = 2$ has a solution in $\mathbb{Z}_7$, by Hensel's lemma, and none in $\mathbb{Z}_{(7)}$. Likewise $k[x] \to k[[x]]$ is flat for the $(x)$-adic completion, and $k[x]_{(x)} \to k[[x]]$ is faithfully flat.

Let $(A, \mathfrak{m})$ be a Noetherian local ring and $\hat{A}$ its $\mathfrak{m}$-adic completion. It is a Noetherian local ring with the maximal ideal $\mathfrak{m}\hat{A}$ (@thm:acmp-noetherian, @prop:acmp-local). So $A \to \hat{A}$ is a flat local homomorphism, and its fibre ring $\hat{A}/\mathfrak{m}\hat{A}$ is a field. Hence @eq:flt-dimension gives $\dim \hat{A} = \dim A$, which Chapter 9 proved with Hilbert-Samuel functions (@cor:hsam-completion). And @eq:flt-contract gives $J\hat{A} \cap A = J$ for every ideal $J$ again (@cor:acmp-embeds).

The proof needs a Noetherian ring for @thm:acmp-exact, which rests on the Artin-Rees lemma, and for @prop:acmp-tensor.

::: check chk:flt-completion
1. Let $A = \mathbb{Z}/6$ and $I = (2)$. Find $\hat{A}$, and check both parts of @prop:flt-completion.
2. Is $k[x, y] \to k[[x, y]]$ faithfully flat?
3. Why does $\hat{\mathbb{Q}} = 0$ not contradict that $\mathbb{Z}_p$ is flat over $\mathbb{Z}$?
:::
