---
title: Paths in a truncation
---

What are the paths between two points $\lvert x \rvert_{n+1}$ and $\lvert y \rvert_{n+1}$ of a truncation? The truncation $\lVert A \rVert_{n+1}$ is an $(n+1)$-type, so these paths form an $n$-type. Each path $p : x = y$ in $A$ gives one, namely $\mathrm{ap}_{\lvert \cdot \rvert_{n+1}}(p)$. This section proves that the paths in $\lVert A \rVert_{n+1}$ are exactly the $n$-truncation of the paths in $A$. The proof uses codes, as in @sec:pths-codes, and the codes take values in the type of $n$-types of @thm:ntyp-type-of-types.

## The theorem

::: theorem thm:trnc-paths (Paths in a truncation) {lean="none: univalence is false in Lean, and the proof needs the type of n-types to be an (n+1)-type"}
Let $n \ge -2$, $A : \mathcal{U}_i$ and $x, y : A$. There is an equivalence
$$ \bigl(\lvert x \rvert_{n+1} = \lvert y \rvert_{n+1}\bigr) \simeq \lVert x = y \rVert_n $$
whose inverse sends $\lvert p \rvert_n$ to $\mathrm{ap}_{\lvert \cdot \rvert_{n+1}}(p)$ for each $p : x = y$. For $n \ge -1$ this holds by a judgement, and for $n = -2$ up to a path. The proof uses the univalence axioms for $\mathcal{U}_i$ and $\mathcal{U}_{i+1}$.
:::

::: proof
Case $n = -2$. The type $\lVert A \rVert_{-1}$ is a proposition, so it is a set by @prop:ntyp-prop-characterization, and $\lvert x \rvert = \lvert y \rvert$ is a proposition. It has an element by $\tau_A$, so it is contractible. The right side is $\lVert x = y \rVert_{-2} \equiv \mathbf{1}$. A map between contractible types is an equivalence, as in the proof of @prop:trnc-universal. The inverse sends $\lvert p \rvert_{-2} \equiv \star$ to a path, and this path is equal to $\mathrm{ap}_{\lvert \cdot \rvert}(p)$ since $\lvert x \rvert = \lvert y \rvert$ is contractible.

Case $n \ge -1$. Put $T := \lVert A \rVert_{n+1}$, an $(n+1)$-type by $\tau^{n+1}_A$. We build codes, then encode and decode, and then check both composites.

