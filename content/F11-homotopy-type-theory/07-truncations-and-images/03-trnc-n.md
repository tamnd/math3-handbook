---
title: n-truncation
---

The propositional truncation makes a type a proposition. The $n$-truncation makes a type an $n$-type, and it keeps as much of the type as an $n$-type can hold. This section states its rules, proves its universal property, and computes the truncation of maps, of $\Sigma$-types and of sums.

## The rules

::: definition def:trnc-n (n-truncation) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so the truncation at a level above 0 and the induction into families of n-types have no counterpart there"}
Let $A : \mathcal{U}_i$ and let $n \ge -1$ be a level. The **n-truncation** of $A$ is a type $\lVert A \rVert_n$ with these rules.

1. Formation: $\lVert A \rVert_n$ is a type of $\mathcal{U}_i$.
2. Constructors: a point $\lvert a \rvert_n : \lVert A \rVert_n$ for each $a : A$, and an element $\tau^n_A : \mathrm{isTrunc}_n(\lVert A \rVert_n)$.
3. Induction: let $P : \lVert A \rVert_n \to \mathcal{U}_j$, for any universe $\mathcal{U}_j$, with $\sigma : \prod_{z : \lVert A \rVert_n} \mathrm{isTrunc}_n(P(z))$, and let $d : \prod_{a : A} P(\lvert a \rvert_n)$. Then there is a function $\mathrm{ind}_n(P, \sigma, d) : \prod_{z : \lVert A \rVert_n} P(z)$.
4. Computation: $\mathrm{ind}_n(P, \sigma, d)(\lvert a \rvert_n) \equiv d(a)$ for each $a : A$, by a judgment.

For $n = -2$ we define $\lVert A \rVert_{-2} := \mathbf{1}$ and $\lvert a \rvert_{-2} := \star$.
:::

At $n = -1$ these are the rules of @def:trnc-propositional, with $\lVert A \rVert := \lVert A \rVert_{-1}$ and $\tau_A := \tau^{-1}_A$. The level $n$ is a fixed numeral in the rules. So the rules form a scheme: one copy for each level $n \ge -1$ and each universe $\mathcal{U}_i$. A result "for all $n \ge -2$" about $\lVert A \rVert_n$ is a scheme in the same way, one result for each $n$. Each proof below says whether it starts at $n = -2$ or at $n = -1$.

The case $n = -2$ is a definition and not a rule. It fits the pattern: $\mathbf{1}$ is a $(-2)$-type, and a family of $(-2)$-types over $\mathbf{1}$ has exactly one section up to paths. As for $n = -1$, we cite the constructions of $\lVert A \rVert_n$ from other rules without proof [@hottbook2013, Section 7.3], [@rijke2017].

Most proofs below use the induction rule for a family of path types. We record the reason once. Let $n \ge -1$ and let $X$ be an $n$-type. For $x, y : X$ the type $x = y$ is an $(n-1)$-type by @def:ntyp-n-type, and so an $n$-type by @prop:ntyp-cumulative. So if $s, t : \prod_{z : \lVert A \rVert_n} P(z)$ for a family $P$ of $n$-types, then the family $z \mapsto (s(z) = t(z))$ is again a family of $n$-types. To build a homotopy $s \sim t$, it is enough to give a path $s(\lvert a \rvert_n) = t(\lvert a \rvert_n)$ for each $a : A$. We call this induction into paths.

## The universal property

::: proposition prop:trnc-universal (Maps out of a truncation) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so the universal property at levels above 0 has no counterpart there"}
Let $n \ge -2$ and $A : \mathcal{U}_i$.

1. Let $P : \lVert A \rVert_n \to \mathcal{U}_j$ be a family of $n$-types. Then the map
$$ \Bigl(\prod_{z : \lVert A \rVert_n} P(z)\Bigr) \to \prod_{a : A} P(\lvert a \rvert_n), \qquad s \mapsto s \circ \lvert \cdot \rvert_n, $$
is an equivalence.
2. Let $B : \mathcal{U}_j$ be an $n$-type. Then $s \mapsto s \circ \lvert \cdot \rvert_n$ is an equivalence $(\lVert A \rVert_n \to B) \simeq (A \to B)$.

The proof uses function extensionality for $\mathcal{U}_{\max(i, j)}$ (@thm:uafe-funext).
:::

