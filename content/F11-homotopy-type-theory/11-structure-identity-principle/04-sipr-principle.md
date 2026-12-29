---
title: The structure identity principle
---

A group is a set with structure, and a group isomorphism is a bijection that preserves the structure. Posets, monoids and topological spaces follow the same pattern. This section puts the pattern into one definition, over any precategory $\mathcal{A}$ in place of the sets. The principle then says: if $\mathcal{A}$ is univalent, then so are its structured objects.

## Notions of structure

Let $\mathcal{A}$ be a precategory with objects in $\mathcal{U}_i$ and morphisms in $\mathcal{U}_j$.

::: definition def:sipr-notion-of-structure (Standard notion of structure) {lean="none: Mathlib states transfer of structure along equivalences for each kind of structure, as Equiv.mulEquiv does for multiplication, and has no general notion of this form; no tie in math3-lean yet"}
A **standard notion of structure** $(P, H)$ over $\mathcal{A}$ consists of:

1. a family $P : \mathcal{A}_0 \to \mathcal{U}_k$; an element $\alpha : P(x)$ is a *structure* on $x$;
2. for $x, y : \mathcal{A}_0$, $\alpha : P(x)$, $\beta : P(y)$ and $f : \mathrm{hom}(x, y)$ a proposition $H_{\alpha\beta}(f) : \mathcal{U}_l$; we read it as "$f$ preserves the structure from $\alpha$ to $\beta$";
3. elements of $H_{\alpha\alpha}(1_x)$, and maps $H_{\alpha\beta}(f) \to H_{\beta\gamma}(g) \to H_{\alpha\gamma}(g \circ f)$;
4. a map $H_{\alpha\beta}(1_x) \to H_{\beta\alpha}(1_x) \to (\alpha = \beta)$ for all $x$ and $\alpha, \beta : P(x)$.

Part 4 is the *standard* condition.
:::

Part 3 says that identities and composites preserve structure. For two structures $\alpha, \beta$ on the same object $x$, write $\alpha \le \beta$ for $H_{\alpha\beta}(1_x)$: the identity preserves the structure from $\alpha$ to $\beta$. By part 3 this relation is reflexive and transitive. Part 4 says that it is antisymmetric. On the sets, with groups as structures, $\alpha \le \beta$ says that the identity map is a homomorphism, so it holds only for $\alpha = \beta$. For topologies $\alpha \le \beta$ says that $\alpha$ is finer than $\beta$.

::: lemma lem:sipr-structures-set (The precategory of structures) {lean="none: the statement is about types of structures with their paths, and in Lean every type is a set; no tie in math3-lean yet"}
Let $(P, H)$ be a standard notion of structure over $\mathcal{A}$.

1. Each $P(x)$ is a set.
2. There is a precategory $\mathsf{Str}_{(P, H)}(\mathcal{A})$ with the objects $\sum_{x : \mathcal{A}_0} P(x)$, with
$$ \mathrm{hom}\bigl((x, \alpha), (y, \beta)\bigr) := \sum_{f : \mathrm{hom}(x, y)} H_{\alpha\beta}(f), $$
and with the identities and composites of $\mathcal{A}$ in the first component.
3. A morphism $(f, h)$ of $\mathsf{Str}_{(P, H)}(\mathcal{A})$ is an isomorphism if and only if $f$ is an isomorphism of $\mathcal{A}$ and $H_{\beta\alpha}(f^{-1})$ holds. More exactly, there is an equivalence
$$ \bigl((x, \alpha) \cong (y, \beta)\bigr) \simeq \sum_{f : x \cong y} H_{\alpha\beta}(f) \times H_{\beta\alpha}(f^{-1}) $$
that keeps the morphism $f$ of $\mathcal{A}$.

The proof uses no axiom.
:::

::: proof
Part 1. Put $R(\alpha, \beta) := H_{\alpha\beta}(1_x) \times H_{\beta\alpha}(1_x)$ on $P(x)$. It is a product of propositions, so a proposition. Part 3 of @def:sipr-notion-of-structure gives $R(\alpha, \alpha)$, and part 4 gives a map $R(\alpha, \beta) \to (\alpha = \beta)$. So $P(x)$ is a set by @thm:ntyp-relation-set.

Part 2. The morphisms form a $\Sigma$-type over a set with propositions as fibers, so a set by part 3 of @thm:ntyp-closure. The identity is $(1_x, i)$ with the element $i$ of $H_{\alpha\alpha}(1_x)$, and $(g, k) \circ (f, h) := (g \circ f, c(h, k))$ with the map $c$ of part 3. For the laws, a path between morphisms is a path between their first components, by @prop:ntyp-subtype-paths. These come from the laws of $\mathcal{A}$.

