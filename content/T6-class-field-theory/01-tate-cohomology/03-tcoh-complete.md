---
title: Complete resolutions
---

Cohomology comes from a resolution $P \to \mathbb{Z}$ that goes to the left. Homology comes from the same resolution with $\otimes_G M$ in place of $\operatorname{Hom}_G(-, M)$. To put both into one complex of Hom groups, we need a second resolution that goes to the right, and a joint in the middle. For a finite group the dual of $P$ is this second resolution.

::: definition def:tcoh-complete-resolution (Complete resolution) {lean="none: Mathlib joins the chain and cochain complexes by Rep.tateNorm in tateComplex, and has no complete resolutions of this form"}
Let $G$ be a finite group. A **complete resolution** of $G$ is an exact complex $X = (X_q, \partial_q)_{q \in \mathbb{Z}}$ of finitely generated free $G$-modules, with $\partial_q\colon X_q \to X_{q-1}$, together with a surjective homomorphism $\varepsilon\colon X_0 \to \mathbb{Z}$ and an injective homomorphism $\eta\colon \mathbb{Z} \to X_{-1}$ of $G$-modules such that $\partial_0 = \eta\varepsilon$.
:::

Here $\mathbb{Z}$ carries the trivial action. Since $\eta$ is injective, $\ker \partial_0 = \ker \varepsilon$. Since $\varepsilon$ is onto, $\operatorname{im} \partial_0 = \operatorname{im} \eta$. So the exactness of $X$ at $X_0$ and at $X_{-1}$ says that both sequences
$$ \cdots \to X_1 \to X_0 \xrightarrow{\ \varepsilon\ } \mathbb{Z} \to 0 , \qquad 0 \to \mathbb{Z} \xrightarrow{\ \eta\ } X_{-1} \to X_{-2} \to \cdots $$ {#eq:tcoh-two-halves}
are exact. The left half is a free resolution of $\mathbb{Z}$, and the right half is a resolution that goes the other way.

## The dual of a module

For a $G$-module $F$ let $F^* = \operatorname{Hom}_{\mathbb{Z}}(F, \mathbb{Z})$, with the action
$$ (g\lambda)(x) = \lambda(g^{-1}x) \qquad (g \in G,\ \lambda \in F^*,\ x \in F) . $$ {#eq:tcoh-dual-action}
This is a left action, since $((gk)\lambda)(x) = \lambda(k^{-1}g^{-1}x) = (g(k\lambda))(x)$. For a homomorphism $u\colon F \to F'$ of $G$-modules the dual map $u^*\colon F'^* \to F^*$, $\lambda \mapsto \lambda u$, is again a homomorphism of $G$-modules, because $\lambda(g^{-1}u(x)) = \lambda(u(g^{-1}x))$.

Take $F = \mathbb{Z}[G]$, and let $e_k^* \in F^*$ be the coordinate of $k$, so $e_k^*(y) = 1$ for $y = k$ and $0$ for the other elements $y \in G$. Then $(ge_k^*)(y) = e_k^*(g^{-1}y)$ is $1$ exactly for $y = gk$, so
$$ g\, e_k^* = e_{gk}^* . $$ {#eq:tcoh-dual-basis}
So $e_g^* \mapsto g$ is an isomorphism $\mathbb{Z}[G]^* \cong \mathbb{Z}[G]$, and $e_1^*$ is a basis of the free module $\mathbb{Z}[G]^*$. It follows that $F^*$ is finitely generated and free when $F$ is. For such $F$ the map $F \to F^{**}$, $x \mapsto (\lambda \mapsto \lambda(x))$, is an isomorphism of $G$-modules.

::: pitfall pit:tcoh-dual-action (The inverse in the dual action)
The formula $(g\lambda)(x) = \lambda(gx)$ does not give a left action: it gives $(gk)\lambda = k(g\lambda)$. With this formula $\mathbb{Z}[G]^*$ is a right module, and $\operatorname{Hom}_G(F^*, M)$ makes no sense for a left module $M$ unless $G$ is abelian. The inverse in @eq:tcoh-dual-action is needed.
:::

## The standard complete resolution

Let $P \xrightarrow{\varepsilon} \mathbb{Z}$ be a resolution by finitely generated free $G$-modules $P_q$, with the differentials $d_q\colon P_q \to P_{q-1}$. The bar resolution is such a resolution, since $G$ is finite (@thm:grco-bar). We put
$$ X_q = P_q , \qquad X_{-q-1} = P_q^* \qquad (q \geq 0) . $$ {#eq:tcoh-standard}
The differentials are $\partial_q = d_q$ for $q \geq 1$, the dual maps $\partial_{-q} = d_q^*\colon P_{q-1}^* \to P_q^*$ for $q \geq 1$, and $\partial_0 = \varepsilon^*\varepsilon\colon P_0 \to P_0^*$. Here $\varepsilon^*\colon \mathbb{Z} = \mathbb{Z}^* \to P_0^*$ maps $1$ to $\varepsilon$, and we take $\eta = \varepsilon^*$. @fig:tcoh-complete shows this complex. We write $X(P)$ for it.

::: proposition prop:tcoh-standard (The standard complete resolution) {lean="none: Mathlib has no complete resolutions; its tateComplex is the complex after Hom, not a resolution"}
$X(P)$ is a complete resolution of $G$.
:::

::: proof
The modules are finitely generated and free, $\varepsilon$ is onto, and $\eta = \varepsilon^*$ is injective, since $\varepsilon \neq 0$. By the remark after @def:tcoh-complete-resolution it remains to show that the two halves @eq:tcoh-two-halves are exact. The left half is $P \to \mathbb{Z}$. The right half is the dual of the left half. The left half is an exact sequence of free abelian groups that is bounded on the right. Its images are subgroups of free abelian groups, so they are free. So each short exact piece $0 \to \ker d_q \to P_q \to \operatorname{im} d_q \to 0$ splits over $\mathbb{Z}$, and the dual of a split exact sequence is exact. So the dual sequence $0 \to \mathbb{Z} \to P_0^* \to P_1^* \to \cdots$ is exact.
:::

## The Tate groups in all degrees

::: definition def:tcoh-tate (Tate cohomology) {lean="none: Mathlib defines tateCohomology from its complex tateComplex; this definition uses a complete resolution and is not tied to it"}
Let $X$ be a complete resolution of $G$, and let $M$ be a $G$-module. The complex $\operatorname{Hom}_G(X, M)$ has the group $\operatorname{Hom}_G(X_q, M)$ in degree $q$, and the differential $f \mapsto f\partial_{q+1}$ from degree $q$ to degree $q + 1$. Its cohomology groups
$$ \widehat{H}^q(G, M) = H^q(\operatorname{Hom}_G(X, M)) \qquad (q \in \mathbb{Z}) $$ {#eq:tcoh-tate}
are the **Tate cohomology** groups of $G$ with values in $M$.
:::

By @prop:tcoh-independent below, two complete resolutions give the same groups, up to a unique isomorphism. Until then we use $X = X(P)$ with a fixed resolution $P$. The next lemma turns the Hom groups of the right half into tensor products.

::: lemma lem:tcoh-dual-tensor (Hom from the dual is a tensor product) {lean="none: Mathlib has no such isomorphism for the dual of a free module over the group ring"}
Let $P$ be a finitely generated free $G$-module, and let $M$ be a $G$-module. The formula
$$ \Psi(p \otimes m)(\lambda) = \sum_{g \in G} \lambda(gp)\, gm $$ {#eq:tcoh-psi}
defines an isomorphism $\Psi\colon P \otimes_G M \to \operatorname{Hom}_G(P^*, M)$. It is natural in $M$ and in $P$: for a homomorphism $u\colon P \to P'$ we have $\Psi(u(p) \otimes m) = \Psi(p \otimes m) \circ u^*$.
:::

::: proof
*It is well defined.* The right side is additive in $p$ and in $m$. In $P \otimes_G M$ we have $pk \otimes m = p \otimes km$, where $pk = k^{-1}p$. The value of $\Psi$ on $k^{-1}p \otimes m$ is $\sum_g \lambda(gk^{-1}p)\, gm$. With $g = g'k$ this is $\sum_{g'} \lambda(g'p)\, g'km$, which is the value on $p \otimes km$.

*The value is $G$-linear in $\lambda$.* By @eq:tcoh-dual-action, $\Psi(p \otimes m)(k\lambda) = \sum_g \lambda(k^{-1}gp)\, gm$. With $g = kg'$ this is $k \sum_{g'} \lambda(g'p)\, g'm = k\,\Psi(p \otimes m)(\lambda)$.

*It is natural.* For $u\colon P \to P'$ we get $\Psi(u(p) \otimes m)(\lambda') = \sum_g \lambda'(u(gp))\, gm = \Psi(p \otimes m)(u^*\lambda')$. The formula is natural in $M$ as well.

*It is bijective.* Both sides are additive in $P$, so by naturality it suffices to take $P = \mathbb{Z}[G]$. Each element of $\mathbb{Z}[G] \otimes_G M$ has the form $1 \otimes m$, since $g \otimes m = 1 \cdot g^{-1} \otimes m = 1 \otimes g^{-1}m$. So $1 \otimes m \mapsto m$ is an isomorphism $\mathbb{Z}[G] \otimes_G M \cong M$. Since $e_1^*$ is a basis of $\mathbb{Z}[G]^*$ by @eq:tcoh-dual-basis, the map $f \mapsto f(e_1^*)$ is an isomorphism $\operatorname{Hom}_G(\mathbb{Z}[G]^*, M) \cong M$. Finally $\Psi(1 \otimes m)(e_1^*) = \sum_g e_1^*(g)\, gm = m$. So in these coordinates $\Psi$ is the identity of $M$.
:::

::: proposition prop:tcoh-agree (Agreement with the old groups) {lean="none: Mathlib proves the same agreement for its own complex as TateCohomology.isoGroupCohomology and TateCohomology.isoGroupHomology"}
Let $M$ be a $G$-module.

1. $\widehat{H}^q(G, M) = H^q(G, M)$ for $q \geq 1$.
2. $\widehat{H}^q(G, M) \cong H_{-q-1}(G, M)$ for $q \leq -2$.
3. $\widehat{H}^0(G, M)$ and $\widehat{H}^{-1}(G, M)$ are the groups $M^G/N_GM$ and $\ker(N_G)/I_GM$ of @def:tcoh-tate-low.

These isomorphisms are natural in $M$. They commute with the connecting maps of the three long exact sequences, and in the degrees $-2$ to $1$ with the maps of @prop:tcoh-norm-sequence.
:::

::: proof
We use $X = X(P)$. In degree $q \geq 0$ the complex $\operatorname{Hom}_G(X, M)$ is $\operatorname{Hom}_G(P, M)$. The cohomology in degree $q \geq 1$ uses only the degrees $q - 1$, $q$ and $q + 1$, with the same maps as in $\operatorname{Hom}_G(P, M)$. By @eq:grco-resolution this gives part 1.

For part 2, let $k \geq 0$. In degree $-k - 1$ we have $\operatorname{Hom}_G(P_k^*, M)$, which is $P_k \otimes_G M$ by @lem:tcoh-dual-tensor. The differential from degree $-k - 1$ to degree $-k$ is $f \mapsto f d_k^*$ for $k \geq 1$, and by naturality it corresponds to $d_k \otimes 1\colon P_k \otimes_G M \to P_{k-1} \otimes_G M$. So in the degrees $\leq -1$ the complex $\operatorname{Hom}_G(X, M)$ is the complex $P \otimes_G M$, with $P_k \otimes_G M$ in degree $-k - 1$. For $q = -k - 1 \leq -2$ the degrees $q - 1$, $q$ and $q + 1$ are all $\leq -1$, so $\widehat{H}^q(G, M) \cong H_k(P \otimes_G M) = H_k(G, M)$.

For part 3 we compute the map in the middle. For $p \otimes m \in P_0 \otimes_G M$ and $x \in P_0$, the map $f \mapsto f\varepsilon^*\varepsilon$ gives
$$ \Psi(p \otimes m)(\varepsilon(x)\varepsilon) = \varepsilon(x) \sum_g \varepsilon(gp)\, gm = \varepsilon(x)\varepsilon(p)\, N_Gm . $$
So, up to $\Psi$, the differential from degree $-1$ to degree $0$ is the composite
$$ P_0 \otimes_G M \xrightarrow{\ \varepsilon \otimes 1\ } M_G \xrightarrow{\ N_G\ } M^G \xrightarrow{\ j\ } \operatorname{Hom}_G(P_0, M) , \qquad j(m)(x) = \varepsilon(x)m . $$ {#eq:tcoh-joint}
The first map is onto, and the last one is injective, because $\varepsilon$ is onto.

In degree $0$, a cocycle is an $f$ with $fd_1 = 0$. Since $P_1 \to P_0 \to \mathbb{Z} \to 0$ is exact, $f$ factors through $\varepsilon$, so $f = j(m)$ for some $m \in M$, and $m \in M^G$ because $f$ is $G$-linear. The coboundaries are the image of @eq:tcoh-joint, which is $j(N_GM)$. So $j$ induces $M^G/N_GM \cong \widehat{H}^0(G, M)$.

In degree $-1$, the cocycles are the kernel of @eq:tcoh-joint. Since $j$ is injective, this is the set of the $x$ with $(\varepsilon \otimes 1)(x) \in \ker(N_G\colon M_G \to M^G)$. The coboundaries are the image of $d_1 \otimes 1$, which is the kernel of $\varepsilon \otimes 1$, because $P_1 \otimes_G M \to P_0 \otimes_G M \to \mathbb{Z} \otimes_G M \to 0$ is exact. So $\varepsilon \otimes 1$ induces $\widehat{H}^{-1}(G, M) \cong \ker(N_G)/I_GM$.

All these maps are natural in $M$. A short exact sequence of modules gives short exact sequences of the complexes $\operatorname{Hom}_G(P, -)$, $P \otimes_G -$ and $\operatorname{Hom}_G(X, -)$, and the identifications above are morphisms between them. Each connecting map comes from the same rule: lift a cocycle, apply the differential, and pull back. So the connecting maps agree in the degrees where the complexes agree. In the degrees $-2$ to $1$ we compare with @prop:tcoh-norm-sequence. From degree $-1$ to degree $0$, a cocycle $x$ with $(\varepsilon \otimes 1)(x) = c$ lifts to a $y$ with $(\varepsilon \otimes 1)(y) = b$ and $\beta(b) = c$. By @eq:tcoh-joint the differential gives $j(N_Gb)$, and $N_Gb = \alpha(a)$. This is the middle map $\delta$. From degree $-2$ to degree $-1$ the rule is the rule of $\partial$, and the result lies in $\widehat{H}^{-1}(G, A) \subseteq A_G$. From degree $0$ to degree $1$, a lift of $j(c)$ is a $G$-linear map $F\colon P_0 \to B$ with $\beta F = j(c)$. For the bar resolution, $F$ maps the basis element $[\,]$ to some $b$ with $\beta(b) = c$, and $F d_1[g] = gb - b$. This is the crossed homomorphism of $\delta(c)$.
:::

::: example ex:tcoh-cyclic-integers (The trivial module over a cyclic group)
Let $G$ be cyclic of order $n$ and $M = \mathbb{Z}$ with the trivial action. By @ex:tcoh-low-examples, $\widehat{H}^0 = \mathbb{Z}/n$ and $\widehat{H}^{-1} = 0$. By part 1 and @thm:grco-cyclic, $\widehat{H}^1 = \ker(N_G)/(\sigma - 1)\mathbb{Z} = 0$ and $\widehat{H}^2 = \mathbb{Z}^G/N_G\mathbb{Z} = \mathbb{Z}/n$, where $\sigma$ is a generator. By part 2 and @prop:grco-h1-homology, $\widehat{H}^{-2} = H_1(G, \mathbb{Z}) \cong G^{\mathrm{ab}} = G$, a cyclic group of order $n$. So in the degrees $-2$ to $2$ the groups are $\mathbb{Z}/n, 0, \mathbb{Z}/n, 0, \mathbb{Z}/n$. The program of Section 9 gives the same list, and also $\widehat{H}^{\pm 3} = 0$.
:::

## The long exact sequence and independence

::: theorem thm:tcoh-long-exact (The long exact sequence) {lean="none: the same sequence for Mathlib's own complex is TateCohomology.exact₁, TateCohomology.exact₃ and TateCohomology.δ_naturality; this statement uses a complete resolution"}
An exact sequence $0 \to A \xrightarrow{\alpha} B \xrightarrow{\beta} C \to 0$ of $G$-modules gives an exact sequence
$$ \cdots \to \widehat{H}^q(G, A) \xrightarrow{\alpha_*} \widehat{H}^q(G, B) \xrightarrow{\beta_*} \widehat{H}^q(G, C) \xrightarrow{\ \delta\ } \widehat{H}^{q+1}(G, A) \to \cdots $$ {#eq:tcoh-long-exact}
that is infinite in both directions. A morphism of two such sequences gives a morphism of the long exact sequences, which commutes with $\delta$.
:::

::: proof
Each $X_q$ is free, so the functor $\operatorname{Hom}_G(X_q, -)$ is exact. So $0 \to \operatorname{Hom}_G(X, A) \to \operatorname{Hom}_G(X, B) \to \operatorname{Hom}_G(X, C) \to 0$ is a short exact sequence of complexes. The long exact sequence @thm:lexh-long-exact gives @eq:tcoh-long-exact, and @prop:lexh-natural gives the naturality.
:::

By @prop:tcoh-agree, the part of @eq:tcoh-long-exact from $\widehat{H}^{-2}$ to $\widehat{H}^1$ is the sequence @eq:tcoh-norm-sequence. To the right of it lies the cohomology sequence, and to the left the homology sequence. So the answer to the question of Section 1 is yes.

::: proposition prop:tcoh-independent (Independence of the resolution) {lean="none: Mathlib uses one fixed complex, tateComplex, and proves no independence of a resolution"}
Let $(X, \varepsilon, \eta)$ and $(X', \varepsilon', \eta')$ be complete resolutions of $G$.

1. There is a morphism of complexes $\Phi\colon X \to X'$ with $\varepsilon'\Phi_0 = \varepsilon$ and $\Phi_{-1}\eta = \eta'$. Any two such morphisms are homotopic.
2. The map $\Phi^*\colon H^q(\operatorname{Hom}_G(X', M)) \to H^q(\operatorname{Hom}_G(X, M))$ is an isomorphism that does not depend on the choice of $\Phi$. It is natural in $M$ and commutes with the connecting maps.
:::

::: proof
The plan: the comparison theorem gives $\Phi$ on the left halves, and the same theorem for the duals gives $\Phi$ on the right halves. The two parts fit at the joint. A homotopy is built in the same way, with the value $0$ at the joint.

*The left half.* By @eq:tcoh-two-halves, $X_{\geq 0} \to \mathbb{Z}$ and $X'_{\geq 0} \to \mathbb{Z}$ are free resolutions. The comparison theorem (@thm:resl-comparison, part 1, with $f$ the identity of $\mathbb{Z}$) gives $\Phi_q\colon X_q \to X'_q$ for $q \geq 0$ with $\varepsilon'\Phi_0 = \varepsilon$, unique up to homotopy.

*The right half.* The sequence $0 \to \mathbb{Z} \to X_{-1} \to X_{-2} \to \cdots$ is exact and consists of finitely generated free abelian groups. As in the proof of @prop:tcoh-standard it splits, so its dual $\cdots \to X_{-2}^* \to X_{-1}^* \xrightarrow{\eta^*} \mathbb{Z} \to 0$ is exact. So it is a free resolution of $\mathbb{Z}$, and the same holds for $X'$. The comparison theorem gives a morphism $\Theta$ from the dual of $X'_{\leq -1}$ to the dual of $X_{\leq -1}$ with $\eta^*\Theta_{-1} = \eta'^*$, where $\Theta_q\colon X_q'^* \to X_q^*$. We put $\Phi_q = \Theta_q^*$ for $q \leq -1$, and we use $X_q^{**} = X_q$. The dual of $\eta^*\Theta_{-1} = \eta'^*$ is $\Phi_{-1}\eta = \eta'$.

*The joint.* $\Phi_{-1}\partial_0 = \Phi_{-1}\eta\varepsilon = \eta'\varepsilon = \eta'\varepsilon'\Phi_0 = \partial'_0\Phi_0$. So $\Phi$ is a morphism of complexes.

*Homotopy.* Let $\Phi'$ be a second morphism with the two properties, and let $\Gamma = \Phi - \Phi'$. By the uniqueness part of the comparison theorem there are maps $s_q\colon X_q \to X'_{q+1}$ for $q \geq 0$ with $\Gamma_q = \partial'_{q+1}s_q + s_{q-1}\partial_q$ for $q \geq 1$ and $\Gamma_0 = \partial'_1 s_0$. In the same way, the dual of a homotopy between the two maps on the duals gives $s_q$ for $q \leq -2$ with $\Gamma_q = \partial'_{q+1}s_q + s_{q-1}\partial_q$ for $q \leq -2$ and $\Gamma_{-1} = s_{-2}\partial_{-1}$. Put $s_{-1} = 0$. Then the formula $\Gamma_q = \partial'_{q+1}s_q + s_{q-1}\partial_q$ holds for every $q$, also for $q = 0$ and $q = -1$. So $\Phi \simeq \Phi'$ (@def:chcx-homotopy).

*Part 2.* Homotopic maps induce the same map in cohomology, so $\Phi^*$ does not depend on the choice. For three complete resolutions, the composite of two such morphisms is again such a morphism, and the identity of $X$ is one. So the map from $X'$ to $X$ and the map from $X$ to $X'$ induce inverse maps in cohomology. The map $f \mapsto f\Phi$ is natural in $M$. For a short exact sequence of modules it is a morphism of short exact sequences of complexes, so by @prop:lexh-natural it commutes with $\delta$.
:::

For two standard complete resolutions $X(P)$ and $X(P')$ we can take $\Phi_q = \varphi_q$ for $q \geq 0$ and $\Phi_{-q-1} = \psi_q^*$, where $\varphi\colon P \to P'$ and $\psi\colon P' \to P$ are comparison maps over the identity of $\mathbb{Z}$. By the naturality in @lem:tcoh-dual-tensor, $\Phi^*$ becomes $\psi \otimes 1$ on the tensor products. Since $\varepsilon'\varphi_0 = \varepsilon$ and $\varepsilon\psi_0 = \varepsilon'$, the maps $j$ and $\varepsilon \otimes 1$ of the proof of @prop:tcoh-agree are kept. So the identifications of @prop:tcoh-agree in degrees $0$ and $-1$ do not depend on $P$. Chapter 2 uses that all these isomorphisms commute with the connecting maps.

::: check chk:tcoh-complete
1. Let $G = \{1, \tau\}$ and $P_0 = \mathbb{Z}[G]$. Write the matrix of $\partial_0 = \varepsilon^*\varepsilon\colon P_0 \to P_0^*$ in the bases $1, \tau$ and $e_1^*, e_\tau^*$. Identify $P_0^*$ with $\mathbb{Z}[G]$ by @eq:tcoh-dual-basis: which element of $\mathbb{Z}[G]$ does $\partial_0$ multiply by?
2. Show with @lem:tcoh-dual-tensor that $\operatorname{Hom}_G(\mathbb{Z}[G]^*, M) \to M$, $f \mapsto f(\varepsilon)$, is $N_G$ up to the identification $\operatorname{Hom}_G(\mathbb{Z}[G]^*, M) \cong M$.
3. Let $G$ be cyclic of order $n$. Use @prop:tcoh-agree to find $\widehat{H}^q(G, \mathbb{Z}/n)$ for $-2 \leq q \leq 2$, with the trivial action.
:::
