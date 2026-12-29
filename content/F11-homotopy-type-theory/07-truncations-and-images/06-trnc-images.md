---
title: The image
---

In set theory a map $f : A \to B$ factors through its image: first a surjection onto the image, then the inclusion of the image into $B$. This section does the same at each level $n$. Every map is an $n$-connected map followed by an $n$-truncated map, and the factorization is unique: the type of all such factorizations is contractible.

## Images and surjections

::: definition def:trnc-image (Image and surjection) {lean="none: Mathlib's Set.range is a subset with a Prop membership, so the n-image for n above -1 has no counterpart there"}
Let $n \ge -2$, $A : \mathcal{U}_i$, $B : \mathcal{U}_j$ and $f : A \to B$.

1. The **n-image** of $f$ is the type
$$ \mathrm{im}_n(f) := \sum_{b : B} \lVert \mathrm{fib}_f(b) \rVert_n, $$
a type of $\mathcal{U}_{\max(i, j)}$. It comes with $h_f : A \to \mathrm{im}_n(f)$, $h_f(a) := (f(a), \lvert (a, \mathrm{refl}_{f(a)}) \rvert_n)$, and $g_f := \mathrm{pr}_1 : \mathrm{im}_n(f) \to B$. The image of $f$ is $\mathrm{im}(f) := \mathrm{im}_{-1}(f)$.
2. The map $f$ is a **surjective map of types**, or a surjection, if it has an element of
$$ \prod_{b : B} \lVert \mathrm{fib}_f(b) \rVert. $$
:::

We have $g_f \circ h_f \equiv f$ by a judgement. In words, $f$ is surjective if for each $b : B$ there merely is an $a : A$ with $f(a) = b$. The $a$ is not data. A proposition with an element is contractible, so $f$ is surjective exactly when it is $(-1)$-connected. An element of $\mathrm{im}(f)$ is a $b : B$ with a proof that $b$ is merely in the image, and a proof of a proposition adds no structure. So $\mathrm{im}(f)$ is a subtype of $B$ in the sense of @def:ntyp-subtype.

The two maps have the right kinds. For the proof we need one more fact on connected maps.

::: lemma lem:trnc-connected-to-ntype (Connected maps into an n-type) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so the truncation at levels above 0 has no counterpart there"}
Let $n \ge -2$, let $T, Y : \mathcal{U}_k$ with $Y$ an $n$-type, and let $e : \lVert T \rVert_n \to Y$. Then $e \circ \lvert \cdot \rvert_n$ is $n$-connected exactly when $e$ is an equivalence. The proof uses function extensionality for $\mathcal{U}_k$.
:::

::: proof
For $n = -2$ both sides hold: every map is $(-2)$-connected, and $e$ is a map between contractible types. Let $n \ge -1$ and $u := e \circ \lvert \cdot \rvert_n$.

Let $e$ be an equivalence. Let $P$ be a family of $n$-types over $Y$. The map $s \mapsto s \circ e$ is an equivalence by @cor:uafe-precompose, and $s' \mapsto s' \circ \lvert \cdot \rvert_n$ is an equivalence by @prop:trnc-universal. Their composite $s \mapsto s \circ u$ is an equivalence. Its inverse gives the section and the homotopy of part 2 of @thm:trnc-connected-induction, so $u$ is $n$-connected.

Let $u$ be $n$-connected. Put $P(y) := \mathrm{fib}_e(y)$. It is a family of $n$-types by part 3 of @thm:ntyp-closure, since $\lVert T \rVert_n$ and the path types of $Y$ are $n$-types. We have $(\lvert t \rvert_n, \mathrm{refl}) : P(u(t))$, since $e(\lvert t \rvert_n) \equiv u(t)$. Part 1 of @thm:trnc-connected-induction gives $s : \prod_{y} P(y)$ and a homotopy $K : s \circ u \sim \lambda t.\, (\lvert t \rvert_n, \mathrm{refl})$. Put $g(y) := \mathrm{pr}_1(s(y))$. Then $\mathrm{pr}_2(s(y)) : e(g(y)) = y$, a homotopy $e \circ g \sim \mathrm{id}_Y$. For $g(e(z)) = z$ use induction into paths. At $z \equiv \lvert t \rvert_n$ the path $\mathrm{ap}_{\mathrm{pr}_1}(K(t))$ goes from $g(u(t))$ to $\lvert t \rvert_n$. So $g$ is an inverse with two homotopies.
:::

