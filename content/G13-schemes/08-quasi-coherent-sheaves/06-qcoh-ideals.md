---
title: Ideals and algebras
---

## Closed subschemes are sheaves of ideals

::: definition def:qcoh-ideal (Sheaf of ideals) {lean="none: the definition is left to a later pass, with the results that use it"}
A **sheaf of ideals** on a scheme $X$ is an $\mathcal{O}_X$-submodule $\mathcal{I}$ of $\mathcal{O}_X$. So $\mathcal{I}(U)$ is an ideal of $\mathcal{O}_X(U)$ for each open set $U$.
:::

Let $i : Z \to X$ be a closed immersion. By definition $i^\flat : \mathcal{O}_X \to i_\ast\mathcal{O}_Z$ is onto (@def:fpr-immersions). Its kernel $\mathcal{I}_Z$ is a sheaf of ideals, the functions that vanish on $Z$. We get the exact sequence
$$ 0 \to \mathcal{I}_Z \to \mathcal{O}_X \to i_\ast\mathcal{O}_Z \to 0 . $$ {#eq:qcoh-ideal-sequence}
It is shown in @fig:qcoh-ideal. The kernel depends only on the closed subscheme, that is, on the class of the closed immersion.

::: figure fig:qcoh-ideal {fig=g13-qcoh-ideal width=0.95}
The exact sequence of a closed subscheme $Z$, here a curve in a plane $X$. The shaded set or the thick curve is the set of the points at which the stalk is not $0$. For $\mathcal{I}_Z$ and $\mathcal{O}_X$ it is the plane. For $i_\ast\mathcal{O}_Z$ it is the curve. Along the curve the stalk of $\mathcal{I}_Z$ is a proper ideal of $\mathcal{O}_{X,x}$, and elsewhere it is all of $\mathcal{O}_{X,x}$.
:::

::: theorem thm:qcoh-closed (Closed subschemes and ideals) {lean="none: this library has only one direction of the bijection"}
Let $X$ be a scheme. The map $Z \mapsto \mathcal{I}_Z$ is a bijection between the closed subschemes of $X$ and the quasi-coherent sheaves of ideals on $X$. The set $Z$ consists of the points $x$ with $\mathcal{I}_{Z, x} \ne \mathcal{O}_{X, x}$. Moreover $Z \subseteq Z'$ as subschemes exactly when $\mathcal{I}_{Z'} \subseteq \mathcal{I}_Z$.
:::

::: proof
*$\mathcal{I}_Z$ is quasi-coherent.* Let $U$ be an affine open set. By @cor:fpr-closed-pieces $i^{-1}(U)$ is the closed subscheme of $U$ with an ideal $I_U$ of $\mathcal{O}_X(U)$, and $\Gamma(U, i_\ast\mathcal{O}_Z) = \mathcal{O}_X(U)/I_U$. So $\mathcal{I}_Z(U) = I_U$. For $f \in \mathcal{O}_X(U)$ the ideal of $i^{-1}(U_f)$ is $I_U \cdot \mathcal{O}_X(U)_f = (I_U)_f$. This is the condition in part 3 of @thm:qcoh-affine.

*The map is bijective.* Let $\mathcal{I}$ be a quasi-coherent sheaf of ideals, and $I_U = \mathcal{I}(U)$ for affine open $U$. By part 3 of @thm:qcoh-affine $I_{U_f} = (I_U)_f$, and this is the ideal of $\mathcal{O}_X(U)_f$ that $I_U$ generates. So by @lem:fpr-ideals there is exactly one closed subscheme $Z$ with $Z \cap U = V(I_U)$ for all $U$. Then $\mathcal{I}_Z(U) = I_U = \mathcal{I}(U)$ for all affine $U$. These sets are a basis, so $\mathcal{I}_Z = \mathcal{I}$.

*Points and inclusions.* The point $x$ lies in $Z$ exactly when the stalk of $i_\ast\mathcal{O}_Z = \mathcal{O}_X/\mathcal{I}_Z$ at $x$ is not $0$. On an affine open set the last claim is part of @thm:fpr-closed-affine, and both inclusions can be tested on affine open sets.
:::

