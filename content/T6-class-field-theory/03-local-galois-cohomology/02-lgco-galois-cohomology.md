---
title: Galois cohomology of a field
---

This section proves four facts that hold over every field. A local field is not needed until the next section. The four facts are the Galois correspondence for every Galois extension, Kummer theory, separable splitting fields for central simple algebras, and the isomorphism $\operatorname{Br}(K) \cong H^2(G_K, K^{\mathrm{sep}\times})$. A10 proved the last one for perfect fields, and it stated the general case without proof.

Let $K$ be a field, and let $K^{\mathrm{sep}}$ be a separable closure of $K$. A10 writes it $k_s$. Let $G_K = \operatorname{Gal}(K^{\mathrm{sep}}/K)$ with the Krull topology (@def:igal-krull). By @thm:igal-galois-limit, which has no condition on the size of the field, $G_K$ is profinite. Each $x \in K^{\mathrm{sep}\times}$ lies in a finite Galois extension $L$ of $K$, and its stabilizer contains the open subgroup $\operatorname{Gal}(K^{\mathrm{sep}}/L)$. So $K^{\mathrm{sep}\times}$ is a discrete $G_K$-module (@def:grco-discrete). For a discrete $G_K$-module $A$ we write
$$ H^q(K, A) = H^q(G_K, A) . $$
For a finite separable extension $E$ of $K$ inside $K^{\mathrm{sep}}$, the field $K^{\mathrm{sep}}$ is also a separable closure of $E$, and $G_E = \operatorname{Gal}(K^{\mathrm{sep}}/E)$ is a subgroup of $G_K$.

## The Galois correspondence for every Galois extension

A5 proved the fundamental theorem of infinite Galois theory for a countable field $L$ (@thm:igal-fundamental). But $\mathbb{Q}_p$ is uncountable, and so is its separable closure. The countability enters the proof at one place, the extension of embeddings in @prop:igal-extend. A5 remarked after that proposition that Zorn's lemma removes the condition. Here is that proof.

::: lemma lem:lgco-extend (Extending embeddings in every Galois extension) {lean="none: Mathlib has the same statement for every normal extension as AlgHom.liftNormal; no Lean file of this handbook points to it yet"}
Let $L/K$ be a Galois extension, and let $F$ be an intermediate field. Each homomorphism $\rho \colon F \to L$ that fixes $K$ extends to an automorphism of $L$.
:::

::: proof
Let $P$ be the set of pairs $(A, \tau)$ with $F \subseteq A \subseteq L$ an intermediate field and $\tau \colon A \to L$ a homomorphism that extends $\rho$. Order $P$ by $(A, \tau) \leq (A', \tau')$ when $A \subseteq A'$ and $\tau'$ extends $\tau$. The set $P$ contains $(F, \rho)$. A chain in $P$ has an upper bound: the union of its fields, with the homomorphism that agrees with each member of the chain. By Zorn's lemma, $P$ has a maximal element $(A, \tau)$.

Suppose that some $\beta \in L$ is not in $A$. Let $m_\beta$ be its minimal polynomial over $K$, and let $g$ be its minimal polynomial over $A$. Then $g$ divides $m_\beta$, so $g^\tau$ divides $m_\beta^\tau = m_\beta$, since $\tau$ fixes $K$. The polynomial $m_\beta$ splits over $L$, since $L/K$ is normal. So $g^\tau$ has a root $\beta'$ in $L$. By @thm:splf-extension, applied to the isomorphism $\tau \colon A \to \tau(A)$, the map $\tau$ extends to $A(\beta)$ with $\beta \mapsto \beta'$. This contradicts the maximality of $(A, \tau)$. So $A = L$.

So $\tau \colon L \to L$ is a homomorphism that fixes $K$, and it is injective. Let $\beta \in L$, and let $R$ be the set of the roots of $m_\beta$ in $L$. The map $\tau$ sends each root of $m_\beta$ to a root of $m_\beta^\tau = m_\beta$. So it maps the finite set $R$ into itself, and it is injective, so it maps $R$ onto $R$. In particular $\beta \in \tau(R)$. So $\tau$ is onto, and $\tau \in \operatorname{Gal}(L/K)$.
:::

::: theorem thm:lgco-krull (The Galois correspondence for every Galois extension) {lean="none: Mathlib proves the same theorem for every Galois extension as InfiniteGalois.IntermediateFieldEquivClosedSubgroup"}
Let $L/K$ be a Galois extension of any size, and let $G = \operatorname{Gal}(L/K)$ with the Krull topology. Then parts 1 to 4 of @thm:igal-fundamental hold for $L/K$. In particular:

