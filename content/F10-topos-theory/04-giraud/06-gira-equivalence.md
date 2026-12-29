---
title: The equivalence
---

Section 4.5 gave a fully faithful functor $\Phi \colon \mathcal{E} \to \mathsf{Sh}(\mathcal{C}_{\mathcal{G}}, J_{\mathcal{G}})$. This section builds a left adjoint $L$ of $\Phi$ and shows that the unit and the counit are isomorphisms. The setting is that of Section 4.5: $\mathcal{E}$ is locally small and satisfies (G1) to (G5), and $\mathcal{G}$ is a generating set. We write $\mathcal{C} = \mathcal{C}_{\mathcal{G}}$ and $J = J_{\mathcal{G}}$.

## A sheaf glued in the category

Let $F$ be a sheaf on $(\mathcal{C}, J)$. We glue an object $L F$ of $\mathcal{E}$ from one copy of $c$ for each element $x \in F(c)$, as in @ex:gira-graph-presentation. Let
$$ A = \coprod_{(c, x)} c , $$
over the pairs with $c$ in $\mathcal{G}$ and $x \in F(c)$, with the injections $\iota_x \colon c \to A$. A *link* is a tuple $t = (B, x, x', u, v)$ with $B \in \mathcal{G}$, $x \in F(c)$, $x' \in F(c')$, $u \colon B \to c$ and $v \colon B \to c'$, such that $x \cdot u = x' \cdot v$. The pairs and the links form sets, since $\mathcal{G}$ is a set and $\mathcal{E}$ is locally small. Let
$$ \rho \colon \coprod_t B \to A \times A $$
be the map that is $(\iota_x u, \iota_{x'} v)$ on the summand of $t$. By @lem:gira-image, $\rho = m e$ with $e$ an effective epimorphism and $m = (r_1, r_2) \colon R \to A \times A$ a mono.

::: lemma lem:gira-relation (The relation of a sheaf) {lean="none: this chapter has no Lean ties"}
The pair $r_1, r_2 \colon R \to A$ is an internal equivalence relation.
:::

::: proof
By part 2 of @lem:gira-image, a map $w \colon T \to A \times A$ factors through $m$ when $w e' = m g$ for an effective epimorphism $e'$ and some map $g$. We use this three times, with $T$ and $e'$ built from links.

*Reflexive.* For each pair $(c, x)$, the link $(c, x, x, 1_c, 1_c)$ gives $\rho \iota = (\iota_x, \iota_x)$ on its summand. So the diagonal $A \to A \times A$ is $m d$, where $d$ is $e$ composed with the injection of this summand, on the summand of $(c, x)$. Thus $(w_0, w_0) = m d w_0$ for each $w_0 \colon T \to A$.

*Symmetric.* Let $s \colon A \times A \to A \times A$ swap the two factors, and let $\tau$ map the summand of $(B, x, x', u, v)$ to the summand of $(B, x', x, v, u)$ by the identity. Then $s \rho = \rho \tau$, so $s m e = m e \tau$. So $s m$ factors through $m$, and with $(r_1 w, r_2 w)$ the relation also contains $(r_2 w, r_1 w)$.

*Transitive.* Let $P = R \times_A R$ be the pullback of $r_2$ and $r_1$, with the projections $p, p'$. We show that $(r_1 p, r_2 p')$ factors through $m$. As in the proof of @lem:gira-image, the map $e \times_A e$ to $P$ is a composite of two pullbacks of $e$, so it is an epi by (G4). By @lem:gira-sum-pullback, its domain is the sum of the objects $B \times_A B'$ over the pairs of links $t = (B, x, x', u, v)$ and $t' = (B', y, y', u', v')$, pulled back along $\iota_{x'} v$ and $\iota_y u'$.

If $x'$ and $y$ are different pairs, then $B \times_A B'$ maps to the pullback of two different injections, which is initial by (G2). So $B \times_A B'$ is initial, since $0$ is strict. If $x' = y$ in $F(c')$, then $B \times_A B' = B \times_{c'} B'$, since $\iota_{x'}$ is a mono. For $D \in \mathcal{G}$ and maps $k \colon D \to B$, $k' \colon D \to B'$ with $v k = u' k'$, the tuple $t'' = (D, x, y', u k, v' k')$ is a link:
$$ x \cdot u k = x' \cdot v k = y \cdot u' k' = y' \cdot v' k' . $$
On $D$ the map $(r_1 p, r_2 p') (e \times_A e)$ is $(\iota_x u k, \iota_{y'} v' k')$, which is $\rho$ on the summand of $t''$. Cover each $B \times_A B'$ by the generators over it, as in Section 4.4. The composite $e''$ from the sum of these $D$ to $P$ is an epi, so it is effective by (G4). By the two cases, $(r_1 p, r_2 p') e'' = \rho g = m e g$ for the map $g$ that sends each $D$ to the summand of its link $t''$, or that is the map out of an initial $D$. So $(r_1 p, r_2 p')$ factors through $m$.
:::

By (G3), $R$ has a coequalizer $q \colon A \to L F$, and $R$ is the kernel pair of $q$. We choose $A$, $m$ and $q$ for each sheaf $F$. This choice ranges over a class, and F6 allows it after @thm:adj-universal-arrows. For $x \in F(c)$ let
$$ \eta_F(x) = q \iota_x \colon c \to L F , $$
an element of $\Phi(L F)(c)$.

::: proposition prop:gira-left-adjoint (The left adjoint) {lean="none: this chapter has no Lean ties"}
The maps $\eta_F$ form a map of sheaves $F \to \Phi(L F)$. It is a universal arrow from $F$ to $\Phi$. So $F \mapsto L F$ is a functor, left adjoint to $\Phi$, with the unit $\eta$.
:::

::: proof
*Natural.* Let $f \colon d \to c$ in $\mathcal{C}$ and $x \in F(c)$. The tuple $(d, x \cdot f, x, 1_d, f)$ is a link, so $(\iota_{x \cdot f}, \iota_x f) = m g$ for some $g$. Since $q r_1 = q r_2$, we get $q \iota_{x \cdot f} = q \iota_x f$, that is, $\eta(x \cdot f) = \eta(x) \cdot f$.

*Universal.* Let $Y$ be an object. A map $A \to Y$ is a family of maps $h_x \colon c \to Y$. It coequalizes $r_1$ and $r_2$ exactly when it coequalizes the two parts of $\rho = m e$, since $e$ is an epi. On the summand of a link, this says $h_x u = h_{x'} v$. So the maps $L F \to Y$ correspond to the families with $h_x u = h_{x'} v$ for each link.

A map of sheaves $\tau \colon F \to \Phi(Y)$ gives such a family $h_x = \tau(x)$. Indeed, $\tau(x) u = \tau(x \cdot u) = \tau(x' \cdot v) = \tau(x') v$. Conversely, such a family is natural, by the link $(d, x \cdot f, x, 1_d, f)$. So the maps $h \colon L F \to Y$ correspond to the maps $\tau \colon F \to \Phi(Y)$, by $\tau(x) = h q \iota_x$, that is, $\tau = \Phi(h) \eta_F$. This is the universal property, and @thm:adj-universal-arrows gives the functor and the adjunction.
:::

## Unit and counit

::: lemma lem:gira-unit-iso (The unit is an isomorphism) {lean="none: this chapter has no Lean ties"}
For each sheaf $F$ on $(\mathcal{C}, J)$, the map $\eta_F \colon F \to \Phi(L F)$ is an isomorphism.
:::

::: proof
A map of sheaves that is a bijection at each stage is an isomorphism. We show that each $\eta_F$ at $c$ is a bijection.

*Injective.* Let $x, x' \in F(c)$ with $q \iota_x = q \iota_{x'}$. Since $R$ is the kernel pair of $q$, the pair $(\iota_x, \iota_{x'})$ is $m w$ for some $w \colon c \to R$. Pull back the epi $e$ along $w$. By (G4) and (G2) this gives an epi onto $c$ from a sum, and we cover each summand by generators. The result is a jointly epic family of arrows $g \colon D \to c$ of $\mathcal{C}$ such that $w g = e \kappa$, with $\kappa$ a map from $D$ into the summand of some link $(B, y, y', u, v)$. Write $\kappa \colon D \to B$ for this map. Then
$$ (\iota_x g, \iota_{x'} g) = m w g = \rho \kappa = (\iota_y u \kappa, \iota_{y'} v \kappa) . $$
If $D$ is initial, then the empty sieve on $D$ is jointly epic, so it covers $D$. Then $F(D)$ has exactly one element, the amalgamation of the empty family, and $x \cdot g = x' \cdot g$. If $D$ is not initial, then $\iota_x g = \iota_y u \kappa$ forces $x = y$ and $g = u \kappa$, by (G2) and since $0$ is strict. In the same way $x' = y'$ and $g = v \kappa$. So $x \cdot g = y \cdot u \kappa = y' \cdot v \kappa = x' \cdot g$. Thus $x$ and $x'$ agree on a covering sieve, and $x = x'$, since $F$ is a sheaf.

*Surjective.* Let $z \colon c \to L F$ be an element of $\Phi(L F)(c)$. The map $q$ is a coequalizer, so an epi. Pull it back along $z$, and use (G4), (G2) and generators as before. This gives a jointly epic family of arrows $g \colon D \to c$ with $z g = q \iota_{x'} k$ for some $x' \in F(c')$ and $k \colon D \to c'$. By naturality, $q \iota_{x'} k = \eta(x' \cdot k)$. So the sieve $S$ of the $g$ with $z g$ in the image of $\eta$ covers $c$. For $g \in S$, let $w_g$ be the element with $\eta(w_g) = z g$. It is unique, since $\eta$ is injective. Then $\eta(w_g \cdot h) = z g h = \eta(w_{g h})$, so $w_g \cdot h = w_{g h}$, and the family is matching. Let $w \in F(c)$ be its amalgamation. Then $\eta(w) g = \eta(w \cdot g) = z g$ for each $g \in S$. The sheaf $\Phi(L F)$ is separated, so $\eta(w) = z$.
:::

::: lemma lem:gira-counit-iso (The counit is an isomorphism) {lean="none: this chapter has no Lean ties"}
For each object $Y$ of $\mathcal{E}$, the counit $\varepsilon_Y \colon L \Phi Y \to Y$ is an isomorphism.
:::

::: proof
By the triangle identities (@thm:adj-unit-counit), $\Phi(\varepsilon_Y) \eta_{\Phi Y} = 1_{\Phi Y}$. The map $\eta_{\Phi Y}$ is an isomorphism by @lem:gira-unit-iso, so $\Phi(\varepsilon_Y)$ is its inverse, and an isomorphism. The functor $\Phi$ is fully faithful by @lem:gira-restricted-yoneda. So the inverse of $\Phi(\varepsilon_Y)$ is $\Phi(\delta)$ for one $\delta$, and $\delta$ is an inverse of $\varepsilon_Y$, since $\Phi$ is faithful.
:::

*End of the proof of @thm:gira-giraud.* The functor $\Phi$ is fully faithful, and each sheaf $F$ is isomorphic to $\Phi(L F)$. By @thm:eqv-criterion, $\Phi$ is an equivalence. So $\mathcal{E}$ is a Grothendieck topos. In particular $\mathcal{E}$ has all small limits and colimits, since $\mathsf{Sh}(\mathcal{C}, J)$ has them (@prop:shfs-limits-colimits).

## What each condition did

The table lists the steps of the proof and the conditions that each step uses. @fig:gira-axioms draws the same steps with the order in which they depend on each other.

| Step | Result | Conditions |
| --- | --- | --- |
| the site is small | @lem:gira-topology | local smallness, (G5) |
| jointly epic sieves form a topology | @lem:gira-topology | (G2), (G4), (G5) |
| images | @lem:gira-image | (G1), (G3), (G4) |
| the gluing rule | @lem:gira-restricted-yoneda | (G1), (G2), (G4), (G5) |
| $\Phi$ lands in sheaves and is fully faithful | @lem:gira-restricted-yoneda | (G5) and the gluing rule |
| the relation of a sheaf | @lem:gira-relation | (G2), (G4), (G5) and images |
| the left adjoint $L$ | @prop:gira-left-adjoint | (G3) |
| the unit is an isomorphism | @lem:gira-unit-iso | (G2), (G4), (G5) |
| the counit is an isomorphism | @lem:gira-counit-iso | the unit, and $\Phi$ fully faithful |

::: figure fig:gira-axioms {fig=f10-gira-axioms width=0.95}
The steps of the proof of Giraud's theorem as boxes, with an arrow from a step to each step that uses it. Each box lists the conditions (G1) to (G5) that the step uses itself. The program checks that the arrows form no cycle and that each of the five conditions is used by some step.
:::

The axiom of choice enters where this section chooses $A$, $m$ and $q$ for each sheaf. The generating set has to be a set at three places: the site must be small, the sums over pairs $(A, a)$ must exist, and the sums over links must exist.

## A better site

The site of the proof can be improved. One can ask for a site with finite limits and a subcanonical topology.

::: corollary cor:gira-good-site (A site with finite limits) {lean="none: this chapter has no Lean ties"}
Each Grothendieck topos $\mathcal{E}$ is equivalent to $\mathsf{Sh}(\mathcal{C}, J)$ for a small site $(\mathcal{C}, J)$ such that $\mathcal{C}$ has finite limits and $J$ is subcanonical. One can take $\mathcal{C}$ to be a full subcategory of $\mathcal{E}$ that is closed under finite limits.
:::

::: proof
By the "only if" part of @thm:gira-giraud, $\mathcal{E}$ satisfies (G1) to (G5). Let $\mathcal{G}$ be a generating set, and let $\mathcal{G}_0 = \mathcal{G} \cup \{1\}$, with a terminal object $1$. Given the set $\mathcal{G}_n$, choose a pullback in $\mathcal{E}$ for each pair of maps $a \to c \leftarrow b$ with $a, b, c \in \mathcal{G}_n$. These pairs form a set, since $\mathcal{E}$ is locally small. Let $\mathcal{G}_{n+1}$ be $\mathcal{G}_n$ with these pullbacks added, and let $\mathcal{G}'$ be the union of all $\mathcal{G}_n$. It is a set, and it generates, since it contains $\mathcal{G}$.

Let $\mathcal{C}$ be the full subcategory on $\mathcal{G}'$. Each pair of maps $a \to c \leftarrow b$ in $\mathcal{C}$ lies in some $\mathcal{G}_n$, so its chosen pullback lies in $\mathcal{G}_{n+1}$. A pullback in $\mathcal{E}$ of objects of a full subcategory is a pullback there. So $\mathcal{C}$ has a terminal object and pullbacks. Then it has products $a \times b = a \times_1 b$, and the equalizer of $f, g \colon a \to b$ is the pullback of $(f, g)$ and the diagonal $b \to b \times b$. So $\mathcal{C}$ has finite limits (@thm:lim-products-equalizers), and they are limits in $\mathcal{E}$. By @thm:gira-giraud, $\mathcal{E} \simeq \mathsf{Sh}(\mathcal{C}, J_{\mathcal{G}'})$, and $J_{\mathcal{G}'}$ is subcanonical by part 4 of @lem:gira-restricted-yoneda.
:::

SGA 4 builds the same countable union [@artingrothendieckverdier1972, Exposé IV, 1.2.3]. The site with finite limits is the one that Chapter 7 uses for geometric morphisms.

::: check chk:gira-equivalence
1. For the terminal sheaf $F = 1$ on $(\mathcal{C}, J)$, what is the object $A$, and what should $L F$ be?
2. In the injectivity step of @lem:gira-unit-iso, where does the proof use that $F$ is a sheaf and not only a presheaf?
3. In the proof of @cor:gira-good-site, why is the union over all $n$ needed, and not only $\mathcal{G}_1$?
:::
