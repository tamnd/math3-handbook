---
title: The invariant map
---

We now have two facts about a local field $K$. The unramified part $\operatorname{Br}(K^{\mathrm{ur}}/K)$ is isomorphic to $\mathbb{Q}/\mathbb{Z}$ by the invariant (@eq:lgco-inv-ur). For each Galois extension $L/K$ of degree $n$, the group $H^2(\operatorname{Gal}(L/K), L^\times)$ has at most $n$ elements (@prop:lgco-order-divides). In this section we put the two facts together. The result is that every class in $\operatorname{Br}(K)$ is split by an unramified extension, so that $\operatorname{inv}_K$ is defined on all of $\operatorname{Br}(K)$. Then we check that the invariants make $(G_K, K^{\mathrm{sep}\times})$ a class formation in the sense of Chapter 2.

All fields are in one separable closure $K^{\mathrm{sep}}$. A finite extension $L$ of $K$ in $K^{\mathrm{sep}}$ is again a local field (@cor:lext-normalized). So it has its own fields $L_m$, its own maximal unramified extension $L^{\mathrm{ur}}$ and its own invariant $\operatorname{inv}_L$ on $\operatorname{Br}(L^{\mathrm{ur}}/L)$. We write $e$ and $f$ for the ramification index and the residue degree of $L/K$, so that $[L : K] = ef$ (@thm:lext-ef).

## Restriction on the unramified part