1. the maps $F \mapsto \operatorname{Gal}(L/F)$ and $H \mapsto L^H$ are inverse bijections between the intermediate fields of $L/K$ and the closed subgroups of $G$;
2. $F/K$ is finite exactly when $\operatorname{Gal}(L/F)$ is open, and then $[G : \operatorname{Gal}(L/F)] = [F : K]$;
3. $F/K$ is Galois exactly when $\operatorname{Gal}(L/F)$ is normal, and then restriction gives $G/\operatorname{Gal}(L/F) \cong \operatorname{Gal}(F/K)$.
:::

::: proof
We run the proof of @thm:igal-fundamental and look at each use of @prop:igal-extend. The other results it uses, @prop:igal-finite-pieces, @prop:igal-closed-open and @thm:ftgt-fundamental, have no condition on the size of $L$. @prop:igal-extend is the only place where countability enters, and it is used in three steps.

1. Step A extends an automorphism $\tau$ of a finite Galois extension $M$ of $F$ inside $L$ to an automorphism of $L$ over $F$. The extension $L/F$ is Galois, so @lem:lgco-extend for $L/F$ and the homomorphism $\tau \colon M \to L$ gives it.
2. Part 3 uses it twice: restriction maps $G$ onto $\operatorname{Gal}(E/K)$, and it maps $\operatorname{Gal}(L/F)$ onto $\operatorname{Gal}(E/F)$. For $\tau \in \operatorname{Gal}(E/K)$ apply @lem:lgco-extend to $L/K$ and $\tau \colon E \to L$. For $\tau \in \operatorname{Gal}(E/F)$ apply it to $L/F$.
3. Part 4 uses it twice. First it extends a homomorphism $K(\alpha) \to L$ to an element of $G$, which is @lem:lgco-extend with $F = K(\alpha)$. Then it shows that restriction $G \to \operatorname{Gal}(F/K)$ is onto. For $\rho \in \operatorname{Gal}(F/K)$, @lem:lgco-extend applied to $\rho \colon F \to L$ gives $\sigma \in G$ with $\sigma|_F = \rho$.

Parts 1 and 2 use only Step A, @prop:igal-closed-open and @thm:ftgt-fundamental. So with @lem:lgco-extend in place of @prop:igal-extend, the proof of @thm:igal-fundamental holds word for word for every Galois extension $L/K$.
:::

For $L = K^{\mathrm{sep}}$ the theorem gives a bijection between the finite separable extensions $E$ of $K$ inside $K^{\mathrm{sep}}$ and the open subgroups $G_E$ of $G_K$. The finite Galois extensions $L$ correspond to the open normal subgroups, with $G_K/G_L \cong \operatorname{Gal}(L/K)$. Chapter 2 used this language for a countable field, through @thm:igal-fundamental. The theorem removes that condition, so it holds for the local fields of this chapter and for their separable closures.

A closed subgroup and a subgroup that is not closed can have the same fixed field. @exr:lgco-krull-closed gives an example inside $G_{\mathbb{F}_p}$.

## Hilbert 90 and Kummer theory

