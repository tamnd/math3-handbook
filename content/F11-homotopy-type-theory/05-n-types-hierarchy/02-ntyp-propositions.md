---
title: Propositions and sets
---

This section studies the two lowest interesting levels. F7 defined them (@def:idty-contractible), and we recall the definitions in the notation of this volume. For a type $A$,

$$ \mathrm{isProp}(A) := \prod_{x, y : A} (x = y), \qquad \mathrm{isSet}(A) := \prod_{x, y : A} \mathrm{isProp}(x = y). $$

A type $A$ with an element of $\mathrm{isProp}(A)$ is a **mere proposition**, or a proposition for short. A type with an element of $\mathrm{isSet}(A)$ is a **set in type theory**, or a set for short. For $A : \mathcal{U}_i$ both types lie in $\mathcal{U}_i$. The word "mere" says that a proof of a proposition carries no information beyond the fact that there is one: any two proofs are equal. The types $\mathbf{0}$ and $\mathbf{1}$ are propositions, and $\mathbf{2}$ is not (@exr:ntyp-small-props).

We never write $\mathrm{Prop}$ for the type of propositions. In Lean, `Prop` is a universe with proof irrelevance built into the rules, so every type in it is a proposition by a judgement. In this volume being a proposition is a property that needs a proof.

## Three forms of one property

::: proposition prop:ntyp-prop-characterization (Propositions) {lean="none: in Lean the statement is about subsingletons and holds by proof irrelevance, and math3-lean has no tie yet"}
For a type $A$ the following give each other:

1. an element of $\mathrm{isProp}(A)$;
2. a map $A \to \mathrm{isContr}(A)$;
3. an element of $\prod_{x, y : A} \mathrm{isContr}(x = y)$.

So a proposition with an element is contractible, and every proposition is a set.
:::

::: proof
From 1 to 2. Let $f : \mathrm{isProp}(A)$ and $a : A$. Then $(a, f(a)) : \sum_{c : A} \prod_{x : A} (c = x)$, so $\lambda a.\, (a, f(a))$ is the map.

From 2 to 3. Let $h : A \to \mathrm{isContr}(A)$ and $x, y : A$. Then $h(x)$ makes $A$ contractible, and the path types of a contractible type are contractible (@sec:eqvt-contractible). So $x = y$ is contractible.

From 3 to 1. Let $k : \prod_{x, y : A} \mathrm{isContr}(x = y)$. Then $\lambda x\, y.\, \mathrm{pr}_1(k(x, y))$, the family of centers, is an element of $\mathrm{isProp}(A)$.

For the last sentence, let $A$ be a proposition. By 3 each $x = y$ is contractible. A contractible type with center $c$ and contraction $K$ is a proposition, by $u, v \mapsto K(u)^{-1} \bullet K(v)$. So each $x = y$ is a proposition, and $A$ is a set.
:::

One more form is useful. If $h : A \to \mathrm{isProp}(A)$, then $A$ is a proposition, by $x, y \mapsto h(x)(x, y)$. So to prove that $A$ is a proposition we may assume an element of $A$.

A map between propositions with a map back is an equivalence, and the homotopies come for free.

::: lemma lem:ntyp-logical-equivalence (Maps both ways between propositions) {lean="none: the statement holds in Lean for subsingletons, and math3-lean has no tie yet"}
Let $A$ and $B$ be propositions, with maps $f : A \to B$ and $g : B \to A$. Then $f$ is an equivalence with inverse $g$.
:::

::: proof
For $a : A$ the proof of $\mathrm{isProp}(A)$ gives a path $g(f(a)) = a$, and for $b : B$ the proof of $\mathrm{isProp}(B)$ gives $f(g(b)) = b$. So $g$ is an inverse of $f$ with two homotopies, and part 2 of @lem:eqvt-biinv-inverse gives $\mathrm{biinv}(f)$.
:::

