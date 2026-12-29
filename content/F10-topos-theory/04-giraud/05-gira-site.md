---
title: The theorem and the site
---

Sections 4.2 to 4.4 found five properties of each Grothendieck topos. Giraud's theorem says that they are enough. This section states the theorem, builds a site from a generating set, and sends each object to a sheaf on this site. Section 4.6 ends the proof.

## The statement

The next theorem is **Giraud's theorem**.

::: theorem thm:gira-giraud (Giraud's theorem) {lean="none: Mathlib does not have this theorem, and this chapter has no Lean ties"}
A locally small category $\mathcal{E}$ is a Grothendieck topos if and only if it satisfies the following five conditions.

- (G1) $\mathcal{E}$ has finite limits.
- (G2) $\mathcal{E}$ has disjoint and stable small coproducts.
- (G3) Each internal equivalence relation in $\mathcal{E}$ is effective.
- (G4) Each epi in $\mathcal{E}$ is an effective epimorphism, and the pullback of an epi along any map is an epi.
- (G5) $\mathcal{E}$ has a generating set of objects.

Then for each generating set $\mathcal{G}$, $\mathcal{E}$ is equivalent to $\mathsf{Sh}(\mathcal{C}_{\mathcal{G}}, J_{\mathcal{G}})$ for the site that @lem:gira-topology builds from $\mathcal{G}$.
:::

The hypotheses ask for no colimits besides small sums and the quotients of equivalence relations. In particular, they do not ask for a coequalizer of each pair of maps. All small limits and colimits follow from the equivalence with sheaves. @exr:gira-limits-direct builds coequalizers without the theorem.

The hypotheses also ask for no subobject classifier and no exponentials, which a Grothendieck topos has by Chapter 3. Chapter 5 starts from these instead.

SGA 4 lists four conditions [@artingrothendieckverdier1972, Exposé IV, 1.1.2]. They are (G1), (G2), (G5), and a form of (G3) in which the quotient of each equivalence relation stays a quotient after each pullback. All of (G4) is then a consequence of the theorem, by @thm:gira-exactness. We keep (G4) as a hypothesis, since the proof uses it at many steps.

*Proof of the "only if" part.* Let $\mathcal{E}$ be equivalent to $\mathsf{Sh}(\mathcal{C}, J)$ for a small site. The category of sheaves satisfies (G1) to (G4) by Section 4.3, and (G5) by @ex:gira-generators. An equivalence of categories keeps each of the five conditions, and it keeps local smallness. The rest of this section and Section 4.6 prove the "if" part.

## The site of the generators

From now to the end of Section 4.6, $\mathcal{E}$ is a locally small category that satisfies (G1) to (G5), and $\mathcal{G}$ is a generating set. A sieve $S$ on $c$ in a subcategory is jointly epic in $\mathcal{E}$ if the family of all arrows of $S$ is jointly epic in $\mathcal{E}$, as in Section 4.4. The test maps $c \to Y$ range over all of $\mathcal{E}$.

::: lemma lem:gira-topology (The topology of jointly epic sieves) {lean="none: this chapter has no Lean ties"}
Let $\mathcal{C}_{\mathcal{G}}$ be the full subcategory of $\mathcal{E}$ whose objects are those of $\mathcal{G}$. For $c$ in $\mathcal{G}$, let $J_{\mathcal{G}}(c)$ be the set of the sieves on $c$ in $\mathcal{C}_{\mathcal{G}}$ that are jointly epic in $\mathcal{E}$. Then $\mathcal{C}_{\mathcal{G}}$ is a small category, and $J_{\mathcal{G}}$ is a Grothendieck topology on it.
:::

::: proof
*Small.* The objects form the set $\mathcal{G}$, and each hom-set is a set, since $\mathcal{E}$ is locally small. A union of sets indexed by the set $\mathcal{G} \times \mathcal{G}$ is a set. So the arrows form a set, and each $J_{\mathcal{G}}(c)$ is a set of subsets of a set. We write $\mathcal{C} = \mathcal{C}_{\mathcal{G}}$ and $J = J_{\mathcal{G}}$ in the proof.

*Maximality.* The maximal sieve contains $1_c$, and $x 1_c = y 1_c$ implies $x = y$.

*Stability.* Let $S \in J(c)$ and $h \colon d \to c$ in $\mathcal{C}$. Since $S$ is jointly epic, the map $e \colon \coprod_{f \in S} \operatorname{dom} f \to c$ is an epi. By (G4), its pullback $P \to d$ along $h$ is an epi. By (G2), $P$ is the sum of the pullbacks $P_f = d \times_c \operatorname{dom} f$, with the projections $p_1 \colon P_f \to d$ and $p_2 \colon P_f \to \operatorname{dom} f$. These need not lie in $\mathcal{G}$, since $\mathcal{G}$ need not have pullbacks. So we cover each of them: the map $\varepsilon_{P_f} \colon \coprod_{(B, b)} B \to P_f$ of Section 4.4 is an epi by (G5). A sum of epis is an epi, since maps out of a sum are equal when they agree on each summand. So the composite
$$ \coprod_{f \in S} \coprod_{(B, b)} B \to \coprod_{f \in S} P_f \to d $$
is an epi. On the summand of $(f, B, b)$ it is $g = p_1 b \colon B \to d$, an arrow of $\mathcal{C}$, with $h g = f p_2 b \in S$. So $g \in h^* S$. Thus the arrows of $h^* S$ contain a jointly epic family, and $h^* S$ is jointly epic.

*Transitivity.* Let $S \in J(c)$, and let $R$ be a sieve on $c$ with $f^* R \in J(\operatorname{dom} f)$ for each $f \in S$. Let $x, y \colon c \to Y$ agree on each arrow of $R$. For $f \in S$ and $k \in f^* R$ we have $f k \in R$, so $x f k = y f k$. Since $f^* R$ is jointly epic, $x f = y f$. Since $S$ is jointly epic, $x = y$. So $R \in J(c)$.
:::

The proof of stability uses (G2), (G4) and (G5). If $\mathcal{G}$ is closed under pullbacks, the projections $p_1 \colon P_f \to d$ already form a jointly epic family of arrows of $\mathcal{C}$, and only (G2) and (G4) are needed.

## Each object gives a sheaf

For an object $X$ of $\mathcal{E}$, let $\Phi(X)(c) = \mathcal{E}(c, X)$ for $c$ in $\mathcal{G}$, with the restriction $x \cdot f = x f$. A map $u \colon X \to Y$ gives $\Phi(u)(x) = u x$. This is the Yoneda embedding of $\mathcal{E}$, restricted to the objects of $\mathcal{C}_{\mathcal{G}}$. The first part of the next lemma is a gluing rule. It is used three times below.

::: lemma lem:gira-restricted-yoneda (The restricted Yoneda functor) {lean="none: this chapter has no Lean ties"}
1. Let $(a_i \colon A_i \to X)_{i \in I}$ be a jointly epic family, with $I$ a set and each $A_i$ in $\mathcal{G}$. Let $y_i \colon A_i \to Y$ be maps such that $y_i g = y_j h$ whenever $B \in \mathcal{G}$, $g \colon B \to A_i$ and $h \colon B \to A_j$ satisfy $a_i g = a_j h$. Then there is exactly one $u \colon X \to Y$ with $u a_i = y_i$ for each $i$.
2. For each $X$, $\Phi(X)$ is a sheaf on $(\mathcal{C}_{\mathcal{G}}, J_{\mathcal{G}})$.
3. The functor $\Phi \colon \mathcal{E} \to \mathsf{Sh}(\mathcal{C}_{\mathcal{G}}, J_{\mathcal{G}})$ is fully faithful.
4. For $c$ in $\mathcal{G}$, $\Phi(c)$ is the representable presheaf $\mathsf{y}(c)$. So the topology $J_{\mathcal{G}}$ is subcanonical.
:::

::: proof
1. The map $a \colon \coprod_i A_i \to X$ is an epi, so by (G4) it is a coequalizer of its kernel pair. By @lem:gira-sum-pullback, the kernel pair is the sum of the objects $P_{ij} = A_i \times_X A_j$, with the projections $p_{ij} \colon P_{ij} \to A_i$ and $p'_{ij} \colon P_{ij} \to A_j$. Let $v \colon \coprod_i A_i \to Y$ be $y_i$ on the summand $A_i$. It coequalizes the kernel pair if $y_i p_{ij} = y_j p'_{ij}$ for all $i, j$. For each $b \colon B \to P_{ij}$ with $B \in \mathcal{G}$, put $g = p_{ij} b$ and $h = p'_{ij} b$. Then $a_i g = a_j h$, so $y_i p_{ij} b = y_j p'_{ij} b$. These maps $b$ are jointly epic by (G5), so $y_i p_{ij} = y_j p'_{ij}$. Thus $v = u a$ for exactly one $u$, and $u a_i = y_i$. The map $u$ is unique, since $a$ is an epi.

2. Let $S \in J_{\mathcal{G}}(c)$, and let $(x_f)_{f \in S}$ be a matching family for $\Phi(X)$. So $x_f \colon \operatorname{dom} f \to X$ and $x_f g = x_{f g}$. Apply part 1 to the family of the arrows $f \in S$, which is jointly epic and indexed by a set, with $y_f = x_f$. If $f g = f' h$, then $x_f g = x_{f g} = x_{f' h} = x_{f'} h$. So exactly one $u \colon c \to X$ has $u f = x_f$ for each $f \in S$. This $u$ is the unique amalgamation.

3. *Faithful.* If $u \neq u' \colon X \to Y$, then $u a \neq u' a$ for some $a \colon A \to X$ with $A \in \mathcal{G}$, by (G5). So $\Phi(u)$ and $\Phi(u')$ differ at the element $a$ of $\Phi(X)(A)$.

   *Full.* Let $\tau \colon \Phi(X) \to \Phi(Y)$ be a map of sheaves. Apply part 1 to the family of all maps $a \colon A \to X$ with $A \in \mathcal{G}$, which is jointly epic by (G5) and indexed by a set, with $y_a = \tau(a)$. If $a g = a' h$, then $\tau(a) g = \tau(a g) = \tau(a' h) = \tau(a') h$, since $\tau$ is natural. So $u a = \tau(a)$ for one $u \colon X \to Y$, and this says $\Phi(u) = \tau$.

4. Since $\mathcal{C}_{\mathcal{G}}$ is a full subcategory, $\Phi(c)(d) = \mathcal{E}(d, c) = \mathcal{C}_{\mathcal{G}}(d, c)$. By part 2 it is a sheaf.
:::

@fig:gira-functors shows the functor $\Phi$, and the functor $L$ in the other direction that Section 4.6 builds.

::: figure fig:gira-functors {fig=f10-gira-functors width=0.95}
(a) The category $\mathcal{E}$ with the small full subcategory $\mathcal{C}_{\mathcal{G}}$ on the generators, and the two functors $\Phi$ and $L$ between $\mathcal{E}$ and $\mathsf{Sh}(\mathcal{C}_{\mathcal{G}}, J_{\mathcal{G}})$. (b) The site of @ex:gira-two-site for the generators $1$ and $\mathbb{Z}/2$: the arrow $\pi$ from $\mathbb{Z}/2$ to $1$, and the two maps from $\mathbb{Z}/2$ to itself. The program finds all maps of $\mathbb{Z}/2$-sets between $1$ and $\mathbb{Z}/2$. It checks that there are two maps $\mathbb{Z}/2 \to \mathbb{Z}/2$, one map $\mathbb{Z}/2 \to 1$, and no map $1 \to \mathbb{Z}/2$.
:::

## The site for sets with an action of two elements

::: example ex:gira-two-site (Sets with an action of the group of order two)
Let $\mathcal{E}$ be the category of the sets with an action of the group $\mathbb{Z}/2 = \{1, \sigma\}$. It is $\mathsf{PSh}(\mathsf{B} \mathbb{Z}/2)$, so it satisfies (G1) to (G5).

*One generator.* Let $\mathcal{G} = \{\mathbb{Z}/2\}$, the group acting on itself. A map $\mathbb{Z}/2 \to X$ is determined by the image of $1$, which can be any element. So $\mathcal{G}$ generates. The maps $\mathbb{Z}/2 \to \mathbb{Z}/2$ are the identity and the map $\sigma$ of the action, so $\mathcal{C}_{\mathcal{G}}$ is $\mathsf{B} \mathbb{Z}/2$ again. A nonempty sieve in a group contains an invertible arrow, so it is maximal. The empty sieve is not jointly epic, since there are two maps $\mathbb{Z}/2 \to \mathbb{Z}/2$. So $J_{\mathcal{G}}$ is the trivial topology, and the proof gives back $\mathcal{E} = \mathsf{PSh}(\mathsf{B} \mathbb{Z}/2)$.

*Two generators.* Let $\mathcal{G} = \{1, \mathbb{Z}/2\}$, with the one-point set $1$. There is one map $\pi \colon \mathbb{Z}/2 \to 1$, and $\pi \sigma = \pi$. There is no map $1 \to \mathbb{Z}/2$, since $\sigma$ fixes no point of $\mathbb{Z}/2$. The sieves on $1$ are the empty sieve, the sieve $\{\pi\}$, and the maximal sieve. The sieve $\{\pi\}$ covers, since $\pi$ is surjective, so an epi. The empty sieve does not cover $1$. Thus a sieve covers exactly when it is not empty. This is the atomic topology on the site $\mathcal{O}_G$ of the orbits of the discrete group $G = \mathbb{Z}/2$, as in @thm:shfs-continuous-g-sets.

A sheaf $P$ on this site has $P(1) \cong P(\mathbb{Z}/2)^{\sigma}$, the fixed points of $\sigma$. A matching family on $\{\pi\}$ is one element $x = x_\pi$ of $P(\mathbb{Z}/2)$ with $x \cdot \sigma = x_{\pi \sigma} = x$, and it has exactly one amalgamation in $P(1)$.
:::

::: check chk:gira-site
1. In the stability step of @lem:gira-topology, why is the pullback $d \times_c \operatorname{dom} f$ covered by generators and not used as it is?
2. Why must $\mathcal{G}$ be a set? What goes wrong if $\mathcal{G}$ is the class of all objects of $\mathsf{Set}$?
3. In @ex:gira-two-site with two generators, find $\Phi(X)(1)$ and $\Phi(X)(\mathbb{Z}/2)$ for $X = \mathbb{Z}/2 \sqcup 1$.
:::
