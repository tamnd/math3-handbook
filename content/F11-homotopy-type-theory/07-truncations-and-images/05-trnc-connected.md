---
title: Connected types and maps
---

A type is an $n$-type when it has no information above level $n$. A connected type is the opposite: it has no information at level $n$ and below. This section defines connected types and maps, proves their induction principle, and computes the first examples.

## Definitions and conventions

::: definition def:trnc-connected (Connected types and maps) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so connectedness at levels above -1 has no counterpart there"}
Let $n \ge -2$.

1. A type $A$ is an **n-connected type** if $\lVert A \rVert_n$ is contractible. We write $\mathrm{isConn}_n(A) := \mathrm{isContr}(\lVert A \rVert_n)$.
2. A map $f : A \to B$ is an **n-connected map** if $\mathrm{fib}_f(b)$ is an $n$-connected type for each $b : B$.

We also say that $A$ is $n$-connected and that $f$ is $n$-connected.
:::

The type $\mathrm{isConn}_n(A)$ is a proposition by part 5 of @thm:ntyp-closure, and so is the type $\prod_{b : B} \mathrm{isConn}_n(\mathrm{fib}_f(b))$ by part 4. Both use function extensionality. Here are the low cases.

1. Every type and every map is $(-2)$-connected, since $\lVert A \rVert_{-2} \equiv \mathbf{1}$ is contractible.
2. A type $A$ is $(-1)$-connected exactly when $\lVert A \rVert$ has an element. Indeed a proposition with an element is contractible, by @prop:ntyp-prop-characterization. So the $(-1)$-connected types are the merely inhabited types.
3. A type $A$ is $n$-connected exactly when the map $A \to \mathbf{1}$ is $n$-connected. The fiber over $\star$ is $\sum_{a : A} (\star = \star)$, and it is equivalent to $A$ since $\star = \star$ is contractible. Part 3 of @lem:trnc-functor carries the equivalence to the truncations.

Our indexing of connected maps differs by one from a common indexing in classical homotopy theory [@hottbook2013, Section 7.5]. For types the two agree. The table compares them. The last row is the theorem of Freudenthal [@hottbook2013, Section 8.6], which Chapter 10 proves and compares with its classical form.

| Object | This volume | Classical indexing |
| --- | --- | --- |
| a type with $\lVert A \rVert_n$ contractible | $n$-connected | $n$-connected |
| a map whose fibers are $n$-connected | $n$-connected | $(n+1)$-connected |
| a surjection | $(-1)$-connected | $0$-connected |
| the map $\mathbf{1} \to A$ at a point, for $A$ $n$-connected | $(n-1)$-connected | $n$-connected |
| the map $X \to \Omega \Sigma X$, for $X$ $n$-connected and $n \ge 0$ | $2n$-connected | $(2n+1)$-connected |

## The induction principle

A family of $n$-types over $B$ cannot see the difference between $B$ and $A$ along an $n$-connected map. @fig:trnc-connected shows the idea: each fiber is connected, so a section over $A$ has one value on each fiber.

::: figure fig:trnc-connected {fig=f11-trnc-connected width=0.85}
On the left, a $0$-connected map $f : A \to B$. Each fiber $\mathrm{fib}_f(b)$ is one connected piece, so a family of sets over $B$ has the same sections over $A$ and over $B$. On the right, a map whose fiber over $b'$ has two pieces. It is not $0$-connected, and a section over $A$ can take two values on the fiber.
:::

::: theorem thm:trnc-connected-induction (Induction along a connected map) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so the families of n-types for n above 0 have no counterpart there"}
Let $n \ge -2$, $A, B : \mathcal{U}_i$ and $f : A \to B$. For a family $P$ over $B$ write $\mathrm{pre}_f(s) := s \circ f$, a map $\prod_{b : B} P(b) \to \prod_{a : A} P(f(a))$.

