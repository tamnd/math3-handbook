---
title: The type of n-types, and n-truncated maps
---

The types of one level form a type of their own, a subtype of the universe. Its paths are equivalences, by univalence, so its level is one more than the level of its elements. Then we pass from types to maps: a map has level $n$ when its fibers have level $n$.

## Equivalences between n-types

::: lemma lem:ntyp-equiv-level (The type of equivalences) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $n \ge -1$, let $A : \mathcal{U}_i$ be a type and $B : \mathcal{U}_j$ an $n$-type. Then $A \simeq B$ is an $n$-type. The proof uses the axiom for $\mathcal{U}_{\max(i, j)}$.
:::

::: proof
By definition $A \simeq B \equiv \sum_{f : A \to B} \mathrm{biinv}(f)$. The base $A \to B$ is an $n$-type by part 4 of @thm:ntyp-closure, for the constant family $B$. Each fiber $\mathrm{biinv}(f)$ is contractible once it has an element, by part 2 of @thm:uafe-equivalence-property, so it is a proposition by @prop:ntyp-prop-characterization. Since $n \ge -1$, a proposition is an $n$-type, by @prop:ntyp-cumulative. Part 3 of @thm:ntyp-closure finishes the proof.
:::

The bound $n \ge -1$ is needed. The type $\mathbf{1}$ is a $(-2)$-type, but $\mathbf{0} \simeq \mathbf{1}$ is not contractible: an equivalence has an inverse map $\mathbf{1} \to \mathbf{0}$, and its value at $\star$ would be an element of $\mathbf{0}$. The proof breaks at the fibers. Each $\mathrm{biinv}(f)$ is a proposition, but a proposition need not be contractible.

## The type of n-types

For a universe $\mathcal{U}_i$ and $n \ge -2$ put
$$ \mathcal{U}_i^{\le n} := \sum_{X : \mathcal{U}_i} \mathrm{isTrunc}_n(X). $$
It is a type of $\mathcal{U}_{i+1}$ and not of $\mathcal{U}_i$, since its base is $\mathcal{U}_i : \mathcal{U}_{i+1}$. By part 5 of @thm:ntyp-closure each $\mathrm{isTrunc}_n(X)$ is a proposition, so $\mathcal{U}_i^{\le n}$ is a subtype of $\mathcal{U}_i$ in the sense of @def:ntyp-subtype. The type $\mathrm{hProp}_{\mathcal{U}_i}$ of @sec:ntyp-propositions is equivalent to $\mathcal{U}_i^{\le -1}$, by @thm:eqvt-total over the same base, since $\mathrm{isProp}(X) \simeq \mathrm{isTrunc}_{-1}(X)$ for each $X$.

::: theorem thm:ntyp-type-of-types (The type of n-types) {lean="none: univalence is false in Lean, so the statement in Lean is empty"}
For each $n \ge -2$ the type $\mathcal{U}_i^{\le n}$ is an $(n + 1)$-type. For $(X, u), (Y, v) : \mathcal{U}_i^{\le n}$ there is an equivalence
$$ \bigl((X, u) = (Y, v)\bigr) \simeq (X \simeq Y). $$
For $n = -2$ the type $\mathcal{U}_i^{\le -2}$ is even contractible. The proof uses the axiom for $\mathcal{U}_i$.
:::

::: proof
The map $\mathrm{ap}_{\mathrm{pr}_1}$ is an equivalence from $(X, u) = (Y, v)$ to $X = Y$, by @prop:ntyp-subtype-paths. The axiom for $\mathcal{U}_i$ makes $\mathrm{idtoeqv}$ an equivalence from $X = Y$ to $X \simeq Y$. Their composite is the equivalence in the statement (@prop:eqvt-two-of-three).

Let $n \ge -1$. Then $X \simeq Y$ is an $n$-type by @lem:ntyp-equiv-level, since $Y$ is an $n$-type. By part 2 of @thm:ntyp-closure each path type of $\mathcal{U}_i^{\le n}$ is an $n$-type, so $\mathcal{U}_i^{\le n}$ is an $(n + 1)$-type.