::: proof
Part 2 is part 1 for the constant family $P(z) := B$. We prove part 1 and start at $n = -2$.

Case $n = -2$. Then $\lVert A \rVert_{-2} \equiv \mathbf{1}$, and $P(\star)$ is contractible. Both $\prod_{z : \mathbf{1}} P(z)$ and $\prod_{a : A} P(\star)$ are contractible, by part 4 of @thm:ntyp-closure at level $-2$, which uses function extensionality. A map $g$ between contractible types $X$ and $Y$ is an equivalence. Let $c$ be the center of $X$. The constant map at $c$ is an inverse, and the two homotopies exist since any two points of a contractible type are equal. Part 2 of @lem:eqvt-biinv-inverse gives the equivalence.

Case $n \ge -1$. Let $\sigma$ be the given proof that each $P(z)$ is an $n$-type, and put $E(d) := \mathrm{ind}_n(P, \sigma, d)$. We give two homotopies.

1. For $d : \prod_{a : A} P(\lvert a \rvert_n)$, the computation rule gives $E(d)(\lvert a \rvert_n) \equiv d(a)$ for each $a$. So $E(d) \circ \lvert \cdot \rvert_n \equiv d$, and $\mathrm{refl}_d$ is a path between them.
2. Let $s : \prod_{z} P(z)$. Then $E(s \circ \lvert \cdot \rvert_n)$ and $s$ are two sections of $P$. By induction into paths, a homotopy between them needs a path at each $\lvert a \rvert_n$. Both sides are $s(\lvert a \rvert_n)$ by the computation rule, and we take $\mathrm{refl}$. Function extensionality turns the homotopy into a path $E(s \circ \lvert \cdot \rvert_n) = s$.

So $E$ is an inverse with two homotopies for the map $s \mapsto s \circ \lvert \cdot \rvert_n$, and part 2 of @lem:eqvt-biinv-inverse gives the equivalence.
:::

Part 2 says that $\lVert A \rVert_n$ is the best approximation of $A$ by an $n$-type. Each map from $A$ to an $n$-type passes through $\lvert \cdot \rvert_n$ in exactly one way, up to paths. The function extensionality is used only to turn the homotopy of step 2 into a path. The two maps of part 2 exist without it.

## Maps, n-types, Σ-types and sums

A map $f : A \to B$ gives a map of truncations.

::: lemma lem:trnc-functor (Truncation of maps) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so the truncation at levels above 0 has no counterpart there"}
Let $n \ge -2$, $A : \mathcal{U}_i$, $B : \mathcal{U}_j$ and $f : A \to B$. There is a map $\lVert f \rVert_n : \lVert A \rVert_n \to \lVert B \rVert_n$ with $\lVert f \rVert_n(\lvert a \rvert_n) \equiv \lvert f(a) \rvert_n$, and these facts hold.

1. $\lVert \mathrm{id}_A \rVert_n \sim \mathrm{id}$, and $\lVert g \circ f \rVert_n \sim \lVert g \rVert_n \circ \lVert f \rVert_n$ for $g : B \to C$.
2. A homotopy $f \sim f'$ gives a homotopy $\lVert f \rVert_n \sim \lVert f' \rVert_n$.
3. If $f$ is an equivalence, then $\lVert f \rVert_n$ is an equivalence.

The proof uses no axiom.
:::

::: proof
Case $n = -2$. Put $\lVert f \rVert_{-2} := \mathrm{id}_{\mathbf{1}}$. Then $\lVert f \rVert_{-2}(\star) \equiv \star$. Any two maps $\mathbf{1} \to \mathbf{1}$ are homotopic by induction on $\mathbf{1}$, which gives parts 1 and 2, and $\mathrm{id}_{\mathbf{1}}$ is an equivalence.