1. If $f$ is $n$-connected, then for each universe $\mathcal{U}_j$ and each family $P : B \to \mathcal{U}_j$ of $n$-types, the map $\mathrm{pre}_f$ is an equivalence. This direction uses function extensionality for $\mathcal{U}_{\max(i, j)}$.
2. Suppose that for each family $P : B \to \mathcal{U}_i$ of $n$-types and each $d : \prod_{a : A} P(f(a))$ there are $s : \prod_{b : B} P(b)$ and a homotopy $s \circ f \sim d$. Then $f$ is $n$-connected. This direction uses no axiom.
:::

::: proof
We use two facts with function extensionality. First, a family of equivalences $e_b : X(b) \simeq Y(b)$ gives an equivalence $\prod_b X(b) \simeq \prod_b Y(b)$, by @cor:uafe-pi-fibrewise. Second, let $C$ be a contractible type with center $c$. Then $x \mapsto \lambda w.\, x$ is an equivalence $X \simeq (C \to X)$ with the inverse $g \mapsto g(c)$. One composite is $\mathrm{id}_X$ by a judgement. For the other, $g(c) = g(w)$ by $\mathrm{ap}_g$ of a path $c = w$, and function extensionality gives $\lambda w.\, g(c) = g$.

Part 1. Let $P$ be a family of $n$-types. We give a chain of equivalences, from the left to the right:
$$ \begin{aligned} \prod_{b : B} P(b) &\simeq \prod_{b : B} \bigl(\lVert \mathrm{fib}_f(b) \rVert_n \to P(b)\bigr) \simeq \prod_{b : B} \bigl(\mathrm{fib}_f(b) \to P(b)\bigr) \\ &\simeq \prod_{b : B} \prod_{a : A} \prod_{p : f(a) = b} P(b) \simeq \prod_{a : A} \prod_{b : B} \prod_{p : f(a) = b} P(b) \simeq \prod_{a : A} P(f(a)). \end{aligned} $$

1. The first map is $s \mapsto \lambda b.\, \lambda w.\, s(b)$. It is an equivalence by the second fact at each $b$ and the first fact, since each $\lVert \mathrm{fib}_f(b) \rVert_n$ is contractible.
2. The second map is precomposition with $\lvert \cdot \rvert_n$ at each $b$. It is an equivalence by part 2 of @prop:trnc-universal, since $P(b)$ is an $n$-type, and the first fact.
3. The third map is currying at each $b$, by part 4 of @cor:uafe-universal-dependent and the first fact.
4. The fourth map exchanges the two arguments. It is its own inverse, by a judgement.
5. The fifth map sends $t$ to $\lambda a.\, t(a, f(a), \mathrm{refl}_{f(a)})$. Its inverse sends $u$ to the function that is defined by based path induction on $p$, with the value $u(a)$ at $p \equiv \mathrm{refl}_{f(a)}$. One composite is $\mathrm{id}$ by the computation rule. For the other, the two functions agree at $(b, p) \equiv (f(a), \mathrm{refl})$, so based path induction gives a homotopy, and function extensionality gives a path.

Follow $s$ through the chain. It goes to $\lambda b.\, \lambda w.\, s(b)$, then to $\lambda b.\, \lambda (a, p).\, s(b)$, then to $\lambda a.\, \lambda b.\, \lambda p.\, s(b)$, and then to $\lambda a.\, s(f(a))$. So the composite of the chain is $\mathrm{pre}_f$ by a judgement, and $\mathrm{pre}_f$ is an equivalence by @prop:eqvt-two-of-three.

Part 2. If $n = -2$, every map is $(-2)$-connected. Let $n \ge -1$. Put $P(b) := \lVert \mathrm{fib}_f(b) \rVert_n$, a family of $n$-types in $\mathcal{U}_i$, and $d(a) := \lvert (a, \mathrm{refl}_{f(a)}) \rvert_n$. The hypothesis gives $s$ and $H : s \circ f \sim d$. We show that $s(b)$ is a center of $P(b)$, that is
$$ \prod_{b : B} \prod_{w : \lVert \mathrm{fib}_f(b) \rVert_n} s(b) = w. $$
The type $s(b) = w$ is a path type in an $n$-type, so it is an $n$-type. Induction on $w$ reduces the claim to $w \equiv \lvert (a, p) \rvert_n$ with $a : A$ and $p : f(a) = b$. Now fix $a$ and use based path induction on $p$, with $b$ free. It reduces the claim to $b \equiv f(a)$ and $p \equiv \mathrm{refl}$. There we need $s(f(a)) = \lvert (a, \mathrm{refl}) \rvert_n$, and $H(a)$ is this path.
:::