1. Codes. By @thm:ntyp-type-of-types, which uses the axiom for $\mathcal{U}_i$, the type $\mathcal{U}_i^{\le n}$ of $n$-types is an $(n+1)$-type of $\mathcal{U}_{i+1}$. By part 4 of @thm:ntyp-closure, which uses the axiom for $\mathcal{U}_{i+1}$, so is $T \to \mathcal{U}_i^{\le n}$. For $x : A$ define $\mathrm{Code}(\lvert x \rvert_{n+1}, -) : T \to \mathcal{U}_i^{\le n}$ by induction for the constant family $\mathcal{U}_i^{\le n}$, with $\lvert y \rvert_{n+1} \mapsto (\lVert x = y \rVert_n, \tau^n)$. Then induction for the constant family $T \to \mathcal{U}_i^{\le n}$ gives
$$ \mathrm{Code} : T \to T \to \mathcal{U}_i^{\le n}, \qquad \mathrm{Code}(\lvert x \rvert_{n+1}, \lvert y \rvert_{n+1}) \equiv (\lVert x = y \rVert_n, \tau^n). $$
Write $\mathrm{code}(u, v) := \mathrm{pr}_1(\mathrm{Code}(u, v))$. Each $\mathrm{code}(u, v)$ is an $n$-type, and $\mathrm{code}(\lvert x \rvert_{n+1}, \lvert y \rvert_{n+1}) \equiv \lVert x = y \rVert_n$.
2. Reflexivity. Each $\mathrm{code}(u, u)$ is an $n$-type, so an $(n+1)$-type by @prop:ntyp-cumulative. Induction on $u : T$ gives $r : \prod_{u : T} \mathrm{code}(u, u)$ with $r(\lvert x \rvert_{n+1}) \equiv \lvert \mathrm{refl}_x \rvert_n$.
3. Encode. For $u, v : T$ and $q : u = v$ put
$$ \mathrm{encode}(u, v, q) := \mathrm{transport}^{\mathrm{code}(u, -)}(q, r(u)) : \mathrm{code}(u, v). $$
4. Decode. The type $u = v$ is an $n$-type, since $T$ is an $(n+1)$-type. So $\mathrm{code}(u, v) \to (u = v)$ is an $n$-type by part 4 of @thm:ntyp-closure, and an $(n+1)$-type by @prop:ntyp-cumulative. Induction on $u$ and then on $v$ reduces the definition to the points. There we need a map $\lVert x = y \rVert_n \to (\lvert x \rvert_{n+1} = \lvert y \rvert_{n+1})$ into an $n$-type, and induction for this constant family gives it with
$$ \mathrm{decode}(\lvert x \rvert_{n+1}, \lvert y \rvert_{n+1}, \lvert p \rvert_n) \equiv \mathrm{ap}_{\lvert \cdot \rvert_{n+1}}(p). $$
5. Decode after encode. Let $q : u = v$. By based path induction on $q$, with $v$ free, we may take $v \equiv u$ and $q \equiv \mathrm{refl}_u$. Then $\mathrm{encode}(u, u, \mathrm{refl}_u) \equiv r(u)$, and we need $\mathrm{decode}(u, u, r(u)) = \mathrm{refl}_u$ for all $u : T$. This is a path in the $n$-type $u = u$, so its type is an $(n-1)$-type and an $(n+1)$-type. Induction on $u$ reduces it to $u \equiv \lvert x \rvert_{n+1}$. There the left side is $\mathrm{ap}_{\lvert \cdot \rvert_{n+1}}(\mathrm{refl}_x) \equiv \mathrm{refl}$, and $\mathrm{refl}$ is the path.
6. Encode after decode. We need $\mathrm{encode}(u, v, \mathrm{decode}(u, v, c)) = c$ for all $u, v : T$ and $c : \mathrm{code}(u, v)$. This is a path in an $n$-type. So the type $\prod_{c} (\ldots)$ is an $(n-1)$-type by part 4 of @thm:ntyp-closure, and an $(n+1)$-type. Induction on $u$ and $v$ reduces the claim to $u \equiv \lvert x \rvert_{n+1}$ and $v \equiv \lvert y \rvert_{n+1}$. Then $c : \lVert x = y \rVert_n$, and the claim for $c$ is a path in an $n$-type, so it is an $n$-type. Induction on $c$ reduces it to $c \equiv \lvert p \rvert_n$ with $p : x = y$. We need
$$ \mathrm{encode}\bigl(\lvert x \rvert_{n+1}, \lvert y \rvert_{n+1}, \mathrm{ap}_{\lvert \cdot \rvert_{n+1}}(p)\bigr) = \lvert p \rvert_n. $$
By based path induction on $p$, with $y$ free, we may take $p \equiv \mathrm{refl}_x$. Then the left side is $\mathrm{transport}(\mathrm{refl}, r(\lvert x \rvert_{n+1})) \equiv \lvert \mathrm{refl}_x \rvert_n$, and $\mathrm{refl}$ is the path.

Steps 5 and 6 make $\mathrm{decode}(u, v)$ an inverse with two homotopies for $\mathrm{encode}(u, v)$. Part 2 of @lem:eqvt-biinv-inverse gives the equivalence. At $u \equiv \lvert x \rvert_{n+1}$ and $v \equiv \lvert y \rvert_{n+1}$ it is the claim, and step 4 is the judgement on $\lvert p \rvert_n$.
:::

