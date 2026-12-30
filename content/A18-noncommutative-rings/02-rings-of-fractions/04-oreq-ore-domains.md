---
title: Ore domains
---

A domain is a ring $R$ with $1 \neq 0$ and no [[zero-divisor|zero divisors]]: $a b = 0$ gives $a = 0$ or $b = 0$. For a domain we may take all nonzero elements as denominators. This section says when the result is a division ring, and shows that every left Noetherian domain qualifies.

## Ore's theorem

::: definition def:oreq-ore-domain (Ore domain) {lean="none: the tie to OreLocalization.OreSet is planned in math3-lean and not written yet"}
Let $R$ be a domain.

1. $R$ is a left **Ore domain** if $R a \cap R b \neq 0$ for all nonzero $a, b \in R$. It is a right Ore domain if $a R \cap b R \neq 0$ for all nonzero $a, b$.
2. A left **division ring of fractions** of $R$ is a division ring $D$ with a one to one ring homomorphism $\varphi : R \to D$. We ask that every element of $D$ is $\varphi(s)^{-1} \varphi(r)$ for some $r, s \in R$ with $s \neq 0$.
:::

So $R$ is left Ore when any two nonzero elements have a nonzero common left multiple $x a = y b$. A commutative domain is left and right Ore, since $b a = a b \neq 0$. The free algebra $k\langle a, b \rangle$ is not left Ore, by @eq:oreq-free-no-multiple.

::: theorem thm:oreq-ore (Ore's theorem) {lean="none: the tie to oreSetOfNoZeroDivisors is planned in math3-lean and not written yet"}
A domain $R$ has a left division ring of fractions if and only if $R$ is a left Ore domain. In that case it is the ring $S^{-1} R$ with $S = R \setminus \{0\}$, and it is unique up to exactly one isomorphism that commutes with the maps from $R$.
:::

::: proof
Let $R$ be a left Ore domain and $S = R \setminus \{0\}$. Since $R$ is a domain, $1 \in S$ and $S$ is closed under products. Let $r \in R$ and $s \in S$. If $r = 0$, then $1 \cdot r = 0 \cdot s$. If $r \neq 0$, then $R r \cap R s \neq 0$ gives $s' r = r' s \neq 0$, and $s' \neq 0$. So $S$ satisfies the left Ore condition. If $r s = 0$ with $s \neq 0$, then $r = 0$ and $1 \cdot r = 0$, so $S$ is left reversible. By @thm:oreq-localization the ring $\varphi : R \to D = S^{-1} R$ exists. Its kernel is the set of $r$ with $s r = 0$ for some $s \neq 0$, which is $0$. So $\varphi$ is one to one, and $1 = \varphi(1) \neq 0$ in $D$. Let $q = \varphi(s)^{-1} \varphi(r)$ be nonzero. Then $r \neq 0$, so $\varphi(r)$ is a unit, and $\varphi(r)^{-1} \varphi(s)$ is an inverse of $q$ on both sides. Hence $D$ is a division ring of left fractions.

Conversely, let $\varphi : R \to D$ be a left division ring of fractions, and let $a, b \in R$ be nonzero. Write $\varphi(a) \varphi(b)^{-1} = \varphi(s)^{-1} \varphi(r)$ with $s \neq 0$. Then $\varphi(s a) = \varphi(r b)$, so $s a = r b$, since $\varphi$ is one to one. This element is nonzero, since $R$ is a domain. So $R a \cap R b \neq 0$.

For uniqueness, a left division ring of fractions satisfies the three conditions of @def:oreq-left-fractions with $S = R \setminus \{0\}$. Each $\varphi(s)$ is nonzero, so a unit, and every element is a left fraction. The kernel is $0$, which is the set of $r$ with $s r = 0$ for some $s \neq 0$. Part 3 of @thm:oreq-localization gives the isomorphism.
:::

For a left Ore domain $R$ we call this ring the division ring of left fractions of $R$. In the commutative case it is the field of fractions (@def:idom-field-of-fractions). We write $s^{-1} r$ for $\varphi(s)^{-1} \varphi(r)$ and treat $R$ as a subring of $D$. In $D$, a right fraction $a b^{-1}$ is a left fraction: this is the step $s a = r b$ of the proof read backwards.

## Noetherian domains are Ore

::: proposition prop:oreq-noetherian-domain (Noetherian domains are Ore) {lean="none: the tie to the Ore set of a Noetherian domain is planned in math3-lean and not written yet"}
A left Noetherian domain is a left Ore domain.
:::

::: proof
Let $R$ be a domain with nonzero $a, b$ and $R a \cap R b = 0$. We show that $R$ is not left Noetherian.

First we show by induction on $n$: if $\sum_{i=0}^{n} r_i a b^i = 0$, then each $r_i a b^i = 0$. For $n = 0$ there is nothing to show. For $n \geq 1$,
$$ r_0 a = - \Big( \sum_{i=1}^{n} r_i a b^{i-1} \Big) b \in R a \cap R b = 0 . $$
So $r_0 a = 0$, and $\big( \sum_{i=1}^{n} r_i a b^{i-1} \big) b = 0$. Since $b \neq 0$ and $R$ is a domain, $\sum_{i=1}^{n} r_i a b^{i-1} = 0$. By induction $r_i a b^{i-1} = 0$, so $r_i a b^i = 0$ for all $i \geq 1$. Hence the sum $R a + R a b + R a b^2 + \cdots$ is direct.

Put $L_n = R a + R a b + \cdots + R a b^n$. The element $a b^{n+1}$ of $L_{n+1}$ is nonzero. It is not in $L_n$, since the sum is direct. So $L_0 \subsetneq L_1 \subsetneq L_2 \subsetneq \cdots$ is a chain of left ideals that does not stop, and $R$ is not left Noetherian (@sec:weya-noetherian).
:::

@fig:oreq-chain draws the direct sum. Right multiplication by $b$ maps each summand $R a b^i$ onto the next one, and $R a \cap R b = 0$ keeps them apart.

::: figure fig:oreq-chain {fig=a18-oreq-chain width=0.9}
The summands $R a b^i$ of the proof of @prop:oreq-noetherian-domain. The arrows are right multiplication by $b$. The bars below show the left ideals $L_0 \subsetneq L_1 \subsetneq L_2 \subsetneq L_3$, and each one adds a new summand.
:::

The mirror image holds with the same proof in $R^{\mathrm{op}}$: a right Noetherian domain is a right Ore domain. The Weyl algebra $A_n(k)$ is a domain (@thm:weya-simple) and a Noetherian ring (@thm:weya-noetherian). So it is a left and right Ore domain, and @sec:oreq-weyl-division-ring studies its division ring of fractions.

The converse of the proposition fails. The polynomial ring over $k$ in the variables $x_1, x_2, \dots$ is a commutative domain, so it is left Ore. It is not Noetherian: the chain $(x_1) \subsetneq (x_1, x_2) \subsetneq \cdots$ does not stop.

::: check chk:oreq-ore-domains

1. Show that a division ring is a left Ore domain and is its own division ring of left fractions.
2. Let $R$ be a left Ore domain and let $a, b, c \in R$ be nonzero. Show that $R a \cap R b \cap R c \neq 0$.
3. Why does the proof of @prop:oreq-noetherian-domain show that $k\langle a, b \rangle$ is not left Noetherian?
:::