Case $n \ge -1$. The type $\lVert B \rVert_n$ is an $n$-type by $\tau^n_B$. Define $\lVert f \rVert_n$ by induction for the constant family $\lVert B \rVert_n$ with $d(a) := \lvert f(a) \rvert_n$. The computation rule gives the judgment. For part 1 use induction into paths. At $\lvert a \rvert_n$ both sides compute to $\lvert a \rvert_n$, or both to $\lvert g(f(a)) \rvert_n$, and we take $\mathrm{refl}$. For part 2 let $H : f \sim f'$. At $\lvert a \rvert_n$ we need a path $\lvert f(a) \rvert_n = \lvert f'(a) \rvert_n$, and $\mathrm{ap}_{\lvert \cdot \rvert_n}(H(a))$ is one. For part 3, part 1 of @lem:eqvt-biinv-inverse gives an inverse $g$ with two homotopies. Parts 1 and 2 give $\lVert g \rVert_n \circ \lVert f \rVert_n \sim \lVert g \circ f \rVert_n \sim \lVert \mathrm{id}_A \rVert_n \sim \mathrm{id}$, and in the same way in the other order. Part 2 of @lem:eqvt-biinv-inverse gives the claim.
:::

If $A$ is already an $n$-type, the truncation changes nothing.

::: corollary cor:trnc-of-ntype (Truncation of an n-type) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so the truncation at levels above 0 has no counterpart there"}
Let $n \ge -2$ and let $A : \mathcal{U}_i$ be an $n$-type. Then $\lvert \cdot \rvert_n : A \to \lVert A \rVert_n$ is an equivalence. The proof uses no axiom.
:::

::: proof
For $n = -2$ both $A$ and $\mathbf{1}$ are contractible, and a map between contractible types is an equivalence, as in the proof of @prop:trnc-universal. Let $n \ge -1$. Induction for the constant family $A$ with $d := \mathrm{id}_A$ gives $r : \lVert A \rVert_n \to A$ with $r(\lvert a \rvert_n) \equiv a$. So $r \circ \lvert \cdot \rvert_n \equiv \mathrm{id}_A$. For $\lvert r(z) \rvert_n = z$ use induction into paths: at $z \equiv \lvert a \rvert_n$ both sides are $\lvert a \rvert_n$. Part 2 of @lem:eqvt-biinv-inverse gives the claim.
:::

For example, $\mathbf{2}$ has decidable equality, so it is a set by @thm:ntyp-hedberg, and an $n$-type for each $n \ge 0$ by @prop:ntyp-cumulative. So $\lVert \mathbf{2} \rVert_n \simeq \mathbf{2}$ for $n \ge 0$. But $\lVert \mathbf{2} \rVert_{-1}$ is a proposition with the element $\lvert 0_{\mathbf{2}} \rvert$, so it is contractible by @prop:ntyp-prop-characterization. The truncation at $-1$ forgets the difference between the two points.

The truncation of a $\Sigma$-type can truncate the fibers first.

::: proposition prop:trnc-sigma (Truncation of a Σ-type) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so the truncation at levels above 0 has no counterpart there"}
Let $n \ge -2$, $A : \mathcal{U}_i$ and $P : A \to \mathcal{U}_j$. There is an equivalence
$$ \varphi : \Bigl\lVert \sum_{x : A} P(x) \Bigr\rVert_n \simeq \Bigl\lVert \sum_{x : A} \lVert P(x) \rVert_n \Bigr\rVert_n $$
with $\varphi(\lvert (x, u) \rvert_n) \equiv \lvert (x, \lvert u \rvert_n) \rvert_n$. The proof uses no axiom.
:::

::: proof
For $n = -2$ both sides are $\mathbf{1}$, and $\varphi := \mathrm{id}_{\mathbf{1}}$. Let $n \ge -1$, and write $S := \lVert \sum_{x} P(x) \rVert_n$ and $T := \lVert \sum_{x} \lVert P(x) \rVert_n \rVert_n$. Both are $n$-types by $\tau^n$.

1. The map $\varphi : S \to T$ comes from induction for the constant family $T$, with $d(x, u) := \lvert (x, \lvert u \rvert_n) \rvert_n$.
2. The map $\psi : T \to S$. First define $\psi_0 : \sum_{x} \lVert P(x) \rVert_n \to S$ by induction on pairs. For $x : A$ the map $\psi_0(x, -) : \lVert P(x) \rVert_n \to S$ comes from induction for the constant family $S$, with $u \mapsto \lvert (x, u) \rvert_n$. Then $\psi$ comes from induction for the constant family $S$ with $d := \psi_0$. The computation rules give $\psi(\lvert (x, \lvert u \rvert_n) \rvert_n) \equiv \lvert (x, u) \rvert_n$.
3. $\psi \circ \varphi \sim \mathrm{id}_S$ by induction into paths: at $\lvert (x, u) \rvert_n$ both sides are $\lvert (x, u) \rvert_n$.
4. $\varphi \circ \psi \sim \mathrm{id}_T$ by induction into paths in three steps. Induction on $T$ reduces the claim to points $\lvert w \rvert_n$. Induction on pairs gives $w \equiv (x, v)$. Then induction on $v : \lVert P(x) \rVert_n$, into the paths of the $n$-type $T$, gives $v \equiv \lvert u \rvert_n$. At this point both sides are $\lvert (x, \lvert u \rvert_n) \rvert_n$.