In @ex:qcoh-dvr the submodule $(0, K)$ of $\mathcal{O}_X$ is a sheaf of ideals that is not quasi-coherent. The quotient $\mathcal{O}_X/(0, K)$ has the stalk $A$ at the closed point $s$ and $0$ at $\eta$. But a closed subscheme with the one point $s$ has a ring $A/(\pi^n)$ with $n \ge 1$. So $(0, K)$ gives no closed subscheme, as in @exr:fpr-dvr-ideal.

::: example ex:qcoh-ideal-operations (Operations with closed subschemes)
Let $Z$ and $Z'$ be closed subschemes of $X$.

- The intersection $Z \cap Z'$ has the sheaf of ideals $\mathcal{I}_Z + \mathcal{I}_{Z'}$ (@def:fpr-intersection).
- The sheaf $\mathcal{I}_Z \cap \mathcal{I}_{Z'}$ is quasi-coherent by @prop:qcoh-operations. Its closed subscheme has the points $Z \cup Z'$.
- For $U$ affine let $N_U$ be the ideal of the nilpotent elements of $\mathcal{O}_X(U)$. If $a/f^n$ is nilpotent in $\mathcal{O}_X(U)_f$, then $f^m a$ is nilpotent in $\mathcal{O}_X(U)$ for some $m$. So the ideals $N_U$ satisfy the condition of @lem:fpr-ideals, and they come from a closed subscheme. It is $X_{\mathrm{red}}$ (@prop:fpr-reduced), and @thm:qcoh-closed gives its sheaf of ideals.
:::

On a locally Noetherian scheme each quasi-coherent sheaf of ideals is coherent. So the closed subschemes belong to the coherent quotients $\mathcal{O}_X/\mathcal{I}$ of the algebra $\mathcal{O}_X$.

## Affine morphisms are sheaves of algebras

An affine scheme over $\operatorname{Spec} A$ is an $A$-algebra. What is an affine morphism to a scheme $X$? It is a sheaf of algebras. A *quasi-coherent $\mathcal{O}_X$-algebra* is a sheaf of commutative rings $\mathcal{A}$ with a homomorphism $\mathcal{O}_X \to \mathcal{A}$ that makes $\mathcal{A}$ a quasi-coherent $\mathcal{O}_X$-module.

::: theorem thm:qcoh-relative-spec (The relative spectrum) {lean="none: the proof needs the relative spectrum of a quasi-coherent sheaf of algebras, which this library has not stated yet"}
Let $X$ be a scheme and $\mathcal{A}$ a quasi-coherent $\mathcal{O}_X$-algebra.

1. There is an affine morphism $\pi : \operatorname{Spec}_X \mathcal{A} \to X$ with an isomorphism $\pi_\ast\mathcal{O} \cong \mathcal{A}$ of $\mathcal{O}_X$-algebras. For affine open $U \subseteq X$ the scheme $\pi^{-1}(U)$ is $\operatorname{Spec}\mathcal{A}(U)$.
2. For each morphism $t : T \to X$ there is a bijection, natural in $T$, between the $X$-morphisms $T \to \operatorname{Spec}_X\mathcal{A}$ and the homomorphisms $\mathcal{A} \to t_\ast\mathcal{O}_T$ of $\mathcal{O}_X$-algebras.
3. Each affine morphism $f : Y \to X$ is isomorphic to $\operatorname{Spec}_X f_\ast\mathcal{O}_Y \to X$.
:::

::: proof
1. For an affine open set $U$ let $Y_U = \operatorname{Spec}\mathcal{A}(U)$, with the morphism $\pi_U : Y_U \to U$. Let $V \subseteq U$ be affine and open. The restriction to $V$ is the pullback under $V \to U$, so $\mathcal{A}(V) = \mathcal{O}_X(V) \otimes_{\mathcal{O}_X(U)} \mathcal{A}(U)$ by part 3 of @prop:qcoh-tilde-rules. This means $Y_V = V \times_U Y_U$ (@lem:fpr-affine). So $Y_V \to Y_U$ is an open immersion with the image $\pi_U^{-1}(V)$ (@lem:fpr-open).

   Let $U$ and $U'$ be affine open sets. For each affine $V \subseteq U \cap U'$ the open subschemes $\pi_U^{-1}(V)$ and $\pi_{U'}^{-1}(V)$ are both identified with $Y_V$. For $V' \subseteq V$ the identifications agree, since the restriction maps of $\mathcal{A}$ compose. So they glue to an isomorphism from $\pi_U^{-1}(U \cap U')$ to $\pi_{U'}^{-1}(U \cap U')$ (@prop:lrs-glue-morphisms). The cocycle condition holds, because over each affine $V \subseteq U \cap U' \cap U''$ all three pieces are identified with $Y_V$. By @thm:schm-glue the $Y_U$ glue to a scheme $Y$, and the $\pi_U$ glue to $\pi : Y \to X$ with $\pi^{-1}(U) = Y_U$. The affine open sets $U$ cover $X$, so $\pi$ is affine (@thm:mph-affine-local). The sections of $\pi_\ast\mathcal{O}_Y$ over $U$ are $\mathcal{A}(U)$, compatible with restriction. So $\pi_\ast\mathcal{O}_Y \cong \mathcal{A}$ (@exr:lrs-basis-morphisms), and this respects products because it does so on a basis.
2. An $X$-morphism $h : T \to Y$ is a family of $U$-morphisms $h_U : t^{-1}(U) \to Y_U$ for all affine open $U$ that agree over $V \subseteq U$. By @thm:aff-adjunction $h_U$ is a homomorphism of $\mathcal{O}_X(U)$-algebras $\mathcal{A}(U) \to \Gamma(t^{-1}(U), \mathcal{O}_T) = (t_\ast\mathcal{O}_T)(U)$. The condition on $V \subseteq U$ says that these maps commute with restriction. By @exr:lrs-basis-morphisms such a family is a morphism of sheaves, and it respects products because it does so on a basis.
3. An affine morphism is quasi-compact and quasi-separated, so $\mathcal{A} = f_\ast\mathcal{O}_Y$ is quasi-coherent (@thm:qcoh-direct-image). By part 2 the identity of $\mathcal{A}$ gives an $X$-morphism $Y \to \operatorname{Spec}_X\mathcal{A}$. Over an affine open set $U$ it is the canonical morphism $f^{-1}(U) \to \operatorname{Spec}\Gamma(f^{-1}(U), \mathcal{O}_Y)$. This is an isomorphism, because $f^{-1}(U)$ is affine.
:::

The scheme $\operatorname{Spec}_X \mathcal{A}$ is the **relative spectrum** of $\mathcal{A}$. For $X = \operatorname{Spec} A$ it is $\operatorname{Spec}\Gamma(X, \mathcal{A})$.

::: example ex:qcoh-relative-spec (Four sheaves of algebras)
- The polynomials $\mathcal{A} = \mathcal{O}_X[x_1, \dots, x_n]$ give affine space $\mathbb{A}^n_X$. By part 2 a morphism $T \to \mathbb{A}^n_X$ over $X$ is a choice of $n$ functions on $T$.
- For a quasi-coherent sheaf of ideals $\mathcal{I}$ the algebra $\mathcal{O}_X/\mathcal{I}$ gives the closed subscheme of @thm:qcoh-closed.
- Let $X$ be an integral scheme and $\nu : X' \to X$ its normalization (@thm:mph-normalization). The morphism $\nu$ is integral, so it is affine, and $\mathcal{A} = \nu_\ast\mathcal{O}_{X'}$ is quasi-coherent by @thm:qcoh-direct-image. For affine nonempty $U$ the ring $\mathcal{A}(U)$ is the integral closure of $\mathcal{O}_X(U)$ in the function field.
- Let $\mathcal{F}$ be a quasi-coherent sheaf. The module $\mathcal{O}_X \oplus \mathcal{F}$ becomes an algebra with $(a, s)(b, t) = (ab, at + bs)$. Its spectrum has the same points as $X$, and $\mathcal{F}$ is a sheaf of ideals with the square $0$ in it.
:::

::: check chk:qcoh-ideals
1. Let $x$ be a closed point of $X = \mathbb{P}^1_k$ with the coordinates $(0 : 1)$. Describe $\mathcal{I}_x$ on the two standard affine pieces. Which of the restrictions are free?
2. For which closed subschemes $Z$ of an integral scheme $X$ is $\mathcal{I}_Z$ the sheaf $0$? For which is it $\mathcal{O}_X$?
3. Let $\mathcal{A} = \mathcal{O}_X \times \mathcal{O}_X$. What is $\operatorname{Spec}_X\mathcal{A}$? What is it for $\mathcal{A} = 0$?
4. Let $j : U \to X$ be the inclusion of the punctured plane in the plane. Compute $\operatorname{Spec}_X j_\ast\mathcal{O}_U$. Why is it not $U$?
:::