::: lemma lem:trnc-image-parts (The two parts of the image) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so the n-image for n above -1 has no counterpart there"}
Let $n \ge -2$ and $f : A \to B$. Then $g_f$ is $n$-truncated, and $h_f$ is $n$-connected. The proof uses no axiom.
:::

::: proof
The fiber of $g_f = \mathrm{pr}_1$ over $b$ is equivalent to $\lVert \mathrm{fib}_f(b) \rVert_n$ by @prop:eqvt-fibre-projection, and this is an $n$-type. Part 2 of @thm:ntyp-closure gives the first claim.

For the second claim, let $\beta : A \simeq \sum_{b} \mathrm{fib}_f(b)$, $\beta(a) := (f(a), (a, \mathrm{refl}))$, be the equivalence of @prop:eqvt-total-fibres. Let $\varphi_b := \lvert \cdot \rvert_n : \mathrm{fib}_f(b) \to \lVert \mathrm{fib}_f(b) \rVert_n$. Then $h_f \equiv \mathrm{tot}(\varphi) \circ \beta$. By Σ-induction a point of $\mathrm{im}_n(f)$ is a pair $(b, v)$, and
$$ \mathrm{fib}_{h_f}((b, v)) \simeq \mathrm{fib}_{\mathrm{tot}(\varphi)}((b, v)) \simeq \mathrm{fib}_{\varphi_b}(v). $$
The first equivalence is part 1 of @prop:eqvt-type-formers, applied to $\beta$ with its half adjoint data from @thm:eqvt-adjointify. The second is @lem:eqvt-fibres-agree. The last fiber is $n$-connected by @lem:trnc-unit-connected, and part 3 of @lem:trnc-functor carries this along the equivalences.
:::

## Uniqueness of the factorization

::: theorem thm:trnc-image-factorization (The image factorization) {lean="none: univalence is false in Lean, and the uniqueness is a statement about paths in a universe"}
Let $n \ge -2$, $A : \mathcal{U}_i$, $B : \mathcal{U}_j$ and $f : A \to B$, and let $k \ge \max(i, j)$. The type
$$ \mathrm{Fact}_n(f) := \sum_{X : \mathcal{U}_k} \ \sum_{h : A \to X} \ \sum_{g : X \to B} \mathrm{isConn}_n(h) \times \mathrm{isTrunc}_n(g) \times (g \circ h \sim f) $$
is contractible. Here $\mathrm{isConn}_n(h)$ and $\mathrm{isTrunc}_n(g)$ say that all fibers of $h$ are $n$-connected and all fibers of $g$ are $n$-types. The tuple $(\mathrm{im}_n(f), h_f, g_f, \ldots, \lambda a.\, \mathrm{refl})$ is an element, so it is a center. The proof uses the univalence axioms for $\mathcal{U}_k$ and $\mathcal{U}_{k+1}$.
:::

The tuple of the theorem is an element by @lem:trnc-image-parts, since $\mathrm{im}_n(f)$ lies in $\mathcal{U}_{\max(i, j)}$ and so in $\mathcal{U}_k$. The proof follows a plan of four steps.

1. Replace the pair $(X, g)$ with $g$ $n$-truncated by a family $Q$ of $n$-types over $B$.
2. Replace the pair $(h, H)$ by a section $d : \prod_{a : A} Q(f(a))$.
3. Show that $h$ is $n$-connected exactly when the maps $e_b : \lVert \mathrm{fib}_f(b) \rVert_n \to Q(b)$ that $d$ gives are equivalences.
4. Show that the remaining type $\prod_{b} \sum_{Y} (\lVert \mathrm{fib}_f(b) \rVert_n \simeq Y)$ is contractible.