The hypothesis of part 2 asks less than the conclusion of part 1. It asks only for families in $\mathcal{U}_i$, and only for a section with a homotopy. So three conditions are logically equivalent: $f$ is $n$-connected; $\mathrm{pre}_f$ is an equivalence for all families of $n$-types; $\mathrm{pre}_f$ has a section with a homotopy for all families of $n$-types in $\mathcal{U}_i$. In part 2 the variable $b$ must stay free in the path induction, as in the proof of @thm:trnc-paths.

The case $B := \mathbf{1}$ gives a test for connected types.

::: corollary cor:trnc-connected-constant (Connected types by constant maps) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so n-types for n above 0 have no counterpart there"}
Let $n \ge -2$ and $A : \mathcal{U}_i$. If $A$ is $n$-connected, then for each $n$-type $Y : \mathcal{U}_j$ the map $\mathrm{const} : Y \to (A \to Y)$, $y \mapsto \lambda a.\, y$, is an equivalence. Conversely, if $\mathrm{const}$ is an equivalence for each $n$-type $Y : \mathcal{U}_i$, then $A$ is $n$-connected. The first part uses function extensionality for $\mathcal{U}_{\max(i, j)}$.
:::

::: proof
By the low case 3 above, $A$ is $n$-connected exactly when $t : A \to \mathbf{1}$ is. Apply part 1 of @thm:trnc-connected-induction to $t$ and the constant family $Y$ over $\mathbf{1}$. The map $\mathrm{pre}_t : (\mathbf{1} \to Y) \to (A \to Y)$ is an equivalence. Its composite with the equivalence $y \mapsto \lambda w.\, y$ from $Y$ to $\mathbf{1} \to Y$, the second fact in the proof of @thm:trnc-connected-induction with $C := \mathbf{1}$, is $\mathrm{const}$. Conversely, let $P$ be a family of $n$-types over $\mathbf{1}$ in $\mathcal{U}_i$ and $d : A \to P(\star)$. Put $y := \mathrm{const}^{-1}(d)$. There is a path $\mathrm{const}(y) = d$, and $\mathrm{happly}$ of it gives $y = d(a)$ for each $a$. Define $s : \prod_{t : \mathbf{1}} P(t)$ by induction on $\mathbf{1}$ with $s(\star) := y$. Part 2 of @thm:trnc-connected-induction gives the claim.
:::

For example, a $0$-connected type $A$ and a set $Y$ give $(A \to Y) \simeq Y$. Every map from $A$ into a set is constant, and @exr:trnc-constant-maps proves this without the theorem.

The induction principle also shows what a connected map does to the truncations.

::: corollary cor:trnc-connected-truncation (A connected map on truncations) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so the truncation at levels above 0 has no counterpart there"}
Let $n \ge -2$, $A, B : \mathcal{U}_i$, and let $f : A \to B$ be $n$-connected. Then $\lVert f \rVert_n : \lVert A \rVert_n \to \lVert B \rVert_n$ is an equivalence. The proof uses function extensionality for $\mathcal{U}_i$.
:::

::: proof
For $n = -2$ the map goes from $\mathbf{1}$ to $\mathbf{1}$, so it is an equivalence. Let $n \ge -1$. Part 1 of @thm:trnc-connected-induction, for the constant family $\lVert A \rVert_n$ over $B$, gives $s : B \to \lVert A \rVert_n$ with $K : \prod_{a : A} s(f(a)) = \lvert a \rvert_n$. Induction gives $r : \lVert B \rVert_n \to \lVert A \rVert_n$ with $r(\lvert b \rvert_n) \equiv s(b)$.