In step 6 the variable $y$ must stay free. The path $p$ goes from $x$ to $y$, and based path induction needs the end point $y$ as a variable. This is why the codes depend on two points of $T$ and not on one.

The case $n = -1$ is the most common. Two points $\lvert x \rvert_0$ and $\lvert y \rvert_0$ of the set $\lVert A \rVert_0$ are equal exactly when there merely is a path $x = y$, in the sense of @def:trnc-logic. For example, in $\lVert \mathbf{2} \rVert_0$ the type $\lvert 0_{\mathbf{2}} \rvert_0 = \lvert 1_{\mathbf{2}} \rvert_0$ is $\lVert 0_{\mathbf{2}} = 1_{\mathbf{2}} \rVert_{-1}$. A map from it into the proposition $\mathbf{0}$ comes from @prop:mltt-true-false and @cor:trnc-recursion, so the two points differ.

@fig:trnc-paths shows the codes for a fixed first point $u := \lvert x \rvert_{n+1}$. Over each point $v$ of $T$ sits the $n$-type $\mathrm{code}(u, v)$. A path $q : u = v$ moves the point $r(u)$ along the family to $\mathrm{encode}(u, v, q)$.

::: figure fig:trnc-paths {fig=f11-trnc-paths width=0.8}
Codes over a truncation. The base line is $T = \lVert A \rVert_{n+1}$ with the points $u = \lvert x \rvert_{n+1}$ and $v = \lvert y \rvert_{n+1}$. Over $v$ sits the $n$-type $\mathrm{code}(u, v) = \lVert x = y \rVert_n$. The path $q : u = v$ carries $r(u) = \lvert \mathrm{refl}_x \rvert_n$ to $\mathrm{encode}(u, v, q)$.
:::

## Loops in a truncation

The theorem has a form for iterated loop spaces. For a pointed type $(X, x)$ and $n \ge -2$ we view $\lVert X \rVert_n$ as pointed at $\lvert x \rvert_n$. Here $k$ is a fixed numeral, like the level $n + k$. By @def:pths-loops, $\Omega^{k+1}(X, x) \equiv \Omega^k(\Omega(X, x))$. Unfolding this $k$ times gives $\Omega^{k+1}(X, x) \equiv \Omega(\Omega^k(X, x))$. So @cor:trnc-loops is a scheme in $n$ and $k$. We also need loop spaces of equivalences.

Let $(f, f_0) : (X, x) \to (Y, y)$ be a pointed map with $f$ an equivalence. Then $\Omega(f)$ is an equivalence. Indeed $\mathrm{ap}_f$ is an equivalence by @thm:eqvt-ap-equivalence. The maps $q \mapsto f_0^{-1} \bullet q$ and $q \mapsto q \bullet f_0$ are equivalences, with the inverses $q \mapsto f_0 \bullet q$ and $q \mapsto q \bullet f_0^{-1}$ by @thm:idty-groupoid. So their composite $\Omega(f)$ is an equivalence by @prop:eqvt-two-of-three. Also $\Omega(f)(p \bullet q) = \Omega(f)(p) \bullet \Omega(f)(q)$, by part 1 of @prop:pths-ap-laws and the cancellation $f_0 \bullet f_0^{-1} = \mathrm{refl}$.

::: corollary cor:trnc-loops (Loops in a truncation) {lean="none: univalence is false in Lean, and the proof needs thm:trnc-paths"}
Let $n \ge -2$, $k \ge 0$, $A : \mathcal{U}_i$ and $a : A$. There is a pointed equivalence
$$ e_k : \Omega^k\bigl(\lVert A \rVert_{n+k}, \lvert a \rvert_{n+k}\bigr) \simeq \bigl\lVert \Omega^k(A, a) \bigr\rVert_n. $$
For $k \ge 1$ it respects concatenation: $e_k(p \bullet q) = e_k(p) \bullet e_k(q)$, where $\lvert s \rvert_n \bullet \lvert t \rvert_n := \lvert s \bullet t \rvert_n$ on the right. The proof uses the univalence axioms for $\mathcal{U}_i$ and $\mathcal{U}_{i+1}$.
:::

