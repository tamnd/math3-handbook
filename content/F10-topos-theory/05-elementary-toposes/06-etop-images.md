---
title: Images and quotients
---

In sets, each function $f \colon X \to Y$ is a surjection onto its image followed by an inclusion. This section proves the same in each topos, with colimits from @sec:etop-colimits. Then it proves the exactness conditions of Chapter 4. Chapter 4 proved them for Grothendieck toposes with sites (@thm:gira-exactness). Here only the axioms of a topos are used.

## Image factorization

::: theorem thm:etop-image (Image factorization) {lean="none: Mathlib has image factorizations as CategoryTheory.Limits.HasImages, and this chapter has no Lean ties"}
Let $f \colon X \to Y$ be a map in a topos. Then $f = m e$ with $m$ a mono and $e$ an epi.

1. The subobject $m$ is the least subobject of $Y$ through which $f$ factors.
2. If $f = m' e'$ with $m'$ a mono and $e'$ an epi, then there is exactly one isomorphism $c$ with $m = m' c$ and $e' = c e$.
:::

The subobject $m$ is the *image* of $f$, written $\operatorname{im} f$.

::: proof
*Plan.* In sets, the image of $f$ is the set of the $y$ on which the two copies of $Y$ in $Y \sqcup_X Y$ agree. We take this as the definition, and then prove the properties.

Let $u, v \colon Y \to C$ be the cokernel pair of $f$, that is, the pushout of $f$ along itself (@cor:etop-finite-colimits). Let $m \colon I \rightarrowtail Y$ be the equalizer of $u$ and $v$. As $u f = v f$, there is exactly one $e \colon X \to I$ with $f = m e$.

*Part 1.* Let $n \colon N \rightarrowtail Y$ be a mono with $f = n g$. By @prop:etop-balanced, $n$ is the equalizer of two maps $h, k \colon Y \to Z$. Then $h f = h n g = k n g = k f$. So by the pushout property there is a map $w \colon C \to Z$ with $w u = h$ and $w v = k$. Then $h m = w u m = w v m = k m$, and $m$ factors through the equalizer $n$. So $m \leq n$.

