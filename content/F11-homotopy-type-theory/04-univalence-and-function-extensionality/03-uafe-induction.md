---
title: Induction on equivalences
---

Based path induction proves a statement about all paths $p : A = B$ with $A$ fixed from its case $\mathrm{refl}_A$ (@thm:mltt-based-induction). Univalence turns paths in a universe into equivalences, so we expect the same principle for all equivalences out of a fixed type. This section proves it. The proof goes through one fact: the type of all equivalences out of $A$ is contractible.

## The equivalences out of a type

Fix $A : \mathcal{U}_i$. The type $\sum_{B : \mathcal{U}_i} (A \simeq B)$ collects all types of $\mathcal{U}_i$ with an equivalence from $A$. It is a type of $\mathcal{U}_{i+1}$, since its base $\mathcal{U}_i$ is. We apply the results of Chapter 3 with $\mathcal{U}_{i+1}$ in place of their universe $\mathcal{U}$.

::: lemma lem:uafe-equivalences-contractible (Equivalences out of a type) {lean="none: univalence is false in Lean, so the statement in Lean is empty"}
For $A : \mathcal{U}_i$ the type $\sum_{B : \mathcal{U}_i} (A \simeq B)$ is contractible, with center $(A, \mathrm{id}_A)$.
:::

::: proof
The maps $\mathrm{idtoeqv} : (A = B) \to (A \simeq B)$ form a family over $B : \mathcal{U}_i$. By the axiom for $\mathcal{U}_i$ each of them is an equivalence. Part 1 of @thm:eqvt-total gives that the total map
$$ \mathrm{tot}(\mathrm{idtoeqv}) : \sum_{B : \mathcal{U}_i} (A = B) \to \sum_{B : \mathcal{U}_i} (A \simeq B), \qquad (B, p) \mapsto (B, \mathrm{idtoeqv}(p)), $$
is an equivalence. Its domain is $\mathrm{singl}(A)$, which is contractible with center $(A, \mathrm{refl}_A)$ by @prop:eqvt-singleton. A right inverse $(k, \varepsilon)$ of $\mathrm{tot}(\mathrm{idtoeqv})$ shows that the codomain is a retract of $\mathrm{singl}(A)$: the section is $k$, the retraction is $\mathrm{tot}(\mathrm{idtoeqv})$, and $\varepsilon$ is the homotopy. By @prop:eqvt-retract-contractible the codomain is contractible, with center $\mathrm{tot}(\mathrm{idtoeqv})(A, \mathrm{refl}_A) \equiv (A, \mathrm{id}_A)$.
:::

@fig:uafe-induction draws the contraction. Each pair $(B, e)$ has a path to $(A, \mathrm{id}_A)$. Along this path the type $B$ moves back to $A$ and the equivalence $e$ moves to the identity.

::: figure fig:uafe-induction {fig=f11-uafe-induction width=0.8}
The type of pairs $(B, e)$ with $e : A \simeq B$. Each pair has a path to the center $(A, \mathrm{id}_A)$, drawn as an arrow. A statement about all pairs then follows from the statement at the center, by transport along these paths.
:::

## The induction principle

::: theorem thm:uafe-equivalence-induction (Equivalence induction) {lean="none: univalence is false in Lean, so the statement in Lean is empty"}
Let $A : \mathcal{U}_i$ and let $P(B, e) : \mathcal{U}_k$ be a family over $B : \mathcal{U}_i$ and $e : A \simeq B$, for any universe $\mathcal{U}_k$. For each $d : P(A, \mathrm{id}_A)$ there is
$$ s : \prod_{B : \mathcal{U}_i} \prod_{e : A \simeq B} P(B, e) $$
with a path $s(A, \mathrm{id}_A) = d$.
:::

The plan is the proof of $2 \Rightarrow 3$ in @thm:eqvt-fundamental-identity, written for this case. We move $d$ from the center to each pair along a path of the contraction. We change the contraction so that its path at the center is $\mathrm{refl}$. Then the result at the center is $d$ up to a path.