::: proof
Each step replaces the type by an equivalent type, and a type that is equivalent to a contractible type is contractible, by part 2 of @thm:ntyp-closure. Two tools recur. First, if $\psi : D' \to D$ is an equivalence, then $\sum_{y : D} C(y) \simeq \sum_{x : D'} C(\psi(x))$, by part 1 of @prop:eqvt-type-formers with @thm:eqvt-adjointify. Second, two propositions with maps both ways are equivalent (@lem:ntyp-logical-equivalence). We may also reorder the components of a Σ-type, by Σ-induction. Write $F_b := \lVert \mathrm{fib}_f(b) \rVert_n$.

Step 1. Reorder $\mathrm{Fact}_n(f)$ as $\sum_{(X, g)} C(X, g)$ with
$$ C(X, g) := \mathrm{isTrunc}_n(g) \times \sum_{h : A \to X} \ (g \circ h \sim f) \times \mathrm{isConn}_n(h). $$
The map $\psi(Q) := (\sum_{b : B} Q(b), \mathrm{pr}_1)$ is an equivalence $(B \to \mathcal{U}_k) \to \sum_{X : \mathcal{U}_k} (X \to B)$ by @thm:uafe-families-maps, with the axioms for $\mathcal{U}_k$ and $\mathcal{U}_{k+1}$. The first tool gives $\mathrm{Fact}_n(f) \simeq \sum_{Q} C(\psi(Q))$. In $C(\psi(Q))$ the first factor is $\mathrm{isTrunc}_n(\mathrm{pr}_1)$. The fibers of $\mathrm{pr}_1$ are equivalent to the $Q(b)$ by @prop:eqvt-fibre-projection. So this factor is equivalent to $\prod_b \mathrm{isTrunc}_n(Q(b))$, by the second tool.

Step 2. Fix $Q$ with $t : \prod_b \mathrm{isTrunc}_n(Q(b))$. For $d : \prod_{a} Q(f(a))$ put $h_d(a) := (f(a), d(a))$. Then $\mathrm{pr}_1 \circ h_d \equiv f$, with the homotopy $\lambda a.\, \mathrm{refl}$. The map $d \mapsto (h_d, \lambda a.\, \mathrm{refl})$ is an equivalence
$$ \prod_{a : A} Q(f(a)) \simeq \sum_{h : A \to \sum_b Q(b)} (\mathrm{pr}_1 \circ h \sim f). $$
Indeed, by @prop:uafe-choice the right side is $\prod_a \mathrm{fib}_{\mathrm{pr}_1}(f(a))$, and @prop:eqvt-fibre-projection with @cor:uafe-pi-fibrewise identifies this with the left side. The map $v \mapsto ((f(a), v), \mathrm{refl})$ of @prop:eqvt-fibre-projection makes the composite the stated map. The first tool gives
$$ \mathrm{Fact}_n(f) \simeq \sum_{Q : B \to \mathcal{U}_k} \ \sum_{t} \ \sum_{d : \prod_a Q(f(a))} \mathrm{isConn}_n(h_d). $$

Step 3. Fix $Q$ and $t$.

First let $n = -2$. Then $F_b \equiv \mathbf{1}$, and $t$ says that each $Q(b)$ is contractible. So $\prod_a Q(f(a))$ is contractible, by @thm:uafe-weak-funext. For each $d$ the type $\mathrm{isConn}_{-2}(h_d)$ is a proposition with an element, so it is contractible. By part 3 of @thm:ntyp-closure, $\sum_d \mathrm{isConn}_{-2}(h_d)$ is contractible. On the other side, $\mathbf{1} \to Q(b)$ is contractible by part 4 of @thm:ntyp-closure. For each $e : \mathbf{1} \to Q(b)$ the type $\mathrm{biinv}(e)$ is a proposition, by part 2 of @thm:uafe-equivalence-property. It has an element, since a map between contractible types is an equivalence. So $F_b \simeq Q(b)$ is contractible for each $b$, and so is $\prod_b (F_b \simeq Q(b))$. Two contractible types are equivalent, and this gives the display at the end of this step.

