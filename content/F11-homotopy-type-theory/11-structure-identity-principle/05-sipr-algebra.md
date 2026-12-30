---
title: "Groups, orders and other structures"
---

This section applies the principle to the structures of algebra and order. For groups the result is the statement of the opening: two groups are equal exactly when they are isomorphic, and a path between them is an isomorphism. The section ends with two counts that the univalent view explains.

## Groups

We use the group structures $\mathrm{Grp}(X)$ and the type $\mathrm{Group}_{\mathcal{U}_i}$ of @ex:ntyp-groups. A group is a triple $G = ((X, u), m, e, i, l)$ with carrier $X$, product $m$, unit $e$, inverse $i$ and laws $l$; we write $G = (X, m)$ for short. For groups $G = (X, m)$ and $G' = (Y, m')$ put
$$ (G \cong G') := \sum_{f : X \cong Y} \ \prod_{x, y : X} f(m(x, y)) = m'(f(x), f(y)), $$
where $X \cong Y$ is the type of isomorphisms of $\mathsf{Set}_i$. An element is an *isomorphism of groups*. It is a bijection that respects the product, as in @def:grp-isomorphism.

::: corollary cor:sipr-groups (Isomorphic groups are equal) {lean="none: the statement needs univalence, which contradicts the proof irrelevant equality of Lean; Mathlib has MulEquiv for isomorphisms of groups; no tie in math3-lean yet"}
For groups $G, G' : \mathrm{Group}_{\mathcal{U}_i}$ there is an equivalence
$$ (G = G') \simeq (G \cong G'), $$
and it sends $\mathrm{refl}_G$ to the identity of the carrier. The proof uses the univalence axiom for $\mathcal{U}_i$.
:::

::: proof
The plan: make $\mathrm{Grp}$ a standard notion of structure over $\mathsf{Set}_i$, apply @cor:sipr-principle-sets, and drop the condition on $f^{-1}$.

Step 1. For $\alpha = (m, e, i, l) : \mathrm{Grp}(X)$, $\beta = (m', e', i', l') : \mathrm{Grp}(Y)$ and $f : X \to Y$, let $H_{\alpha\beta}(f)$ be the type $\prod_{x, y} f(m(x, y)) = m'(f(x), f(y))$. It is a product of path types in the set $Y$, so it is a proposition by part 4 of @thm:ntyp-closure, with function extensionality for $\mathcal{U}_i$. The identity map respects the product, and a composite of maps that respect products does too, by $\mathrm{ap}$ and concatenation.

Step 2. The standard condition. Let $\alpha, \beta : \mathrm{Grp}(X)$ with $H_{\alpha\beta}(\mathrm{id}_X)$, that is, $m(x, y) = m'(x, y)$ for all $x, y$. Function extensionality, used twice, gives $m = m'$. With $m = m'$, the units agree:
$$ e = m'(e, e') = m(e, e') = e', $$
by the right unit law of $e'$ and the left unit law of $e$. The inverses agree at each $x$:
$$ i(x) = m(i(x), m(x, i'(x))) = m(m(i(x), x), i'(x)) = m(e, i'(x)) = i'(x), $$
by the laws of $e = e'$, associativity and the laws of $i$. Function extensionality gives $i = i'$. The laws are a proposition, so @prop:ntyp-subtype-paths and @thm:pths-sigma-paths give $\alpha = \beta$. So $(\mathrm{Grp}, H)$ is a standard notion of structure, and $\mathsf{Str}_{(\mathrm{Grp}, H)}(\mathsf{Set}_i)$ has the objects $\mathrm{Group}_{\mathcal{U}_i}$.

Step 3. By @cor:sipr-principle-sets, with the axiom for $\mathcal{U}_i$,
$$ (G = G') \simeq \sum_{f : X \cong Y} H_{\alpha\beta}(f) \times H_{\beta\alpha}(f^{-1}). $$
If $f$ respects the product, then so does $f^{-1}$:
$$ f^{-1}(m'(a, b)) = f^{-1}(m'(f(f^{-1} a), f(f^{-1} b))) = f^{-1}(f(m(f^{-1} a, f^{-1} b))) = m(f^{-1} a, f^{-1} b). $$
So $H_{\alpha\beta}(f) \times H_{\beta\alpha}(f^{-1})$ and $H_{\alpha\beta}(f)$ are propositions with maps both ways. By @lem:ntyp-logical-equivalence and part 1 of @thm:eqvt-total the right side is equivalent to $G \cong G'$. Each step keeps $f$, so $\mathrm{refl}_G$ goes to the identity.
:::

The corollary keeps the promise of @ex:ntyp-groups. Its proof did not use the condition on $f^{-1}$ in a real way: for groups it is automatic. Three consequences are worth stating.

1. *Transfer.* Let $Q : \mathrm{Group}_{\mathcal{U}_i} \to \mathcal{U}$ be any family, for instance "$G$ is abelian" or "$G$ has an element of order 4". An isomorphism $\varphi : G \cong G'$ gives a path $p : G = G'$, and $\mathrm{transport}^Q(p, -) : Q(G) \to Q(G')$ is an equivalence. No proof by hand that $Q$ respects isomorphisms is needed.
2. *Loops.* For $G' := G$ the corollary gives $(G = G) \simeq \mathrm{Aut}(G)$, the automorphisms of $G$. This equivalence is $\mathrm{idtoiso}$ of the precategory of groups, by Step 4 of the proof of @thm:sipr-principle. Concatenation of loops corresponds to composition in the opposite order, by part 1 of @lem:sipr-idtoiso-laws.
3. *The opening.* The tables $T_1$ and $T_2$ of @fig:sipr-tables are equal as groups along the isomorphism $0 \mapsto 1$, $1 \mapsto i$, $2 \mapsto -1$, $3 \mapsto -i$, and along one more. These are the two elements of $T_1 = T_2$, since $\mathrm{Aut}(\mathbb{Z}/4)$ has two elements (@prop:hom-aut-cyclic, with $U(4) = \{1, 3\}$).

## Other structures

The same pattern gives many more univalent categories. In each case we name $P$ and $H$ and say where the standard condition comes from.

::: example ex:sipr-more-structures (Magmas, monoids, posets and spaces)
1. *Magmas.* A **magma** is a set $X$ with a binary operation, an element of $P(X) := X \to X \to X$. Let $H(f)$ say that $f$ respects the operation. The standard condition is function extensionality, used twice. As for groups, $f^{-1}$ respects the operation when $f$ does. So two magmas are equal exactly when they are isomorphic.
2. *Monoids.* $P(X)$ consists of an operation, a unit and the laws of a monoid, and $H(f)$ says that $f$ respects the operation and the unit. The proof for groups works without the inverse.
3. *Posets.* $P(X)$ consists of a relation $\le$ with values in the propositions of $\mathcal{U}_i$ and the three laws of a partial order (@def:partial-order). Let $H(f)$ be $\prod_{x, y} (x \le y) \to (f(x) \le' f(y))$. If $H_{\alpha\beta}(\mathrm{id})$ and $H_{\beta\alpha}(\mathrm{id})$ hold, then $x \le y$ and $x \le' y$ are propositions with maps both ways. Propositional extensionality (@prop:ntyp-prop-extensionality) gives a path $(x \le y) = (x \le' y)$ in $\mathrm{hProp}_{\mathcal{U}_i}$ for all $x, y$. This type lies in $\mathcal{U}_{i+1}$, so function extensionality for $\mathcal{U}_{i+1}$ gives $\le \, = \, \le'$. The laws are propositions. So the condition uses the univalence axioms for $\mathcal{U}_i$ and $\mathcal{U}_{i+1}$. The type $P(X)$ lies in $\mathcal{U}_{i+1}$, and it is a set by @thm:ntyp-type-of-types and @thm:ntyp-closure.
4. *Topological spaces.* $P(X)$ consists of a map $(X \to \mathrm{hProp}_{\mathcal{U}_i}) \to \mathrm{hProp}_{\mathcal{U}_i}$ that says which subsets are open. The open subsets are closed under finite intersections and under unions of families indexed by types of $\mathcal{U}_i$. So $P(X)$ lies in $\mathcal{U}_{i+1}$. Let $H(f)$ say that $f$ is continuous: the preimage of an open set is open. Here $H_{\alpha\beta}(\mathrm{id})$ says that every $\beta$-open set is $\alpha$-open, and both directions give $\alpha = \beta$ by propositional and function extensionality. As for posets, this uses the univalence axioms for $\mathcal{U}_i$ and $\mathcal{U}_{i+1}$.
:::

For posets and spaces the condition on $f^{-1}$ is not automatic. On the set $\mathbf{2}$, the identity is monotone from the discrete order, with $0 \le 0$ and $1 \le 1$ only, to the order with $0 \le 1$. Its inverse is not monotone. In the same way, a continuous bijection need not be a homeomorphism. So a path of posets is an order isomorphism in both directions, and a path of spaces is a homeomorphism, not a continuous bijection.

## Two counts

The corollary turns the classification of structures up to isomorphism into a statement about paths. Two small cases show it.

::: example ex:sipr-magmas-two (Magmas with two elements)
A magma on $\mathbf{2}$ is a table of four entries in $\mathbf{2}$, so there are $2^4 = 16$ of them. Two of them are isomorphic exactly when the exchange $\sigma$ carries one to the other, that is, when $m'(\sigma x, \sigma y) = \sigma(m(x, y))$ for all $x, y$. A table fixed by $\sigma$ is given by its two entries $m(0, 0)$ and $m(0, 1)$, since $m(1, 1) = \sigma(m(0, 0))$ and $m(1, 0) = \sigma(m(0, 1))$. So 4 tables are fixed, and the other 12 fall into pairs. There are $4 + 6 = 10$ classes, as Burnside's lemma also gives: $(16 + 4)/2 = 10$ (@thm:act-burnside). By @ex:sipr-more-structures, these are 10 magmas up to paths. Each of the 4 fixed tables has two loops, and each of the other 6 classes has one. So the sum of $1/|\mathrm{Aut}|$ over the classes is $4 \cdot \tfrac12 + 6 = 8 = 16/2$.
:::

::: example ex:sipr-order-four (Groups of order 4)
Let $\mathrm{Group}_4 := \sum_{G : \mathrm{Group}_{\mathcal{U}_0}} \| X_G \simeq \mathrm{Fin}(4) \|$, where $X_G$ is the carrier of $G$. We claim:

1. for each $G : \mathrm{Group}_4$, merely $G = \mathbb{Z}/4$ or $G = V_4$;
2. $\mathbb{Z}/4 = V_4$ has no element, even merely;
3. $(\mathbb{Z}/4 = \mathbb{Z}/4)$ has 2 elements and $(V_4 = V_4)$ has 6.

Here $\mathbb{Z}/4$ and $V_4$ stand for these groups on $\mathrm{Fin}(4)$, with $|\mathrm{id}|$ as the second component. By @prop:ntyp-subtype-paths, paths in $\mathrm{Group}_4$ are paths in $\mathrm{Group}_{\mathcal{U}_0}$. The proof uses the univalence axiom for $\mathcal{U}_0$.

Part 1 is a proposition, so by @cor:trnc-recursion we may assume an equivalence $X_G \simeq \mathrm{Fin}(4)$. Then equality in $X_G$ is decidable, and we may test the four elements. By @cor:cos-order-divides each element has order 1, 2 or 4. If some $g$ has order 4, then $e, g, g^2, g^3$ are the four elements, and $g^k \mapsto k$ is an isomorphism $G \cong \mathbb{Z}/4$. If not, then $x^2 = e$ for all $x$. Let $a \ne b$ be two elements other than $e$. Then $ab \ne e$, since $b \ne a^{-1} = a$, and $ab \ne a$, $ab \ne b$ by cancellation. So $ab$ is the fourth element $c$. In the same way $ba = c$, and the whole table is that of $V_4$. In both cases @cor:sipr-groups turns the isomorphism into a path. For part 2 we need a map $\| \mathbb{Z}/4 = V_4 \| \to \mathbf{0}$, and by @cor:trnc-recursion a map on paths is enough. A path would give an isomorphism, which preserves the orders of elements (@prop:grp-isomorphism-invariants), but $\mathbb{Z}/4$ has an element of order 4 and $V_4$ does not. Part 3 follows from the loops in the list after @cor:sipr-groups: $\mathrm{Aut}(\mathbb{Z}/4)$ has 2 elements, and $\mathrm{Aut}(V_4)$ is a copy of $S_3$ (@ex:hom-automorphisms).
:::

The *components* of a type $A$ are the elements of its $0$-truncation $\lVert A \rVert_0$ (@def:trnc-n). The type $\mathrm{Group}_4$ has two of them, $\lvert \mathbb{Z}/4 \rvert_0$ and $\lvert V_4 \rvert_0$. Each $z : \lVert \mathrm{Group}_4 \rVert_0$ is merely equal to one of the two, by induction on $z$ into this family of propositions and by part 1 with $\mathrm{ap}_{\lvert \cdot \rvert_0}$. The two differ. The type $\mathrm{hProp}_{\mathcal{U}_1}$ is a set by @thm:ntyp-type-of-types, with the univalence axiom for $\mathcal{U}_1$. So the induction rule of @def:trnc-n gives a map $c : \lVert \mathrm{Group}_4 \rVert_0 \to \mathrm{hProp}_{\mathcal{U}_1}$ with $c(\lvert G \rvert_0) \equiv \lVert G = \mathbb{Z}/4 \rVert$. A path $\lvert \mathbb{Z}/4 \rvert_0 = \lvert V_4 \rvert_0$ would give $c(\lvert \mathbb{Z}/4 \rvert_0) = c(\lvert V_4 \rvert_0)$, and transport would carry $\lvert \mathrm{refl} \rvert$ to an element of $\lVert V_4 = \mathbb{Z}/4 \rVert$, against part 2. By part 3 the type $\mathrm{Group}_4$ is not a set. It is a 1-type, by @prop:sipr-objects-level and @prop:ntyp-subtype-paths. @fig:sipr-order-four draws the result.

::: figure fig:sipr-order-four {fig=f11-sipr-order-four width=0.8}
The type of groups of order 4 as a 1-type. It has two components, one around $\mathbb{Z}/4$ and one around $V_4$. Each loop drawn at a point is a path from the group to itself other than $\mathrm{refl}$: one at $\mathbb{Z}/4$ and five at $V_4$.
:::

The count of group tables on a fixed set comes out of the same numbers. The group $S_4$ of permutations of $\mathrm{Fin}(4)$ acts on the set of group structures on $\mathrm{Fin}(4)$, by moving the names. The stabilizer of a table is its automorphism group. By the orbit-stabilizer theorem (@thm:act-orbit-stabilizer) there are $24/2 = 12$ cyclic tables and $24/6 = 4$ Klein tables, 16 in all. The Go package `examples/F11/structures` lists all 16 tables and sorts them into the two classes. A finite model of this kind shows the example; it proves no theorem. With a given equivalence $X_G \simeq \mathrm{Fin}(4)$ in place of a mere one, the type becomes the set of these 16 tables (@exr:sipr-given-equivalence).

::: check chk:sipr-algebra

1. In Step 2 of the proof of @cor:sipr-groups, which direction of the standard condition was used?
2. Give a family $Q$ over $\mathrm{Group}_{\mathcal{U}_0}$ with $Q(\mathbb{Z}/4)$ inhabited and $Q(V_4)$ empty.
3. On $\mathbf{2}$, which of the three partial orders are isomorphic, and how many loops does each have in the type of posets?
:::
