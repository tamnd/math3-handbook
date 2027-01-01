---
title: Restriction, corestriction and the transfer
---

A subgroup $H$ of $G$ gives maps between the Tate groups of $G$ and of $H$ in both directions. In the positive degrees they are the restriction and the corestriction of Volume A10. In degree $-2$ the restriction is a map $G^{\mathrm{ab}} \to H^{\mathrm{ab}}$. It is the transfer of group theory, and we find its formula with coset representatives.

In this section $H$ is a subgroup of the finite group $G$, and $X$ is a complete resolution of $G$. By the remark before @prop:tcoh-induced-trivial, $X$ is also a complete resolution of $H$. We fix the side of the cosets in two different ways, as the formulas need:

1. $T$ is a set of representatives of the right cosets, so $G = \bigsqcup_{t \in T} Ht$;
2. the sums $\sum_{gH \in G/H}$ run over the left cosets $gH$, with any representative $g$.

## The two maps

A $G$-linear map is $H$-linear, so $\operatorname{Hom}_G(X_q, M) \subseteq \operatorname{Hom}_H(X_q, M)$. In the other direction we use the map $\operatorname{Tr}$ of @eq:grco-transfer,
$$ (\operatorname{Tr} f)(x) = \sum_{gH \in G/H} g f(g^{-1}x) \qquad (f \in \operatorname{Hom}_H(X_q, M)) . $$
The argument after @eq:grco-transfer shows that $\operatorname{Tr} f$ is well defined and $G$-linear, and that $\operatorname{Tr}$ commutes with $f \mapsto f\partial$. So the inclusion and $\operatorname{Tr}$ are morphisms of complexes.

::: definition def:tcoh-res-cor (Restriction and corestriction) {lean="none: Mathlib has no restriction and corestriction maps on its tateCohomology"}
The **restriction** $\operatorname{res}\colon \widehat{H}^q(G, M) \to \widehat{H}^q(H, M)$ is the map on cohomology of the inclusion $\operatorname{Hom}_G(X, M) \subseteq \operatorname{Hom}_H(X, M)$. The **corestriction** $\operatorname{cor}\colon \widehat{H}^q(H, M) \to \widehat{H}^q(G, M)$ is the map on cohomology of $\operatorname{Tr}$.
:::

A morphism $\Phi\colon X \to X'$ of complete resolutions of $G$ as in @prop:tcoh-independent is also one of complete resolutions of $H$. Since $\Phi$ is $G$-linear, $f \mapsto f\Phi$ commutes with the inclusion and with $\operatorname{Tr}$. So $\operatorname{res}$ and $\operatorname{cor}$ do not depend on $X$. For $q \geq 1$ and $X = X(P)$ they are the maps $\operatorname{res}$ and $\operatorname{cor}$ of Volume A10 (@eq:grco-restriction, @eq:grco-transfer).

::: proposition prop:tcoh-res-cor-low (The maps in low degrees) {lean="none: Mathlib has no restriction and corestriction maps on its tateCohomology"}
In the degrees $0$ and $-1$, with the groups of @def:tcoh-tate-low:

1. $\operatorname{res}[m] = [m]$ on $\widehat{H}^0$, and $\operatorname{cor}[m] = [N_{G/H}m]$ with $N_{G/H}m = \sum_{gH \in G/H} gm$;
2. $\operatorname{res}[m] = [\sum_{t \in T} tm]$ on $\widehat{H}^{-1}$, and $\operatorname{cor}[m] = [m]$.

In the degrees $q \leq -2$, under the isomorphism with $H_{-q-1}$, the restriction comes from the map $P \otimes_G M \to P \otimes_H M$, $p \otimes m \mapsto \sum_{t \in T} tp \otimes tm$, and the corestriction from the projection $P \otimes_H M \to P \otimes_G M$.
:::

::: proof
We use $X = X(P)$ and the maps $j$, $\varepsilon \otimes 1$ and $\Psi$ of @prop:tcoh-agree and @lem:tcoh-dual-tensor, with a subscript $G$ or $H$ for the group.

