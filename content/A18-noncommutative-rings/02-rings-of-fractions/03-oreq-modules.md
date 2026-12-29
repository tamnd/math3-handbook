---
title: Fractions and modules
---

In this section $S$ is a left denominator set of $R$, and $\varphi : R \to Q$ is the ring $Q = S^{-1} R$ of @thm:oreq-localization. All modules are [[left-module|left modules]]. We form fractions of modules and compare the left ideals of $Q$ with those of $R$.

## Fractions of a module

Let $M$ be a left $R$-module. On $S \times M$ put $(s_1, m_1) \sim (s_2, m_2)$ if there are $a, b \in R$ with $a s_1 = b s_2 \in S$ and $a m_1 = b m_2$. Write $[s, m]$ for the class of $(s, m)$ and $S^{-1} M$ for the set of classes. We think of $[s, m]$ as $s^{-1} m$.

In the proof of @thm:oreq-localization, Steps 2 to 8 multiply the numerator of the last factor only on the left. So these steps hold word for word with $m \in M$ in place of that numerator. They give:

1. $\sim$ is an equivalence relation, and $(s, m) \sim (c s, c m)$ when $c s \in S$;
2. finitely many classes have a common denominator, and $[w, m] = [w, m']$ if and only if $e m = e m'$ for some $e \in S$;
3. $[w, m] + [w, m'] = [w, m + m']$ is a well defined addition;
4. $[s, r] \cdot [t, m] = [t' s, r' m]$, with an Ore pair $t' r = r' t$, is a well defined action of $Q$, and it makes $S^{-1} M$ a left $Q$-module.

The map $m \mapsto [1, m]$ from $M$ to $S^{-1} M$ is $R$-linear, where $R$ acts on $S^{-1} M$ through $\varphi$. By item 2, its kernel is the set of $m$ with $e m = 0$ for some $e \in S$. For $M = R$ we get back $S^{-1} R = Q$.

An $R$-linear map $f : M \to N$ gives $S^{-1} f : S^{-1} M \to S^{-1} N$ with $S^{-1} f ([s, m]) = [s, f(m)]$. It is well defined by Step 3 of the proof of the theorem, since $f(c m) = c f(m)$. It is $Q$-linear, since $[s, r] \cdot [t, m] = [t' s, r' m]$ goes to $[t' s, r' f(m)] = [s, r] \cdot [t, f(m)]$.

## Left ideals and exactness

::: proposition prop:oreq-ideals (Left ideals and exactness) {lean="none: Mathlib has OreLocalization but no statement on the left ideals of the localization"}
Let $S$ be a left denominator set of $R$ and $\varphi : R \to Q = S^{-1} R$.

1. Every left ideal $J$ of $Q$ satisfies $J = \{ \varphi(s)^{-1} \varphi(r) : s \in S, \ r \in \varphi^{-1}(J) \} = Q \varphi(\varphi^{-1}(J))$. So $J \mapsto \varphi^{-1}(J)$ is a one to one map from left ideals of $Q$ to left ideals of $R$, and it keeps inclusions.
2. If $R$ is left Noetherian, then $Q$ is left Noetherian.
3. If $L \to M \to N$ is exact at $M$, with maps $f$ and $g$, then $S^{-1} L \to S^{-1} M \to S^{-1} N$ is exact at $S^{-1} M$.
:::

::: proof
1. The preimage $\varphi^{-1}(J)$ of a left ideal is a left ideal of $R$. Let $q = \varphi(s)^{-1} \varphi(r)$ lie in $J$. Then $\varphi(r) = \varphi(s) q \in J$, so $r \in \varphi^{-1}(J)$. Conversely, if $r \in \varphi^{-1}(J)$, then $\varphi(s)^{-1} \varphi(r) \in J$, since $J$ is a left ideal. This proves the first equation. The ideal $Q \varphi(\varphi^{-1}(J))$ lies in $J$ and contains all the elements $\varphi(s)^{-1} \varphi(r)$ of the first set, so it equals $J$. Thus $J$ is determined by $\varphi^{-1}(J)$, and $J_1 \subseteq J_2$ gives $\varphi^{-1}(J_1) \subseteq \varphi^{-1}(J_2)$.
2. Let $J_1 \subseteq J_2 \subseteq \cdots$ be a chain of left ideals of $Q$. The chain $\varphi^{-1}(J_1) \subseteq \varphi^{-1}(J_2) \subseteq \cdots$ stops, since $R$ is left Noetherian (@sec:weya-noetherian). By part 1, the chain of the $J_i$ stops at the same place.
3. Since $g f = 0$, we get $S^{-1} g (S^{-1} f [s, l]) = [s, g f (l)] = 0$. Conversely, let $S^{-1} g ([s, m]) = [s, g(m)]$ be zero, that is, equal to $[s, 0]$. By item 2 above, $e g(m) = 0$ for some $e \in S$. Then $g(e m) = 0$, so $e m = f(l)$ for some $l \in L$, by exactness. With an expansion, $[s, m] = [e s, e m] = [e s, f(l)] = S^{-1} f ([e s, l])$.
:::

The proof never uses that $\varphi$ is one to one, so the proposition holds when $S$ contains zero divisors. The next example shows such a case, and that the map of part 1 need not be onto.

::: example ex:oreq-zero-divisors (Fractions in the integers modulo 6)
Let $R = \mathbb{Z}/6$ and $S = \{1, 2, 4\}$, the powers of $2$ modulo $6$. $R$ is commutative, so $S$ is a left denominator set, and $2$ is a zero divisor: $2 \cdot 3 = 0$. The reduction map $\varphi : \mathbb{Z}/6 \to \mathbb{Z}/3$ is a ring of left fractions. Indeed, $\varphi(2) = 2$ and $\varphi(4) = 1$ are units, $\varphi$ is onto, and its kernel $\{0, 3\}$ is the set of $r$ with $2 r = 0$ or $4 r = 0$. The field $\mathbb{Z}/3$ has the left ideals $0$ and $\mathbb{Z}/3$, with the preimages $\{0, 3\}$ and $R$. The ideals $0$ and $\{0, 2, 4\}$ of $R$ are not preimages.
:::

A left ideal $I$ of $R$ gives the left ideal $Q \varphi(I)$ of $Q$. By common denominators (@prop:oreq-common-denominator), its elements are the fractions $\varphi(w)^{-1} \varphi(r)$ with $w \in S$ and $r \in I$: a sum $\sum q_i \varphi(r_i)$ becomes $\varphi(w)^{-1} \sum \varphi(p_i r_i)$. In the language of modules, $Q \varphi(I)$ is the image of $S^{-1} I$ in $S^{-1} R$, and part 3 says that this map is one to one.

::: check chk:oreq-modules

1. Let $R = \mathbb{Z}$, $S = \{1, 2, 4, \dots\}$ and $M = \mathbb{Z}/6$. Find $S^{-1} M$.
2. Which left ideal $J$ of $Q$ has $\varphi^{-1}(J) = R$? Which has the kernel of $\varphi$ as its preimage?
3. In @ex:oreq-zero-divisors, find $Q \varphi(I)$ for the ideal $I = \{0, 2, 4\}$.
:::
