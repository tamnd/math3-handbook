---
title: Subtypes and embeddings
---

In set theory a subset of $A$ is given by a property of the elements of $A$. In type theory a family $P : A \to \mathcal{U}$ gives the type $\sum_{x : A} P(x)$, and an element of it is a pair $(x, u)$ of an element and a proof. If $P(x)$ can have two different proofs, then $x$ occurs twice in the $\Sigma$-type, and the $\Sigma$-type is not a part of $A$. If each $P(x)$ is a proposition, then the proofs add nothing, and the paths of the $\Sigma$-type are the paths of $A$.

## Paths in a subtype

::: proposition prop:ntyp-subtype-paths (Paths in a subtype) {lean="none: the Lean form is about Eq in Prop, and math3-lean has no tie yet"}
Let $P : A \to \mathcal{U}$ be a family with each $P(x)$ a proposition, and let $(x, u), (y, v) : \sum_{x : A} P(x)$. Then
$$ \mathrm{ap}_{\mathrm{pr}_1} : \bigl((x, u) = (y, v)\bigr) \to (x = y) $$
is an equivalence.
:::

::: proof
Write $S := \sum_{x : A} P(x)$, $w := (x, u)$ and $w' := (y, v)$. By @thm:pths-sigma-paths the map $\mathrm{split}$ is an equivalence from $w = w'$ to
$$ \mathrm{Pair}(w, w') \equiv \sum_{p : x = y} \bigl(\mathrm{transport}^P(p, u) = v\bigr). $$
Let $\pi : \mathrm{Pair}(w, w') \to (x = y)$ be the first projection. By @prop:eqvt-fibre-projection, for the family $p \mapsto (\mathrm{transport}^P(p, u) = v)$ over $x = y$, each fiber $\mathrm{fib}_\pi(p)$ is a retract of $\mathrm{transport}^P(p, u) = v$. This is a path type in the proposition $P(y)$, so it is contractible by @prop:ntyp-prop-characterization. By @prop:eqvt-retract-contractible each fiber of $\pi$ is contractible. Part 2 of @thm:eqvt-contractible-fibres then gives an inverse of $\pi$ with two homotopies, so $\pi$ is an equivalence.

So $\pi \circ \mathrm{split}$ is an equivalence (@prop:eqvt-two-of-three). It remains to give a homotopy $\pi \circ \mathrm{split} \sim \mathrm{ap}_{\mathrm{pr}_1}$, and then @lem:eqvt-homotopic-equivalence finishes the proof. We construct a path $\pi(\mathrm{split}(e)) = \mathrm{ap}_{\mathrm{pr}_1}(e)$ for all $w' : S$ and $e : w = w'$, by based path induction on $e$. For $e \equiv \mathrm{refl}_w$ the left side is $\pi(\mathrm{refl}, \mathrm{refl}) \equiv \mathrm{refl}_x$ and the right side is $\mathrm{refl}_x$, by the rule of $\mathrm{ap}$. So $\mathrm{refl}_{\mathrm{refl}_x}$ is the path.
:::

The proof uses no function extensionality. It uses only that each path type $\mathrm{transport}^P(p, u) = v$ is contractible, and this holds because $P(y)$ is a proposition.

::: definition def:ntyp-subtype (Subtypes) {lean="none: Lean's subtypes take a predicate with values in its own universe of propositions, which is another notion, and math3-lean has no tie yet"}
Let $A$ be a type and $P : A \to \mathcal{U}$ a family with each $P(x)$ a proposition. The type $\sum_{x : A} P(x)$ is the **subtype of a type** $A$ cut out by $P$. We also write $\{x : A \mid P(x)\}$ for it.
:::

The subtype contains, for each $x$ with a proof of $P(x)$, one element up to paths, with all the paths of $A$ between such elements. @fig:ntyp-subtype draws it.

::: figure fig:ntyp-subtype {fig=f11-ntyp-subtype width=0.8}
A subtype of $A$, drawn as a part of $A$. A point $x$ of $A$ belongs to the part when $P(x)$ has an element, and then it has one element up to paths. Two points of the part are joined by the same paths as in $A$, so the map $\mathrm{pr}_1$ keeps every path and adds none.
:::

## Embeddings

The property of $\mathrm{pr}_1$ that @prop:ntyp-subtype-paths proves has a name.

::: definition def:ntyp-embedding (Embeddings) {lean="none: every type of Lean is a set, so this notion reduces there to injective maps, and math3-lean has no tie yet"}
A map $f : A \to B$ is an **embedding of types** if each map $\mathrm{ap}_f : (x = y) \to (f(x) = f(y))$ is an equivalence. We write
$$ \mathrm{isEmb}(f) := \prod_{x, y : A} \mathrm{biinv}\bigl(\mathrm{ap}_f : (x = y) \to (f(x) = f(y))\bigr). $$
The map $f$ is injective if $\mathrm{inj}(f) := \prod_{x, y : A} \bigl(f(x) = f(y)\bigr) \to (x = y)$ has an element.
:::

An embedding is injective: the inverse of $\mathrm{ap}_f$ at $x, y$ is a map from $f(x) = f(y)$ to $x = y$. Every equivalence is an embedding, by @thm:eqvt-ap-equivalence, and the projection of a subtype is an embedding, by @prop:ntyp-subtype-paths. Between sets the two notions agree (@exr:ntyp-embedding-injective). In general, injective says less. It asks for a way back from paths $f(x) = f(y)$ to paths $x = y$, but it does not ask that this way back be inverse to $\mathrm{ap}_f$. The type $B$ may have more paths between $f(x)$ and $f(y)$ than $A$ has between $x$ and $y$.

Here is the smallest example. Let $f : \mathbf{1} \to \mathcal{U}_0$ have the value $\mathbf{2}$. Then $f$ is injective in this exact sense: the type $\prod_{x, y : \mathbf{1}} (f(x) = f(y)) \to (x = y)$ has an element, since any two elements of $\mathbf{1}$ are equal, whatever the given path. But $f$ is not an embedding, by the axiom for $\mathcal{U}_0$. The type $\star = \star$ is contractible, while $\mathbf{2} = \mathbf{2}$ has the two different elements $\mathrm{refl}_{\mathbf{2}}$ and $\mathrm{ua}(\mathrm{exch})$ (@prop:uafe-universe-not-set). If $\mathrm{ap}_f$ were an equivalence, then $\mathbf{2} = \mathbf{2}$ would be equivalent to a proposition and hence a proposition. @fig:ntyp-embedding shows the map, and @exr:ntyp-point-two computes the fibers of $\mathrm{ap}_f$.

::: figure fig:ntyp-embedding {fig=f11-ntyp-embedding width=0.8}
The map $f : \mathbf{1} \to \mathcal{U}_0$ with value $\mathbf{2}$. On points it is injective, since $\mathbf{1}$ has one point. On paths it is not onto: the loop $\mathrm{refl}_\star$ goes to $\mathrm{refl}_{\mathbf{2}}$, and the loop $\mathrm{ua}(\mathrm{exch})$ at $\mathbf{2}$ is not the image of any path. So $\mathrm{ap}_f$ is not an equivalence.
:::

## A proposition about numbers

A $\Sigma$-type holds data. Chapter 7 introduces truncations, which turn a type into a proposition. Until then "there is a $k$ with $Q(k)$" means the $\Sigma$-type $\sum_k Q(k)$, and a proof of it hands over a particular $k$. So we must check by hand whether a statement built from $\Sigma$-types is a proposition. On $\mathbb{N}$ define
$$ m \le n := \sum_{k : \mathbb{N}} (m + k = n), \qquad d \mid n := \sum_{k : \mathbb{N}} (d \cdot k = n). $$
Here $d \cdot k$ is defined by recursion on $k$, with $d \cdot 0 := 0$ and $d \cdot \mathrm{succ}(k) := d \cdot k + d$.

::: example ex:ntyp-prime (Being prime is a proposition)
Define the type of proofs that $n : \mathbb{N}$ is prime by
$$ \mathrm{isPrime}(n) := (2 \le n) \times \prod_{d : \mathbb{N}} \bigl((d \mid n) \to (d = 1) + (d = n)\bigr). $$
We prove that it is a proposition. By the remark after @prop:ntyp-prop-characterization we may assume an element $(h, \varphi)$ of it, so $2 \le n$ holds. Then we show that both factors are propositions, and a product of two propositions is a proposition (@exr:ntyp-product-prop).

The first factor. The type $2 + k = n$ is a proposition for each $k$, since $\mathbb{N}$ is a set (@ex:ntyp-nat-codes). By @prop:ntyp-subtype-paths two elements $(k, p)$ and $(k', p')$ of $2 \le n$ are equal as soon as $k = k'$. From $p$ and $p'$ we get $2 + k = 2 + k'$, and two uses of $(\mathrm{succ}(a) = \mathrm{succ}(b)) \simeq (a = b)$ from @prop:pths-nat-codes give $k = k'$. Addition is defined by recursion on the second argument (@sec:mltt-data), so we first need a path $2 + k = \mathrm{succ}(\mathrm{succ}(k))$. Induction on $k$ gives it, as in @ex:mltt-zero-plus.

The second factor. By @thm:uafe-funext a function into a proposition is determined by its values, so a $\Pi$-type of propositions is a proposition. This applies twice, over $d$ and over $d \mid n$. It remains to show that $(d = 1) + (d = n)$ is a proposition. Each summand is a proposition, since $\mathbb{N}$ is a set. The summands exclude each other: paths $d = 1$ and $d = n$ give $1 = n$, and with $h$ we get $\mathrm{succ}(0) = \mathrm{succ}(\mathrm{succ}(k))$ for some $k$. Then $0 = \mathrm{succ}(k)$, which @prop:pths-nat-codes refutes. A sum of two propositions that exclude each other is a proposition (@exr:ntyp-sum-prop).
:::

Only the second factor needs the assumed element, through $h : 2 \le n$. Without $2 \le n$ the second factor can fail to be a proposition: for $n := 1$ and $d := 1$ the sum $(1 = 1) + (1 = 1)$ has the two different elements $\mathrm{inl}(\mathrm{refl})$ and $\mathrm{inr}(\mathrm{refl})$, by @thm:pths-coproduct.

::: check chk:ntyp-subtypes

1. Let $P(x) := \mathbf{2}$ for all $x : A$. Show that $\mathrm{pr}_1 : A \times \mathbf{2} \to A$ is not an embedding when $A$ has an element.
2. Why is every equivalence an embedding?
3. Which step of @ex:ntyp-prime uses function extensionality?
:::
