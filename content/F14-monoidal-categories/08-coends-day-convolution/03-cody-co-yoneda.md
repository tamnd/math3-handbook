---
title: The co-Yoneda lemma
---

Which functors are easy to glue? Each class of $X \times_G G$ contains one pair $(x, 1)$, as you saw in @sec:cody-opening. Hom functors have this property over each category.

## One arrow

Let $\mathcal{C}$ be the category with two objects $0$ and $1$ and one morphism $f \colon 0 \to 1$ besides the identities. A functor $F \colon \mathcal{C} \to \mathsf{Set}$ is a map of sets. Take $F(0) = \{p, q, r\}$ and $F(1) = \{s, t\}$ with $f p = f q = s$ and $f r = t$. We glue the presheaf $W = \mathcal{C}(-, 1)$ to $F$. It has the sets $W(0) = \{f\}$ and $W(1) = \{1\}$, so there are the five pairs $(f, p)$, $(f, q)$, $(f, r)$, $(1, s)$ and $(1, t)$. Since $f = 1 f$, rule @eq:cody-functor-gluing gives $(f, x) = (1 f, x) \sim (1, f x)$. So $(f, p) \sim (1, s)$, $(f, q) \sim (1, s)$ and $(f, r) \sim (1, t)$. Two classes remain, and each contains exactly one pair with the identity (@fig:cody-co-yoneda). The quotient is the set $F(1)$.

::: figure fig:cody-co-yoneda {fig=f14-cody-co-yoneda width=0.85}
The coend of $\mathcal{C}(x, 1) \times F(x)$ for a category with one arrow $f$. The upper row has the pairs at $0$, the lower row those at $1$. Each arrow applies $f$ to the second entry. A shaded class has exactly one pair with the identity.
:::

## The lemma