Let $n = -2$, so $X$ and $Y$ are contractible, with centers $c$, $d$ and contractions $K$, $L$. Then $X \simeq Y$ has an element: the constant maps $\lambda x.\, d$ and $\lambda y.\, c$ are inverse to each other, with the homotopies $K$ and $L$, and part 2 of @lem:eqvt-biinv-inverse gives $\mathrm{biinv}$. The type $Y$ is also a $(-1)$-type, so $X \simeq Y$ is a proposition by @lem:ntyp-equiv-level with $n = -1$. A proposition with an element is contractible. So all path types of $\mathcal{U}_i^{\le -2}$ are contractible, and it is a $(-1)$-type. It has the element $(\mathbf{1}, (\star, k))$, where $k$ is the contraction of $\mathbf{1}$ by $\mathbf{1}$-induction. A proposition with an element is contractible.
:::

For $n = -1$ the theorem says that $\mathrm{hProp}_{\mathcal{U}_i}$ is a set (@exr:ntyp-prop-type-set). For $n = 0$ it says that the sets of $\mathcal{U}_i$ form a $1$-type. They do not form a set: the paths from $\mathbf{2}$ to itself in $\mathcal{U}_0^{\le 0}$ correspond to $\mathbf{2} \simeq \mathbf{2}$, which has two different elements (@exr:ntyp-sets-groupoid).

::: example ex:ntyp-groups (The type of groups is a 1-type)
For a type $X$ define the group structures on $X$ as
$$ \mathrm{Grp}(X) := \sum_{m : X \to X \to X} \ \sum_{e : X} \ \sum_{i : X \to X} \mathrm{Laws}(m, e, i), $$
where $\mathrm{Laws}(m, e, i)$ is the product of the path types $m(m(x, y), z) = m(x, m(y, z))$, $m(e, x) = x$, $m(x, e) = x$, $m(i(x), x) = e$ and $m(x, i(x)) = e$, each under $\prod$ over its variables in $X$. Put
$$ \mathrm{Group}_{\mathcal{U}_i} := \sum_{(X, u) : \mathcal{U}_i^{\le 0}} \mathrm{Grp}(X). $$
We show that it is a $1$-type. Let $X$ be a set. Each path type in $X$ is a proposition, so $\mathrm{Laws}(m, e, i)$ is a proposition by part 4 of @thm:ntyp-closure. The types $X \to X \to X$, $X$ and $X \to X$ are sets by part 4. So $\mathrm{Grp}(X)$ is a set by part 3 and by @prop:ntyp-cumulative for the laws. The base $\mathcal{U}_i^{\le 0}$ is a $1$-type by @thm:ntyp-type-of-types, and each fiber is a set, hence a $1$-type. Part 3 of @thm:ntyp-closure shows that $\mathrm{Group}_{\mathcal{U}_i}$ is a $1$-type, a type of $\mathcal{U}_{i+1}$.

The carrier must be a set. For a general $X : \mathcal{U}_i$ the laws are paths with their own paths, so $\mathrm{Laws}(m, e, i)$ need not be a proposition. Two proofs of associativity can then be different, and a "group" would carry this choice as data.
:::

The paths in $\mathrm{Group}_{\mathcal{U}_i}$ are the isomorphisms of groups. This is a case of the structure identity principle of Chapter 11. Coquand and Danielsson proved such a statement for a large class of algebraic structures on sets, among them monoids [@coquanddanielsson2013].

## Maps of level n

::: definition def:ntyp-truncated-map (n-truncated maps) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $n \ge -2$. A map $f : A \to B$ is an **n-truncated map** if each fiber $\mathrm{fib}_f(b)$ is an $n$-type.
:::

The $(-2)$-truncated maps are the contractible maps, so they are the equivalences, by @thm:eqvt-contractible-fibres. A type $A$ is an $n$-type exactly when the map $A \to \mathbf{1}$ is $n$-truncated, since its fiber over $\star$ is equivalent to $A$. The next result moves the level of a map down by one, through $\mathrm{ap}_f$.

::: proposition prop:ntyp-truncated-maps (Truncated maps by ap) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $n \ge -1$ and $f : A \to B$. Then $f$ is $n$-truncated exactly when each map $\mathrm{ap}_f : (x = y) \to (f(x) = f(y))$ is $(n - 1)$-truncated. Here $n - 1$ is the level $m$ with $m + 1 \equiv n$.
:::