From now on let $n \ge -1$, and fix $d$. Define $e_b : F_b \to Q(b)$ by induction into the $n$-type $Q(b)$, with $e_b(\lvert (a, p) \rvert_n) \equiv \mathrm{transport}^Q(p, d(a))$. Put $\varphi_b := e_b \circ \lvert \cdot \rvert_n : \mathrm{fib}_f(b) \to Q(b)$. With $\beta$ as in the proof of @lem:trnc-image-parts,
$$ \mathrm{tot}(\varphi)(\beta(a)) \equiv (f(a), \mathrm{transport}^Q(\mathrm{refl}, d(a))) \equiv h_d(a). $$
As in that proof, $\mathrm{fib}_{h_d}((b, v)) \simeq \mathrm{fib}_{\varphi_b}(v)$. So $h_d$ is $n$-connected exactly when each $\varphi_b$ is. By @lem:trnc-connected-to-ntype this holds exactly when each $e_b$ is an equivalence. Both $\mathrm{isConn}_n(h_d)$ and $\prod_b \mathrm{biinv}(e_b)$ are propositions, by @thm:ntyp-closure, part 2 of @thm:uafe-equivalence-property and @prop:ntyp-prop-characterization. So the second tool gives $\mathrm{isConn}_n(h_d) \simeq \prod_b \mathrm{biinv}(e_b)$.

Next, $d \mapsto e$ is an equivalence $\prod_a Q(f(a)) \simeq \prod_b (F_b \to Q(b))$. Its inverse sends $e$ to $\lambda a.\, e_{f(a)}(\lvert (a, \mathrm{refl}) \rvert_n)$. One composite is $\lambda a.\, \mathrm{transport}^Q(\mathrm{refl}, d(a)) \equiv d$. For the other, a path between the two values at $w : F_b$ comes from induction into paths, to $w \equiv \lvert (a, p) \rvert_n$, and based path induction on $p$ with $b$ free. Function extensionality ends the proof. With the first tool and @prop:uafe-choice we get
$$ \mathrm{Fact}_n(f) \simeq \sum_{Q} \ \sum_{t} \ \prod_{b : B} (F_b \simeq Q(b)). $$

Step 4. Two uses of @prop:uafe-choice move the product outside:
$$ \mathrm{Fact}_n(f) \simeq \prod_{b : B} \ \sum_{Y : \mathcal{U}_k} \mathrm{isTrunc}_n(Y) \times (F_b \simeq Y). $$
Fix $b$. If $F_b \simeq Y$, then $Y$ is an $n$-type by part 2 of @thm:ntyp-closure, so $\mathrm{isTrunc}_n(Y)$ is a proposition with an element, and it is contractible. So the projection that forgets $\mathrm{isTrunc}_n(Y)$ has contractible fibers, by @prop:eqvt-fibre-projection, and it is an equivalence by part 2 of @thm:eqvt-contractible-fibres. Now $\sum_{Y : \mathcal{U}_k} (F_b \simeq Y)$ is contractible by @lem:uafe-equivalences-contractible, with the axiom for $\mathcal{U}_k$, since $F_b : \mathcal{U}_k$. The product over $b$ of contractible types is contractible by @thm:uafe-weak-funext.
:::

So the image factorization is the only one, up to paths. If $f = g \circ h$ with $h$ $n$-connected and $g$ $n$-truncated, then the middle type $X$ is equal to $\mathrm{im}_n(f)$, by a path that carries $h$ to $h_f$ and $g$ to $g_f$. For each $k \ge \max(i, j)$ the center has the same middle type $\mathrm{im}_n(f)$, which lies in $\mathcal{U}_{\max(i, j)}$.

## Two consequences

::: corollary cor:trnc-surjective-embedding (A surjective embedding is an equivalence) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so the proof by fibers and truncation has no content there"}
Let $n \ge -2$ and $f : A \to B$.

1. If $f$ is $n$-connected and $n$-truncated, then $f$ is an equivalence.
2. If $f$ is a surjection and an embedding, then $f$ is an equivalence.
:::

::: proof
Part 1. Let $b : B$. The fiber $\mathrm{fib}_f(b)$ is an $n$-type, so $\lvert \cdot \rvert_n : \mathrm{fib}_f(b) \simeq \lVert \mathrm{fib}_f(b) \rVert_n$ by @cor:trnc-of-ntype. The right side is contractible, so the fiber is contractible. Part 2 of @thm:eqvt-contractible-fibres gives the claim.

