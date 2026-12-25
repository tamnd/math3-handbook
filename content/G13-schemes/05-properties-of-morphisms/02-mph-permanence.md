---
title: Properties of morphisms
---

## Three questions for a property

Let $f : X \to S$ be a morphism. For an open set $V \subseteq S$ we write $f^{-1}(V) \to V$ for the restriction of $f$. It is the base change of $f$ to $V$ (@lem:fpr-open). Let $\mathbf{P}$ be a property of morphisms. We ask three questions.

1. Is $\mathbf{P}$ *local on the target*? This means: for each open cover $S = \bigcup_i V_i$, the morphism $f$ has $\mathbf{P}$ exactly when all $f^{-1}(V_i) \to V_i$ have $\mathbf{P}$.
2. Is $\mathbf{P}$ *kept under composition*? If $f : X \to Y$ and $g : Y \to S$ have $\mathbf{P}$, then $g \circ f$ must have $\mathbf{P}$.
3. Is $\mathbf{P}$ kept under base change, as in @sec:fpr-base-change?

@fig:mph-permanence shows the last two questions.

::: figure fig:mph-permanence {fig=g13-mph-permanence width=0.95}
The questions 2 and 3 as diagrams. Left: two morphisms with the property $\mathbf{P}$, and the composite. Right: a morphism with the property $\mathbf{P}$, and its base change to $S'$. The dashed arrows are those that must have $\mathbf{P}$ too.
:::

The property "surjective" has all three answers yes (@exr:fpr-surjective for the third). The property "injective" is local on the target and kept under composition, but it is not kept under base change (@exr:fpr-universally-injective).

If a property is kept under composition and base change, then it is kept under products: when $X \to X'$ and $Y \to Y'$ have it, so has $X \times_S Y \to X' \times_S Y'$ (@exr:fpr-pasting).

## From one affine cover to all affine open sets

Many properties of $f : X \to Y$ are conditions on the sets $f^{-1}(V)$ for all affine open sets $V$ of $Y$. We want to test them on one affine cover. For rings this is @lem:schm-communication. The same argument works for a condition on open sets.

::: lemma lem:mph-communication (Communication on the target) {lean="none: the proof is long and is left to a later pass"}
Let $Y$ be a scheme and $\mathbf{Q}$ a condition on affine open sets of $Y$ with two properties.

1. *Down.* If $V$ satisfies $\mathbf{Q}$, then $V_a$ satisfies $\mathbf{Q}$ for every $a \in \mathcal{O}_Y(V)$.
2. *Up.* Let $a_1, \dots, a_n$ generate the ideal $\mathcal{O}_Y(V)$. If all $V_{a_i}$ satisfy $\mathbf{Q}$, then $V$ satisfies $\mathbf{Q}$.

If $Y$ has a cover by affine open sets $V_i$ that satisfy $\mathbf{Q}$, then every affine open set of $Y$ satisfies $\mathbf{Q}$.
:::

::: proof
Let $V$ be affine and $y \in V$. Choose $i$ with $y \in V_i$. By part 3 of @prop:schm-basis there is an open set $W$ around $y$ that is a basic open set of $V$ and of $V_i$. By *Down* for $V_i$ the set $W$ satisfies $\mathbf{Q}$. So $V$ is covered by basic open sets $V_a$ that satisfy $\mathbf{Q}$. Finitely many of them cover $V$, and then their functions $a$ generate the ideal $\mathcal{O}_Y(V)$. Now use *Up*.
:::

## Quasi-compact and quasi-separated morphisms

::: definition def:mph-quasi-compact (Quasi-compact morphism)
A morphism $f : X \to Y$ is a **quasi-compact morphism** if $f^{-1}(V)$ is quasi-compact for each affine open set $V$ of $Y$. It is a *quasi-separated morphism* if each $f^{-1}(V)$ is a quasi-separated scheme (@def:schm-qcqs).
:::

::: lean def:mph-quasi-compact
:::

This is the condition that @prop:fpr-image needs. If $X$ is a Noetherian scheme, then each subset of $X$ is quasi-compact, so each morphism from $X$ is quasi-compact and quasi-separated. So the conditions can fail only outside of the Noetherian world or for infinite unions.

::: example ex:mph-quasi-compact (Two morphisms that are not quasi-compact)
1. Let $X$ be the disjoint union of infinitely many copies of $\operatorname{Spec} k$. Then $X \to \operatorname{Spec} k$ is not quasi-compact. It is quasi-separated, because a quasi-compact open subset of $X$ is finite.
2. Let $Y = \operatorname{Spec} k[x_1, x_2, \dots]$ with infinitely many variables, and let $U$ be the open set of the points where some $x_i$ is not zero. The inclusion $U \to Y$ is not quasi-compact. The preimage of $Y$ is $U$, and no finite number of the sets $D(x_i)$ covers $U$: the point with $x_{n + 1} = 1$ and all other coordinates $0$ is not in $D(x_1) \cup \dots \cup D(x_n)$.
:::

## Affine morphisms

::: definition def:mph-affine (Affine morphism)
A morphism $f : X \to Y$ is an **affine morphism** if $f^{-1}(V)$ is affine for each affine open set $V$ of $Y$.
:::

::: lean def:mph-affine
:::

