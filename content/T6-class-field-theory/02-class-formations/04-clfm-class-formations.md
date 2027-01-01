---
title: Class formations
---

Tate's theorem needs two facts for one finite group and all its subgroups. In class field theory these facts come from a whole tower of extensions at once. A class formation packs the tower into one profinite group. It also fixes the generator $u$ of each layer by a number, the invariant, and this removes the choice of @pit:clfm-tate-choice.

## The language of fields

Let $G$ be a profinite group, and let $C$ be a discrete $G$-module (@def:grco-discrete). We use the language of fields of Artin and Tate. The open subgroups of $G$ are written $G_K$, and we call the index $K$ a *field*. We write $K \subseteq L$ when $G_L \subseteq G_K$, and $[L : K] = [G_K : G_L]$, which is finite. The pair $L/K$ is a *layer*. It is *normal* when $G_L$ is a normal subgroup of $G_K$, and then
$$ \operatorname{Gal}(L/K) = G_K/G_L , \qquad C_K = C^{G_K} , \qquad H^q(L/K) = H^q(\operatorname{Gal}(L/K), C_L) . $$
The group $\operatorname{Gal}(L/K)$ acts on $C_L$, since $G_L$ fixes each element of $C_L$, and $C_L^{\operatorname{Gal}(L/K)} = C_K$. The fields $K'$ with $K \subseteq K' \subseteq L$ correspond to the subgroups $\operatorname{Gal}(L/K') = G_{K'}/G_L$ of $\operatorname{Gal}(L/K)$, and $L/K'$ is again normal. We write $\widehat{H}^q(L/K)$ for the Tate groups of $\operatorname{Gal}(L/K)$ with values in $C_L$.

For a normal layer $L/K$ the norm is $N_{L/K} = \sum_{s \in \operatorname{Gal}(L/K)} s \colon C_L \to C_K$. So $\widehat{H}^0(L/K) = C_K/N_{L/K}C_L$.

Let $\Omega/k$ be a Galois extension of fields with $\Omega$ countable, and let $G = \operatorname{Gal}(\Omega/k)$. By @thm:igal-fundamental the open subgroups of $G$ are the groups $\operatorname{Gal}(\Omega/K)$ of the finite extensions $K$ of $k$ in $\Omega$, and the index is the degree. So the fields of $G$ are then the fields in the usual sense. This is where the language comes from.