A10 derived Hilbert's Theorem 90 for $G_K$ from the finite case and the colimit of @thm:grco-profinite:
$$ H^1(K, K^{\mathrm{sep}\times}) = 0 , \qquad H^q(K, K^{\mathrm{sep}}) = 0 \quad (q \geq 1) , $$
which is @eq:grco-separable. Let $n \geq 1$ be an integer that is not $0$ in $K$, and let $\mu_n \subset K^{\mathrm{sep}\times}$ be the group of the $n$-th roots of unity. It is cyclic of order $n$, since $x^n - 1$ is separable. Suppose that $\mu_n \subset K$. Then @cor:grco-kummer gives an isomorphism
$$ \kappa \colon K^\times/K^{\times n} \to \operatorname{Hom}_c(G_K, \mu_n) , \qquad \kappa(a)(\sigma) = \frac{\sigma(\alpha)}{\alpha} \quad \text{with } \alpha^n = a . $$ {#eq:lgco-kummer}
The quotient does not depend on the choice of $\alpha$, since two choices differ by an element of $\mu_n \subset K$. Here $\operatorname{Hom}_c$ means the continuous homomorphisms, those with open kernel. Kummer theory turns this isomorphism into a list of the abelian extensions of exponent dividing $n$. We need one fact on finite abelian groups first.

::: lemma lem:lgco-characters (Characters of a finite abelian group) {lean="none: Mathlib has the characters of a finite abelian group with values in a field, but not this statement with values in a cyclic group of order n"}
Let $Q$ be a finite abelian group with $q^n = 1$ for all $q \in Q$, and let $\widehat{Q} = \operatorname{Hom}(Q, \mu_n)$.

1. $\lvert \widehat{Q} \rvert = \lvert Q \rvert$, and for each $q \neq 1$ there is $\chi \in \widehat{Q}$ with $\chi(q) \neq 1$.
2. Let $S$ be a subgroup of $\widehat{Q}$, and let $N = \bigcap_{\chi \in S} \ker \chi$. The characters $\chi \in \widehat{Q}$ with $\chi(N) = 1$ are exactly the elements of $S$.
:::

::: proof
1. By @thm:fab-structure, $Q \cong \mathbb{Z}/d_1 \times \dots \times \mathbb{Z}/d_t$, and each $d_i$ divides $n$. A homomorphism $\mathbb{Z}/d \to \mu_n$ sends $1$ to an element $\zeta$ with $\zeta^d = 1$. The cyclic group $\mu_n$ has exactly $d$ such elements. So $\lvert \widehat{Q} \rvert = d_1 \cdots d_t = \lvert Q \rvert$. If $q \neq 1$, some coordinate $q_i \in \mathbb{Z}/d_i$ of $q$ is not $0$. Let $\zeta$ generate the elements of order dividing $d_i$ in $\mu_n$, and let $\chi$ be the character $x \mapsto \zeta^{x_i}$. Then $\chi(q) = \zeta^{q_i} \neq 1$.

2. Each $\chi \in S$ has $\chi(N) = 1$. The map $Q/N \to \operatorname{Hom}(S, \mu_n)$ with $qN \mapsto (\chi \mapsto \chi(q))$ is injective, by the definition of $N$. So $\lvert Q/N \rvert \leq \lvert \operatorname{Hom}(S, \mu_n) \rvert = \lvert S \rvert$ by part 1 for $S$. The characters with $\chi(N) = 1$ form $\operatorname{Hom}(Q/N, \mu_n)$, of order $\lvert Q/N \rvert \leq \lvert S \rvert$ by part 1. This group contains $S$, so it equals $S$.
:::

For a subgroup $\Delta$ of $K^\times$ with $K^{\times n} \subseteq \Delta$, let $K(\sqrt[n]{\Delta})$ be the subfield of $K^{\mathrm{sep}}$ generated over $K$ by the roots of the polynomials $x^n - a$ with $a \in \Delta$.

::: proposition prop:lgco-kummer-theory (Kummer theory) {lean="none: Mathlib has Kummer theory for one cyclic extension in KummerExtension.lean, as autEquivRootsOfUnity, but not this correspondence for all abelian extensions"}
Let $K$ be a field, and let $n \geq 1$ be an integer that is not $0$ in $K$ with $\mu_n \subset K$.

1. For each subgroup $\Delta$ with $K^{\times n} \subseteq \Delta \subseteq K^\times$, the extension $K(\sqrt[n]{\Delta})/K$ is Galois and abelian, and $\sigma^n = 1$ for each $\sigma$ in its group.
2. The map $\Delta \mapsto K(\sqrt[n]{\Delta})$ is a bijection from these subgroups to the Galois extensions $L/K$ inside $K^{\mathrm{sep}}$ that are abelian with $\sigma^n = 1$ for all $\sigma \in \operatorname{Gal}(L/K)$. The inverse map sends $L$ to $K^\times \cap L^{\times n}$.
3. The map $a \mapsto (\sigma \mapsto \sigma(\alpha)/\alpha)$, with $\alpha^n = a$, is an isomorphism from $\Delta/K^{\times n}$ onto $\operatorname{Hom}_c(\operatorname{Gal}(K(\sqrt[n]{\Delta})/K), \mu_n)$. If $\Delta/K^{\times n}$ is finite, then $[K(\sqrt[n]{\Delta}) : K] = [\Delta : K^{\times n}]$.
:::

::: proof
Plan: the isomorphism @eq:lgco-kummer turns subgroups $\Delta$ into groups $Y$ of characters of $G_K$. A group $Y$ fixes the closed subgroup $N_Y$ on which all its characters vanish, and @thm:lgco-krull turns $N_Y$ into a field. @lem:lgco-characters shows that no information is lost on the way.

Let $X = \operatorname{Hom}_c(G_K, \mu_n)$. For a subgroup $\Delta$ let $Y = \kappa(\Delta/K^{\times n}) \subseteq X$, and let $N_Y = \bigcap_{\chi \in Y} \ker \chi$. Each $\ker \chi$ is open, so it is closed by @prop:igal-closed-open, and $N_Y$ is a closed normal subgroup.

*Part 1.* For $a \in \Delta$ with $\alpha^n = a$, an element $\sigma \in G_K$ fixes $\alpha$ exactly when $\kappa(a)(\sigma) = 1$. So $\operatorname{Gal}(K^{\mathrm{sep}}/K(\sqrt[n]{\Delta})) = N_Y$. The roots of $x^n - a$ are the $\zeta\alpha$ with $\zeta \in \mu_n$, and they lie in $K(\sqrt[n]{\Delta})$. So $K(\sqrt[n]{\Delta})/K$ is normal, and it is separable since it lies in $K^{\mathrm{sep}}$. By @thm:lgco-krull its group is $G_K/N_Y$. The map $\sigma \mapsto (\chi(\sigma))_{\chi \in Y}$ is an injective homomorphism from $G_K/N_Y$ into a product of copies of $\mu_n$. So the group is abelian, and $\sigma^n = 1$ for each $\sigma$.

*The characters that vanish on $N_Y$.* Let $\chi \in X$ with $\chi(N_Y) = 1$. We show $\chi \in Y$. The fixed field $F$ of $\ker \chi$ is finite over $K$, and $F \subseteq K(\sqrt[n]{\Delta})$ by @thm:lgco-krull, since $\ker \chi \supseteq N_Y$. Each of the finitely many generators of $F$ is a rational expression in finitely many roots. So $F \subseteq K(\alpha_1, \dots, \alpha_r)$ for some $a_i \in \Delta$ with $\alpha_i^n = a_i$. So $\ker \chi$ contains $N = \bigcap_i \ker \kappa(a_i)$. The group $Q = G_K/N$ is finite abelian with $q^n = 1$, and each homomorphism $Q \to \mu_n$ is a continuous character of $G_K$, since $N$ is open. Apply part 2 of @lem:lgco-characters to $Q$ and to the subgroup $S$ generated by the $\kappa(a_i)$. It gives $\chi \in S \subseteq Y$. So
$$ Y = \{ \chi \in X : \chi(N_Y) = 1 \} . $$ {#eq:lgco-kummer-annihilator}

*Part 3.* A character of $\operatorname{Gal}(K(\sqrt[n]{\Delta})/K) = G_K/N_Y$ is a character of $G_K$ that vanishes on $N_Y$. So the map of part 3 is $\kappa$ followed by the identification of @eq:lgco-kummer-annihilator, and it is an isomorphism. If $\Delta/K^{\times n}$ has $r$ elements, then $N_Y$ is the intersection of $r$ open subgroups, so $G_K/N_Y$ is finite. Its character group has $r$ elements, so it has $r$ elements by part 1 of @lem:lgco-characters. By @thm:lgco-krull, $[K(\sqrt[n]{\Delta}) : K] = r$.

*Part 2.* The field $K(\sqrt[n]{\Delta})$ determines $N_Y$, as the group that fixes it. By @eq:lgco-kummer-annihilator, $N_Y$ determines $Y$, and $Y$ determines $\Delta$. So the map is injective.

Let $L$ be an abelian extension with $\sigma^n = 1$ on $\operatorname{Gal}(L/K)$, and let $H = \operatorname{Gal}(K^{\mathrm{sep}}/L)$. Let $\Delta_L = K^\times \cap L^{\times n}$. For $a \in K^\times$ with $\alpha^n = a$, the root $\alpha$ lies in $L$ exactly when $\kappa(a)$ vanishes on $H$, by @thm:lgco-krull. So $\kappa(\Delta_L/K^{\times n})$ is the group $Y_L$ of characters that vanish on $H$, and $N_{Y_L} \supseteq H$. Conversely let $\sigma \notin H$. Then $\sigma$ moves some element of $L$, which lies in a finite Galois extension $E \subseteq L$ of $K$ (@prop:igal-finite-pieces). The group $\operatorname{Gal}(E/K)$ is a quotient of $\operatorname{Gal}(L/K)$, so it is finite abelian with $q^n = 1$. By part 1 of @lem:lgco-characters some character $\psi$ of $\operatorname{Gal}(E/K)$ has $\psi(\sigma|_E) \neq 1$. Then $\tau \mapsto \psi(\tau|_E)$ lies in $Y_L$, and it does not vanish at $\sigma$. So $N_{Y_L} = H$, and $K(\sqrt[n]{\Delta_L})$ is the fixed field of $H$, which is $L$ by @thm:lgco-krull. So the map is onto, and $L \mapsto \Delta_L$ is its inverse.
:::

::: example ex:lgco-kummer-q (Two square roots over the rationals)
Let $K = \mathbb{Q}$ and $n = 2$, so $\mu_2 = \{\pm 1\} \subset \mathbb{Q}$. Let $\Delta$ be generated by $-1$, $2$ and $\mathbb{Q}^{\times 2}$. The quotient $\Delta/\mathbb{Q}^{\times 2}$ has the four classes of $1$, $-1$, $2$ and $-2$. So $K(\sqrt{\Delta}) = \mathbb{Q}(i, \sqrt 2)$ has degree $4$, and its group is $\operatorname{Hom}(\Delta/\mathbb{Q}^{\times 2}, \mu_2) \cong (\mathbb{Z}/2)^2$. The three subgroups of order $2$ in $\Delta/\mathbb{Q}^{\times 2}$ give the three quadratic subfields $\mathbb{Q}(i)$, $\mathbb{Q}(\sqrt 2)$ and $\mathbb{Q}(\sqrt{-2})$.
:::

For $K = \mathbb{Q}_p$ with $p$ odd and $n = 2$, T5 found exactly three quadratic extensions (@prop:lunr-quadratic). By part 2 they correspond to the subgroups of order $2$ in $\mathbb{Q}_p^\times/\mathbb{Q}_p^{\times 2}$. A vector space over $\mathbb{F}_2$ with three lines has dimension $2$, so $[\mathbb{Q}_p^\times : \mathbb{Q}_p^{\times 2}] = 4$. The whole group gives the only abelian extension of exponent $2$ and degree $4$, the field $\mathbb{Q}_p(\sqrt\varepsilon, \sqrt p)$ for a unit $\varepsilon$ that is not a square. @exr:lgco-kummer-three does the same count for $n = 3$ over $\mathbb{Q}_3(\zeta_3)$.

## Separable maximal subfields

A10 built the isomorphism $\operatorname{Br}(K) \cong H^2(G_K, \bar K^\times)$ for a perfect field from the fact that each class has a Galois splitting field. For a field that is not perfect we must find a separable splitting field. The local fields of characteristic $p$, such as $\mathbb{F}_q((t))$, are not perfect. The work is in one lemma.

::: lemma lem:lgco-separable-element (A separable element outside the center) {lean="none: Mathlib has no statement on separable elements of a central division algebra"}
Let $D$ be a central division algebra over a field $K$ with $D \neq K$. Then some $\alpha \in D$ with $\alpha \notin K$ is separable over $K$.
:::

::: proof
For each $z \in D$ the ring $K(z)$ is a commutative subring of finite dimension with no zero divisors, so it is a field. The minimal polynomial of $z$ over $K$ is irreducible. If $K$ has characteristic $0$, each $z \notin K$ is separable. Let $K$ have characteristic $p > 0$. We first show that some power $z^{p^f}$ with $f \geq 0$ is separable over $K$, by induction on the degree of the minimal polynomial $m$ of $z$. If $m$ is inseparable, then $m = g(x^p)$ by @prop:sepn-inseparable-form. A factorization of $g$ would give one of $m$, so $g$ is irreducible. Then $z^p$ is a root of $g$, which has a smaller degree.

Suppose now that every element of $D$ that is separable over $K$ lies in $K$. We derive a contradiction. Take $\beta \in D$ with $\beta \notin K$, and let $e \geq 1$ be the least integer with $\beta^{p^e} \in K$. Then $\alpha = \beta^{p^{e-1}}$ has $\alpha \notin K$ and $\alpha^p = c \in K$.

Let $\delta \colon D \to D$ be the map $\delta(x) = \alpha x - x\alpha$. It is the difference of the left and the right multiplication by $\alpha$, and these two maps commute. In characteristic $p$ the binomial coefficients $\binom{p}{i}$ with $0 < i < p$ vanish. So $\delta^p(x) = \alpha^p x - x\alpha^p = cx - xc = 0$. But $\delta \neq 0$, since $\alpha$ is not in the center $K$. Let $j \geq 1$ be the largest integer with $\delta^j \neq 0$, choose $y$ with $\delta^j(y) \neq 0$, and put $x = \delta^{j-1}(y)$. Then $c' = \delta(x) \neq 0$ and $\delta(c') = \delta^{j+1}(y) = 0$. So $c'$ commutes with $\alpha$, and so does $c'^{-1}$.

Put $w = c'^{-1}x$. Then $\alpha w - w\alpha = c'^{-1}(\alpha x - x\alpha) = 1$. Put $z = w\alpha$. Then
$$ \alpha z \alpha^{-1} = \alpha w = w\alpha + 1 = z + 1 . $$
Choose $f$ with $b = z^{p^f}$ separable over $K$. By our assumption $b \in K$, so $\alpha b \alpha^{-1} = b$. But conjugation by $\alpha$ is a ring automorphism, and $(z + 1)^{p^f} = z^{p^f} + 1$ in characteristic $p$. So $\alpha b \alpha^{-1} = b + 1$. Then $1 = 0$, a contradiction.
:::

::: proposition prop:lgco-separable-splitting (Separable splitting fields) {lean="none: Mathlib has no maximal subfields of central simple algebras"}
Let $A$ be a central simple algebra over a field $K$.

1. If $A$ is a division algebra of degree $m$, then $A$ contains a subfield $E$ with $E/K$ separable and $[E : K] = m$.
2. Some finite Galois extension $L \subseteq K^{\mathrm{sep}}$ of $K$ splits $A$. The class of $A$ contains an algebra of degree $[L : K]$ that contains $L$.
:::

::: proof
1. The field $K$ is a separable subfield of $A$. Among the subfields of $A$ that are separable over $K$, choose one, $E$, of the largest degree. Let $C = C_A(E)$. It is a subalgebra of the division algebra $A$, and the inverse of an element of $C$ also commutes with $E$. So $C$ is a division algebra. By part 2 of @thm:csa-double-centralizer, the center of $C$ is the center of $E$, which is $E$. If $C \neq E$, @lem:lgco-separable-element over $E$ gives $\alpha \in C$, $\alpha \notin E$, separable over $E$. Then $E(\alpha)$ is a field, since $\alpha$ commutes with $E$. It is separable over $K$, since $E(\alpha)/E$ and $E/K$ are separable (@cor:sepn-separable-tower). This contradicts the choice of $E$. So $C_A(E) = E$, and $[E : K] = m$ by @prop:csa-maximal-subfield.

2. By @thm:artw-wedderburn, $A \cong M_r(D)$ for a central division algebra $D$, and $[A] = [D]$. Let $E \subseteq D$ be as in part 1. It splits $D$ by @prop:csa-subfield-splits. The separable extension $E$ has a $K$-embedding into $K^{\mathrm{sep}}$. Let $L$ be the field generated over $K$ by the images of all such embeddings. It is a finite Galois extension that contains a copy of $E$, so it splits $D$ and then $A \otimes_K L \cong M_r(D \otimes_K L)$ is a matrix algebra. The last claim is @lem:grco-splitting.
:::

::: pitfall pit:lgco-inseparable-maximal (A maximal subfield can be inseparable)
Part 1 says that some maximal subfield is separable, not that all are. Let $K = \mathbb{F}_q((t))$, let $K_p$ be its unramified extension of degree $p$, and let $A = (K_p/K, \operatorname{Frob}, t)$. Since $v(t) = 1$ is not divisible by $p$, the element $t$ is not a norm (@prop:lunr-norm-units), and $A$ is a division algebra, as in Section 1. The element $u \in A$ has $u^p = t$. So $K(u)$ is a subfield of degree $p$, a maximal subfield, and $x^p - t = (x - u)^p$ shows that it is purely inseparable over $K$. It splits $A$, but no Galois extension of $K$ contains it.
:::

## The Brauer group as a cohomology group

Let $E$ be an extension of $K$, and let $A$ be central simple over $K$. By @thm:csa-tensor with $B = E$, the algebra $A \otimes_K E$ is simple with center $E$, so it is central simple over $E$ of the same degree. Tensor products are associative, so $(A \otimes_K B) \otimes_K E \cong (A \otimes_K E) \otimes_E (B \otimes_K E)$, and $M_r(K) \otimes_K E \cong M_r(E)$. So
$$ \operatorname{Br}(K) \to \operatorname{Br}(E) , \qquad [A] \mapsto [A \otimes_K E] $$
is a well defined homomorphism. Its kernel is $\operatorname{Br}(E/K)$, by the definition of a splitting field (@def:csa-splitting-field). The next lemma computes this map when $E$ lies inside $A$.

::: lemma lem:lgco-centralizer (The centralizer of a subfield) {lean="none: Mathlib has no double centralizer theorem"}
Let $A$ be central simple over $K$, and let $E \subseteq A$ be a subfield that contains $K$.

1. The centralizer $C_A(E)$ is central simple over $E$, and $[C_A(E)] = [A \otimes_K E]$ in $\operatorname{Br}(E)$.
2. Let $M/K$ be a finite Galois extension with group $G$, let $f$ be a normalized cocycle, and let $K \subseteq E \subseteq M$ with $H = \operatorname{Gal}(M/E)$. Then the centralizer of $E$ in the crossed product $A_f$ is $\bigoplus_{\tau \in H} Mu_\tau$. It is the crossed product of $M/E$ for the cocycle $f$ restricted to $H \times H$.
:::

::: proof
1. Let $V$ be the set $A$, as a vector space over $E$ by the right multiplication $x \cdot e = xe$. For $a \in A$ let $\lambda_a(x) = ax$, and for $e \in E$ let $\rho_e(x) = xe$. Both are $E$-linear maps $V \to V$, since $E$ is commutative, and $\lambda_a \rho_e = \rho_e \lambda_a$. By @lem:csa-commuting there is a homomorphism $h \colon A \otimes_K E \to \operatorname{End}_E(V)$ with $h(a \otimes e) = \lambda_a \rho_e$. It is $E$-linear, and it is injective since $A \otimes_K E$ is simple. So its image $B$ is a central simple $E$-subalgebra of $\operatorname{End}_E(V)$, and $B \cong A \otimes_K E$.

Let $\phi \in \operatorname{End}_E(V)$ commute with every $\lambda_a$. Then $\phi(a) = \phi(\lambda_a 1) = a\phi(1)$, so $\phi$ is the right multiplication by $c = \phi(1)$. It also commutes with every $\rho_e$ exactly when $xec = xce$ for all $x$, that is, when $c \in C_A(E)$. Right multiplications compose in the reverse order. So the centralizer of $B$ in $\operatorname{End}_E(V)$ is isomorphic to $C_A(E)^{\mathrm{op}}$. By part 3 of @thm:csa-double-centralizer over $E$, this centralizer is central simple over $E$, and $B \otimes_E C_A(E)^{\mathrm{op}} \cong \operatorname{End}_E(V)$. So $C_A(E)$ is central simple over $E$, and $[A \otimes_K E] = [C_A(E)^{\mathrm{op}}]^{-1} = [C_A(E)]$.

2. Let $z = \sum_\sigma x_\sigma u_\sigma$ with $x_\sigma \in M$, and let $y \in E$. Then $zy = \sum_\sigma x_\sigma \sigma(y) u_\sigma$. So $zy = yz$ for all $y \in E$ exactly when $x_\sigma = 0$ for each $\sigma$ that moves some element of $E$, that is, for each $\sigma \notin H$. The elements $u_\tau$ with $\tau \in H$ satisfy $u_\tau x = \tau(x)u_\tau$ and $u_\tau u_{\tau'} = f(\tau, \tau')u_{\tau\tau'}$. These are the rules of @def:grco-crossed-product for $M/E$.
:::

::: proposition prop:lgco-brauer-limit (The Brauer group as a cohomology group) {lean="none: Mathlib has the Brauer group only as a set of classes, BrauerGroup, with no group law and no cohomology"}
Let $K$ be a field.

1. Let $L \subseteq M$ be finite Galois extensions of $K$ inside $K^{\mathrm{sep}}$. Inflation $H^2(\operatorname{Gal}(L/K), L^\times) \to H^2(\operatorname{Gal}(M/K), M^\times)$ is injective. Under the isomorphisms of @thm:grco-brauer it is the inclusion $\operatorname{Br}(L/K) \subseteq \operatorname{Br}(M/K)$.
2. $\operatorname{Br}(K)$ is the union of the groups $\operatorname{Br}(L/K)$ over the finite Galois extensions $L \subseteq K^{\mathrm{sep}}$. The isomorphisms of @thm:grco-brauer combine to an isomorphism $\operatorname{Br}(K) \cong H^2(K, K^{\mathrm{sep}\times})$.
3. Let $E \subseteq K^{\mathrm{sep}}$ be a finite extension of $K$. Under the isomorphisms of part 2 for $K$ and for $E$, restriction $H^2(K, K^{\mathrm{sep}\times}) \to H^2(E, K^{\mathrm{sep}\times})$ is the map $[A] \mapsto [A \otimes_K E]$. Its kernel is $\operatorname{Br}(E/K)$.
:::

::: proof
1. Let $H = \operatorname{Gal}(M/L)$. Then $H^1(H, M^\times) = 0$ by @thm:grco-hilbert-90. So @prop:tcoh-inf-res with $q = 2$ gives the exact sequence $0 \to H^2(G/H, L^\times) \to H^2(G, M^\times) \to H^2(H, M^\times)$, where $G = \operatorname{Gal}(M/K)$. On cocycles inflation is $f \mapsto f_M$ with $f_M(\sigma, \tau) = f(\sigma|_L, \tau|_L)$. A10 showed $[A_{f_M}] = [A_f]$ in the section on all splitting fields at once. That argument assumed $K$ perfect only to find the splitting fields, not in the computation.

2. By part 2 of @prop:lgco-separable-splitting, each class lies in some $\operatorname{Br}(L/K)$. Two such fields lie in their compositum, so the union is directed. By part 1 of @thm:grco-profinite, $H^2(G_K, K^{\mathrm{sep}\times})$ is the colimit of the groups $H^2(G_K/U, (K^{\mathrm{sep}\times})^U)$ over the open normal subgroups $U$. By @thm:lgco-krull these $U$ are the groups $G_L$, with $G_K/G_L = \operatorname{Gal}(L/K)$ and $(K^{\mathrm{sep}\times})^{G_L} = L^\times$. The maps of the colimit are the inflations, which are injective by part 1. So the colimit is the union of the groups $H^2(\operatorname{Gal}(L/K), L^\times)$, and by part 1 it matches the union of the groups $\operatorname{Br}(L/K)$.

3. Let $[A] \in \operatorname{Br}(K)$, and choose a finite Galois extension $M \supseteq E$ of $K$ with $[A] \in \operatorname{Br}(M/K)$. So $A \sim A_f$ for a normalized cocycle $f$ of $G = \operatorname{Gal}(M/K)$. Restriction of a continuous cochain of $G_K$ that comes from $G$ gives the cochain of $G_E$ that comes from $f$ restricted to $H = \operatorname{Gal}(M/E)$. By @lem:lgco-centralizer, $[A_f \otimes_K E] = [C_{A_f}(E)]$, and $C_{A_f}(E)$ is the crossed product of $M/E$ for $f$ restricted to $H \times H$. So both maps send $[A]$ to the same class in $\operatorname{Br}(M/E) \subseteq \operatorname{Br}(E)$. The kernel of $[A] \mapsto [A \otimes_K E]$ is $\operatorname{Br}(E/K)$.
:::

Two consequences are used often. First, $[L : K]$ kills $H^2(\operatorname{Gal}(L/K), L^\times)$ by @cor:tcoh-killed, so each element of $\operatorname{Br}(K)$ has finite order. Second, let $n$ be an integer that is not $0$ in $K$. The sequence $1 \to \mu_n \to K^{\mathrm{sep}\times} \xrightarrow{n} K^{\mathrm{sep}\times} \to 1$ is exact, and $H^1(K, K^{\mathrm{sep}\times}) = 0$. So its long exact sequence gives
$$ H^2(K, \mu_n) \cong \operatorname{Br}(K)[n] , $$ {#eq:lgco-brauer-n}
the elements of $\operatorname{Br}(K)$ with $x^n = 1$. Section 5 computes both sides for a local field: $\operatorname{Br}(K)[n]$ is cyclic of order $n$.

::: check chk:lgco-galois-cohomology
1. Which result of A5 needs a countable field, and which steps of the proof of @thm:igal-fundamental use it?
2. Over $\mathbb{Q}$ with $n = 2$, which field belongs to the subgroup generated by $-1$, $3$ and $\mathbb{Q}^{\times 2}$, and what is its degree?
3. Why is $\operatorname{Br}(K)$ a torsion group for every field $K$, and where does the proof need a separable splitting field?
:::
