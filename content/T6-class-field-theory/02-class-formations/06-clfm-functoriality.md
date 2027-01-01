---
title: Functoriality
---

The reciprocity maps of different layers are not independent. When the top field grows, when the base field grows, or when we move a layer by an element of $G$, the maps change in a fixed way. This section proves four such rules. Each proof uses the rules for the cup product of Section 2.2 and the rules for the invariant of Section 2.4.

## The four rules

Let $(G, C)$ be a class formation. For fields $K \subseteq K'$, where $K'/K$ need not be normal, the norm $N_{K'/K}\colon C_{K'} \to C_K$ is
$$ N_{K'/K}(a) = \sum_{t G_{K'} \in G_K/G_{K'}} t a . $$
The sum does not depend on the representatives $t$, since $G_{K'}$ fixes $a$. It is fixed by $G_K$, since left multiplication by $G_K$ permutes the cosets. For $\sigma \in G$ the field $\sigma K$ has the group $G_{\sigma K} = \sigma G_K \sigma^{-1}$. Then $C_{\sigma K} = \sigma C_K$, and if $L/K$ is normal, so is $\sigma L/\sigma K$.

The transfer $\operatorname{Ver}\colon \operatorname{Gal}(L/K)^{\mathrm{ab}} \to \operatorname{Gal}(L/K')^{\mathrm{ab}}$ is the map of @def:tcoh-transfer. It corresponds to $\operatorname{res}\colon \widehat{H}^{-2}(\operatorname{Gal}(L/K), \mathbb{Z}) \to \widehat{H}^{-2}(\operatorname{Gal}(L/K'), \mathbb{Z})$, so $\operatorname{res}\bar g = \overline{\operatorname{Ver}(g)}$. @thm:tcoh-transfer computes it with coset representatives.

::: theorem thm:clfm-functorial (Functoriality of the reciprocity map) {lean="none: Mathlib has no class formation"}
Let $K \subseteq K' \subseteq L \subseteq M$ be fields of a class formation, with $L/K$ and $M/K$ normal, and let $\sigma \in G$.

1. *Projection.* For $a \in C_K$, $\operatorname{rec}_{L/K}(a) = \pi\big(\operatorname{rec}_{M/K}(a)\big)$, where $\pi\colon \operatorname{Gal}(M/K)^{\mathrm{ab}} \to \operatorname{Gal}(L/K)^{\mathrm{ab}}$ is induced by the projection.
2. *Norm and inclusion.* For $a \in C_{K'}$, $\operatorname{rec}_{L/K}(N_{K'/K}a) = \iota\big(\operatorname{rec}_{L/K'}(a)\big)$, where $\iota\colon \operatorname{Gal}(L/K')^{\mathrm{ab}} \to \operatorname{Gal}(L/K)^{\mathrm{ab}}$ is induced by the inclusion.
3. *Inclusion and transfer.* For $a \in C_K$, $\operatorname{rec}_{L/K'}(a) = \operatorname{Ver}\big(\operatorname{rec}_{L/K}(a)\big)$.
4. *Conjugation.* For $a \in C_K$, $\operatorname{rec}_{\sigma L/\sigma K}(\sigma a) = \sigma\operatorname{rec}_{L/K}(a)\sigma^{-1}$.
:::

@fig:clfm-functorial draws the four rules as commutative squares. In each square the horizontal maps are reciprocity maps, and the left vertical map acts on the groups $C$.

::: figure fig:clfm-functorial {fig=t6-clfm-functorial width=0.97}
The four rules of @thm:clfm-functorial as commutative squares. Top left, the projection: the quotient map on the left and $\pi$ on the right. Top right, the norm $N_{K'/K}$ and the map $\iota$. Bottom left, the inclusion $C_K \subseteq C_{K'}$ and the transfer. Bottom right, the action of $\sigma$ and conjugation by $\sigma$.
:::

The left vertical maps are well defined on the quotients. For part 1, $N_{M/K} = N_{L/K} \circ N_{M/L}$, so $N_{M/K}C_M \subseteq N_{L/K}C_L$. For part 2, $N_{K'/K} \circ N_{L/K'} = N_{L/K}$. For part 3, write $\operatorname{Gal}(L/K)$ as a union of right cosets $\operatorname{Gal}(L/K')\,t$; then $N_{L/K}c = N_{L/K'}\big(\sum_t tc\big)$. For part 4, $\sigma N_{L/K}c = N_{\sigma L/\sigma K}(\sigma c)$.

## The proofs

::: proof
In parts 1, 2 and 4 we show that both sides take the same value at every character. This is enough, since the characters of a finite abelian group separate its elements. We write $\Gamma = \operatorname{Gal}(L/K)$.

*Part 1.* Let $\chi$ be a character of $\Gamma$. Then $\chi \circ \pi$ is a character of $\operatorname{Gal}(M/K)$, and $\delta(\chi \circ \pi) = \inf \delta\chi$, since inflation commutes with $\delta$ (@prop:lexh-natural). The class of $a \in C_K = H^0(\Gamma, C_L)$ inflates to the class of $a$ in $H^0(\operatorname{Gal}(M/K), C_M)$. By @thm:clfm-cup the products $\widehat{H}^0 \times H^2 \to H^2$ come from the cup product of @def:grco-cup, so part 6 of @prop:clfm-cup-rules applies. With @prop:clfm-character-formula and axiom 2 of @def:clfm-formation,
$$ \begin{aligned} \chi\big(\pi\operatorname{rec}_{M/K}(a)\big) &= \operatorname{inv}_{M/K}(a \cup \inf\delta\chi) = \operatorname{inv}_{M/K}\big(\inf(a \cup \delta\chi)\big) \\ &= \operatorname{inv}_{L/K}(a \cup \delta\chi) = \chi\big(\operatorname{rec}_{L/K}(a)\big) . \end{aligned} $$

*Part 2.* Let $\Delta = \operatorname{Gal}(L/K')$, and let $\chi$ be a character of $\Gamma$. Its restriction $\chi|_\Delta$ is a character of $\Delta$ with $\delta(\chi|_\Delta) = \operatorname{res}\delta\chi$ (@prop:tcoh-cor-res). On $\widehat{H}^0$ the corestriction is $[a] \mapsto [N_{K'/K}a]$ (@prop:tcoh-res-cor-low). We use part 4 of @prop:clfm-cup-rules and @prop:clfm-cor:
$$ \begin{aligned} \chi\big(\operatorname{rec}_{L/K}(N_{K'/K}a)\big) &= \operatorname{inv}_{L/K}(\operatorname{cor} a \cup \delta\chi) = \operatorname{inv}_{L/K}\big(\operatorname{cor}(a \cup \operatorname{res}\delta\chi)\big) \\ &= \operatorname{inv}_{L/K'}\big(a \cup \delta(\chi|_\Delta)\big) = \chi\big(\operatorname{rec}_{L/K'}(a)\big) . \end{aligned} $$
The last value is $\chi(\iota\operatorname{rec}_{L/K'}(a))$.

*Part 3.* Let $g = \operatorname{rec}_{L/K}(a)$, so the class of $a$ in $\widehat{H}^0(L/K)$ is $\bar g \cup u_{L/K}$. The restriction on $\widehat{H}^0$ is $[a] \mapsto [a]$ (@prop:tcoh-res-cor-low). By part 3 of @prop:clfm-cup-rules and part 1 of @prop:clfm-fundamental-class, the class of $a$ in $\widehat{H}^0(L/K')$ is
$$ \operatorname{res}(\bar g \cup u_{L/K}) = \operatorname{res}\bar g \cup \operatorname{res}u_{L/K} = \overline{\operatorname{Ver}(g)} \cup u_{L/K'} . $$
By the definition of $\operatorname{rec}_{L/K'}$, this says $\operatorname{rec}_{L/K'}(a) = \operatorname{Ver}(g)$.

*Part 4.* The conjugation of Chapter 1 works inside one finite group, so we first move to one. The subgroup $G_L$ has finitely many conjugates $\tau G_L \tau^{-1}$, since the conjugate depends only on the coset $\tau G_L$. Their intersection is an open normal subgroup $G_\Omega$ of $G$, for a field $\Omega \supseteq L$. Let $K_0$ be the field with $G_{K_0} = G$. Put $\Pi = \operatorname{Gal}(\Omega/K_0) = G/G_\Omega$ and let $\bar\sigma$ be the image of $\sigma$. Then $H = \operatorname{Gal}(\Omega/K)$ and $H' = \operatorname{Gal}(\Omega/\sigma K) = \bar\sigma H\bar\sigma^{-1}$ are subgroups of $\Pi$. We write $c_\sigma$ for the map $c_{\bar\sigma}$ of @prop:tcoh-conjugation from $H$ to $H'$.

Step 1: $c_\sigma$ on $H^1$. Let $A$ be a $\Pi$-module, and let $f$ be a crossed homomorphism $H \to A$. We show that $c_\sigma[f]$ is the class of $f'(h') = \sigma f(\sigma^{-1}h'\sigma)$. The second sequence of @eq:tcoh-shift gives an onto connecting map $\delta\colon \widehat{H}^0(H, J \otimes A) \to H^1(H, A)$, with $J = J_\Pi$. So $[f] = \delta[m]$ for some $m \in (J \otimes A)^H$. By @prop:tcoh-agree, $\delta$ is the connecting map of ordinary cohomology: lift $m$ to $\tilde m \in \mathbb{Z}[\Pi] \otimes A$, and then $f(h) = h\tilde m - \tilde m$ up to a coboundary. By part 1 of @prop:tcoh-conjugation and since $c_\sigma$ commutes with $\delta$, $c_\sigma[f] = \delta[\sigma m]$. The element $\sigma\tilde m$ lifts $\sigma m$, so $\delta[\sigma m]$ is the class of
$$ h' \mapsto h'\sigma\tilde m - \sigma\tilde m = \sigma\big((\sigma^{-1}h'\sigma)\tilde m - \tilde m\big) , $$
which is $f'$ up to a coboundary. For a character $\psi$ of $H$ with values in $\mathbb{Q}/\mathbb{Z}$ this gives $c_\sigma\psi = \psi(\sigma^{-1} \cdot \sigma)$.

Step 2: $c_\sigma$ keeps the invariant. Let $x \in H^2(\Omega/K)$. By part 1 of @prop:clfm-fundamental-class, $u_{\Omega/K} = \operatorname{res}^\Pi_H u_{\Omega/K_0}$, and it generates $H^2(\Omega/K)$, so $x = k\operatorname{res}^\Pi_H u_{\Omega/K_0}$. By part 3 of @prop:tcoh-conjugation,
$$ c_\sigma x = k\operatorname{res}^\Pi_{H'}u_{\Omega/K_0} = k u_{\Omega/\sigma K} . $$
Since $[\Omega : \sigma K] = [\Omega : K]$, we get $\operatorname{inv}_{\Omega/\sigma K}(c_\sigma x) = k/[\Omega : K] = \operatorname{inv}_{\Omega/K}(x)$.

Step 3: the layer $\Omega/K$. Let $\chi$ be a character of $H'$, and let $\chi^\sigma(h) = \chi(\sigma h\sigma^{-1})$, a character of $H$. By step 1, $c_\sigma\delta\chi^\sigma = \delta c_\sigma\chi^\sigma = \delta\chi$. By part 1 of @prop:tcoh-conjugation, $c_\sigma[a] = [\sigma a]$ in $\widehat{H}^0$. By part 5 of @prop:clfm-cup-rules, step 2 and @prop:clfm-character-formula,
$$ \begin{aligned} \chi\big(\operatorname{rec}_{\Omega/\sigma K}(\sigma a)\big) &= \operatorname{inv}_{\Omega/\sigma K}\big(c_\sigma(a \cup \delta\chi^\sigma)\big) = \operatorname{inv}_{\Omega/K}(a \cup \delta\chi^\sigma) \\ &= \chi^\sigma\big(\operatorname{rec}_{\Omega/K}(a)\big) = \chi\big(\sigma\operatorname{rec}_{\Omega/K}(a)\sigma^{-1}\big) . \end{aligned} $$
So $\operatorname{rec}_{\Omega/\sigma K}(\sigma a) = \sigma\operatorname{rec}_{\Omega/K}(a)\sigma^{-1}$ in $H'^{\mathrm{ab}}$.

Step 4: the layer $L/K$. The projections $\pi\colon H \to \operatorname{Gal}(L/K)$ and $\pi'\colon H' \to \operatorname{Gal}(\sigma L/\sigma K)$ satisfy $\pi'(\sigma x\sigma^{-1}) = \sigma\pi(x)\sigma^{-1}$, since both sides are the coset of $\sigma x\sigma^{-1}$. By part 1 for $K \subseteq L \subseteq \Omega$ and for $\sigma K \subseteq \sigma L \subseteq \Omega$, and by step 3,
$$ \operatorname{rec}_{\sigma L/\sigma K}(\sigma a) = \pi'\big(\sigma\operatorname{rec}_{\Omega/K}(a)\sigma^{-1}\big) = \sigma\,\pi\big(\operatorname{rec}_{\Omega/K}(a)\big)\sigma^{-1} = \sigma\operatorname{rec}_{L/K}(a)\sigma^{-1} . $$
:::

For $\sigma \in G_K$ part 4 says that $\operatorname{rec}_{L/K}(a)$ and its conjugate by $\sigma$ agree in $\operatorname{Gal}(L/K)^{\mathrm{ab}}$. This is no news, since $\operatorname{Gal}(L/K)^{\mathrm{ab}}$ is abelian. The content of part 4 lies in the elements $\sigma \notin G_K$, which move the layer.

## The finite fields again

::: example ex:clfm-zhat-functorial (The four rules for the finite fields)
Take $(\widehat{\mathbb{Z}}, \mathbb{Z})$ with $K = K_1$, $K' = K_2$, $L = K_6$ and $M = K_{12}$. By @ex:clfm-zhat-rec, $\operatorname{rec}_{K_n/K_m}(a) = aF_{K_m}$, and $F_{K_m} = m$ in $\widehat{\mathbb{Z}}/n\widehat{\mathbb{Z}}$. We write the Galois groups additively.

1. $\operatorname{rec}_{K_{12}/K_1}(a) = a + 12\widehat{\mathbb{Z}}$ projects to $a + 6\widehat{\mathbb{Z}} = \operatorname{rec}_{K_6/K_1}(a)$.
2. $N_{K_2/K_1}$ is multiplication by $2$. So $\operatorname{rec}_{K_6/K_1}(N_{K_2/K_1}a) = 2a + 6\widehat{\mathbb{Z}}$. And $\operatorname{rec}_{K_6/K_2}(a) = aF_{K_2} = 2a + 6\widehat{\mathbb{Z}}$.
3. $C_{K_1} \subseteq C_{K_2}$ is the identity of $\mathbb{Z}$. The group $\operatorname{Gal}(K_6/K_1)$ is abelian, so @thm:tcoh-transfer gives $\operatorname{Ver}(g) = [K_2 : K_1]g = 2g$. Indeed, in an abelian group the sum of the elements $h(g, t) = t + g - t'$ is $[G : H]g$, since $t'$ runs through the representatives when $t$ does. So $\operatorname{Ver}(\operatorname{rec}_{K_6/K_1}(a)) = 2a + 6\widehat{\mathbb{Z}} = \operatorname{rec}_{K_6/K_2}(a)$. In words: the transfer sends the Frobenius of $K_1$ to the Frobenius of $K_2$.
4. $\widehat{\mathbb{Z}}$ is abelian and $\mathbb{Z}$ has the trivial action, so both sides of part 4 are $\operatorname{rec}_{L/K}(a)$.

The script of @fig:clfm-functorial checks the first three equalities for all $a$ modulo $12$. It also computes the fourth for all $\sigma$ modulo $12$, but there both sides are the same element, since the group is abelian and the action is trivial.
:::

::: check chk:clfm-functoriality
1. In part 2 of @thm:clfm-functorial take $K' = L$. What does the rule say?
2. Why does the proof of part 4 use a field $\Omega$ with $G_\Omega$ normal in all of $G$, and not only in $G_K$?
3. In $(\widehat{\mathbb{Z}}, \mathbb{Z})$ compute $\operatorname{Ver}\colon \operatorname{Gal}(K_{12}/K_2) \to \operatorname{Gal}(K_{12}/K_6)$ on the Frobenius of $K_2$.
:::