Each morphism $\operatorname{Spec} B \to \operatorname{Spec} A$ is affine, because the preimage of an affine open set $V$ is the affine scheme $\operatorname{Spec} B \times_{\operatorname{Spec} A} V$ (@lem:fpr-affine). Closed immersions are affine by @cor:fpr-closed-pieces. The projection $\mathbb{A}^n_S \to S$ is affine.

The inclusion of the plane without the origin into the plane is not affine. The preimage of the whole plane is the plane without the origin, and it is not affine (@prop:aff-punctured).

::: theorem thm:mph-affine-local (One affine cover is enough) {lean="none: the proof is long and is left to a later pass"}
Let $f : X \to Y$ be a morphism and $Y = \bigcup_i V_i$ a cover by affine open sets.

1. If all $f^{-1}(V_i)$ are quasi-compact, then $f$ is quasi-compact. If all $f^{-1}(V_i)$ are quasi-separated, then $f$ is quasi-separated.
2. If all $f^{-1}(V_i)$ are affine, then $f$ is affine.
:::

::: proof
We check the two conditions of @lem:mph-communication. Let $V = \operatorname{Spec} A$ be an affine open set of $Y$, let $W = f^{-1}(V)$, and for $a \in A$ let $a' = f^\flat(a) \in \Gamma(W, \mathcal{O}_X)$. Then $f^{-1}(V_a) = W_{a'}$ by @eq:aff-preimage. If $U$ is an affine open set of $W$, then $U \cap W_{a'}$ is a basic open set of $U$. So it is affine and in particular quasi-compact.

*Quasi-compact.* If $W$ is a finite union of affine open sets $U_j$, then $W_{a'}$ is the finite union of the affine sets $U_j \cap W_{a'}$. This is *Down*. If $V$ is the union of $V_{a_1}, \dots, V_{a_n}$, then $W$ is the finite union of the sets $W_{a_i'}$. This is *Up*.

*Quasi-separated.* An open subscheme of a quasi-separated scheme is quasi-separated. This is *Down*. For *Up*, let $W$ be the union of quasi-separated sets $W_i = W_{a_i'}$, for $i = 1, \dots, n$. Let $U$ and $U'$ be quasi-compact open sets of $W$. Each is a finite union of affine open sets, so we may take $U$ and $U'$ affine. Then $U \cap W_i$ and $U' \cap W_i$ are quasi-compact open sets of $W_i$, so $U \cap U' \cap W_i$ is quasi-compact. The set $U \cap U'$ is the union of these $n$ sets.

*Affine.* If $W = \operatorname{Spec} B$, then $W_{a'} = \operatorname{Spec} B_{a'}$. This is *Down*. For *Up*, let $a_1, \dots, a_n$ generate the ideal $A$, and let all $W_{a_i'}$ be affine. From $1 = \sum_i c_i a_i$ in $A$ we get $1 = \sum_i c_i' a_i'$ in $\Gamma(W, \mathcal{O}_X)$. So the functions $a_i'$ generate the ideal $\Gamma(W, \mathcal{O}_X)$, and the sets $W_{a_i'}$ are affine. By @thm:schm-affine-criterion the scheme $W$ is affine.
:::

So all three properties are local on the target. To see this, let $Y = \bigcup_i V_i$ be any open cover for which all $f^{-1}(V_i) \to V_i$ have the property. The affine open sets that lie in some $V_i$ cover $Y$, and the theorem applies.

::: proposition prop:mph-permanence (Composition and base change)
The properties quasi-compact, quasi-separated and affine are kept under composition and under base change.
:::

::: proof
*Composition.* Let $f : X \to Y$ and $g : Y \to S$ be morphisms and $V \subseteq S$ affine and open. If $f$ and $g$ are affine, then $g^{-1}(V)$ is affine, and so is $f^{-1}(g^{-1}(V))$. If $f$ and $g$ are quasi-compact, then $g^{-1}(V)$ is a finite union of affine open sets $V_j$. So $f^{-1}(g^{-1}(V))$ is the finite union of the quasi-compact sets $f^{-1}(V_j)$. For quasi-separated morphisms, part 2 of @exr:mph-quasi-compact-base-change treats composition and base change.

*Base change.* Let $X \to S$ have the property and let $S' \to S$ be a morphism. Cover $S'$ by affine open sets $T_i$ whose images lie in affine open sets $V_i$ of $S$. The preimage of $T_i$ in $X_{S'}$ is $X_i \times_{V_i} T_i$, where $X_i$ is the preimage of $V_i$ in $X$. By @thm:mph-affine-local it is enough to look at one $i$. So let $S = \operatorname{Spec} A$ and $S' = \operatorname{Spec} A'$. If $X = \operatorname{Spec} B$, then $X_{S'} = \operatorname{Spec}(B \otimes_A A')$ is affine. The quasi-compact case is part 1 of @exr:mph-quasi-compact-base-change.
:::

::: lean prop:mph-permanence
:::

::: check chk:mph-permanence
1. Show that "injective" is kept under composition and is local on the target. Is "the fibres are finite sets" kept under composition?
2. Is the projection $\mathbb{P}^1_{\mathbb{Z}} \to \operatorname{Spec}\mathbb{Z}$ an affine morphism? Is it quasi-compact?
3. Let $f : X \to Y$ be an affine morphism. Show that $X$ is quasi-compact if $Y$ is quasi-compact.
4. The line with two origins has a morphism to the line that is the identity on both pieces. Is this morphism affine? Use @thm:mph-affine-local.
:::