Part 3. Write $\mathrm{Iso}_H$ for the right side. From left to right, let $(f, h)$ have the inverse $(g, h')$ in $\mathsf{Str}_{(P, H)}(\mathcal{A})$. Applying $\mathrm{ap}_{\mathrm{pr}_1}$ to the two paths of $\mathrm{isIso}$ shows that $g$ is an inverse of $f$ in $\mathcal{A}$. This gives $f : x \cong y$ with $f^{-1} \equiv g$, together with $h$ and $h'$. From right to left, let $f : x \cong y$, $h : H_{\alpha\beta}(f)$ and $h' : H_{\beta\alpha}(f^{-1})$. Then $(f^{-1}, h')$ is an inverse of $(f, h)$, since by @prop:ntyp-subtype-paths the two paths of $\mathrm{isIso}$ come from those of $f$. Both maps keep the morphism $f$. Two isomorphisms of $\mathsf{Str}_{(P, H)}(\mathcal{A})$ with the same $f$ are equal, by part 2 of @prop:sipr-isomorphism-property and @prop:ntyp-subtype-paths. Two elements of $\mathrm{Iso}_H$ with the same $f$ are equal by the same two results, since $\mathrm{Iso}_H$ has propositions as fibers over $x \cong y$. So the two composites are homotopic to the identities, and the maps are inverse equivalences (part 2 of @lem:eqvt-biinv-inverse).
:::

@fig:sipr-principle shows the precategory of structures as a picture over $\mathcal{A}$.

::: figure fig:sipr-principle {fig=f11-sipr-principle width=0.8}
Structures over a precategory. Below, two objects $x$ and $y$ of $\mathcal{A}$ with an isomorphism $f$. Above each object, the set $P(x)$ or $P(y)$ of its structures. The structures $\alpha$ and $\beta$ are joined by the morphism $(f, h)$ of $\mathsf{Str}_{(P, H)}(\mathcal{A})$, where $h$ says that $f$ preserves the structure.
:::

## The principle

::: theorem thm:sipr-principle (Structure identity principle) {lean="none: the statement needs a univalent category and the paths of its objects, which the proof irrelevant equality of Lean cannot express; no tie in math3-lean yet"}
Let $\mathcal{A}$ be a univalent category and $(P, H)$ a standard notion of structure over $\mathcal{A}$. Then $\mathsf{Str}_{(P, H)}(\mathcal{A})$ is a univalent category. The proof uses no axiom beyond the univalence of $\mathcal{A}$.
:::

This is the **structure identity principle**. In words: for structured objects, a path is the same as an isomorphism that preserves the structure.

::: proof
Let $(x, \alpha)$ and $(y, \beta)$ be objects of $\mathsf{Str}_{(P, H)}(\mathcal{A})$, and write $B(f) := H_{\alpha\beta}(f) \times H_{\beta\alpha}(f^{-1})$ for $f : x \cong y$. The plan has four steps:

1. split a path of pairs into a path $p : x = y$ and a path of structures;
2. replace the path of structures by $B(\mathrm{idtoiso}(p))$;
3. replace $p$ by the isomorphism $\mathrm{idtoiso}(p)$;
4. compare the composite with $\mathrm{idtoiso}$ at $\mathrm{refl}$.

Step 1. By @thm:pths-sigma-paths there is an equivalence
$$ \bigl((x, \alpha) = (y, \beta)\bigr) \simeq \sum_{p : x = y} \bigl(\mathrm{transport}^P(p, \alpha) = \beta\bigr). $$

Step 2. We give, for all $y$, $p : x = y$ and $\beta : P(y)$, maps both ways
$$ \bigl(\mathrm{transport}^P(p, \alpha) = \beta\bigr) \leftrightarrow B(\mathrm{idtoiso}(p)). $$
By based path induction on $p$ we may take $p \equiv \mathrm{refl}_x$. Then the left side is $\alpha = \beta$, by the computation rule of transport, and the right side is $H_{\alpha\beta}(1_x) \times H_{\beta\alpha}(1_x)$, since $1_x^{-1} \equiv 1_x$. From left to right, by path induction on $\alpha = \beta$, part 3 of @def:sipr-notion-of-structure gives two elements of $H_{\alpha\alpha}(1_x)$. From right to left, part 4 gives $\alpha = \beta$. Both sides are propositions: the left side is a path type in the set $P(y)$ (@lem:sipr-structures-set), and the right side is a product of propositions. By @lem:ntyp-logical-equivalence the maps are equivalences, and part 1 of @thm:eqvt-total gives
$$ \sum_{p : x = y} \bigl(\mathrm{transport}^P(p, \alpha) = \beta\bigr) \simeq \sum_{p : x = y} B(\mathrm{idtoiso}(p)). $$

Step 3. The map $\mathrm{idtoiso} : (x = y) \to (x \cong y)$ is an equivalence, since $\mathcal{A}$ is univalent. By @thm:eqvt-adjointify it has the data of a half adjoint equivalence. Part 1 of @prop:eqvt-type-formers then says that $(p, u) \mapsto (\mathrm{idtoiso}(p), u)$ is an equivalence
$$ \sum_{p : x = y} B(\mathrm{idtoiso}(p)) \simeq \sum_{f : x \cong y} B(f). $$
Part 3 of @lem:sipr-structures-set gives an equivalence from the right side to $(x, \alpha) \cong (y, \beta)$.