*Degree $0$.* The map $j(m)(x) = \varepsilon(x)m$ is the same for $G$ and for $H$, so $\operatorname{res}[m] = [m]$. For $m \in M^H$ we get $(\operatorname{Tr} j_H(m))(x) = \sum_{gH} g\,\varepsilon(g^{-1}x)m = \varepsilon(x) N_{G/H}m$, so $\operatorname{Tr} j_H(m) = j_G(N_{G/H}m)$.

*Negative degrees.* Let $p \in P_k$ and $m \in M$. Each $g \in G$ has a unique form $g = ht$ with $h \in H$ and $t \in T$. So
$$ \Psi_G(p \otimes m)(\lambda) = \sum_{t \in T} \sum_{h \in H} \lambda(htp)\, htm = \sum_{t \in T} \Psi_H(tp \otimes tm)(\lambda) . $$
This gives the claim on $\operatorname{res}$. For $\operatorname{Tr}$, let $f = \Psi_H(p \otimes m)$. By @eq:tcoh-dual-action, $f(g^{-1}\lambda) = \sum_{h \in H} \lambda(ghp)\, hm$. So
$$ (\operatorname{Tr} f)(\lambda) = \sum_{gH \in G/H} \sum_{h \in H} \lambda(ghp)\, ghm = \sum_{g \in G} \lambda(gp)\, gm = \Psi_G(p \otimes m)(\lambda) . $$
So $\operatorname{Tr}$ corresponds to the projection $p \otimes m \mapsto p \otimes m$. In degree $-1$ we apply $\varepsilon \otimes 1$. Since $\varepsilon(tp) = \varepsilon(p)$, the class of $\varepsilon(p)m$ goes to the class of $\sum_t \varepsilon(p)\, tm$ under $\operatorname{res}$, and to the class of $\varepsilon(p)m$ in $M_G$ under $\operatorname{cor}$.
:::

In part 2 the class of $\sum_{t} tm$ in $M/I_HM$ does not depend on $T$, since $htm - tm \in I_HM$. For $q \geq 1$ the restriction is the inclusion $M^G \subseteq M^H$ in degree $0$, as in Volume A10. The corestriction in degree $0$ is the norm $N_{G/H}\colon M^H/N_HM \to M^G/N_GM$. It is well defined, since $N_{G/H}N_H = N_G$.

::: proposition prop:tcoh-cor-res (The composite of corestriction and restriction) {lean="none: Mathlib has no restriction and corestriction maps on its tateCohomology"}
For every $q \in \mathbb{Z}$ the composite $\operatorname{cor} \circ \operatorname{res}\colon \widehat{H}^q(G, M) \to \widehat{H}^q(G, M)$ is multiplication by $[G : H]$. The maps $\operatorname{res}$ and $\operatorname{cor}$ are natural in $M$ and commute with the connecting maps of @thm:tcoh-long-exact.
:::

::: proof
Let $f \in \operatorname{Hom}_G(X_q, M)$. Then $gf(g^{-1}x) = f(x)$ for all $g \in G$, so $\operatorname{Tr} f = [G : H] f$. A short exact sequence of modules gives short exact sequences of the complexes $\operatorname{Hom}_G(X, -)$ and $\operatorname{Hom}_H(X, -)$. The inclusion and $\operatorname{Tr}$ are morphisms between them, so @prop:lexh-natural gives the last claim.
:::

In degree $0$ the proposition says $N_{G/H}m = [G : H]m$ for $m \in M^G$. In degree $-1$ it says $\sum_t tm \equiv [G : H]m$ modulo $I_GM$.