::: proof
Write $E := \sum_{B : \mathcal{U}_i} (A \simeq B)$ and $c := (A, \mathrm{id}_A)$. Let $K : \prod_{w : E} (c = w)$ be the contraction of @lem:uafe-equivalences-contractible.

Step 1. Put $K'(w) := K(c)^{-1} \bullet K(w)$. Then $K'(w) : c = w$, and the law $p^{-1} \bullet p = \mathrm{refl}$ of @sec:pths-concatenation gives a path $\nu : K'(c) = \mathrm{refl}_c$.

Step 2. Define $\hat{P} : E \to \mathcal{U}_k$ by $\hat{P}(w) := P(\mathrm{pr}_1(w), \mathrm{pr}_2(w))$. This is well typed, since $\mathrm{pr}_2(w) : A \simeq \mathrm{pr}_1(w)$. Then $\hat{P}((B, e)) \equiv P(B, e)$ by the computation rules of the projections.

Step 3. Put $s(B, e) := \mathrm{transport}^{\hat{P}}(K'((B, e)), d)$. Since $d : \hat{P}(c)$ and $K'((B, e)) : c = (B, e)$, we get $s(B, e) : P(B, e)$.

Step 4. At the center, $s(A, \mathrm{id}_A) \equiv \mathrm{transport}^{\hat{P}}(K'(c), d)$. Apply the function $q \mapsto \mathrm{transport}^{\hat{P}}(q, d)$ to $\nu$. This gives a path to $\mathrm{transport}^{\hat{P}}(\mathrm{refl}_c, d)$, which is $d$ by the computation rule of transport.
:::

We call this principle **equivalence induction**. Like the axiom, it computes only up to a path: the value $s(A, \mathrm{id}_A)$ is not $d$ judgmentally, since $K'(c)$ is not $\mathrm{refl}_c$ judgmentally. In each use below we keep track of the path $s(A, \mathrm{id}_A) = d$.

::: pitfall pit:uafe-free-end (The other end must vary)
Equivalence induction needs a statement about all pairs $(B, e)$, with $B$ free. It does not prove a statement about the equivalences $\mathbf{2} \simeq \mathbf{2}$ with both ends fixed. For example, it does not prove that each $e : \mathbf{2} \simeq \mathbf{2}$ is equal to $\mathrm{id}_{\mathbf{2}}$, which is false for $\mathrm{exch}$ by @prop:uafe-universe-not-set. The same is true for path induction and loops (@sec:mltt-identity).
:::

::: example ex:uafe-invariance (Properties move along equivalences)
Let $Q : \mathcal{U}_i \to \mathcal{U}_k$ be any family, read as a property of types. We prove that for each $e : A \simeq B$ there is a map $Q(A) \to Q(B)$. Take $P(B, e) := Q(A) \to Q(B)$ and $d := \mathrm{id}_{Q(A)}$. @thm:uafe-equivalence-induction gives the maps, and the map for $\mathrm{id}_A$ is $\mathrm{id}_{Q(A)}$ up to a path. For instance, if $A$ has an element $a$ with $\prod_{x : A} (a = x)$, then so does $B$. Here $Q(X) := \mathrm{isContr}(X)$ (@def:idty-contractible).
:::

The map of @ex:uafe-invariance can also be written as $\mathrm{transport}^Q(\mathrm{ua}(e), -)$. @sec:uafe-structure proves that the two maps agree up to a path, and it uses equivalence induction for this. The next section uses it to prove function extensionality.

::: check chk:uafe-induction

1. Where does the proof of @lem:uafe-equivalences-contractible use the axiom, and for which universe?
2. In the proof of @thm:uafe-equivalence-induction, why do we replace $K$ by $K'$?
3. Use equivalence induction to give, for each $e : A \simeq B$, a map $(A \to A) \to (B \to B)$. Which map do you get for $\mathrm{id}_A$, up to a path?
:::