For $r(\lVert f \rVert_n(z)) = z$ use induction into paths. At $z \equiv \lvert a \rvert_n$ the left side is $s(f(a))$ by judgements, and $K(a)$ is the path.

For $\lVert f \rVert_n(r(z)) = z$, induction into paths reduces the claim to $C(b) := (\lVert f \rVert_n(s(b)) = \lvert b \rvert_n)$ for $b : B$. Each $C(b)$ is a path type of an $n$-type, so an $n$-type. By part 1 of @thm:trnc-connected-induction it is enough to give an element of $C(f(a))$ for each $a : A$. The path $\mathrm{ap}_{\lVert f \rVert_n}(K(a))$ goes from $\lVert f \rVert_n(s(f(a)))$ to $\lVert f \rVert_n(\lvert a \rvert_n) \equiv \lvert f(a) \rvert_n$, so it is one. Part 2 of @lem:eqvt-biinv-inverse gives the claim.
:::

The converse is false: @exr:trnc-base-point has a map that is an equivalence on $\lVert \cdot \rVert_0$ and is not $0$-connected.

## Three facts on connected maps

::: lemma lem:trnc-unit-connected (The unit is connected) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so the truncation at levels above 0 has no counterpart there"}
Let $n \ge -2$ and $A : \mathcal{U}_i$. The map $\lvert \cdot \rvert_n : A \to \lVert A \rVert_n$ is $n$-connected. The proof uses no axiom.
:::

::: proof
For $n = -2$ every map is $(-2)$-connected. Let $n \ge -1$. We check the hypothesis of part 2 of @thm:trnc-connected-induction. Let $P$ be a family of $n$-types over $\lVert A \rVert_n$ and $d : \prod_{a} P(\lvert a \rvert_n)$. Then $s := \mathrm{ind}_n(P, \sigma, d)$ has $s(\lvert a \rvert_n) \equiv d(a)$, and $a \mapsto \mathrm{refl}$ is the homotopy.
:::

::: lemma lem:trnc-connected-lower (Lower connectedness) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so the truncation at levels above 0 has no counterpart there"}
Let $-2 \le m \le n$. Every $n$-connected type is $m$-connected, and every $n$-connected map is $m$-connected. The proof uses no axiom.
:::

::: proof
Let $A$ be $n$-connected, so $\lVert A \rVert_n \simeq \mathbf{1}$. Then
$$ \lVert A \rVert_m \simeq \bigl\lVert \lVert A \rVert_n \bigr\rVert_m \simeq \lVert \mathbf{1} \rVert_m \simeq \mathbf{1}, $$
by @lem:trnc-twice, part 3 of @lem:trnc-functor, and @cor:trnc-of-ntype, since $\mathbf{1}$ is contractible and so an $m$-type. A type that is equivalent to $\mathbf{1}$ is contractible, by part 2 of @thm:ntyp-closure. For maps apply this to each fiber.
:::

::: proposition prop:trnc-point-connected (Connectedness from a point) {lean="none: univalence is false in Lean, and the proof needs thm:trnc-paths"}
Let $n \ge -1$, $A : \mathcal{U}_i$ and $a : A$, and let $\hat a : \mathbf{1} \to A$ be the map with value $a$. Then $A$ is $n$-connected exactly when $\hat a$ is $(n-1)$-connected. The proof uses the univalence axioms for $\mathcal{U}_i$ and $\mathcal{U}_{i+1}$.
:::

::: proof
For $x : A$ the fiber $\mathrm{fib}_{\hat a}(x) \equiv \sum_{t : \mathbf{1}} (a = x)$ is equivalent to $a = x$, by $(\star, p) \mapsto p$ and induction on $\mathbf{1}$. By part 3 of @lem:trnc-functor, $\hat a$ is $(n-1)$-connected exactly when $\lVert a = x \rVert_{n-1}$ is contractible for each $x : A$. By @thm:trnc-paths at level $n - 1 \ge -2$,
$$ \bigl(\lvert a \rvert_n = \lvert x \rvert_n\bigr) \simeq \lVert a = x \rVert_{n-1}. $$