::: proof
First the concatenation on the right. Let $X$ be a type with $x : X$, and put $L := \lVert x = x \rVert_n$, an $n$-type. For $n = -2$ it is $\mathbf{1}$, and the operation is the identity of $\star$. For $n \ge -1$, induction for the constant family $L$, first on $s$ and then on $t$, gives $\lvert s \rvert_n \bullet \lvert t \rvert_n \equiv \lvert s \bullet t \rvert_n$.

We prove the claim for all $n \ge -2$, all types $A$ and all $a : A$ at once, by induction on $k$.

1. Case $k = 0$. Both sides are $(\lVert A \rVert_n, \lvert a \rvert_n)$, and $e_0$ is the identity.
2. Case $k + 1$. The induction hypothesis at level $n + 1$ gives a pointed equivalence $e_k : \Omega^k(\lVert A \rVert_{n+1+k}) \simeq \lVert \Omega^k(A, a) \rVert_{n+1}$. Apply $\Omega$ to it. Then apply @thm:trnc-paths to the type $\Omega^k(A, a)$, at its base point $c$ and at level $n$:
$$ \Omega^{k+1}\bigl(\lVert A \rVert_{n+k+1}\bigr) \simeq \Omega\bigl(\lVert \Omega^k(A, a) \rVert_{n+1}, \lvert c \rvert_{n+1}\bigr) \simeq \bigl\lVert \Omega^{k+1}(A, a) \bigr\rVert_n. $$
The first map is $\Omega(e_k)$, an equivalence by the remark above. If $n = -2$, the last type is $\mathbf{1}$. So the composite is pointed and respects concatenation, since any two elements of $\mathbf{1}$ are equal. Let $n \ge -1$. The second map is $\mathrm{encode}$. It is pointed, since $\mathrm{encode}(\mathrm{refl}) \equiv r(\lvert c \rvert_{n+1}) \equiv \lvert \mathrm{refl}_c \rvert_n$ by step 3 of the proof of @thm:trnc-paths. So $e_{k+1}$, the composite, is a pointed equivalence.

For the concatenation let $n \ge -1$. The map $\Omega(e_k)$ respects it by the remark above. For $\mathrm{encode}$ it is enough to show that its inverse $\mathrm{decode}$ respects it. A path $\mathrm{decode}(c_1 \bullet c_2) = \mathrm{decode}(c_1) \bullet \mathrm{decode}(c_2)$ lies in a path type of an $n$-type, so in an $n$-type. Induction on $c_1$ and $c_2$ reduces it to $c_1 \equiv \lvert s \rvert_n$ and $c_2 \equiv \lvert t \rvert_n$. Then the left side is $\mathrm{ap}_{\lvert \cdot \rvert}(s \bullet t)$, and part 1 of @prop:pths-ap-laws gives the path. Apply $\mathrm{encode}$ to both sides of this path, and use the homotopies of steps 5 and 6.
:::

Chapter 8 uses the corollary for the homotopy groups. There $\pi_k(A, a)$ is the set $\lVert \Omega^k(A, a) \rVert_0$, and $e_k$ at $n = 0$ gives $\pi_k(A, a) \simeq \Omega^k(\lVert A \rVert_k, \lvert a \rvert_k)$ for $k \ge 1$, compatible with concatenation. Chapter 8 also needs that truncation above level $k$ does not change $\pi_k$. For this we compare two truncations.

::: lemma lem:trnc-twice (Truncating twice) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so the truncation at levels above 0 has no counterpart there"}
Let $-2 \le n \le m$ and $A : \mathcal{U}_i$. There is an equivalence $\lVert \lVert A \rVert_m \rVert_n \simeq \lVert A \rVert_n$ that sends $\lvert \lvert a \rvert_m \rvert_n$ to $\lvert a \rvert_n$. The proof uses no axiom.
:::

