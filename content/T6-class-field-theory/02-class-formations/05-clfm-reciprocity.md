---
title: The reciprocity map
---

In a class formation each normal layer satisfies the hypotheses of Tate's theorem, and the fundamental class is a fixed generator. So @cor:clfm-tate-ab gives an isomorphism with no choice in it. Its inverse is the reciprocity map. This section defines it, computes it by characters, and finds it for the finite fields.

## The definition

Let $(G, C)$ be a class formation, and let $L/K$ be a normal layer. Recall from @eq:clfm-gbar the isomorphism $\operatorname{Gal}(L/K)^{\mathrm{ab}} \to \widehat{H}^{-2}(\operatorname{Gal}(L/K), \mathbb{Z})$, $g \mapsto \bar g$.

::: definition def:clfm-reciprocity (Reciprocity map) {lean="none: Mathlib has no class formation"}
The **reciprocity map** of the normal layer $L/K$ is the homomorphism
$$ \operatorname{rec}_{L/K} \colon C_K/N_{L/K}C_L \to \operatorname{Gal}(L/K)^{\mathrm{ab}} $$
that is inverse to $g \mapsto \bar g \cup u_{L/K}$. For $a \in C_K$ we write $\operatorname{rec}_{L/K}(a)$ for the image of the class of $a$.
:::

The definition needs the map $g \mapsto \bar g \cup u_{L/K}$ to be bijective. The next theorem says that it is.

::: theorem thm:clfm-reciprocity (Reciprocity) {lean="none: Mathlib has no class formation"}
Let $L/K$ be a normal layer of a class formation. The map
$$ \operatorname{Gal}(L/K)^{\mathrm{ab}} \to C_K/N_{L/K}C_L , \qquad g \mapsto \bar g \cup u_{L/K} $$
is an isomorphism of groups. So $\operatorname{rec}_{L/K}$ is an isomorphism, and $a \mapsto \operatorname{rec}_{L/K}(a)$ is a homomorphism from $C_K$ onto $\operatorname{Gal}(L/K)^{\mathrm{ab}}$ with the kernel $N_{L/K}C_L$.
:::

::: proof
By @rem:clfm-layer-tate the module $C_L$ over $\operatorname{Gal}(L/K)$, with $u = u_{L/K}$, satisfies the hypotheses of @thm:clfm-tate. So @cor:clfm-tate-ab shows that $g \mapsto \bar g \cup u_{L/K}$ is an isomorphism onto $\widehat{H}^0(L/K) = C_K/N_{L/K}C_L$. The last sentence follows, since $C_K \to C_K/N_{L/K}C_L$ is onto with the kernel $N_{L/K}C_L$.
:::

In particular the index $[C_K : N_{L/K}C_L]$ is $\lvert \operatorname{Gal}(L/K)^{\mathrm{ab}} \rvert$, and it equals $[L : K]$ when $L/K$ is abelian.

## The character formula

The definition of $\operatorname{rec}_{L/K}$ inverts a map, so it does not compute $\operatorname{rec}_{L/K}(a)$ for a given $a$. The characters of $\operatorname{Gal}(L/K)$ do this. A homomorphism $\chi\colon \operatorname{Gal}(L/K) \to \mathbb{Q}/\mathbb{Z}$ has the class $\delta\chi \in H^2(\operatorname{Gal}(L/K), \mathbb{Z})$ of @eq:clfm-delta-characters. For $a \in C_K$ the cup product $a \cup \delta\chi$ lies in $H^2(\operatorname{Gal}(L/K), C_L \otimes \mathbb{Z}) = H^2(L/K)$.