The same argument transfers the property back along a map with a left inverse. If $e : X \to Y$ has a left inverse $g$ with $\eta : g \circ e \sim \mathrm{id}_X$ and $Y$ is a proposition, then $X$ is a proposition. Indeed, for $x, x' : X$ the path $e(x) = e(x')$ gives $x = g(e(x)) = g(e(x')) = x'$, with $\eta$ at both ends. In particular a type equivalent to a proposition is a proposition.

## Being a proposition is a proposition

From here on we use function extensionality, which is a theorem since Chapter 4. We say at each use where it enters.

::: lemma lem:ntyp-isprop-prop (isProp and isSet are propositions) {lean="none: in Lean these two types lie in its own universe of propositions, so the statement holds there by proof irrelevance, and math3-lean has no tie yet"}
For each type $A : \mathcal{U}_i$ the types $\mathrm{isProp}(A)$ and $\mathrm{isSet}(A)$ are propositions. The proof uses @thm:uafe-funext with the axiom for $\mathcal{U}_i$.
:::

::: proof
Let $f, g : \mathrm{isProp}(A)$. Then $A$ is a set by @prop:ntyp-prop-characterization, so the two paths $f(x, y)$ and $g(x, y)$ from $x$ to $y$ are equal. So for each $x$ there is a homotopy $\sigma_x : \prod_{y : A} \bigl(f(x)(y) = g(x)(y)\bigr)$, and @thm:uafe-funext turns it into a path $f(x) = g(x)$. These paths form a homotopy $f \sim g$, and @thm:uafe-funext again gives $f = g$.

Let $s, t : \mathrm{isSet}(A)$. For $x, y : A$ the values $s(x, y)$ and $t(x, y)$ lie in $\mathrm{isProp}(x = y)$, which is a proposition by the first part, applied to the type $x = y$. So $s(x, y) = t(x, y)$, and two uses of @thm:uafe-funext give $s = t$.
:::

## Sets and loops

The next lemma is the form of axiom K for one type (@def:idty-uip). It says that a set is a type in which every loop is trivial.

::: lemma lem:ntyp-set-loops (Sets by loops) {lean="none: every type of Lean is a set, so both sides of the statement hold there, and math3-lean has no tie yet"}
A type $A$ is a set exactly when there is an element of $\prod_{x : A} \prod_{p : x = x} (p = \mathrm{refl}_x)$.
:::

::: proof
If $A$ is a set, then each $p : x = x$ is equal to $\mathrm{refl}_x$, since $x = x$ is a proposition. Conversely, let $\ell$ give $\ell(x, p) : p = \mathrm{refl}_x$. Fix $x$, and prove $\prod_{p : x = y} (p = q)$ for all $y$ and $q : x = y$, by based path induction on $q$. For $q \equiv \mathrm{refl}_x$ the goal is $\prod_{p : x = x} (p = \mathrm{refl}_x)$, and $\ell(x)$ is an element of it.
:::

This is the first half of the proof of @thm:idty-k-uip, in which K gives the case $q \equiv \mathrm{refl}_x$. Based path induction cannot produce this case by itself, since the motive fixes both ends of $p$.

## Propositional extensionality

Two propositions that imply each other are equal. This needs the univalence axiom, and the universe matters, so we state it with levels.

::: proposition prop:ntyp-prop-extensionality (Propositional extensionality) {lean="none: Lean takes this as an axiom for its own universe of propositions, which is another notion, and math3-lean has no tie yet"}
Let $A, B : \mathcal{U}_i$ be propositions with maps $f : A \to B$ and $g : B \to A$. Put
$$ \mathrm{hProp}_{\mathcal{U}_i} := \sum_{X : \mathcal{U}_i} \mathrm{isProp}(X), $$
a type of $\mathcal{U}_{i+1}$. Then:

1. $A \simeq B$;
2. with the axiom for $\mathcal{U}_i$, there is a path $A = B$ in $\mathcal{U}_i$;
3. for $u : \mathrm{isProp}(A)$ and $v : \mathrm{isProp}(B)$ there is a path $(A, u) = (B, v)$ in $\mathrm{hProp}_{\mathcal{U}_i}$.

More precisely, the map $\mathrm{ap}_{\mathrm{pr}_1}$ from $(A, u) = (B, v)$ to $A = B$ is an equivalence, and these types are equivalent to $A \simeq B$ and to $(A \to B) \times (B \to A)$.
:::

::: proof
Part 1 is @lem:ntyp-logical-equivalence, which gives $e := (f, w) : A \simeq B$. For part 2 put $p := \mathrm{ua}(e) : A = B$.

For part 3 we use @thm:pths-sigma-paths. A path $(A, u) = (B, v)$ comes from a pair of a path $p : A = B$ and a path $\mathrm{transport}^{\mathrm{isProp}}(p, u) = v$ in $\mathrm{isProp}(B)$. Take $p$ from part 2. The second path exists since $\mathrm{isProp}(B)$ is a proposition by @lem:ntyp-isprop-prop, and this step uses @thm:uafe-funext with the axiom for $\mathcal{U}_i$.

For the last claim, @prop:ntyp-subtype-paths of the next section shows that $\mathrm{ap}_{\mathrm{pr}_1}$ is an equivalence, since each $\mathrm{isProp}(X)$ is a proposition. The axiom gives $(A = B) \simeq (A \simeq B)$. Finally $A \simeq B$ is a $\Sigma$-type over $A \to B$ with fibers $\mathrm{biinv}(h)$. These fibers are propositions: by @thm:uafe-equivalence-property each $\mathrm{biinv}(h)$ is contractible once it has an element, so @prop:ntyp-prop-characterization applies. The map $(h, w) \mapsto (h, g)$ goes from $A \simeq B$ to $(A \to B) \times (B \to A)$, and @lem:ntyp-logical-equivalence gives a map back. Both types are propositions: the first by @prop:ntyp-subtype-paths and the fact that $A \to B$ is a proposition, the second as a product of propositions (@exr:ntyp-product-prop). Here $A \to B$ is a proposition since two maps into the proposition $B$ agree at each point, and @thm:uafe-funext applies. So @lem:ntyp-logical-equivalence makes the map an equivalence.
:::

The type $\mathrm{hProp}_{\mathcal{U}_i}$ lies in $\mathcal{U}_{i+1}$ and not in $\mathcal{U}_i$, since it is a $\Sigma$-type over $\mathcal{U}_i : \mathcal{U}_{i+1}$. Whether it has a copy in $\mathcal{U}_i$ is the question of propositional resizing in @sec:ntyp-logic. @exr:ntyp-prop-type-set proves that $\mathrm{hProp}_{\mathcal{U}_i}$ is a set.

::: example ex:ntyp-nat-codes (The natural numbers form a set, by codes)
By @prop:pths-nat-codes there is an equivalence $(m = n) \simeq \mathrm{code}(m, n)$ for all $m, n : \mathbb{N}$. We prove by induction on $m$ and $n$ that each $\mathrm{code}(m, n)$ is a proposition. In the three base cases the code is $\mathbf{1}$ or $\mathbf{0}$, and both are propositions. In the step, $\mathrm{code}(\mathrm{succ}(m), \mathrm{succ}(n)) \equiv \mathrm{code}(m, n)$, which is a proposition by the hypothesis of induction. A type equivalent to a proposition is a proposition, so each $m = n$ is a proposition, and $\mathbb{N}$ is a set. No step uses function extensionality.
:::

::: check chk:ntyp-propositions

1. Give an element of $\mathbf{1} \to \mathrm{isContr}(\mathbf{1})$ and an element of $\mathbf{0} \to \mathrm{isContr}(\mathbf{0})$.
2. Where does the proof of @lem:ntyp-isprop-prop use that $A$ is a set, and where does it use function extensionality?
3. Which universe contains $\mathrm{hProp}_{\mathcal{U}_0}$, and which univalence axiom does part 2 of @prop:ntyp-prop-extensionality use for $A, B : \mathcal{U}_0$?
:::