*The map $e$ is an epi.* Let $a, b \colon I \to W$ satisfy $a e = b e$, and let $n' \colon E \rightarrowtail I$ be their equalizer. Then $e = n' t$ for some $t$, so $f = (m n') t$, and $m n'$ is a mono. By part 1, $m = m n' s$ for some $s$. As $m$ is a mono, $n' s = 1_I$. Then $n' s n' = n'$ gives $s n' = 1_E$, since $n'$ is a mono. So $n'$ is an isomorphism, and $a = b$.

*Part 2.* By part 1, $m = m' c$ for some $c$. Then $m' e' = f = m' c e$, so $e' = c e$, as $m'$ is a mono. The map $c$ is a mono, since $m' c = m$ is one. It is an epi, since $c e = e'$ is one. A topos is balanced, so $c$ is an isomorphism. It is unique, since $m'$ is a mono.
:::

For a subobject $a \colon A \rightarrowtail X$, write $\exists_f(A)$ for the image of the composite $A \to X \to Y$. For a mono $f$ this is the subobject $f(A)$ of @sec:etop-colimits. By part 1, the map $f a$ factors through a subobject $B$ of $Y$ exactly when $\exists_f(A) \leq B$, and by the pullback property exactly when $A \leq f^{-1}(B)$. So
$$ \exists_f(A) \leq B \quad \Longleftrightarrow \quad A \leq f^{-1}(B) . \tag{I1} $$

## Epis in slices and under pullback

A map $h \colon (X, p) \to (Y, q)$ over $B$ is an epi in $\mathcal{E}/B$ if and only if it is an epi in $\mathcal{E}$. One direction holds since maps over $B$ are maps. For the other, let $a, b \colon Y \to W$ satisfy $a h = b h$. The maps $(a, q), (b, q) \colon (Y, q) \to (W \times B, \pi_2)$ are maps over $B$, and they agree after $h$. So they are equal, and $a = b$.

A map $e$ is an epi exactly when the square with the sides $e$, $e$, $1$, $1$ is a pushout. A left adjoint preserves pushouts (@thm:adj-preserves-limits), so it preserves epis.

::: lemma lem:etop-epi-stable (Epis and images under pullback) {lean="none: this chapter has no Lean ties"}
In a topos, let $e \colon X \to Y$ be an epi and $g \colon Y' \to Y$ a map.

1. The pullback $Y' \times_Y X \to Y'$ of $e$ along $g$ is an epi.
2. The inverse image $e^{-1} \colon \operatorname{Sub}(Y) \to \operatorname{Sub}(X)$ is injective.
3. For each map $f \colon X \to Y$, the image of the pullback of $f$ along $g$ is $g^{-1}(\operatorname{im} f)$.
:::

::: proof
1. The map $e \colon (X, e) \to (Y, 1_Y)$ is an epi in $\mathcal{E}/Y$. The functor $g^*$ is a left adjoint by @thm:etop-pullback-functor, so $g^*(e)$ is an epi in $\mathcal{E}/Y'$, and so in $\mathcal{E}$. It is the pullback of $e$ along $g$.

2. Let $S \rightarrowtail Y$. The map $e^{-1}(S) \to S$ is a pullback of $e$, so it is an epi by part 1. So $e^{-1}(S) \to S \rightarrowtail Y$ is an epi followed by a mono, and by part 2 of @thm:etop-image, $S = \exists_e(e^{-1}(S))$. Thus $S$ is determined by $e^{-1}(S)$.

3. Let $f = m e$ be the image factorization. Pull back both maps along $g$. The pullback of $m$ is a mono (@prop:lim-mono-pullback), and the pullback of $e$ is an epi by part 1. By @prop:lim-pasting their composite is the pullback of $f$. Part 2 of @thm:etop-image gives the claim.
:::

## Exactness

::: lemma lem:etop-pushout-mono (Pushouts of monos) {lean="none: this chapter has no Lean ties"}
In a topos, let $m \colon A \rightarrowtail X$ be a mono and $g \colon A \to B$ a map. Let $\iota_X \colon X \to Q$ and $\iota_B \colon B \to Q$ be their pushout. Then $\iota_B$ is a mono, and the square is a pullback.
:::

::: proof
*Plan.* In sets, a point of $X$ outside $A$ goes to the empty set of $B$, and a point $m(a)$ goes to $\{ g(a) \}$. This map $X \to PB$ and the singleton map $B \to PB$ agree on $A$, so they glue to a map $Q \to PB$.

The map $(m, g) \colon A \to X \times B$ is a mono, since $m$ is. Let $R$ be this subobject and $\varphi \colon X \to PB$ its name. First, $\varphi m = \{\}_B g$. Indeed, $\varphi m$ names $(m \times 1_B)^{-1}(R)$. A map $(t, b) \colon Z \to A \times B$ factors through it when $(m t, b) = (m a', g a')$ for some $a'$. Then $a' = t$, as $m$ is a mono, and $b = g t$. So $(m \times 1_B)^{-1}(R)$ is the graph $\Gamma_g$, whose name is $\{\}_B g$ by @lem:etop-singleton.

By the pushout property there is a map $h \colon Q \to PB$ with $h \iota_X = \varphi$ and $h \iota_B = \{\}_B$. As $\{\}_B$ is a mono, so is $\iota_B$.

Now let $x \colon T \to X$ and $b \colon T \to B$ satisfy $\iota_X x = \iota_B b$. Then $\varphi x = h \iota_X x = h \iota_B b = \{\}_B b$. So $(x \times 1_B)^{-1}(R)$ and the graph $\Gamma_b$ have the same name, and they are equal. The map $(1_T, b)$ factors through $\Gamma_b$, so $(x, b)$ factors through $R$. This gives $a \colon T \to A$ with $m a = x$ and $g a = b$, and $a$ is unique since $m$ is a mono. So the square is a pullback.
:::

::: proposition prop:etop-exactness (Exactness of a topos) {lean="none: this chapter has no Lean ties"}
Let $\mathcal{E}$ be a topos.

1. The initial object $0$ is strict, and each map $0 \to X$ is a mono.
2. Finite sums in $\mathcal{E}$ are disjoint and stable under pullback (@def:gira-disjoint).
3. Each epi is effective, and epis are stable under pullback.
4. Each internal equivalence relation is effective (@def:gira-equivalence-relation).

So each topos is a pretopos (@def:gira-pretopos).
:::

::: proof
*1.* Let $h \colon Y \to 0$. The map $(1_Y, h) \colon Y \to Y \times 0$ has the retraction $\pi_1$. The topos is cartesian closed (@thm:etop-ccc) and has finite sums (@cor:etop-finite-colimits). So by @prop:mcc-distributive, $Y \times 0 \cong 0 \times Y$ is initial. So there is a map from $Y$ to each object, through $Y \times 0$. Two maps $a, b \colon Y \to Z$ satisfy $a \pi_1 = b \pi_1$, as $Y \times 0$ is initial, and so $a = a \pi_1 (1_Y, h) = b$. Thus $Y$ is initial, and $h$ is an isomorphism. Now let $a, b \colon T \to 0$. Then $T$ is initial, so $a = b$. Thus each map out of $0$ is a mono.

*2.* The sum $X_1 + X_2$ is the pushout of the maps $0 \to X_1$ and $0 \to X_2$, and $0 \to X_2$ is a mono by part 1. By @lem:etop-pushout-mono, $\iota_1$ is a mono and the pullback of $\iota_1$ and $\iota_2$ is $0$. The same holds for $\iota_2$. Sums of more terms follow by induction, and the empty sum is $0$. Finite sums are finite colimits, so they are stable by @cor:etop-stable.

*3.* Stability is part 1 of @lem:etop-epi-stable. Let $q \colon X \to Y$ be an epi, with the kernel pair $k_1, k_2 \colon K \to X$. Let $c \colon X \to C$ be a coequalizer of $k_1$ and $k_2$. As $q k_1 = q k_2$, we get $q = h c$ for a map $h \colon C \to Y$, and $h$ is an epi, as $q$ is one. We show that $h$ is a mono.

The map $c \times 1_X$ is the pullback of $c$ along the projection $C \times X \to C$, so it is an epi, and so is $1_C \times c$. Thus $c \times c$ is an epi. Let $L \rightarrowtail C \times C$ be the kernel pair of $h$. Its inverse image along $c \times c$ is the subobject of the pairs $(x, x')$ with $h c x = h c x'$, that is, $K$. The inverse image of the diagonal $\Delta_C$ is the kernel pair of $c$. It contains $K$, since $c k_1 = c k_2$, and it lies in $K$, since $q = h c$. So $L$ and $\Delta_C$ have the same inverse image along the epi $c \times c$. By part 2 of @lem:etop-epi-stable, $L = \Delta_C$. So the two projections of the kernel pair of $h$ are equal, and $h$ is a mono. As $\mathcal{E}$ is balanced, $h$ is an isomorphism, and $q$ is a coequalizer of $k_1$ and $k_2$.

*4.* Let $(r_1, r_2) \colon R \rightarrowtail X \times X$ be an internal equivalence relation, and let $\rho \colon X \to PX$ be the name of $R$. Let $x, x' \colon T \to X$. The map $\rho x$ names $(x \times 1_X)^{-1}(R)$, the class of $x$. We show that $\rho x = \rho x'$ exactly when $(x, x')$ factors through $R$.

Let $(x, x')$ factor through $R$. A map $(t, y) \colon Z \to T \times X$ factors through $(x \times 1_X)^{-1}(R)$ when $(x t, y)$ factors through $R$. By symmetry and transitivity of the relation on $\mathcal{E}(Z, X)$, this holds exactly when $(x' t, y)$ factors through $R$. So the two classes are equal, and $\rho x = \rho x'$. Conversely, let $\rho x = \rho x'$. By reflexivity $(x', x')$ factors through $R$, so $(1_T, x')$ factors through the class of $x'$. This is the class of $x$, so $(x, x')$ factors through $R$.

So $R$, with $r_1$ and $r_2$, is the kernel pair of $\rho$. Let $\rho = m e$ be the image factorization. As $m$ is a mono, $e$ has the same kernel pair $R$. By part 3, $e$ is a coequalizer of $r_1$ and $r_2$. So $R$ is effective.

The four parts are the conditions of @def:gira-pretopos, so $\mathcal{E}$ is a pretopos.
:::

::: check chk:etop-images
1. In $\mathsf{Set}$, compute the cokernel pair of the inclusion $\{1\} \to \{1, 2\}$ and the equalizer of its two maps.
2. In finite graphs, the map from the graph with two vertices and no edge to the edge graph $\mathsf{y}(E)$ is a mono. Is it an epi? Find its image.
3. Use part 1 of @prop:etop-exactness to show that a topos with a map $1 \to 0$ has every object initial.
:::