For a set $S$ and an object $E$ of $\mathcal{E}$, let $S \cdot E$ be the coproduct of copies of $E$, one for each $s \in S$, if it exists. A morphism $S \cdot E \to Z$ is a family of morphisms $v_s \colon E \to Z$, so
$$ \mathcal{E}(S \cdot E, Z) \cong \mathsf{Set}(S, \mathcal{E}(E, Z)) . $$ {#eq:cody-copower}
For $\mathcal{E} = \mathsf{Set}$, $S \cdot E$ is $S \times E$.

::: theorem thm:cody-co-yoneda (Co-Yoneda lemma)
Let $\mathcal{C}$ be a locally small category and $a$ an object of $\mathcal{C}$.

1. Let $F \colon \mathcal{C} \to \mathsf{Set}$ be a functor. The maps $\mathcal{C}(x, a) \times F(x) \to F(a)$, $(h, s) \mapsto h s$, form a universal cowedge. So
$$ F(a) \cong \int^x \mathcal{C}(x, a) \times F(x) . $$ {#eq:cody-co-yoneda}
2. More generally, let $F \colon \mathcal{C} \to \mathcal{E}$ be a functor such that the coproducts $\mathcal{C}(x, a) \cdot F(y)$ exist. Then $F(a) \cong \int^x \mathcal{C}(x, a) \cdot F(x)$, where the component of $h \colon x \to a$ is $F(h) \colon F(x) \to F(a)$.
3. For $F \colon \mathcal{C} \to \mathsf{Set}$, the maps $F(a) \to \mathsf{Set}(\mathcal{C}(a, x), F(x))$, $s \mapsto (h \mapsto h s)$, form a universal wedge. So
$$ F(a) \cong \int_x \mathsf{Set}(\mathcal{C}(a, x), F(x)) . $$ {#eq:cody-yoneda-end}

All these isomorphisms are natural in $a$ and in $F$.
:::

Part 1 is the **co-Yoneda lemma**. Part 3 is the Yoneda lemma, written as an end.

::: proof
*Part 2.* A cowedge from $\mathcal{C}(-, a) \cdot F$ to $Z$ is a family of morphisms $v_{x, h} \colon F(x) \to Z$, one for each $h \colon x \to a$. The cowedge condition for $g \colon x \to x'$ and $h \colon x' \to a$ is
$$ v_{x, h \circ g} = v_{x', h} \circ F(g) . $$ {#eq:cody-co-yoneda-cowedge}
The family $v_{x, h} = F(h)$ satisfies it. Now let $v$ be any cowedge. We need exactly one $u \colon F(a) \to Z$ with $u \circ F(h) = v_{x, h}$ for all $h$. For $h = 1_a$ this says $u = v_{a, 1}$, so there is at most one $u$. And $u = v_{a, 1}$ works: @eq:cody-co-yoneda-cowedge with $x' = a$ and the identity in place of $h$ gives $v_{x, g} = v_{a, 1} \circ F(g)$ for each $g \colon x \to a$.

*Part 1* is part 2 for $\mathcal{E} = \mathsf{Set}$.

*Part 3.* The set $\mathsf{Set}(\mathcal{C}(a, x), F(x))$ is the hom set of @prop:kan-end-nat for the functors $\mathcal{C}(a, -)$ and $F$. The proof given there works whenever the natural transformations form a set. By the Yoneda lemma (@thm:yon-lemma) they do, and $s \mapsto (h \mapsto h s)$ is a bijection from $F(a)$ to them.

*Naturality* follows from $k (h s) = (k h) s$ for $k \colon a \to a'$, and from $\theta(h s) = h \, \theta(s)$ for $\theta \colon F \Rightarrow F'$.
:::

In a group, $\mathcal{C} = \mathsf{B}G$, part 1 says $G \times_G Y \cong Y$. For a presheaf $W$ the lemma on $\mathcal{C}^{\mathrm{op}}$ reads
$$ W(a) \cong \int^x W(x) \times \mathcal{C}(a, x) . $$ {#eq:cody-co-yoneda-presheaf}
So each presheaf is glued from representable ones, as in @thm:kan-density.

## The rules of the calculus

All ends and coends are assumed to exist.

1. *Hom.* $\mathcal{E}(X, \int_c T) \cong \int_c \mathcal{E}(X, T)$ and $\mathcal{E}(\int^c T, X) \cong \int_c \mathcal{E}(T, X)$ (@prop:cody-hom).
2. *Order.* Two ends can be exchanged, and so can two coends (@thm:cody-fubini).
3. *Colimits.* A functor that keeps colimits keeps coends (@prop:cody-existence). So $S \times -$ and $S \cdot -$ do. The second one is a coproduct of identity functors, and colimits commute (@cor:lim-commute).
4. *Yoneda.* A hom functor under the integral sign can be removed (@thm:cody-co-yoneda).
5. *Naturality.* If $T \cong T'$ as functors, then they have the same wedges up to this isomorphism, and so isomorphic ends and coends.
6. *Test objects.* If $\mathcal{E}(A, Z) \cong \mathcal{E}(B, Z)$ naturally in $Z$, then $A \cong B$ (@cor:yon-iso for $\mathcal{E}^{\mathrm{op}}$).

::: proposition prop:cody-kan (Left Kan extensions as coends)
Let $K \colon \mathcal{C} \to \mathcal{D}$ and $F \colon \mathcal{C} \to \mathcal{E}$ be functors, where $\mathcal{C}$ is small, $\mathcal{D}$ is locally small and $\mathcal{E}$ is locally small and cocomplete. Then $L(d) = \int^c \mathcal{D}(K(c), d) \cdot F(c)$ is a left Kan extension of $F$ along $K$.
:::

::: proof
The dual of part 1 of @thm:cody-fubini makes $L$ a functor. Let $S \colon \mathcal{D} \to \mathcal{E}$ be a functor. By @prop:kan-end-nat, rule 1 and @eq:cody-copower,
$$ \begin{aligned} \operatorname{Nat}(L, S) &= \int_d \mathcal{E}\Bigl( \int^c \mathcal{D}(K(c), d) \cdot F(c), \, S(d) \Bigr) \cong \int_d \int_c \mathsf{Set}\bigl( \mathcal{D}(K(c), d), \mathcal{E}(F(c), S(d)) \bigr) \\ &\cong \int_c \int_d \mathsf{Set}\bigl( \mathcal{D}(K(c), d), \mathcal{E}(F(c), S(d)) \bigr) \cong \int_c \mathcal{E}(F(c), S(K(c))) = \operatorname{Nat}(F, S \circ K) . \end{aligned} $$
The second line uses @eq:cody-interchange, and then @eq:cody-yoneda-end for the functor $d \mapsto \mathcal{E}(F(c), S(d))$ and the object $K(c)$.

If $\mathcal{D}$ is large, we must show that these ends exist. For all $c'$ and $c$ the end $\int_d \mathsf{Set}(\mathcal{D}(K(c), d), \mathcal{E}(F(c'), S(d)))$ exists by @eq:cody-yoneda-end, and it is $\mathcal{E}(F(c'), S(K(c)))$. The ends over $c$ exist because $\mathcal{C}$ is small. So part 3 of @thm:cody-fubini applies: the double end at the start of the second line exists, and so the one at the end of the first line does. Its elements are the natural transformations $L \Rightarrow S$, as in the proof of @prop:kan-end-nat, so these form a set.

The bijection is natural in $S$. For $S = L$ let $\eta \colon F \Rightarrow L \circ K$ be the image of $1_L$. By naturality, $\beta \colon L \Rightarrow S$ goes to $\beta K \circ \eta$. So each $\alpha \colon F \Rightarrow S \circ K$ is $\beta K \circ \eta$ for exactly one $\beta$, which is @def:kan-left.
:::

For sets this is @prop:kan-coend-formula.

::: check chk:cody-co-yoneda
1. In the example with one arrow, compute $\int^x \mathcal{C}(x, 0) \times F(x)$ by listing pairs.
2. Which pair with the identity lies in the class of $(h, s)$ in @eq:cody-co-yoneda?
3. Let $S$ be a set and $\mathcal{C}$ a small category. Use the rules to show $\mathsf{Set}(\int^x \mathcal{C}(x, a), S) \cong S$. What is $\int^x \mathcal{C}(x, a)$, the coend of a functor that does not depend on the covariant variable?
:::