Part 2 of @lem:eqvt-biinv-inverse gives the equivalence.
:::

The same proof, with induction on a sum in place of induction on pairs, gives the result for sums.

::: corollary cor:trnc-sum (Truncation of a sum) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so the truncation at levels above 0 has no counterpart there"}
Let $n \ge -2$, $A : \mathcal{U}_i$ and $B : \mathcal{U}_j$. Then $\lVert A + B \rVert_n \simeq \lVert \lVert A \rVert_n + \lVert B \rVert_n \rVert_n$, by a map that sends $\lvert \mathrm{inl}(a) \rvert_n$ to $\lvert \mathrm{inl}(\lvert a \rvert_n) \rvert_n$ and $\lvert \mathrm{inr}(b) \rvert_n$ to $\lvert \mathrm{inr}(\lvert b \rvert_n) \rvert_n$. The proof uses no axiom.
:::

The outer truncation on the right is necessary at $n = -1$. Take $A := B := \mathbf{1}$. Then $\lVert \mathbf{1} \rVert + \lVert \mathbf{1} \rVert \simeq \mathbf{2}$ by @cor:trnc-of-ntype, and $\mathbf{2}$ is not a proposition. With the outer truncation both sides are $\mathbf{1} \lor \mathbf{1}$, a contractible type. @exr:trnc-product treats products, where no outer truncation is needed.

@fig:trnc-levels shows the truncations of one type at three levels. The type is the sum $X := S^1 + S^2$ of the circle and the sphere of Chapter 6. At level $-1$ one point remains, since $\lVert X \rVert_{-1}$ is a proposition with an element. At level $0$ one point remains for each part. Indeed $\lVert S^1 \rVert_0$ and $\lVert S^2 \rVert_0$ are contractible (@ex:trnc-circle-truncations and @cor:trnc-spheres). So @cor:trnc-sum, part 2 of @prop:eqvt-type-formers and @lem:trnc-functor give $\lVert X \rVert_0 \simeq \lVert \mathbf{1} + \mathbf{1} \rVert_0$. The type $\mathbf{1} + \mathbf{1}$ has decidable equality, so it is a set, and @cor:trnc-of-ntype gives $\lVert X \rVert_0 \simeq \mathbf{1} + \mathbf{1}$. At level $1$ the picture shows what topology predicts: the hole of the circle stays, and the hollow ball is filled. This chapter proves that $\lVert S^2 \rVert_1$ is contractible. It does not prove that $S^1$ is a $1$-type, which is a result of Chapter 8.

::: figure fig:trnc-levels {fig=f11-trnc-levels width=0.9}
The truncations of $X := S^1 + S^2$. On the left is $X$, a circle and a hollow ball. Then come $\lVert X \rVert_1$, where the hole of the circle stays and the ball is filled, $\lVert X \rVert_0$ with two points, and $\lVert X \rVert_{-1}$ with one point.
:::

::: check chk:trnc-n

1. Why does the proof of @prop:trnc-universal need function extensionality for step 2 but not for step 1?
2. What is $\lVert A \rVert_{-2}$ for $A := \mathbf{0}$? Is $\lvert \cdot \rvert_{-2} : \mathbf{0} \to \lVert \mathbf{0} \rVert_{-2}$ an equivalence?
3. By @cor:trnc-sum, $\lVert \mathbf{1} + \mathbf{1} \rVert_{-1} \simeq \lVert \lVert \mathbf{1} \rVert_{-1} + \lVert \mathbf{1} \rVert_{-1} \rVert_{-1}$. Is $\lVert \mathbf{1} \rVert_{-1} + \lVert \mathbf{1} \rVert_{-1}$ without the outer truncation a proposition?
:::
