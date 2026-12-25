---
title: The reduced structure and the image
---

## Closed subschemes from ideals

To define a closed subscheme of a scheme $X$ we give an ideal for each affine open set. The ideals must agree on smaller sets.

::: lemma lem:fpr-ideals (Closed subschemes from ideals) {lean="none: the proof is long and is left to a later pass"}
Let $X$ be a scheme. For each affine open set $U$ let $I_U$ be an ideal of $\mathcal{O}_X(U)$ such that $I_{U_f} = I_U\,\mathcal{O}_X(U)_f$ for each $f \in \mathcal{O}_X(U)$.

1. There is exactly one closed subscheme $i : Z \to X$ with $i^{-1}(U) = \operatorname{Spec}\mathcal{O}_X(U)/I_U$ for each affine open set $U$.
2. A morphism $g : T \to X$ factors through $Z$ exactly when $g^\flat(I_U) = 0$ in $\Gamma(g^{-1}(U), \mathcal{O}_T)$ for all members $U$ of one affine open cover.
:::

::: proof
1. Let $Z_U = \operatorname{Spec}\mathcal{O}_X(U)/I_U$, a closed subscheme of $U$. Let $U$ and $V$ be affine open sets. By part 3 of @prop:schm-basis the set $U \cap V$ is covered by open sets $W$ that are basic open sets of $U$ and of $V$. By the condition on the ideals the preimage of $W$ in $Z_U$ is $Z_W$, and so is the preimage of $W$ in $Z_V$. This gives an isomorphism over $W$ between the two preimages. An isomorphism over $W$ is unique, because a morphism factors through a closed immersion in at most one way (@cor:fpr-closed-pieces). So these isomorphisms agree on overlaps, and they glue to an isomorphism over $U \cap V$ between the preimages of $U \cap V$ in $Z_U$ and in $Z_V$. The cocycle condition holds by the same uniqueness. By @thm:schm-glue the $Z_U$ glue to a scheme $Z$ with a morphism $i$ to $X$. As in @eq:fpr-preimage, $i^{-1}(U) = Z_U$. So $i$ is a closed immersion over each $U$, and hence a closed immersion.

   If $Z'$ is another such closed subscheme, then over each $U$ there is exactly one isomorphism to $Z$ over $U$, and these isomorphisms glue.
2. If $g = i \circ h$, then $g^\flat(I_U) = h^\flat(i^\flat(I_U)) = 0$. Conversely, let $g^\flat(I_U) = 0$ for the members of the cover. By part 3 of @prop:aff-closed there is a unique $h_U : g^{-1}(U) \to Z_U$ with $i \circ h_U = g$. The $h_U$ agree on overlaps by uniqueness, and they glue.
:::

By @cor:fpr-closed-pieces each closed subscheme comes from such a family of ideals. Chapter 8 packs the family into one sheaf of ideals. Not each sheaf of ideals gives a closed subscheme (@exr:fpr-dvr-ideal).

## The reduced structure

