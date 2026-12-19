---
title: Hartogs' theorem and the alephs
---

Is there an uncountable ordinal? Cantor's theorem gives an uncountable set, $\mathcal{P}(\omega)$, but no well-order on it. This section builds, for each set $A$, an ordinal that does not inject into $A$. The proof uses replacement, and no choice. With it we list the infinite cardinals in order, as the alephs.

## The Hartogs number

::: definition def:crd-hartogs (Hartogs number)
The **Hartogs number** $h(A)$ of a set $A$ is the least ordinal that does not inject into $A$.
:::

::: lean def:crd-hartogs
:::

The definition makes sense once we know that such an ordinal exists. For a finite set $A$ with $n$ elements, $h(A) = n + 1$. For $A = \omega$, $h(A)$ is the least uncountable ordinal.

::: theorem thm:crd-hartogs (Hartogs' theorem)
For each set $A$ there is an ordinal that does not inject into $A$. The Hartogs number $h(A)$ is the set of the ordinals that inject into $A$, and it is a cardinal. The proof does not use the axiom of choice.
:::

::: proof
Let $W$ be the set of the pairs $(B, R)$ such that $B \subseteq A$ and $R \subseteq B \times B$ is a well-order on $B$. It is a set, by separation from $\mathcal{P}(A) \times \mathcal{P}(A \times A)$. Each pair in $W$ has an order type, by @thm:wo-ordinal-type, and replacement gives the set

$$
H = \{\operatorname{type}(B, R) : (B, R) \in W\}.
$$

An ordinal $\alpha$ is in $H$ exactly when it injects into $A$. If $f \colon \alpha \to A$ is injective, then the image $B = f[\alpha]$ with the order carried over by $f$ is a well-ordered subset of type $\alpha$. Conversely, if $\alpha$ is the type of $(B, R)$, then the isomorphism from $\alpha$ onto $B$ is an injection into $A$.

$H$ is a set of ordinals, and it is closed downward: if $\beta < \alpha$ and $\alpha$ injects into $A$, then so does $\beta \subseteq \alpha$. So $H$ is a transitive set of ordinals, which is an ordinal (@def:wo-ordinal). No ordinal is a member of itself, so $H \notin H$, and $H$ does not inject into $A$. Each ordinal below $H$ is in $H$ and injects into $A$. So $H$ is the least ordinal that does not inject into $A$, and $H = h(A)$.

Suppose that some $\beta < h(A)$ were equinumerous to $h(A)$. Then $h(A) \approx \beta$, and $\beta$ injects into $A$, so $h(A)$ would inject into $A$. This is false, so $h(A)$ is an initial ordinal.
:::

::: lean thm:crd-hartogs
:::

@fig:crd-hartogs shows the idea. The order types of the well-ordered subsets of $A$ fill an initial segment of the ordinals, and $h(A)$ is the first ordinal past it. The step that needs care is the set $H$. The class of all well-orders that inject into $A$ is not a set, but each one is isomorphic to a well-order of a subset of $A$, and there is only a set of those.

::: figure fig:crd-hartogs {fig=f3-crd-hartogs width=0.8}
The Hartogs number of a set $A$. Each well-ordered subset $W$ of $A$ has an order type, and these order types form an initial segment of the ordinals. The Hartogs number $h(A)$ is the least ordinal past them all, so it does not inject into $A$.
:::

If $A$ has a well-order, then $|A| < h(A)$, and no cardinal lies strictly between them. If $|A| < \kappa$, then $\kappa$ does not inject into $A$ by @prop:crd-compare, so $h(A) \le \kappa$. Thus $h(\kappa)$ is the least cardinal larger than $\kappa$. We write $\kappa^+ = h(\kappa)$, the *successor cardinal* of $\kappa$.

## The alephs

The transfinite recursion of Chapter 4, @thm:tfr-recursion, with three cases as in @prop:tfr-three-cases, now gives the infinite cardinals in order.

::: definition def:crd-aleph (Aleph)
By recursion on the ordinal $\alpha$, let

1. $\omega_0 = \omega$;
2. $\omega_{\alpha + 1} = \omega_\alpha^+ = h(\omega_\alpha)$;
3. $\omega_\lambda = \sup \{\omega_\alpha : \alpha < \lambda\}$ for a limit ordinal $\lambda$.

The cardinal $\omega_\alpha$ is also written $\aleph_\alpha$, and it is the **aleph** with index $\alpha$.
:::

::: lean def:crd-aleph
:::

The two names $\omega_\alpha$ and $\aleph_\alpha$ are for one set. We write $\omega_\alpha$ when we use it as an ordinal, for example as the domain of a sequence, and $\aleph_\alpha$ when we use it as a size. @fig:crd-cardinal-line shows the first three on the line of ordinals.

::: figure fig:crd-cardinal-line {fig=f3-crd-cardinal-line width=1}
The ordinals on a line, with the initial ordinals $\omega$, $\omega_1$ and $\omega_2$ marked. Between $\omega$ and $\omega_1$ lie the countable infinite ordinals, as $\omega + 1$, $\omega \cdot 2$, $\omega^2$ and $\omega^\omega$. Between $\omega_1$ and $\omega_2$ lie the ordinals of size $\aleph_1$.
:::

::: proposition prop:crd-alephs (The alephs list the infinite cardinals)
1. Each $\omega_\alpha$ is an infinite cardinal, and $\alpha < \beta$ implies $\omega_\alpha < \omega_\beta$.
2. The map $\alpha \mapsto \omega_\alpha$ is a normal function.
3. Each infinite cardinal is $\omega_\alpha$ for exactly one $\alpha$.
:::

::: proof
1. By induction on $\alpha$, with the three cases. The ordinal $\omega$ is an infinite cardinal, and $h(\omega_\alpha)$ is a cardinal larger than $\omega_\alpha$ by @thm:crd-hartogs. For a limit $\lambda$, let $\beta < \omega_\lambda$, and suppose that $\beta \approx \omega_\lambda$. Then $\beta < \omega_\alpha$ for some $\alpha < \lambda$. Now $\omega_{\alpha + 1} \subseteq \omega_\lambda$ injects into $\beta \subseteq \omega_\alpha$, against the choice of $\omega_{\alpha + 1}$ as $h(\omega_\alpha)$. So $\omega_\lambda$ is a cardinal. The map is strictly increasing because $\omega_\alpha < \omega_{\alpha + 1}$, and limits take suprema.

2. It is strictly increasing by part 1, and continuous by case 3 of the definition. This is @def:tfr-normal.

3. Let $\kappa$ be an infinite cardinal. A strictly increasing function of ordinals satisfies $\alpha \le \omega_\alpha$, by induction, so $\kappa \le \omega_\kappa$. Let $\alpha$ be the least ordinal with $\kappa \le \omega_\alpha$. If $\alpha = 0$, then $\kappa = \omega$. If $\alpha = \gamma + 1$, then $\omega_\gamma < \kappa$. So $\kappa$ does not inject into $\omega_\gamma$, by @prop:crd-compare, and $h(\omega_\gamma) \le \kappa$. Hence $\kappa = \omega_\alpha$. If $\alpha$ is a limit, then $\omega_\gamma < \kappa$ for each $\gamma < \alpha$, so $\omega_\alpha \le \kappa$, and again $\kappa = \omega_\alpha$. The index is unique, by part 1.
:::

::: lean prop:crd-alephs
:::

Part 2 and the fixed point theorem of Chapter 4, @thm:tfr-fixed-point, give a cardinal $\kappa$ with $\aleph_\kappa = \kappa$. The least one is the supremum of $\omega$, $\omega_\omega$, $\omega_{\omega_\omega}$ and so on. Such a cardinal has $\kappa$ smaller cardinals below it.

## The first uncountable ordinal

The ordinal $\omega_1 = h(\omega)$ is the set of the ordinals that inject into $\omega$, that is, the set of the countable ordinals. It is the least uncountable ordinal. Each countable ordinal, such as $\omega^\omega$ or $\varepsilon_0$ of Chapter 5, lies below it. Chapter 3 showed that each countable ordinal is the type of a subset of $\mathbb{Q}$ (@thm:wo-countable-in-q). So $\omega_1$ is also the set of the order types of the well-ordered subsets of $\mathbb{Q}$.

The cardinal $\aleph_1$ is the least uncountable cardinal. The set $\mathbb{R}$ is uncountable, so $\aleph_1 \le |\mathbb{R}|$ once $\mathbb{R}$ has a well-order. The continuum hypothesis of F1, @rem:card-continuum-hypothesis, says that $|\mathbb{R}| = \aleph_1$. ZFC proves neither this statement nor its negation.

::: example ex:crd-omega-one-limit (A countable sequence in $\omega_1$ is bounded)
Let $\alpha_0, \alpha_1, \alpha_2, \dots$ be countable ordinals. Their supremum is the union $\bigcup_n \alpha_n$, a countable union of countable sets. With a choice of a bijection $f_n \colon \omega \to \alpha_n$ for each $n$, it is countable, by the proof of @prop:card-countable-union. So the supremum is a countable ordinal, and it lies below $\omega_1$. Chapter 8 calls this property of $\omega_1$ regularity.
:::

::: check chk:crd-hartogs
1. What is $h(\{a, b, c\})$? What is $h(\omega + 5)$?
2. Why is the set $H$ in the proof of @thm:crd-hartogs an ordinal?
3. Is $\omega_\omega$ a successor cardinal? Is it a limit ordinal?
:::