::: proof
For $n = -2$ both sides are $\mathbf{1}$. Let $n \ge -1$. An $n$-type is an $m$-type, by @prop:ntyp-cumulative applied $m - n$ times. So $\lVert A \rVert_n$ is an $m$-type, and induction on $\lVert A \rVert_m$ into it gives a map with $\lvert a \rvert_m \mapsto \lvert a \rvert_n$. Induction on the outer truncation gives $\alpha : \lVert \lVert A \rVert_m \rVert_n \to \lVert A \rVert_n$. In the other direction $\beta := \lVert \lvert \cdot \rvert_m \rVert_n$ sends $\lvert a \rvert_n$ to $\lvert \lvert a \rvert_m \rvert_n$. Both composites are homotopic to the identity by induction into paths. For $\beta \circ \alpha$ this takes two inductions, the inner one on $\lVert A \rVert_m$ into the paths of an $n$-type, which are $m$-types. At the points both sides agree by a judgement. Part 2 of @lem:eqvt-biinv-inverse gives the equivalence.
:::

::: corollary cor:trnc-homotopy-groups (Truncation keeps low homotopy groups) {lean="none: univalence is false in Lean, and the proof needs thm:trnc-paths"}
Let $0 \le k \le n$, $A : \mathcal{U}_i$ and $a : A$. Then
$$ \bigl\lVert \Omega^k(\lVert A \rVert_n, \lvert a \rvert_n) \bigr\rVert_0 \simeq \bigl\lVert \Omega^k(A, a) \bigr\rVert_0. $$
For $k \ge 1$ the equivalence respects concatenation, with $\lvert s \rvert_0 \bullet \lvert t \rvert_0 := \lvert s \bullet t \rvert_0$ on both sides. The proof uses the univalence axioms for $\mathcal{U}_i$ and $\mathcal{U}_{i+1}$.
:::

::: proof
Put $m := n - k \ge 0$. Then @cor:trnc-loops at level $m$ gives $\Omega^k(\lVert A \rVert_n) \simeq \lVert \Omega^k(A, a) \rVert_m$. Part 3 of @lem:trnc-functor gives $\lVert \Omega^k(\lVert A \rVert_n) \rVert_0 \simeq \lVert \lVert \Omega^k(A, a) \rVert_m \rVert_0$, and @lem:trnc-twice with $0 \le m$ removes the inner truncation.

Let $k \ge 1$. The type in the middle has the operation with $\lvert c \rvert_0 \bullet \lvert c' \rvert_0 \equiv \lvert c \bullet c' \rvert_0$, where $c \bullet c'$ is the operation of @cor:trnc-loops on $\lVert \Omega^k(A, a) \rVert_m$. That corollary gives a path $e_k(p \bullet q) = e_k(p) \bullet e_k(q)$. So $\lVert e_k \rVert_0$ respects concatenation at the points $\lvert p \rvert_0$ and $\lvert q \rvert_0$, by its computation rule. It does so everywhere, by induction into the paths of a set. The map of @lem:trnc-twice sends $\lvert \lvert s \rvert_m \rvert_0$ to $\lvert s \rvert_0$, and $\lvert s \rvert_m \bullet \lvert t \rvert_m \equiv \lvert s \bullet t \rvert_m$. So it respects concatenation at the points. The paths of a set are propositions, so they are $m$-types and $0$-types. Induction at level $0$ and then at level $m$ gives the claim everywhere.
:::

::: check chk:trnc-paths

1. What does @thm:trnc-paths say for $n = -1$ and the type $\mathbb{N}$, at the points $\lvert 2 \rvert_0$ and $\lvert 3 \rvert_0$?
2. In step 1 of the proof, why must the codes take values in $\mathcal{U}_i^{\le n}$ and not in $\mathcal{U}_i$?
3. What does @cor:trnc-loops say for $k = 1$ and $n = -1$?
:::