::: corollary cor:tcoh-sylow (Sylow subgroups) {lean="none: Mathlib has no restriction maps on its tateCohomology"}
Let $M$ be a $G$-module, $q \in \mathbb{Z}$, and for each prime $p$ let $G_p$ be a Sylow $p$-subgroup of $G$. Then $\widehat{H}^q(G, M)$ is the direct sum of its $p$-primary parts $\widehat{H}^q(G, M)(p)$ for the primes $p$ that divide $\lvert G \rvert$, and the restriction to $G_p$ is injective on $\widehat{H}^q(G, M)(p)$. So $x \in \widehat{H}^q(G, M)$ is $0$ when $\operatorname{res}_{G_p} x = 0$ for each $p$.
:::

::: proof
A Sylow subgroup exists by @thm:syl-first. By @cor:tcoh-killed, $\lvert G \rvert$ kills $\widehat{H}^q(G, M)$, so the group is the sum of its $p$-parts for these $p$. Let $x$ be in the $p$-part with $\operatorname{res}_{G_p} x = 0$. By @prop:tcoh-cor-res, $[G : G_p]x = 0$. The order of $x$ is a power of $p$, and $p$ does not divide $[G : G_p]$, so $x = 0$. For the last claim write $x = \sum_\ell x_\ell$ with $x_\ell$ in the $\ell$-part. For $\ell \neq p$ the element $\operatorname{res}_{G_p} x_\ell$ lies in $\widehat{H}^q(G_p, M)$, which a power of $p$ kills by @cor:tcoh-killed, and its order divides a power of $\ell$. So it is $0$, and $\operatorname{res}_{G_p} x_p = \operatorname{res}_{G_p} x = 0$. So $x_p = 0$ for each $p$.
:::

This is the Tate form of @cor:grco-sylow, which holds only for $q \geq 1$.

## Conjugation and Shapiro's lemma