For two normal layers with $K \subseteq L \subseteq M$, the inflation is a map $\inf\colon H^q(L/K) \to H^q(M/K)$, since $\operatorname{Gal}(L/K)$ is the quotient of $\operatorname{Gal}(M/K)$ by $\operatorname{Gal}(M/L)$ and $C_L = C_M^{\operatorname{Gal}(M/L)}$. For fields $K \subseteq K' \subseteq L$ with $L/K$ normal, the restriction is a map $\operatorname{res}\colon H^q(L/K) \to H^q(L/K')$, and the corestriction is a map $\operatorname{cor}\colon H^q(L/K') \to H^q(L/K)$.

## The axioms

::: definition def:clfm-formation (Class formation) {lean="none: Mathlib has no class formation"}
A **class formation** is a profinite group $G$ with a discrete $G$-module $C$ and, for each normal layer $L/K$, an isomorphism
$$ \operatorname{inv}_{L/K} \colon H^2(L/K) \to \tfrac{1}{[L : K]}\mathbb{Z}/\mathbb{Z} , $$
the *invariant*, with the following properties.

1. $H^1(L/K) = 0$ for each normal layer $L/K$.
2. Let $K \subseteq L \subseteq M$, with $L/K$ and $M/K$ normal. Then $\operatorname{inv}_{M/K}(\inf x) = \operatorname{inv}_{L/K}(x)$ for $x \in H^2(L/K)$.
3. Let $K \subseteq K' \subseteq L$, with $L/K$ normal. Then $\operatorname{inv}_{L/K'}(\operatorname{res} x) = [K' : K]\operatorname{inv}_{L/K}(x)$ for $x \in H^2(L/K)$.
:::

Axiom 2 says that the invariants of all layers over $K$ fit together. Since $\operatorname{inv}_{L/K}$ is injective, axiom 2 also shows that inflation is injective on $H^2$. Axiom 3 says how the invariant changes when the base field grows. In the example below the factor $[K' : K]$ appears because the Frobenius of $K'$ is the $[K' : K]$-th power of the Frobenius of $K$.

::: example ex:clfm-zhat (The class formation of the finite fields)
Let $G = \widehat{\mathbb{Z}}$, and let $C = \mathbb{Z}$ with the trivial action. The open subgroups of $\widehat{\mathbb{Z}}$ are the groups $m\widehat{\mathbb{Z}}$ with $m \geq 1$, so the fields are $K_m$ with $G_{K_m} = m\widehat{\mathbb{Z}}$. For a finite field $k$, the field $K_m$ is the extension $k_m$ of degree $m$, and $G = G_k$ as in Section 2.1.

Here $K_m \subseteq K_n$ exactly when $m \mid n$, with $[K_n : K_m] = n/m$. Every layer is normal, since $\widehat{\mathbb{Z}}$ is abelian. The group $\operatorname{Gal}(K_n/K_m) = m\widehat{\mathbb{Z}}/n\widehat{\mathbb{Z}}$ is cyclic of order $n/m$, with the generator $F_{K_m} = m + n\widehat{\mathbb{Z}}$. We call it the Frobenius of $K_m$. All $C_K$ equal $\mathbb{Z}$, and the norm $N_{K_n/K_m}$ is multiplication by $n/m$.

By @eq:clfm-model-groups, $H^1(K_n/K_m) = 0$, and $\delta$ is an isomorphism from the characters of $\operatorname{Gal}(K_n/K_m)$ to $H^2(K_n/K_m)$. Put
$$ \operatorname{inv}_{K_n/K_m}(\delta\chi) = \chi(F_{K_m}) . $$ {#eq:clfm-zhat-inv}
A character of a cyclic group is given by its value at a generator, and each value in $\frac{m}{n}\mathbb{Z}/\mathbb{Z}$ occurs. So $\operatorname{inv}_{K_n/K_m}$ is an isomorphism onto $\frac{1}{[K_n : K_m]}\mathbb{Z}/\mathbb{Z}$.

Axiom 2. Inflation is a map of cochain complexes that is natural in the module. So it commutes with the connecting map $\delta$ of $0 \to \mathbb{Z} \to \mathbb{Q} \to \mathbb{Q}/\mathbb{Z} \to 0$ by @prop:lexh-natural. So $\inf \delta\chi = \delta(\chi \circ \pi)$, where $\pi\colon \operatorname{Gal}(K_{n'}/K_m) \to \operatorname{Gal}(K_n/K_m)$ is the projection for $n \mid n'$. The projection sends $m + n'\widehat{\mathbb{Z}}$ to $m + n\widehat{\mathbb{Z}}$, so $(\chi \circ \pi)(F_{K_m}) = \chi(F_{K_m})$.

Axiom 3. Restriction commutes with $\delta$ (@prop:tcoh-cor-res), so $\operatorname{res} \delta\chi = \delta(\chi|_{\operatorname{Gal}(K_n/K_{m'})})$ for $m \mid m' \mid n$. The Frobenius of $K_{m'}$ is $m' + n\widehat{\mathbb{Z}} = \frac{m'}{m}F_{K_m}$, and $\frac{m'}{m} = [K_{m'} : K_m]$. So
$$ \operatorname{inv}_{K_n/K_{m'}}(\operatorname{res}\delta\chi) = \chi\big([K_{m'} : K_m]F_{K_m}\big) = [K_{m'} : K_m]\,\operatorname{inv}_{K_n/K_m}(\delta\chi) . $$
So $(\widehat{\mathbb{Z}}, \mathbb{Z})$ is a class formation. We test every sign of the chapter on it.
:::

@fig:clfm-formation shows the fields $K_m$ with $m \mid 12$ of this class formation, with their groups $H^2$ over $K_{12}$.

::: figure fig:clfm-formation {fig=t6-clfm-formation width=0.8}
The fields $K_m$ of the class formation $(\widehat{\mathbb{Z}}, \mathbb{Z})$ for the divisors $m$ of $12$. A line joins $K_m$ to $K_{mp}$ for a prime $p$, and carries the degree $p$. Beside each field $K_m$ stands the group $H^2(K_{12}/K_m)$, which is cyclic of order $12/m$, and the invariant $m/12$ of its fundamental class.
:::

## The fundamental class

::: definition def:clfm-fundamental-class (Fundamental class) {lean="none: Mathlib has no class formation"}
Let $L/K$ be a normal layer of a class formation. The **fundamental class of a class formation** at the layer $L/K$ is the class $u_{L/K} \in H^2(L/K)$ with
$$ \operatorname{inv}_{L/K}(u_{L/K}) = \frac{1}{[L : K]} + \mathbb{Z} . $$
:::

It exists and is unique, since $\operatorname{inv}_{L/K}$ is an isomorphism. It generates $H^2(L/K)$, which is cyclic of order $[L : K]$. For $(\widehat{\mathbb{Z}}, \mathbb{Z})$ the fundamental class of $K_n/K_m$ is $\delta\chi_0$ with $\chi_0(F_{K_m}) = \frac{m}{n}$. This is the class $u = \delta\chi_0$ of Section 2.1.

::: proposition prop:clfm-fundamental-class (Fundamental classes in a tower) {lean="none: Mathlib has no class formation"}
Let $K \subseteq K' \subseteq L \subseteq M$ be fields, with $L/K$ and $M/K$ normal. Then

1. $\operatorname{res} u_{L/K} = u_{L/K'}$;
2. $\inf u_{L/K} = [M : L]\, u_{M/K}$;
3. $\operatorname{cor} u_{L/K'} = [K' : K]\, u_{L/K}$.
:::

::: proof
Part 1. By axiom 3, $\operatorname{inv}_{L/K'}(\operatorname{res} u_{L/K}) = [K' : K]/[L : K] = 1/[L : K']$. This is the invariant of $u_{L/K'}$, and $\operatorname{inv}_{L/K'}$ is injective.

Part 2. By axiom 2, $\operatorname{inv}_{M/K}(\inf u_{L/K}) = 1/[L : K] = [M : L]/[M : K]$, which is the invariant of $[M : L]u_{M/K}$.

Part 3. By part 1 and @prop:tcoh-cor-res, $\operatorname{cor} u_{L/K'} = \operatorname{cor}\operatorname{res} u_{L/K} = [K' : K]u_{L/K}$.
:::

::: proposition prop:clfm-cor (The invariant and corestriction) {lean="none: Mathlib has no class formation"}
Let $K \subseteq K' \subseteq L$ be fields with $L/K$ normal. Then $\operatorname{inv}_{L/K}(\operatorname{cor} x) = \operatorname{inv}_{L/K'}(x)$ for every $x \in H^2(L/K')$.
:::

::: proof
The class $u_{L/K'}$ generates $H^2(L/K')$, so $x = k u_{L/K'}$ for an integer $k$. By part 3 of @prop:clfm-fundamental-class,
$$ \operatorname{inv}_{L/K}(\operatorname{cor} x) = k[K' : K]\operatorname{inv}_{L/K}(u_{L/K}) = \frac{k[K' : K]}{[L : K]} = \frac{k}{[L : K']} = \operatorname{inv}_{L/K'}(x) . $$
:::

Parts 1 and 2 are the axioms 3 and 2, said with fundamental classes. Part 3 and @prop:clfm-cor are consequences, and the proofs use only that restriction is onto between the cyclic groups $H^2(L/K)$ and $H^2(L/K')$. Milne works with one map $\operatorname{inv}_K$ on the union of the groups $H^2(L/K)$ over all normal $L$ [@milne2020, Chapter III, Section 2]. Axiom 2 is what makes the maps $\operatorname{inv}_{L/K}$ fit together into such a map.

## Each layer satisfies Tate's hypotheses

::: remark rem:clfm-layer-tate
Let $L/K$ be a normal layer of a class formation, with $G = \operatorname{Gal}(L/K)$. Each subgroup $H$ of $G$ is $\operatorname{Gal}(L/K')$ for a field $K'$ between $K$ and $L$, and $L/K'$ is normal. By axiom 1, $H^1(H, C_L) = 0$. The group $H^2(H, C_L) = H^2(L/K')$ is cyclic of order $[L : K'] = \lvert H \rvert$, and by part 1 of @prop:clfm-fundamental-class its generator $u_{L/K'}$ is $\operatorname{res} u_{L/K}$. So $C_L$ and $u = u_{L/K}$ satisfy the hypotheses of @thm:clfm-tate.
:::

::: pitfall pit:clfm-formation-all-layers
The axioms concern all normal layers, not only the layers over one base field. For the trivial module $\mathbb{Z}$ over a finite group $G$ that is not cyclic, $H^2(G, \mathbb{Z}) \cong \operatorname{Hom}(G, \mathbb{Q}/\mathbb{Z})$ has the order $\lvert G^{\mathrm{ab}} \rvert$, and it is not cyclic of order $\lvert G \rvert$. So a profinite group with the trivial module $\mathbb{Z}$ can be a class formation only if each group $\operatorname{Gal}(L/K)$ is cyclic, as for $\widehat{\mathbb{Z}}$.
:::

::: check chk:clfm-class-formations
1. In $(\widehat{\mathbb{Z}}, \mathbb{Z})$, compute $\operatorname{inv}_{K_{12}/K_2}(\delta\chi)$ for the character $\chi$ of $\operatorname{Gal}(K_{12}/K_2)$ with $\chi(F_{K_2}) = \frac{5}{6}$. Is $\delta\chi$ a generator?
2. In the same class formation, verify part 2 of @prop:clfm-fundamental-class for $K_1 \subseteq K_2 \subseteq K_4$ with cocycles.
3. Why does the definition ask for $\operatorname{inv}_{L/K}$ to be an isomorphism onto $\frac{1}{[L : K]}\mathbb{Z}/\mathbb{Z}$, and not only an injection into $\mathbb{Q}/\mathbb{Z}$?
:::
