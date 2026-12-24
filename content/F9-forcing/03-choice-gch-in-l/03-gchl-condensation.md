---
title: Condensation
---

Take a large stage $L_\delta$ and choose countably many of its elements, so that the chosen part $X$ satisfies the same sentences. The set $X$ is full of gaps. It contains $\omega_1$, but it misses most of the countable ordinals. Now close the gaps. What do we get?

For a submodel of $V_\delta$ or of $H(\theta)$ the answer is "some countable transitive set" (@prop:absm-submodels). We learn which sentences are true in it, but not which set it is. For $\mathbf{L}$ the answer is much better. The result is $L_\beta$ for some ordinal $\beta$. There is only one constructible world of each height.

## The lemma

Recall the collapse of a set $X$ on which extensionality is true (@lem:absm-collapse). It is the isomorphism $\pi$ from $(X, \in)$ onto a transitive set, and it is given by
$$ \pi(x) = \{\pi(y) : y \in x \cap X\} . $$ {#eq:gchl-collapse}

::: theorem thm:gchl-condensation (Condensation lemma)
ZF proves the following. Let $\delta$ be an ordinal such that $\sigma$ is true in $L_\delta$, and let $(X, \in) \preccurlyeq (L_\delta, \in)$. Let $\pi : X \to M$ be the collapse of $X$. Then:

1. $M = L_\beta$ for a limit ordinal $\beta \le \delta$, and $\beta$ is the order type of $X \cap \delta$;
2. if $T \subseteq X$ is a transitive set, then $\pi(x) = x$ for each $x \in T$;
3. for $x, y \in X$ we have $x <_{\mathbf{L}} y$ if and only if $\pi(x) <_{\mathbf{L}} \pi(y)$.
:::

We call this theorem the **condensation lemma**. @fig:gchl-condensation shows it.

::: figure fig:gchl-condensation {fig=f9-gchl-condensation width=0.95}
The condensation lemma. On the left a submodel $X$ of $L_\delta$, with gaps. The low part $T$ is transitive and has no gaps. The collapse $\pi$ closes the gaps. The result is a stage $L_\beta$ with $\beta \le \delta$, and $T$ stays where it is.
:::

::: proof
The stage $L_\delta$ is transitive, so extensionality is true in it, and so in $X$. The collapse exists. Its image $M$ is a transitive set, and $\pi$ is an isomorphism from $(X, \in)$ onto $(M, \in)$.

*Part 1.* The sentence $\sigma$ is true in $L_\delta$. As $X$ is an elementary submodel, it is true in $X$. Isomorphic structures satisfy the same sentences (@thm:fol-isomorphism-invariance), so $\sigma$ is true in $M$. By @thm:cstr-recognition, $M = L_\beta$ for the limit ordinal $\beta = M \cap \mathbf{Ord}$.

The formula "$x$ is an ordinal" is $\Delta_0$. Let $x \in X$. Then $x$ is an ordinal exactly if the formula holds of $x$ in $L_\delta$, and exactly if it holds of $x$ in $X$. This is so exactly if it holds of $\pi(x)$ in $M$, and exactly if $\pi(x)$ is an ordinal. So $\pi$ maps $X \cap \delta$ onto $\beta$, and it keeps the order. This says that $\beta$ is the order type of $X \cap \delta$. The inverse map $j : \beta \to \delta$ is increasing. Suppose that $\delta < \beta$. Then $j$ maps $\beta$ into $\delta \subseteq \beta$, so $j(\delta) \ge \delta$ by @lem:wo-increasing. But all values of $j$ are less than $\delta$. So $\beta \le \delta$.

*Part 2.* This is part 2 of @lem:absm-collapse.

*Part 3.* The sentence $\sigma$ is true in $L_\delta$ and in $L_\beta$. So the formula $\vartheta$ of @prop:gchl-order-absolute defines the order $<_{\mathbf{L}}$ in both of them. If $x, y \in X$, then $\vartheta(x, y)$ is true in $L_\delta$ exactly if it is true in $X$, and this holds exactly if $\vartheta(\pi(x), \pi(y))$ is true in $L_\beta$.
:::

Look at what the proof uses of $X \preccurlyeq L_\delta$. It needs agreement of $X$ and $L_\delta$ for four formulas: extensionality, $\sigma$, "$x$ is an ordinal", and $\vartheta$. We use full elementary submodels, since the theorem of Löwenheim and Skolem gives them at no extra cost.

The set $X$ itself is in general not transitive, and it is not a stage. Only its collapse is. And $\pi$ moves many elements of $X$. It keeps an element $x$ in its place if $x$ is in a transitive set that is a subset of $X$. That $x$ is in $X$ is not enough.

::: remark rem:gchl-condensation-all
The conclusion $M = L_\beta$ is true for each limit ordinal $\delta$, with or without $\sigma$ [@devlin1984]. For this one writes a sentence that is true in all limit stages, and its axioms are much weaker than those of $\sigma$. We do not need this. Above each ordinal there is a $\delta$ with $\sigma$ in $L_\delta$, and we can always choose such a $\delta$.
:::

## What happens to ω₁

::: example ex:gchl-collapse-omega-two (A countable submodel of $L_{\omega_2}$)
Assume $\mathbf{V} = \mathbf{L}$. The cardinal $\omega_2$ is regular, so $\sigma$ is true in $L_{\omega_2}$ (@prop:cstr-l-kappa). Let $X \preccurlyeq L_{\omega_2}$ be countable.

*The numbers.* By the test of Tarski and Vaught (@thm:lsk-tarski-vaught), each element of $L_{\omega_2}$ that can be defined in $L_{\omega_2}$ from elements of $X$ is in $X$. So $\omega \subseteq X$ and $\omega \in X$.

*The countable ordinals.* Let $\gamma \in X$ be a countable ordinal, $\gamma > 0$. There is a function $f$ from $\omega$ onto $\gamma$. It is in $H(\omega_1)$, and $H(\omega_1) = L_{\omega_1}$ by @exr:cstr-h-omega-one. So $L_{\omega_2}$ satisfies "there is a function from $\omega$ onto $\gamma$". Then some such $f$ is in $X$, and all values $f(n)$ are in $X$. So $\gamma \subseteq X$.

This shows that $X \cap \omega_1$ is transitive. So it is an ordinal $\alpha$. It is countable, as $X$ is, and it is a limit ordinal, since $\gamma \in X$ gives $\gamma + 1 \in X$.

*The ordinal $\omega_1$.* No function from $\omega$ onto $\omega_1$ exists, and for smaller ordinals $\gamma > 0$ there is one in $L_{\omega_2}$. So $\omega_1$ can be defined in $L_{\omega_2}$, and $\omega_1 \in X$.

*The collapse.* By @thm:gchl-condensation the collapse is $\pi : X \to L_\beta$, and $\beta$ is a countable limit ordinal. The ordinal $\alpha$ is a transitive subset of $X$, so $\pi(\gamma) = \gamma$ for $\gamma < \alpha$. Now @eq:gchl-collapse gives
$$ \pi(\omega_1) = \{\pi(\gamma) : \gamma \in X \cap \omega_1\} = \{\gamma : \gamma < \alpha\} = \alpha . $$
In $L_\beta$ the ordinal $\alpha$ is the first uncountable ordinal. From outside we see that it is countable.

*Subsets of $\omega_1$.* Let $A \in X$ and $A \subseteq \omega_1$. In the same way
$$ \pi(A) = \{\pi(\gamma) : \gamma \in A \cap X\} = A \cap \alpha . $$ {#eq:gchl-restrict}
The collapse cuts $A$ off at $\alpha$. For a real $x \in X$ nothing is cut off: $\pi(x) = x$, since $x \subseteq \omega \subseteq X$.
:::

The two last lines of the example are used again and again. *A bounded set stays, and a subset of $\omega_1$ is cut off at $\alpha$.* The first statement gives GCH in the next section. The second one gives Jensen's principle in @sec:gchl-diamond.

::: pitfall
The ordinal $\beta$ can be much larger than $\alpha$. In the example, $\alpha$ is the $\omega_1$ of $L_\beta$, and many ordinals of $L_\beta$ lie above it, for example $\alpha + \alpha$. The two letters do different work: $\alpha$ is the place where $X$ begins to have gaps, and $\beta$ is the height of the small world.
:::

::: check chk:gchl-condensation
1. Let $X \preccurlyeq L_{\omega_2}$ be countable, under $\mathbf{V} = \mathbf{L}$. What is $\pi(\omega_1 + 5)$? What is $\pi(\omega_1 \cdot 2)$?
2. Is $\{\omega_1\} \subseteq X$ a transitive subset of $X$? What does part 2 of @thm:gchl-condensation say about $\omega_1$?
3. Which set is the collapse of a countable $X \preccurlyeq L_{\omega_1}$, if $\mathbf{V} = \mathbf{L}$?
4. Let $X \preccurlyeq V_{\omega + \omega}$ be countable. Can we say that its collapse is some $V_\beta$?
:::