Let $g \in G$. For $f \in \operatorname{Hom}_H(X_q, M)$ put
$$ (c_g f)(x) = g f(g^{-1}x) . $$ {#eq:tcoh-conjugation}
For $h \in H$ we get $(c_gf)(ghg^{-1}x) = gf(hg^{-1}x) = (ghg^{-1})\,(c_gf)(x)$. So $c_gf$ is linear for the subgroup $gHg^{-1}$. The map $c_g$ commutes with $f \mapsto f\partial$, because $\partial$ is $G$-linear.

::: proposition prop:tcoh-conjugation (Conjugation) {lean="none: Mathlib has no conjugation maps on its tateCohomology"}
The map @eq:tcoh-conjugation induces an isomorphism $c_g\colon \widehat{H}^q(H, M) \to \widehat{H}^q(gHg^{-1}, M)$ for each $q$, which does not depend on $X$ and commutes with the connecting maps. Moreover:

1. in the degrees $0$ and $-1$ it is $[m] \mapsto [gm]$;
2. $c_h$ is the identity of $\widehat{H}^q(H, M)$ for $h \in H$, and in particular conjugation by any $g \in G$ acts as the identity on $\widehat{H}^q(G, M)$;
3. $c_g \circ \operatorname{res}^G_H = \operatorname{res}^G_{gHg^{-1}}$.
:::

::: proof
The map $c_{g^{-1}}$ is inverse to $c_g$ on cochains. A morphism $\Phi$ of complete resolutions of $G$ is $G$-linear, so $c_g(f\Phi) = (c_gf)\Phi$, and $c_g$ does not depend on $X$. It is natural in $M$, so it commutes with the connecting maps by @prop:lexh-natural.

For part 1 in degree $0$: $c_g j(m)(x) = g\,\varepsilon(g^{-1}x)m = j(gm)(x)$. In degree $-1$ we use $X(P)$ and $\Psi$. With $H' = gHg^{-1}$ we get
$$ (c_g \Psi_H(p \otimes m))(\lambda) = \sum_{h \in H} \lambda(ghp)\, ghm = \sum_{h' \in H'} \lambda(h'gp)\, h'gm = \Psi_{H'}(gp \otimes gm)(\lambda) . $$
Then $\varepsilon \otimes 1$ maps $gp \otimes gm$ to $\varepsilon(p)\, gm$.

For parts 2 and 3: if $f$ is $H$-linear and $h \in H$, then $hf(h^{-1}x) = f(x)$. So $c_h$ is the identity already on cochains. A $G$-linear $f$ is fixed by every $c_g$, which gives part 3.
:::

The proof is short because the cochains of $H$ and of $gHg^{-1}$ are maps on the same complex $X$. On the old groups $H^q$ the same statement needs a comparison of two resolutions. Chapter 2 uses part 3 for the functoriality of the reciprocity map.

The coinduced module $\operatorname{Coind}_H^G A$ of @eq:grco-coinduced consists of the maps $\varphi\colon G \to A$ with $\varphi(hx) = h\varphi(x)$, with $(g\varphi)(x) = \varphi(xg)$.

::: theorem thm:tcoh-shapiro (Shapiro's lemma for Tate groups) {lean="none: Mathlib has groupCohomology.coindIso for ordinary cohomology only"}
Let $A$ be an $H$-module. For every $q \in \mathbb{Z}$ the restriction to $H$, followed by the map of $\varphi \mapsto \varphi(1)$, is an isomorphism
$$ \widehat{H}^q(G, \operatorname{Coind}_H^G A) \xrightarrow{\ \cong\ } \widehat{H}^q(H, A) . $$
It is natural in $A$ and commutes with the connecting maps.
:::

::: proof
On cochains the map sends $F \in \operatorname{Hom}_G(X_q, \operatorname{Coind}_H^GA)$ to $u(x) = F(x)(1)$. The proof of @thm:grco-shapiro works for any $G$-module in place of $P_n$: it shows that $u$ is $H$-linear, and that $u \mapsto F_u$ with $F_u(x)(y) = u(yx)$ is the inverse. These maps commute with $f \mapsto f\partial$. So they give an isomorphism of complexes $\operatorname{Hom}_G(X, \operatorname{Coind}_H^GA) \cong \operatorname{Hom}_H(X, A)$. It is natural in $A$, and a short exact sequence of $H$-modules gives a short exact sequence of coinduced modules, since $\operatorname{Coind}_H^GA$ is a product of copies of $A$, one for each coset. So @prop:lexh-natural gives the last claim.
:::

For $H = 1$ the module $\operatorname{Coind}_1^GA$ of all maps $G \to A$ has no Tate groups, since every module of the trivial group is induced, so the trivial group has $\widehat{H}^q = 0$ for all $q$. It is isomorphic to the induced module $\mathbb{Z}[G] \otimes A$ by $\varphi \mapsto \sum_g g^{-1} \otimes \varphi(g)$. So @thm:tcoh-shapiro contains @prop:tcoh-induced-trivial for $H = G$.

## The transfer

By @prop:tcoh-agree and @prop:grco-h1-homology we have $\widehat{H}^{-2}(G, \mathbb{Z}) = H_1(G, \mathbb{Z}) \cong G^{\mathrm{ab}}$, and the same for $H$.

::: definition def:tcoh-transfer (The transfer) {lean="none: Mathlib defines the transfer as MonoidHom.transfer by coset representatives, not by Tate cohomology"}
The **transfer** $\operatorname{Ver}\colon G^{\mathrm{ab}} \to H^{\mathrm{ab}}$ is the map that corresponds to $\operatorname{res}\colon \widehat{H}^{-2}(G, \mathbb{Z}) \to \widehat{H}^{-2}(H, \mathbb{Z})$ under these isomorphisms.
:::

The name $\operatorname{Ver}$ comes from the German word Verlagerung. The volume on finite group theory, Volume A15, defines the transfer by coset representatives and uses it for theorems on finite groups. The next theorem shows that the two definitions give the same map.

::: theorem thm:tcoh-transfer (The transfer formula) {lean="none: this compares Mathlib's MonoidHom.transfer with a restriction in Tate cohomology, which Mathlib does not have"}
Let $G = \bigsqcup_{t \in T} Ht$. For $g \in G$ and $t \in T$ write $tg = h(g, t)\, t'$ with $h(g, t) \in H$ and $t' \in T$. Then
$$ \operatorname{Ver}(g) = \prod_{t \in T} h(g, t) \quad \text{in } H^{\mathrm{ab}} , $$ {#eq:tcoh-transfer}
where the product may be taken in any order.
:::

::: proof
Write $I_G$ and $I_H \subseteq I_G$ for the augmentation ideals. By @prop:grco-h1-homology the isomorphism $H_1(G, \mathbb{Z}) \cong I_G/I_G^2$ is the connecting map of $0 \to I_G \to \mathbb{Z}[G] \to \mathbb{Z} \to 0$, and $I_G/I_G^2 \cong G^{\mathrm{ab}}$ sends $g - 1$ to $g$. By @prop:tcoh-agree this connecting map is the Tate connecting map
$$ \delta_G\colon \widehat{H}^{-2}(G, \mathbb{Z}) \to \widehat{H}^{-1}(G, I_G) = I_G/I_G^2 . $$
Here $\widehat{H}^{-1}(G, I_G)$ is all of $I_G/I_G^2$, because $N_G(g - 1) = 0$.

Over $H$ we have two sequences: $0 \to I_H \to \mathbb{Z}[H] \to \mathbb{Z} \to 0$ with the connecting map $\delta'_H$ into $\widehat{H}^{-1}(H, I_H) = I_H/I_H^2$, and the sequence of $G$ with the connecting map $\delta_H$ into $\widehat{H}^{-1}(H, I_G)$. The inclusions form a morphism from the first sequence to the second, with the identity on $\mathbb{Z}$. By naturality, $\iota_* \delta'_H = \delta_H$, where $\iota_*\colon I_H/I_H^2 \to \widehat{H}^{-1}(H, I_G)$ maps a class $[x]$ to $[x]$. Both $\delta'_H$ and $\delta_H$ are isomorphisms by @prop:tcoh-shift, so $\iota_*$ is an isomorphism.

By @prop:tcoh-cor-res, $\operatorname{res}\,\delta_G = \delta_H \operatorname{res}$. So, up to the isomorphisms, $\operatorname{Ver}(g)$ corresponds to $\operatorname{res}[g - 1] \in \widehat{H}^{-1}(H, I_G)$, and we must find $y \in I_H$ with $\operatorname{res}[g - 1] = \iota_*[y]$. By @prop:tcoh-res-cor-low,
$$ \operatorname{res}[g - 1] = \Bigl[\sum_{t \in T} t(g - 1)\Bigr] \in \widehat{H}^{-1}(H, I_G) \subseteq I_G/I_HI_G . $$
We have $tg - t = h(g, t)t' - t$. Since $Htg = Ht'$, the map $t \mapsto t'$ is a permutation of $T$, so $\sum_t t' = \sum_t t$. Hence
$$ \sum_{t} t(g - 1) = \sum_{t} (h(g, t) - 1)\, t' = \sum_{t} (h(g, t) - 1) + \sum_{t} (h(g, t) - 1)(t' - 1) . $$
The last sum lies in $I_HI_G$. So $\operatorname{res}[g - 1] = \iota_*[y]$ with $y = \sum_t (h(g, t) - 1)$. Finally $ab - 1 = (a - 1) + (b - 1) + (a - 1)(b - 1)$ for $a, b \in H$, so $y \equiv \prod_t h(g, t) - 1$ modulo $I_H^2$. Under $I_H/I_H^2 \cong H^{\mathrm{ab}}$ this is @eq:tcoh-transfer.
:::

::: example ex:tcoh-transfer-s3 (The transfer from the symmetric group to its subgroup of order three)
Let $G = S_3$, $H = A_3 = \{1, r, r^2\}$ with $r = (1\,2\,3)$, and let $s$ be a transposition, so $srs^{-1} = r^{-1}$ and $T = \{1, s\}$. For $g = r$: $1 \cdot r = r \cdot 1$ and $s r = r^{-1} s$, so $\operatorname{Ver}(r) = r \cdot r^{-1} = 1$. For $g = s$: $1 \cdot s = 1 \cdot s$ and $s \cdot s = 1 \cdot 1$, so $\operatorname{Ver}(s) = 1$. So $\operatorname{Ver}$ is trivial. This also follows from the orders, since $G^{\mathrm{ab}}$ has order $2$ and $H$ has order $3$.
:::

::: example ex:tcoh-transfer-q8 (The transfer from the quaternion group to a cyclic subgroup)
Let $G = Q_8 = \{\pm 1, \pm i, \pm j, \pm k\}$ with $ij = k$, $jk = i$, $ki = j$ and $i^2 = j^2 = k^2 = -1$. Let $H = \langle i \rangle$, of order $4$, and $T = \{1, j\}$.

1. For $g = i$: $1 \cdot i = i \cdot 1$, and $ji = -k = (-i)j$. So $\operatorname{Ver}(i) = i \cdot (-i) = 1$.
2. For $g = j$: $1 \cdot j = 1 \cdot j$, and $jj = (-1) \cdot 1$. So $\operatorname{Ver}(j) = -1$.
3. For $g = k$: $1 \cdot k = i \cdot j$, and $jk = i \cdot 1$. So $\operatorname{Ver}(k) = i \cdot i = -1$.

Since $H$ is abelian, $H^{\mathrm{ab}} = H$. The group $G^{\mathrm{ab}}$ has order $4$, with the classes of $1, i, j, k$. So $\operatorname{Ver}$ maps $G^{\mathrm{ab}}$ onto $\{\pm 1\}$, with the kernel generated by the class of $i$. The program of Section 9 gives the same values on all eight elements.
:::

## Inflation and restriction

Let $H$ be a normal subgroup of $G$. For $q \geq 1$ the Tate groups are the groups $H^q$, and the inflation $\operatorname{inf}\colon H^q(G/H, M^H) \to H^q(G, M)$ is the map of Volume A10.

::: proposition prop:tcoh-inf-res (Inflation and restriction) {lean="none: Mathlib has only the first three terms of the sequence, in degree one"}
Let $H$ be a normal subgroup of $G$, let $q \geq 1$, and let $M$ be a $G$-module with $\widehat{H}^i(H, M) = 0$ for $1 \leq i \leq q - 1$. Then
$$ 0 \to \widehat{H}^q(G/H, M^H) \xrightarrow{\ \operatorname{inf}\ } \widehat{H}^q(G, M) \xrightarrow{\ \operatorname{res}\ } \widehat{H}^q(H, M) $$ {#eq:tcoh-inf-res}
is exact.
:::

::: proof
For $q \geq 1$ the Tate groups are the groups $H^q$ by @prop:tcoh-agree, and the restriction is the map of Volume A10. So @eq:tcoh-inf-res is the beginning of @eq:grss-inflation-restriction with $n = q$.
:::

The condition is needed: @exr:tcoh-inf-res-fails gives a module for which the sequence is not exact in degree $2$.

::: check chk:tcoh-res-cor
1. Let $G$ be cyclic of order $4$ and $H$ its subgroup of order $2$, acting on $\mathbb{Z}$ with the trivial action. Compute $\operatorname{res}$ and $\operatorname{cor}$ between $\widehat{H}^0(G, \mathbb{Z}) = \mathbb{Z}/4$ and $\widehat{H}^0(H, \mathbb{Z}) = \mathbb{Z}/2$.
2. Take $H = G$ and $T = \{1\}$. Show with @eq:tcoh-transfer that $\operatorname{Ver}$ is the identity, and check this with @def:tcoh-transfer.
3. In @ex:tcoh-transfer-q8 replace $T = \{1, j\}$ by $T = \{1, k\}$, and compute $\operatorname{Ver}(j)$ again.
:::