::: proposition prop:clfm-character-formula (The character formula) {lean="none: Mathlib has no class formation"}
Let $L/K$ be a normal layer of a class formation. For every $a \in C_K$ and every homomorphism $\chi\colon \operatorname{Gal}(L/K) \to \mathbb{Q}/\mathbb{Z}$,
$$ \chi\big(\operatorname{rec}_{L/K}(a)\big) = \operatorname{inv}_{L/K}(a \cup \delta\chi) . $$ {#eq:clfm-character-formula}
:::

::: proof
Write $\Gamma = \operatorname{Gal}(L/K)$, $n = \lvert \Gamma \rvert$, $u = u_{L/K}$ and $g = \operatorname{rec}_{L/K}(a)$. Then the class of $a$ in $\widehat{H}^0(L/K)$ is $\bar g \cup u$. The character $\chi$ factors through $\Gamma^{\mathrm{ab}}$, so $\chi(g)$ does not depend on the lift of $g$ to $\Gamma$. We compute in four steps.

1. By associativity (part 1 of @prop:clfm-cup-rules), $a \cup \delta\chi = (\bar g \cup u) \cup \delta\chi = \bar g \cup (u \cup \delta\chi)$.
2. By part 2 of @prop:clfm-cup-rules in the degrees $(2, 2)$, $u \cup \delta\chi = (-1)^{4}\,\delta\chi \cup u = \delta\chi \cup u$, where we identify $C_L \otimes \mathbb{Z}$ and $\mathbb{Z} \otimes C_L$ with $C_L$.
3. By associativity again and @prop:clfm-character-cup, $\bar g \cup (\delta\chi \cup u) = (\bar g \cup \delta\chi) \cup u = (k + n\mathbb{Z}) \cup u$ with $k = n\tilde\chi(g)$.
4. By part 1 of @lem:clfm-low-degrees, the cup product with the class of $k \in \mathbb{Z} = \mathbb{Z}^\Gamma$ is multiplication by $k$. So $a \cup \delta\chi = ku$.

Now $\operatorname{inv}_{L/K}(ku) = k/n + \mathbb{Z} = \tilde\chi(g) + \mathbb{Z} = \chi(g)$.
:::

The characters of a finite abelian group separate its elements. So @eq:clfm-character-formula determines $\operatorname{rec}_{L/K}(a)$ in $\operatorname{Gal}(L/K)^{\mathrm{ab}}$. Milne states the same formula for local fields and refers to Serre for the proof [@milne2020, Chapter III, Proposition 3.6]. Here the proof rests on @prop:clfm-character-cup, which the program of Section 2.2 tests.

::: example ex:clfm-zhat-rec (The reciprocity map of the finite fields)
Take the class formation $(\widehat{\mathbb{Z}}, \mathbb{Z})$ of @ex:clfm-zhat and the layer $K_n/K_m$. Here $C_{K_m} = \mathbb{Z}$, and $N_{K_n/K_m}C_{K_n} = d\mathbb{Z}$ with $d = n/m$. The group $\operatorname{Gal}(K_n/K_m)$ is cyclic of order $d$ with the generator $F_{K_m}$.

Let $a = 1 \in C_{K_m}$. By part 1 of @prop:clfm-cup-rules, $1 \cup \delta\chi = \delta\chi$, and by @eq:clfm-zhat-inv its invariant is $\chi(F_{K_m})$. So @eq:clfm-character-formula reads
$$ \chi\big(\operatorname{rec}_{K_n/K_m}(1)\big) = \chi(F_{K_m}) \quad \text{for every character } \chi . $$
Hence $\operatorname{rec}_{K_n/K_m}(1) = F_{K_m}$, and $\operatorname{rec}_{K_n/K_m}(a) = aF_{K_m}$ for $a \in \mathbb{Z}$, in the additive notation of $m\widehat{\mathbb{Z}}/n\widehat{\mathbb{Z}}$. The map $\mathbb{Z}/d\mathbb{Z} \to \operatorname{Gal}(K_n/K_m)$ is the isomorphism of Section 2.1 that sends $1$ to the Frobenius.

The test `TestCharacterCup` of the package `examples/T6/cup` checks @prop:clfm-character-cup for all cyclic groups of order at most $12$ and all their characters. For the layer of degree $d$ with $\chi_0(F) = \frac1d$ it gives $\bar F \cup \delta\chi_0 = 1 + d\mathbb{Z}$, which is the case $a = 1$ above.
:::

This is the test of signs that the chapter promised. Chapter 4 finds the same rule for local fields: the reciprocity map sends a uniformizer to the Frobenius on each unramified extension. Milne proves this form from the character formula [@milne2020, Chapter III, Lemma 3.7].

::: pitfall pit:clfm-rec-sign
The sign of @prop:clfm-character-cup decides the direction of every reciprocity map. Suppose a computation gave $\bar g \cup \delta\chi = -n\tilde\chi(g)$. Then @ex:clfm-zhat-rec would give $\operatorname{rec}(1) = -F_{K_m}$, the inverse of the Frobenius. So a lost sign in a cup product of negative degree does not give a wrong theorem. It gives the inverse map, and the error shows only in a test such as $(\widehat{\mathbb{Z}}, \mathbb{Z})$.
:::

::: check chk:clfm-reciprocity
1. In $(\widehat{\mathbb{Z}}, \mathbb{Z})$, find $\operatorname{rec}_{K_6/K_1}(4)$ and $\operatorname{rec}_{K_6/K_2}(4)$.
2. Let $L/K$ be a normal layer and $a \in N_{L/K}C_L$. Show directly that $a \cup \delta\chi = 0$ for every character $\chi$.
3. Why is the character $\chi$ in @prop:clfm-character-formula enough to find $\operatorname{rec}_{L/K}(a)$ only in $\operatorname{Gal}(L/K)^{\mathrm{ab}}$, and not in $\operatorname{Gal}(L/K)$?
:::