::: proposition prop:fpr-reduced (The reduced structure on a closed set) {lean="none: the proof is long and is left to a later pass"}
Let $Z$ be a closed subset of a scheme $X$. There is exactly one reduced closed subscheme of $X$ with the underlying set $Z$. On an affine open set $U$ its ideal is
$$ I_U = \{ a \in \mathcal{O}_X(U) : a(x) = 0 \text{ for all } x \in Z \cap U \} . $$ {#eq:fpr-vanishing}
Let $T$ be a reduced scheme and $g : T \to X$ a morphism with $g(T) \subseteq Z$. Then $g$ factors through this closed subscheme in exactly one way.
:::

::: proof
*The ideals agree.* Let $f \in \mathcal{O}_X(U)$. A fraction $a/f^n$ in $\mathcal{O}_X(U)_f$ vanishes at all points of $Z \cap U_f$ exactly when $af$ vanishes at all points of $Z \cap U$. This means $af \in I_U$. So $I_{U_f} = I_U\,\mathcal{O}_X(U)_f$, and @lem:fpr-ideals gives a closed subscheme.

*Set and functions.* Let $U = \operatorname{Spec} A$. By @thm:prsp-correspondence $I_U$ is the radical ideal of the closed set $Z \cap U$. So $V(I_U) = Z \cap U$, and $A/I_U$ is a reduced ring.

*Uniqueness.* Let $Z'$ be a reduced closed subscheme with the same set. Over $U$ it is $\operatorname{Spec} A/J$ for a radical ideal $J$ with $V(J) = Z \cap U$. A radical ideal is determined by its closed set, so $J = I_U$.

*Morphisms from reduced schemes.* Let $a \in I_U$. The function $g^\flat(a)$ on $g^{-1}(U)$ has the value $0$ at each point $t$, because $a(g(t)) = 0$ (@prop:lrs-vanish). On an affine open set of $g^{-1}(U)$ the function lies in all prime ideals, so it is nilpotent. The scheme $T$ is reduced, so $g^\flat(a) = 0$. Now use part 2 of @lem:fpr-ideals. The factorization is unique by @cor:fpr-closed-pieces.
:::

We call it the **reduced induced structure** on $Z$. For $Z = X$ we write $X_{\mathrm{red}}$. This is the closed subscheme with the ideals of nilpotent functions on affine open sets, and each morphism $T \to X$ from a reduced scheme factors through $X_{\mathrm{red}}$. So a morphism $u : X \to Y$ gives a morphism $X_{\mathrm{red}} \to Y_{\mathrm{red}}$.

::: pitfall pit:fpr-reduced (Where reduced is needed)
1. *The scheme $T$.* Let $X = \operatorname{Spec} k[\varepsilon]$. The identity of $X$ has its image in the set of $X_{\mathrm{red}} = \operatorname{Spec} k$, but it does not factor through $X_{\mathrm{red}}$. The function $\varepsilon$ would go to $0$.
2. *Intersections.* The conic and its tangent line in @ex:fpr-conic-lines are reduced, but their intersection is not. The operation "take the reduced structure" loses the multiplicity $2$.
:::

Now we can compare the two orders in the definition of an immersion. Let $i : Z \to U$ be a closed immersion with a reduced $Z$, and let $U$ be open in $X$. Give the closure $\overline{Z}$ of $i(Z)$ in $X$ the reduced structure. Then $\overline{Z} \cap U$ is a reduced closed subscheme of $U$ with the set $i(Z)$. So it is $Z$, and $Z \to X$ is the open immersion $Z \to \overline{Z}$ followed by a closed immersion.

## The image of a morphism

The image of a morphism is a set. We look for a closed subscheme that contains the image and that is as small as possible. We call a morphism $g : T \to X$ *quasi-compact* if $g^{-1}(U)$ is quasi-compact for each affine open set $U$ of $X$. Chapter 5 studies these morphisms. If $T$ and $X$ are affine, then $g^{-1}(U) = T \times_X U$ is affine by @lem:fpr-affine, so $g$ is quasi-compact.

::: proposition prop:fpr-image (The scheme-theoretic image) {lean="none: the proof is long and is left to a later pass"}
Let $g : T \to X$ be a quasi-compact morphism. The ideals $I_U = \ker\big(\mathcal{O}_X(U) \to \Gamma(g^{-1}(U), \mathcal{O}_T)\big)$ define a closed subscheme $Z$ of $X$.

1. The morphism $g$ factors through $Z$. If $g$ factors through a closed subscheme $Z'$, then $Z \to X$ factors through $Z'$.
2. The underlying set of $Z$ is the closure of $g(T)$.
3. If $T$ is reduced, then $Z$ is the reduced structure on this closure.
:::

::: proof
*The ideals agree.* Let $U$ be affine, $f \in \mathcal{O}_X(U)$ and $T' = g^{-1}(U)$. The function $f$ gives a function $f'$ on $T'$, and $g^{-1}(U_f) = T'_{f'}$. Let $a/f^n$ be in the kernel for $U_f$. Then the pullback $a'$ of $a$ is $0$ on $T'_{f'}$. The scheme $T'$ is quasi-compact, so $f'^m a' = 0$ on $T'$ for some $m$, by part 1 of @lem:schm-qcqs. So $f^ma \in I_U$ and $a/f^n \in I_U\,\mathcal{O}_X(U)_f$. The other inclusion is clear from the definition of $I_U$. So @lem:fpr-ideals applies.

1. The first sentence is part 2 of @lem:fpr-ideals. Let $g$ factor through $Z'$, with the ideals $I'_U$. Then $I'_U$ goes to $0$ in $\Gamma(g^{-1}(U), \mathcal{O}_T)$, so $I'_U \subseteq I_U$. By the same lemma $Z \to X$ factors through $Z'$.
2. The set of $Z$ is closed and contains $g(T)$. Let $x \in X$ be a point outside of the closure of $g(T)$. Take an affine open set $U$ around $x$ that does not meet $g(T)$. Then $g^{-1}(U) = \varnothing$, and its ring is $0$. So $I_U = \mathcal{O}_X(U)$, and $x \notin Z$.
3. If $T$ is reduced, the ring $\Gamma(g^{-1}(U), \mathcal{O}_T)$ is reduced. So $\mathcal{O}_X(U)/I_U$, a subring of it, is reduced. Use the uniqueness in @prop:fpr-reduced.
:::

The closed subscheme $Z$ is the **scheme-theoretic image** of $g$. For $T = \operatorname{Spec} B$ and $X = \operatorname{Spec} A$ it is $\operatorname{Spec}$ of the image of $A \to B$.

::: example ex:fpr-images (Two images)
Let $k$ be a field.

1. The morphism $\mathbb{A}^1_k \to \mathbb{A}^2_k$, $t \mapsto (t^2, t^3)$, belongs to $k[x, y] \to k[t]$. The kernel is $(y^2 - x^3)$, since modulo this polynomial each element is $a(x) + b(x)y$, and it goes to $a(t^2) + b(t^2)t^3$ with even and odd powers of $t$. So the scheme-theoretic image is the cuspidal cubic. The morphism from the line to it is bijective, but it is not an isomorphism. Outside the origin $t = y/x$ is an inverse, and over the origin $k[t]/(t^2, t^3)$ has one prime ideal.
2. *A limit of two points.* Let $T$ be the closed subscheme $x(x - t) = 0$ of $\operatorname{Spec} k[t, t^{-1}, x]$. It consists of the points $0$ and $t$ on a line, for $t \ne 0$. Its image in $\operatorname{Spec} k[t, x]$ is $\operatorname{Spec} k[t, x]/(x^2 - tx)$, because $t$ is not a zero divisor in this ring. The fibre over $t = 0$ is $\operatorname{Spec} k[x]/(x^2)$. Two points that meet become one point with multiplicity $2$.
:::

If $g$ is not quasi-compact, part 2 can fail. In @exr:fpr-thickenings the image of $g$ is one closed point of the line, but the whole line is the only closed subscheme through which $g$ factors.

::: check chk:fpr-reduced
1. Let $X = \operatorname{Spec}\mathbb{Z}/72$. Find $X_{\mathrm{red}}$ and all closed subschemes of $X$.
2. What is the scheme-theoretic image of an open immersion $D(f) \to \operatorname{Spec} A$, when $A$ is a domain and $f \ne 0$? And when $f$ is nilpotent?
3. Is $(X_K)_{\mathrm{red}} = (X_{\mathrm{red}})_K$ for a scheme $X$ over a field $k$ and a field $K$ over $k$?
:::