Step 4. Let $\Phi$ be the composite of the four equivalences, an equivalence by @prop:eqvt-two-of-three. We give a path $\Phi(e) = \mathrm{idtoiso}(e)$ for all $(y, \beta)$ and $e : (x, \alpha) = (y, \beta)$, by based path induction on $e$. For $e \equiv \mathrm{refl}$, Step 1 gives $(\mathrm{refl}_x, \mathrm{refl}_\alpha)$ and Step 3 replaces $\mathrm{refl}_x$ by $\mathrm{idtoiso}(\mathrm{refl}_x) \equiv 1_x$. So $\Phi(\mathrm{refl})$ is an isomorphism whose morphism has the first component $1_x$. The identity $\mathrm{idtoiso}(\mathrm{refl}) \equiv 1_{(x, \alpha)}$ has the first component $1_x$ too. The morphisms are equal by @prop:ntyp-subtype-paths, and the isomorphisms by part 2 of @prop:sipr-isomorphism-property. So $\Phi \sim \mathrm{idtoiso}$, and @lem:eqvt-homotopic-equivalence finishes the proof.
:::

The proof gives more than the statement. A path $(x, \alpha) = (y, \beta)$ is the same as an isomorphism $f : x \cong y$ with $H_{\alpha\beta}(f)$ and $H_{\beta\alpha}(f^{-1})$. Over $\mathsf{Set}_i$ this reads as follows.

::: corollary cor:sipr-principle-sets (The principle over the sets) {lean="none: the statement needs univalence, which contradicts the proof irrelevant equality of Lean; no tie in math3-lean yet"}
Let $(P, H)$ be a standard notion of structure over $\mathsf{Set}_i$, and let $(X, \alpha)$ and $(Y, \beta)$ be sets with structures. Then
$$ \bigl((X, \alpha) = (Y, \beta)\bigr) \simeq \sum_{f : X \cong Y} H_{\alpha\beta}(f) \times H_{\beta\alpha}(f^{-1}), $$
and $\mathrm{refl}$ goes to the identity of $X$. The proof uses the univalence axiom for $\mathcal{U}_i$.
:::

::: proof
@thm:sipr-sets-univalent makes $\mathsf{Set}_i$ univalent, with the axiom for $\mathcal{U}_i$. Then @thm:sipr-principle applies, and Steps 1 to 3 of its proof give the equivalence. Step 4 says that $\mathrm{refl}$ goes to the identity.
:::

Here we write $(X, \alpha)$ for the object $((X, u), \alpha)$, and leave out the proof $u$ that $X$ is a set.

## When the condition fails

The standard condition cannot be dropped. Take $\mathcal{A} := \mathsf{Set}_i$, $P(X) := X$ and $H_{ab}(f) := \mathbf{1}$ for every map $f$. Parts 1 to 3 of @def:sipr-notion-of-structure hold, and $\mathsf{Str}_{(P, H)}(\mathsf{Set}_i)$ is the precategory of sets with a chosen point and all maps. Part 4 fails: it would make any two elements of a set equal. The conclusion fails too. In this precategory the object $(\mathbf{2}, 0_{\mathbf{2}})$ has two automorphisms, the identity and the exchange. By @thm:pths-sigma-paths, @prop:ntyp-subtype-paths, the univalence axiom for $\mathcal{U}_i$ and @lem:uafe-transport-ua, a loop at $(\mathbf{2}, 0_{\mathbf{2}})$ is an equivalence $e : \mathbf{2} \simeq \mathbf{2}$ with a path $e(0_{\mathbf{2}}) = 0_{\mathbf{2}}$. Then $e(1_{\mathbf{2}}) = 1_{\mathbf{2}}$, since $e$ has an inverse and $1_{\mathbf{2}} \ne 0_{\mathbf{2}}$. So $e$ is the identity by @cor:uafe-equal-maps, and the path $e(0_{\mathbf{2}}) = 0_{\mathbf{2}}$ is unique since $\mathbf{2}$ is a set. So there is one loop and there are two isomorphisms.

With $H_{ab}(f) := (f(a) = b)$ the condition holds: $H_{ab}(\mathrm{id})$ is $a = b$. This gives the precategory of pointed sets and pointed maps, which is univalent by @thm:sipr-principle. Its object $(\mathbf{2}, 0_{\mathbf{2}})$ has one automorphism.

::: check chk:sipr-principle

1. For the notion of pointed sets with pointed maps, write out the three parts of the condition of @def:sipr-notion-of-structure.
2. In Step 2 of the proof of @thm:sipr-principle, where is it used that $P(y)$ is a set?
3. Let $\mathcal{A}$ be univalent, $P(x) := \mathbf{1}$ and $H_{\star\star}(f) := \mathbf{1}$. What is $\mathsf{Str}_{(P, H)}(\mathcal{A})$?
:::