Part 2. Each fiber $\mathrm{fib}_f(b)$ of the embedding $f$ is a proposition, by @cor:ntyp-embedding-fibres. Surjectivity gives an element of $\lVert \mathrm{fib}_f(b) \rVert$. @cor:trnc-recursion, applied to the identity of the proposition $\mathrm{fib}_f(b)$, takes it to an element of $\mathrm{fib}_f(b)$. A proposition with an element is contractible, and part 2 of @thm:eqvt-contractible-fibres ends the proof.
:::

In part 2 the data come out of $\lVert \mathrm{fib}_f(b) \rVert$ only because $\mathrm{fib}_f(b)$ is a proposition. For a surjection that is not an embedding, such as $\mathbf{2} \to \mathbf{1}$, the truncation gives no element of a fiber with a named first component.

::: example ex:trnc-image-fin (The image of a map Fin 6 → Fin 4)
Let $f : \mathrm{Fin}(6) \to \mathrm{Fin}(4)$ have the values $0, 2, 0, 3, 2, 0$ at $0, 1, 2, 3, 4, 5$. By @thm:pths-coproduct, each path type between two elements of $\mathrm{Fin}(4)$ is empty or contractible. So $\mathrm{fib}_f(0)$ has the three elements $(0, \mathrm{refl})$, $(2, \mathrm{refl})$ and $(5, \mathrm{refl})$ up to paths, $\mathrm{fib}_f(2)$ has two and $\mathrm{fib}_f(3)$ has one. The fiber $\mathrm{fib}_f(1)$ is empty: a case split on the six elements of $\mathrm{Fin}(6)$ gives a map $\mathrm{fib}_f(1) \to \mathbf{0}$.

1. The image. The type $\lVert \mathrm{fib}_f(b) \rVert$ is contractible for $b = 0, 2, 3$, since it is a proposition with an element. For $b = 1$ it is empty, by @cor:trnc-recursion. So $\mathrm{im}(f)$ has three points, one over each of $0, 2, 3$. The map $h_f$ is a surjection onto it, and $g_f$ is an embedding into $\mathrm{Fin}(4)$.
2. The $0$-image. Each fiber is a set by part 3 of @thm:ntyp-closure, since $\mathrm{Fin}(6)$ is a set by @thm:ntyp-hedberg. So $\lVert \mathrm{fib}_f(b) \rVert_0 \simeq \mathrm{fib}_f(b)$, and $\mathrm{im}_0(f) \simeq \sum_b \mathrm{fib}_f(b) \simeq \mathrm{Fin}(6)$ by @prop:eqvt-total-fibres. The factorization is $f$ after the identity, up to equivalence. This holds for every map between sets: it is already $0$-truncated.

@fig:trnc-factorization shows both factorizations. This finite computation shows what the image is for this map. It says nothing about maps between types that are not sets, where the fibers carry paths.
:::

::: figure fig:trnc-factorization {fig=f11-trnc-factorization width=0.9}
The map $f : \mathrm{Fin}(6) \to \mathrm{Fin}(4)$ with the values $0, 2, 0, 3, 2, 0$. In the top row it factors through $\mathrm{im}(f)$, with three points: a surjection $h_f$, then an embedding $g_f$. In the bottom row it factors through $\mathrm{im}_0(f)$, with six points: the identity, then $f$, up to the equivalence $\mathrm{im}_0(f) \simeq \mathrm{Fin}(6)$.
:::

::: check chk:trnc-images

1. Is the map $\mathbf{2} \to \mathbf{1}$ a surjection? Is it an embedding?
2. What are $\mathrm{im}_{-2}(f)$ and $h_f$ for a map $f : A \to B$? Why is $g_f$ $(-2)$-truncated exactly when it is an equivalence?
3. In step 4 of the proof of @thm:trnc-image-factorization, why is $\mathrm{isTrunc}_n(Y)$ contractible once $F_b \simeq Y$?
:::