1. Let $A$ be $n$-connected. Then $\lVert A \rVert_n$ is contractible, so it is a $(-1)$-type by @prop:ntyp-cumulative, and its path types are contractible by @def:ntyp-n-type. So $\lvert a \rvert_n = \lvert x \rvert_n$ is contractible. By the equivalence, so is $\lVert a = x \rVert_{n-1}$.
2. Let each $\lVert a = x \rVert_{n-1}$ be contractible. We show that $\lvert a \rvert_n$ is a center of $\lVert A \rVert_n$. Induction into paths reduces $\lvert a \rvert_n = z$ to $z \equiv \lvert x \rvert_n$. There the equivalence gives a path from the center of $\lVert a = x \rVert_{n-1}$.
:::

The bound $n \ge -1$ is needed because the map has level $n - 1$, and the lowest level is $-2$. The point $a$ plays two roles. It defines the map $\hat a$, and in step 2 it gives the center $\lvert a \rvert_n$. For $n \ge -1$ an $n$-connected type is merely inhabited, by @lem:trnc-connected-lower, but a mere element cannot define $\hat a$. At $n = -1$ the claim says that $A$ is merely inhabited exactly when $\hat a$ is $(-2)$-connected. Both sides hold, since $\lvert a \rvert$ is an element of $\lVert A \rVert$.

## The circle

::: example ex:trnc-circle-truncations (The circle is 0-connected and not 1-connected)
First, $\lVert S^1 \rVert_0$ is contractible, with center $\lvert \mathrm{base} \rvert_0$. Induction into paths reduces the claim $\lvert \mathrm{base} \rvert_0 = z$ to $z \equiv \lvert x \rvert_0$ with $x : S^1$. The family $x \mapsto (\lvert \mathrm{base} \rvert_0 = \lvert x \rvert_0)$ is a family of propositions, since $\lVert S^1 \rVert_0$ is a set. Apply circle induction (@def:hits-circle). At $\mathrm{base}$ take $\mathrm{refl}$. Over $\mathrm{loop}$ we need a path between two elements of a proposition, and one exists.

Second, $\lVert S^1 \rVert_1$ is not contractible. Suppose it is. Then $\lvert \mathrm{base} \rvert_1 = \lvert \mathrm{base} \rvert_1$ is contractible, as in step 1 of the proof of @prop:trnc-point-connected. By @thm:trnc-paths at $n = 0$ the set $\lVert \mathrm{base} = \mathrm{base} \rVert_0$ is contractible, so $\lvert \mathrm{loop} \rvert_0 = \lvert \mathrm{refl} \rvert_0$. By @thm:trnc-paths at $n = -1$ this gives an element of $\lVert \mathrm{loop} = \mathrm{refl} \rVert$. But @prop:hits-loop-nontrivial gives $(\mathrm{loop} = \mathrm{refl}) \to \mathbf{0}$, and @cor:trnc-recursion extends it to $\lVert \mathrm{loop} = \mathrm{refl} \rVert \to \mathbf{0}$. So we get an element of $\mathbf{0}$.

So $S^1$ is $0$-connected and not $1$-connected. The second part uses univalence, through @thm:trnc-paths and @prop:hits-loop-nontrivial.
:::

::: check chk:trnc-connected

1. Is the map $\mathbf{0} \to \mathbf{1}$ $(-1)$-connected? Is it $(-2)$-connected?
2. Why is part 1 of @thm:trnc-connected-induction false for a family $P$ that is not a family of $n$-types? Take $f := \lvert \cdot \rvert : \mathbf{2} \to \lVert \mathbf{2} \rVert$ and $P(z) := \mathbf{2}$.
3. In the table of conventions, what is the classical name of a map whose fibers are $1$-connected?
:::