::: lemma lem:lgco-res-unramified (Restriction multiplies the invariant by the degree) {lean="none: Mathlib has no Brauer group with a group law and no local invariant"}
Let $L \subseteq K^{\mathrm{sep}}$ be a finite extension of $K$ of degree $n$, and let $x \in \operatorname{Br}(K_m/K)$. Then $L' = LK_m$ is an unramified extension of $L$, the class $x \otimes_K L$ lies in $\operatorname{Br}(L'/L)$, and
$$ \operatorname{inv}_L(x \otimes_K L) = n \operatorname{inv}_K(x) . $$ {#eq:lgco-res-unramified}
:::

::: proof
The extension $L'/L$ is unramified by part 2 of @prop:lunr-composite. It is Galois by part 3 of @cor:lunr-galois, since its residue extension is an extension of finite fields. Let $m' = [L' : L]$. Then $L' = L_{m'}$, the unique unramified extension of $L$ of degree $m'$ in $K^{\mathrm{sep}}$ (@cor:lunr-each-degree).

Let $G = \operatorname{Gal}(K_m/K)$ and $H = \operatorname{Gal}(L'/L)$, and let $\mathrm{r} \colon H \to G$ be the restriction to $K_m$. It is defined, since $K_m/K$ is Galois.

*The Frobenius.* Let $q = \lvert k \rvert$. The residue field of $L$ has $q^f$ elements. So the Frobenius $\operatorname{Frob}_L$ of $L'/L$ acts on the residue field of $L'$ as $y \mapsto y^{q^f}$ (@eq:lunr-frobenius). Its restriction $\mathrm{r}(\operatorname{Frob}_L)$ acts on the residue field of $K_m$ in the same way, and this is the action of $\operatorname{Frob}_K^f$. The reduction $G \to \operatorname{Gal}(k_m/k)$ is injective (@cor:lunr-galois), so $\mathrm{r}(\operatorname{Frob}_L) = \operatorname{Frob}_K^f$.

*The valuations.* By @prop:lext-tower, $e(L'/K) = e(L'/L)e(L/K) = e$, and also $e(L'/K) = e(L'/K_m)e(K_m/K) = e(L'/K_m)$. So $e(L'/K_m) = e$, and $v_{L'}(a) = e\, v_{K_m}(a)$ for $a \in K_m^\times$.

*The cocycles.* Let $g$ be a 2-cocycle of $G$ with values in $K_m^\times$ and with $x = [A_g]$. Put $(\mathrm{r}^*g)(\sigma, \tau) = g(\mathrm{r}\sigma, \mathrm{r}\tau)$ for $\sigma, \tau \in H$. An element $\sigma \in H$ acts on $K_m$ as $\mathrm{r}\sigma$, so $\mathrm{r}^*g$ is a 2-cocycle of $H$ with values in $K_m^\times \subseteq L'^\times$. The inflation of $g$ to $G_K$, restricted to $G_L$, is the inflation of $\mathrm{r}^*g$ to $G_L$: both send $(\sigma, \tau)$ to $g(\sigma|_{K_m}, \tau|_{K_m})$. By part 3 of @prop:lgco-brauer-limit, restriction from $G_K$ to $G_L$ is $[A] \mapsto [A \otimes_K L]$. So $x \otimes_K L$ is the class of $\mathrm{r}^*g$ in $H^2(H, L'^\times) = \operatorname{Br}(L'/L)$.

*The invariant.* Let $\delta\chi = v_*[g]$ in $H^2(G, \mathbb{Z})$, so that $\operatorname{inv}_K(x) = \chi(\operatorname{Frob}_K)$. By the valuations step, $v_{L'} \circ \mathrm{r}^*g = e \cdot \mathrm{r}^*(v_{K_m} \circ g)$. The map $\mathrm{r}^*$ is a map of cochain complexes for each trivial module, and it is natural in the module. So it commutes with the connecting map $\delta$ of $0 \to \mathbb{Z} \to \mathbb{Q} \to \mathbb{Q}/\mathbb{Z} \to 0$ (@prop:lexh-natural). This gives
$$ v_*[\mathrm{r}^*g] = e\, \mathrm{r}^*(\delta\chi) = \delta(e\,\chi \circ \mathrm{r}) . $$
By @eq:lgco-inv-unramified for $L'/L$,
$$ \operatorname{inv}_L(x \otimes_K L) = e\,\chi(\mathrm{r}(\operatorname{Frob}_L)) = e\,\chi(\operatorname{Frob}_K^f) = ef\,\chi(\operatorname{Frob}_K) = n \operatorname{inv}_K(x) . $$
:::

The two factors have different sources. The factor $e$ comes from the valuation, because a uniformizer of $K$ has the valuation $e$ in $L$. The factor $f$ comes from the Frobenius, because the Frobenius of $L$ is the $f$-th power of the Frobenius of $K$. Milne draws the same proof as a diagram with three squares [@milne2020, Chapter III, Proposition 1.8]. He shows that $L^{\mathrm{ur}} = LK^{\mathrm{ur}}$ with roots of unity. Here @prop:lunr-composite gives the same for each $K_m$, and we do not need more.

## The Brauer group of a local field

Here is the main theorem of the chapter. The plan of the proof has four steps.

1. The lemma shows that each extension $L$ of degree $n$ splits every class in $\operatorname{Br}(K_n/K)$.
2. So $\operatorname{Br}(K_n/K) \subseteq \operatorname{Br}(L/K)$. The left side has $n$ elements.
3. For $L/K$ Galois, the right side has at most $n$ elements (@prop:lgco-order-divides). So the two sides are equal.
4. Every class is split by some finite Galois $L$, so every class is in some $\operatorname{Br}(K_n/K)$.

::: theorem thm:lgco-brauer (The Brauer group of a local field) {lean="none: Mathlib has the Brauer group only as a set of classes, with no group law and no local invariant"}
Let $K$ be a local field.

1. Let $L/K$ be a finite Galois extension of degree $n$. Then $\operatorname{Br}(L/K) = \operatorname{Br}(K_n/K)$.
2. $\operatorname{Br}(K) = \operatorname{Br}(K^{\mathrm{ur}}/K)$. So the invariant is an isomorphism
$$ \operatorname{inv}_K \colon \operatorname{Br}(K) \to \mathbb{Q}/\mathbb{Z} . $$ {#eq:lgco-inv}
3. For each finite Galois extension $L/K$ of degree $n$, the map
$$ \operatorname{inv}_{L/K} \colon H^2(\operatorname{Gal}(L/K), L^\times) \cong \operatorname{Br}(L/K) \xrightarrow{\operatorname{inv}_K} \tfrac1n\mathbb{Z}/\mathbb{Z} $$ {#eq:lgco-inv-galois}
is an isomorphism. Here the first map is the isomorphism of @thm:grco-brauer. For $L = K_n$ it is the map of @eq:lgco-inv-unramified.
:::

::: proof
1. Let $x \in \operatorname{Br}(K_n/K)$. By @eq:lgco-inv-ur, $\operatorname{inv}_K(x) \in \frac1n\mathbb{Z}/\mathbb{Z}$. By @lem:lgco-res-unramified, $x \otimes_K L$ lies in $\operatorname{Br}(L^{\mathrm{ur}}/L)$ and has the invariant $n \operatorname{inv}_K(x) = 0$. The invariant $\operatorname{inv}_L$ is injective on $\operatorname{Br}(L^{\mathrm{ur}}/L)$, so $x \otimes_K L = 0$. By part 3 of @prop:lgco-brauer-limit, the kernel of $[A] \mapsto [A \otimes_K L]$ is $\operatorname{Br}(L/K)$. So $x \in \operatorname{Br}(L/K)$, and $\operatorname{Br}(K_n/K) \subseteq \operatorname{Br}(L/K)$.

The group $\operatorname{Br}(K_n/K)$ has $n$ elements, since $\operatorname{inv}_K$ maps it onto $\frac1n\mathbb{Z}/\mathbb{Z}$. The group $\operatorname{Br}(L/K)$ is isomorphic to $H^2(\operatorname{Gal}(L/K), L^\times)$ by @thm:grco-brauer, so its order divides $n$ by @prop:lgco-order-divides. A subgroup with $n$ elements of a group with at most $n$ elements is the whole group.

2. By part 2 of @prop:lgco-brauer-limit, each class of $\operatorname{Br}(K)$ lies in $\operatorname{Br}(L/K)$ for some finite Galois extension $L$. By part 1 this group is $\operatorname{Br}(K_n/K) \subseteq \operatorname{Br}(K^{\mathrm{ur}}/K)$. So the two groups are equal, and @eq:lgco-inv-ur gives the isomorphism.

3. By part 1 and @eq:lgco-inv-ur, $\operatorname{inv}_K$ maps $\operatorname{Br}(L/K) = \operatorname{Br}(K_n/K)$ onto $\frac1n\mathbb{Z}/\mathbb{Z}$, and it is injective. For $L = K_n$ the composite is the map of @def:lgco-inv-unramified.
:::

So $H^2(\operatorname{Gal}(L/K), L^\times)$ is cyclic of order $n$ for every Galois extension of degree $n$, and each element of $\operatorname{Br}(K)$ has a period $m$ that is the order of $\operatorname{inv}_K(x)$ in $\mathbb{Q}/\mathbb{Z}$. This is the computation that Section 2 promised after @eq:lgco-brauer-n: if $n$ is not $0$ in $K$, then $H^2(K, \mu_n) \cong \operatorname{Br}(K)[n] \cong \frac1n\mathbb{Z}/\mathbb{Z}$.

Milne proves the theorem with the same two bounds [@milne2020, Chapter III, Theorem 2.1 and Lemmas 2.2 to 2.6]. He also gives a second proof in his Chapter IV, where he shows with division algebras that every class is split by an unramified extension [@milne2020, Chapter IV, Section 4, the subsection on a nonarchimedean local field, and Proposition 4.3]. The proof above needs only the cohomology of Section 4. The result is due to Hasse. Milne notes that his proof in Chapter IV is in essence the original proof of Hasse, which came before group cohomology [@milne2020, Chapter IV, Section 4, Notes].

::: example ex:lgco-ramified-quadratic (A ramified quadratic field splits the quaternion class)
Let $p$ be odd, let $K = \mathbb{Q}_p$ and let $L = \mathbb{Q}_p(\sqrt p)$. This extension is Galois and totally ramified. Part 1 of the theorem says that $\operatorname{Br}(L/K) = \operatorname{Br}(K_2/K)$, the two classes with the invariants $0$ and $\frac12$.

We check this directly. Let $D = (K_2/K, \operatorname{Frob}, p)$, the cyclic algebra $K_2 \oplus K_2 u$ with $u^2 = p$ and $ux = \operatorname{Frob}(x)u$. Section 7 shows that its invariant is $\frac12$, and for $m = 2$ this also follows from @ex:lgco-unramified-cocycle with $3$ replaced by $2$. The subalgebra $K(u)$ is a field isomorphic to $L$, since $u^2 = p$ and $p$ is not a square in $K$. It has the dimension $2$ over $K$, and $D$ has the degree $2$. By @prop:csa-subfield-splits, $L$ splits $D$. So $L$ and $K_2$ split the same two classes, although $L \not\cong K_2$.
:::

## Restriction and corestriction

The lemma now holds for every class, since every class is unramified.

::: proposition prop:lgco-res (The invariant and restriction) {lean="none: Mathlib has no Brauer group with a group law and no local invariant"}
Let $L \subseteq K^{\mathrm{sep}}$ be a finite extension of $K$ of degree $n$.

1. For every $x \in \operatorname{Br}(K)$,
$$ \operatorname{inv}_L(x \otimes_K L) = n \operatorname{inv}_K(x) . $$
2. The map $\operatorname{Br}(K) \to \operatorname{Br}(L)$, $x \mapsto x \otimes_K L$, is onto. The field $L$ splits $x$ exactly when $n \operatorname{inv}_K(x) = 0$. So $\operatorname{Br}(L/K)$ is the subgroup of $\operatorname{Br}(K)$ with the invariants in $\frac1n\mathbb{Z}/\mathbb{Z}$, also when $L/K$ is not Galois.
3. Let $M/K$ be a finite Galois extension with $L \subseteq M$. Then for $x \in H^2(\operatorname{Gal}(M/K), M^\times)$,
$$ \operatorname{inv}_{M/L}(\operatorname{res} x) = n \operatorname{inv}_{M/K}(x) , $$
where $\operatorname{res}$ is the restriction to the subgroup $\operatorname{Gal}(M/L)$.
:::

::: proof
1. By part 2 of @thm:lgco-brauer, $x \in \operatorname{Br}(K_m/K)$ for some $m$. Now use @lem:lgco-res-unramified.

2. By part 2 of @thm:lgco-brauer for $K$ and for $L$, the map is multiplication by $n$ from $\mathbb{Q}/\mathbb{Z}$ to $\mathbb{Q}/\mathbb{Z}$, and this map is onto. Its kernel is $\frac1n\mathbb{Z}/\mathbb{Z}$.

3. Let $f$ be a 2-cocycle of $\operatorname{Gal}(M/K)$ that represents $x$. By part 3 of @prop:lgco-brauer-limit, the restriction of $f$ to $\operatorname{Gal}(M/L)$ represents $x \otimes_K L$ in $\operatorname{Br}(M/L)$. Now use part 1 and the definition @eq:lgco-inv-galois for $M/K$ and for $M/L$.
:::

::: example ex:lgco-res-cubic (The cubic algebra over two quadratic fields)
Let $p$ be odd, and let $A_1 = (K_3/\mathbb{Q}_p, \operatorname{Frob}, p)$ be the algebra of Section 1, with the invariant $\frac13$ (@ex:lgco-unramified-cocycle). Over each quadratic extension $L$ of $\mathbb{Q}_p$, the algebra $A_1 \otimes L$ has the invariant $2 \cdot \frac13 = \frac23$ by @prop:lgco-res. So it is not split. Its degree $3$ is prime, so it is a division algebra over $L$.

For $L = K_2$ we have $e = 1$ and $f = 2$. The factor $2$ comes from the Frobenius: the Frobenius of $K_6/K_2$ restricts to $\operatorname{Frob}^2$ on $K_3$. For $L = \mathbb{Q}_p(\sqrt p)$ we have $e = 2$ and $f = 1$. The factor $2$ comes from the valuation: $p = (\sqrt p)^2$ has the valuation $2$ in $L$. In both cases no quadratic field splits $A_1$, as part 2 says, since $2 \cdot \frac13 \neq 0$. Each cubic extension of $\mathbb{Q}_p$ splits it.
:::

::: proposition prop:lgco-cor (The invariant and corestriction) {lean="none: Mathlib has no local invariant"}
Let $M/K$ be a finite Galois extension, and let $K \subseteq L \subseteq M$. Then for $y \in H^2(\operatorname{Gal}(M/L), M^\times)$,
$$ \operatorname{inv}_{M/K}(\operatorname{cor} y) = \operatorname{inv}_{M/L}(y) . $$
:::

::: proof
Let $n = [L : K]$. By part 3 of @prop:lgco-res and part 3 of @thm:lgco-brauer, the restriction $H^2(\operatorname{Gal}(M/K), M^\times) \to H^2(\operatorname{Gal}(M/L), M^\times)$ is, in terms of the invariants, the multiplication by $n$ from $\frac{1}{[M:K]}\mathbb{Z}/\mathbb{Z}$ to $\frac{1}{[M:L]}\mathbb{Z}/\mathbb{Z}$. This map is onto. So $y = \operatorname{res} x$ for some $x$. By @prop:tcoh-cor-res, $\operatorname{cor}\operatorname{res} x = nx$. So
$$ \operatorname{inv}_{M/K}(\operatorname{cor} y) = n \operatorname{inv}_{M/K}(x) = \operatorname{inv}_{M/L}(\operatorname{res} x) = \operatorname{inv}_{M/L}(y) . $$
:::

This is the same argument as @prop:clfm-cor. Milne states the rule for restriction for a Galois extension in the diagram (28) of his Theorem 2.1, which also defines @eq:lgco-inv-galois. After the proof he states it for every finite extension as equation (29). He states the rule for corestriction as equation (30), and both rules for fundamental classes in Lemma 2.7 [@milne2020, Chapter III, Theorem 2.1, equations (28) to (30), and Lemma 2.7].

::: pitfall pit:lgco-h2-not-h0 (The second cohomology group is cyclic, the norm quotient need not be)
For a cyclic group $G$, periodicity (@thm:tcoh-periodic) gives $K^\times/N(L^\times) = \widehat{H}^0(G, L^\times) \cong H^2(G, L^\times)$. For other groups the two groups can differ, although $H^2$ is always cyclic of order $n$. Let $p$ be odd, let $u \in \mathbb{Z}_p^\times$ be a nonsquare, and let $L = \mathbb{Q}_p(\sqrt u, \sqrt p)$, with $G \cong \mathbb{Z}/2 \times \mathbb{Z}/2$. Then $H^2(G, L^\times)$ is cyclic of order $4$.

Let $F_1 = \mathbb{Q}_p(\sqrt u) = K_2$ and $F_2 = \mathbb{Q}_p(\sqrt p)$. Since $N_{L/K} = N_{F_i/K} \circ N_{L/F_i}$, the group $N(L^\times)$ lies in $N_1 \cap N_2$, where $N_i = N_{F_i/K}(F_i^\times)$. Each $N_i$ has index $2$ (@prop:lgco-cyclic-order). By part 3 of @thm:lext-ef the elements of $N_1$ have even valuation, but $N_{F_2/K}(\sqrt p) = -p$ has the valuation $1$. So $N_1 \neq N_2$. Two different subgroups of index $2$ meet in a subgroup of index $4$, and $K^\times/(N_1 \cap N_2)$ embeds in $K^\times/N_1 \times K^\times/N_2$. So $K^\times/(N_1 \cap N_2) \cong \mathbb{Z}/2 \times \mathbb{Z}/2$. This group is a quotient of $K^\times/N(L^\times)$, and it is not cyclic. So $K^\times/N(L^\times)$ is not cyclic, and it is not isomorphic to $H^2(G, L^\times)$. Milne makes the same remark for every abelian group that is not cyclic [@milne2020, Chapter III, Remark 2.8]. Chapter 4 shows that $K^\times/N(L^\times) \cong G^{\mathrm{ab}}$.
:::

## The class formation of a local field

We now use the language of fields of Chapter 2 for $G = G_K$ and $C = K^{\mathrm{sep}\times}$. This is a discrete $G_K$-module (@def:grco-discrete): the stabilizer of $y \in K^{\mathrm{sep}\times}$ is the open subgroup $G_{K(y)}$. Chapter 2 gave the language for countable fields with @thm:igal-fundamental. Here @thm:lgco-krull applies to $K^{\mathrm{sep}}$ of any size, so the fields of $G_K$ are the fields in the usual sense. In detail, @thm:lgco-krull for the Galois extensions $K^{\mathrm{sep}}/K$ and $K^{\mathrm{sep}}/L$ gives the following.

- The open subgroups of $G_K$ are the groups $G_L = \operatorname{Gal}(K^{\mathrm{sep}}/L)$ with $L$ a finite extension of $K$ in $K^{\mathrm{sep}}$, and $[G_K : G_L] = [L : K]$.
- $G_{L'} \subseteq G_L$ exactly when $L \subseteq L'$. The layer $L'/L$ is normal exactly when $L'/L$ is Galois, and then restriction gives $G_L/G_{L'} \cong \operatorname{Gal}(L'/L)$.
- $C_L = (K^{\mathrm{sep}\times})^{G_L} = L^\times$. So $H^q(L'/L) = H^q(\operatorname{Gal}(L'/L), L'^\times)$, and the maps $\inf$, $\operatorname{res}$ and $\operatorname{cor}$ of Chapter 2 are the maps of Chapter 1 for these finite groups.

For each normal layer $L'/L$, let $\operatorname{inv}_{L'/L}$ be the isomorphism @eq:lgco-inv-galois for the local field $L$.

::: theorem thm:lgco-formation (The class formation of a local field) {lean="none: Mathlib has no class formation"}
Let $K$ be a local field. Then $G_K$, the module $K^{\mathrm{sep}\times}$ and the maps $\operatorname{inv}_{L'/L}$ form a class formation (@def:clfm-formation).
:::

::: proof
Each $\operatorname{inv}_{L'/L}$ is an isomorphism onto $\frac{1}{[L' : L]}\mathbb{Z}/\mathbb{Z}$ by part 3 of @thm:lgco-brauer for the local field $L$. We check the three axioms.

Axiom 1. $H^1(\operatorname{Gal}(L'/L), L'^\times) = 0$ by Hilbert 90 (@thm:grco-hilbert-90).

Axiom 2. Let $L \subseteq L' \subseteq M$ with $L'/L$ and $M/L$ Galois. By part 1 of @prop:lgco-brauer-limit over the base $L$, inflation is the inclusion $\operatorname{Br}(L'/L) \subseteq \operatorname{Br}(M/L)$. Both invariants are the restrictions of $\operatorname{inv}_L$ to these groups. So $\operatorname{inv}_{M/L}(\inf x) = \operatorname{inv}_{L'/L}(x)$.

Axiom 3. Let $L \subseteq L_1 \subseteq L'$ with $L'/L$ Galois. Part 3 of @prop:lgco-res, with $L$ as the base field, $L_1$ in the place of $L$ and $L'$ in the place of $M$, gives $\operatorname{inv}_{L'/L_1}(\operatorname{res} x) = [L_1 : L] \operatorname{inv}_{L'/L}(x)$.
:::

So all of Chapter 2 applies to $(G_K, K^{\mathrm{sep}\times})$. The *local fundamental class* of a finite Galois extension $L/K$ of degree $n$ is the class $u_{L/K} \in H^2(\operatorname{Gal}(L/K), L^\times)$ with $\operatorname{inv}_{L/K}(u_{L/K}) = \frac1n$ (@def:clfm-fundamental-class). It satisfies the rules of @prop:clfm-fundamental-class for restriction, inflation and corestriction. Section 7 shows that the cyclic algebra $(K_n/K, \operatorname{Frob}, a)$ has the invariant $v(a)/n$. So $u_{K_n/K}$ is the class of $(K_n/K, \operatorname{Frob}, \pi)$, and the classes $u_{K_n/K}$ map to the classes of the finite fields in @ex:clfm-zhat under $v_*$.

By @rem:clfm-layer-tate, the module $L^\times$ and the class $u_{L/K}$ satisfy the hypotheses of Tate's theorem (@thm:clfm-tate). So the cup product with $u_{L/K}$ gives isomorphisms $\widehat{H}^q(G, \mathbb{Z}) \to \widehat{H}^{q+2}(G, L^\times)$ for all $q$. For $q = -2$ this is an isomorphism $G^{\mathrm{ab}} \to K^\times/N(L^\times)$. Its inverse is the local reciprocity map of Chapter 4.

::: pitfall pit:lgco-sign (The sign of the invariant)
The invariant depends on a convention. We used the arithmetic Frobenius, which acts as $y \mapsto y^q$ on the residue field. Suppose that we use the geometric Frobenius $\operatorname{Frob}^{-1}$ in its place. Then @eq:lgco-inv-unramified changes sign, and the algebra $A_1$ of Section 1 gets the invariant $\frac23$. The groups and the theorem do not change, but each invariant is replaced by its negative. Our convention is that of Milne [@milne2020, Chapter III, Section 1], and with it $(K_n/K, \operatorname{Frob}, \pi)$ has the invariant $\frac1n$. Before you compare invariants from two sources, check which Frobenius each uses.
:::

::: check chk:lgco-invariant
1. Let $A$ be the algebra over $\mathbb{Q}_p$ with the invariant $\frac14$, and let $L = \mathbb{Q}_p(\sqrt p)$ with $p$ odd. What is the invariant of $A \otimes L$? Is $A \otimes L$ a division algebra?
2. Which quadratic extensions of $\mathbb{Q}_p$ split the class with the invariant $\frac12$? Which cubic extensions split it?
3. In the proof of @thm:lgco-brauer, where did we use that $L/K$ is Galois? Which inclusion holds for every finite separable $L$?
:::