The statement needs $n \ge -1$, since $\mathbb{N}_{-2}$ has no level below $-2$. For $n = -1$ it says that the $(-1)$-truncated maps are the maps for which each $\mathrm{ap}_f$ is an equivalence, that is, the embeddings of @def:ntyp-embedding. The proof rests on two equivalences between path types in fibers.

::: proof
Write $n = m + 1$. Let $x, y : A$ and $r : f(x) = f(y)$. We use two facts.

(i) $\mathrm{fib}_{\mathrm{ap}_f}(r) \simeq \bigl((x, r) = (y, \mathrm{refl}_{f(y)})\bigr)$, where the right side is a path type in $\mathrm{fib}_f(f(y))$.

(ii) For $b : B$, $r : f(x) = b$ and $s : f(y) = b$ there is an equivalence $\bigl((x, r) = (y, s)\bigr) \simeq \bigl((x, r \bullet s^{-1}) = (y, \mathrm{refl}_{f(y)})\bigr)$, from a path type in $\mathrm{fib}_f(b)$ to a path type in $\mathrm{fib}_f(f(y))$.

Proof of (i). By @thm:pths-sigma-paths the right side is equivalent to
$$ \sum_{\gamma : x = y} \bigl(\mathrm{transport}^{P}(\gamma, r) = \mathrm{refl}_{f(y)}\bigr), \qquad P(z) := \bigl(f(z) = f(y)\bigr). $$
The left side is $\sum_{\gamma : x = y} (\mathrm{ap}_f(\gamma) = r)$. By @thm:eqvt-total it is enough to give, for each $\gamma$, an equivalence between $\mathrm{transport}^{P}(\gamma, r) = \mathrm{refl}_{f(y)}$ and $\mathrm{ap}_f(\gamma) = r$. We prove this for all $y$, $\gamma : x = y$ and $r : f(x) = f(y)$, by based path induction on $\gamma$. For $\gamma \equiv \mathrm{refl}_x$ we need an equivalence from $r = \mathrm{refl}_{f(x)}$ to $\mathrm{refl}_{f(x)} = r$, since transport along $\mathrm{refl}$ and $\mathrm{ap}_f(\mathrm{refl}_x)$ compute. Path inversion is such an equivalence: it is its own inverse up to the law $(e^{-1})^{-1} = e$ of @thm:idty-groupoid.

Proof of (ii). We prove it for all $b$, $s : f(y) = b$ and $r : f(x) = b$, by based path induction on $s$, with base point $f(y)$. For $s \equiv \mathrm{refl}_{f(y)}$ we have $r \bullet \mathrm{refl}^{-1} \equiv r \bullet \mathrm{refl} \equiv r$, so both sides are the same type, and the identity is the equivalence.

Now let $f$ be $n$-truncated, and fix $r : f(x) = f(y)$. By (i) the fiber $\mathrm{fib}_{\mathrm{ap}_f}(r)$ is equivalent to a path type of the $(m + 1)$-type $\mathrm{fib}_f(f(y))$, so it is an $m$-type by part 2 of @thm:ntyp-closure. So $\mathrm{ap}_f$ is $m$-truncated.

Conversely, let each $\mathrm{ap}_f$ be $m$-truncated, and let $(x, r), (y, s) : \mathrm{fib}_f(b)$. By (ii) and (i), the type $(x, r) = (y, s)$ is equivalent to $\mathrm{fib}_{\mathrm{ap}_f}(r \bullet s^{-1})$, which is an $m$-type. So $\mathrm{fib}_f(b)$ is an $(m + 1)$-type, and $f$ is $n$-truncated.
:::

No step uses function extensionality or univalence. Composites of $n$-truncated maps are $n$-truncated (@exr:ntyp-truncated-compose).

::: check chk:ntyp-universe

1. Which universe contains $\mathcal{U}_0^{\le 1}$, and which level does the theorem give it?
2. Why is $\mathbf{1} \simeq \mathbf{1}$ contractible, while $\mathbf{0} \simeq \mathbf{1}$ is empty?
3. Use @prop:ntyp-truncated-maps to show that every embedding is a $(-1)$-truncated map.
:::
