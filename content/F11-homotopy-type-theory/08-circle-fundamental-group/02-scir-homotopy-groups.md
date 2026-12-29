---
title: Homotopy groups of a type
---

A loop space $\Omega(A, a)$ has concatenation, $\mathrm{refl}$ and inverses, and Chapter 2 proved the group laws up to paths. But $a = a$ need not be a set, so these laws come with paths between paths, and the structure is not a group in the sense of @ex:ntyp-groups. The set truncation of Chapter 7 removes the higher paths. This gives a group for each $n \ge 1$, and for $n \ge 2$ the group is commutative.

## The groups

::: definition def:scir-homotopy-group (Homotopy groups) {lean="none: Lean's Eq is a Prop with proof irrelevance, so the loop types of this section have no content there"}
Let $(A, a)$ be a pointed type and $n \ge 1$. The **homotopy group of a type** $A$ at $a$ in degree $n$ is the set
$$ \pi_n(A, a) := \bigl\lVert \Omega^n(A, a) \bigr\rVert_0 . $$
For a pointed type $B = (X, x)$ we write $\pi_1(B) := \lVert x = x \rVert_0$, and $\pi_1(A, a)$ is the fundamental group of $A$ at $a$. We call $\pi_n(A, a)$ trivial if it is contractible.
:::

By the definition in @def:pths-loops, $\Omega^{n+1}(A, a) \equiv \Omega^n(\Omega(A, a))$. So the loop space is taken first, and the outer step is not a loop type for a variable $n$. For a numeral $n$ both sides compute to the same type. For a variable $n$ we need a path.

::: lemma lem:scir-loop-shift (The outer loop) {lean="none: Lean's Eq is a Prop with proof irrelevance, so the loop types of this section have no content there"}
For each $n : \mathbb{N}$ and each pointed type $(A, a)$ there is a path $\lambda_n(A, a) : \Omega^{n+1}(A, a) = \Omega(\Omega^n(A, a))$ in $\mathcal{U}_\bullet$. For each numeral $n$ it is $\mathrm{refl}$.
:::

::: proof
We use induction on $n$, with the statement for all pointed types as the motive. For $n = 0$ both sides are $\Omega(A, a)$ by the definition, and $\lambda_0 := \mathrm{refl}$. For the step, the definition gives
$$ \Omega^{n+2}(A, a) \equiv \Omega^{n+1}(\Omega(A, a)) \quad \text{and} \quad \Omega(\Omega^{n+1}(A, a)) \equiv \Omega(\Omega^n(\Omega(A, a))). $$
The hypothesis at the pointed type $\Omega(A, a)$ gives $\lambda_n(\Omega(A, a)) : \Omega^{n+1}(\Omega(A, a)) = \Omega(\Omega^n(\Omega(A, a)))$, and this path is $\lambda_{n+1}(A, a)$. For a numeral, each step is $\mathrm{refl}$.
:::

::: proposition prop:scir-groups (Homotopy groups are groups) {lean="none: Lean's Eq is a Prop with proof irrelevance, so the loop types of this section have no content there"}
Let $(A, a)$ be a pointed type.

1. For a pointed type $B = (X, x)$, the set $\pi_1(B)$ is a group with the product $\lvert p \rvert_0 \cdot \lvert q \rvert_0 = \lvert p \bullet q \rvert_0$, the unit $\lvert \mathrm{refl}_x \rvert_0$ and the inverse $\lvert p \rvert_0^{-1} = \lvert p^{-1} \rvert_0$.
2. For $n \ge 1$, the path $\lambda_{n-1}(A, a)$ carries this group structure from $\pi_1(\Omega^{n-1}(A, a))$ to $\pi_n(A, a)$. For a numeral $n$ the two groups are the same.
3. For $n \ge 2$ the group $\pi_n(A, a)$ is commutative.
4. A pointed map $(f, f_0) : (A, a) \to (B, b)$ gives a homomorphism $\pi_1(f) : \pi_1(A, a) \to \pi_1(B, b)$ with $\pi_1(f)(\lvert q \rvert_0) = \lvert \Omega(f)(q) \rvert_0$. The identity map gives the identity. For a second pointed map $(g, g_0) : (B, b) \to (C, c)$, point $g \circ f$ by $\mathrm{ap}_g(f_0) \bullet g_0$. Then $\pi_1(g \circ f) = \pi_1(g) \circ \pi_1(f)$.
5. Put $\Omega^0(f) := f$ and $\Omega^{m+1}(f) := \Omega^m(\Omega(f))$. For $n \ge 1$ let $\pi_n(f) : \pi_n(A, a) \to \pi_n(B, b)$ be the map that corresponds to $\pi_1(\Omega^{n-1}(f))$ under the isomorphisms of part 2. It is a homomorphism. The identity goes to the identity, and a composite goes to the composite.

The proof uses function extensionality.
:::

::: proof
Part 1. The type $\pi_1(B)$ is a set by @def:trnc-n, and so is $\pi_1(B) \to \pi_1(B)$ by part 4 of @thm:ntyp-closure. Recursion out of the truncation into this set (@def:trnc-n) defines the product on elements $\lvert p \rvert_0$ and $\lvert q \rvert_0$ as $\lvert p \bullet q \rvert_0$. In the same way $\lvert p \rvert_0 \mapsto \lvert p^{-1} \rvert_0$ defines the inverse.

Each law is a path in the set $\pi_1(B)$, so it is a proposition. A proposition is a set by @prop:ntyp-cumulative. So induction out of the truncation (@prop:trnc-universal) reduces each law to elements $\lvert p \rvert_0$, $\lvert q \rvert_0$ and $\lvert r \rvert_0$. There the law follows from @thm:idty-groupoid. For associativity, apply $\lvert \cdot \rvert_0$ to the path $(p \bullet q) \bullet r = p \bullet (q \bullet r)$. The unit laws and the inverse laws come in the same way from parts 1 and 2 of @thm:idty-groupoid.

Part 2. The first part of $\lambda_{n-1}(A, a)$ is a path of types $\Omega^n(A, a) = \Omega(\Omega^{n-1}(A, a))$. Apply the function $X \mapsto \lVert X \rVert_0$ to it. The result is a path from $\pi_n(A, a)$ to $\pi_1(\Omega^{n-1}(A, a))$ between sets. Transport in the family $\mathrm{Grp}$ of @ex:ntyp-groups along its inverse carries the group structure of part 1 to $\pi_n(A, a)$. By path induction on the path, transport along it is then an isomorphism of groups. For a numeral $n$ the path is $\mathrm{refl}$ by @lem:scir-loop-shift.

Part 3. Write $n = m + 2$ and $C := \Omega^m(A, a)$. By part 2, $\pi_n(A, a)$ is isomorphic to $\pi_1(\Omega^{m+1}(A, a))$. The path $\lambda_m(A, a) : \Omega^{m+1}(A, a) = \Omega(C)$ gives a second isomorphism, from $\pi_1(\Omega^{m+1}(A, a))$ to $\pi_1(\Omega(C))$, by path induction on $\lambda_m(A, a)$ with the identity at $\mathrm{refl}$. A group isomorphic to a commutative group is commutative. So it is enough to show that $\pi_1(\Omega(C))$ is commutative.

Its elements come from $\Omega(\Omega(C)) \equiv \Omega^2(C)$. The claim $g \cdot h = h \cdot g$ is a proposition, so induction out of the truncation reduces it to $g = \lvert \alpha \rvert_0$ and $h = \lvert \beta \rvert_0$. Then $\lvert \alpha \rvert_0 \cdot \lvert \beta \rvert_0 = \lvert \alpha \bullet \beta \rvert_0 = \lvert \beta \bullet \alpha \rvert_0 = \lvert \beta \rvert_0 \cdot \lvert \alpha \rvert_0$ by @thm:pths-eckmann-hilton.

Part 4. The map $\Omega(f)$ of @def:pths-loops goes from $a = a$ to $b = b$. By @lem:trnc-functor it gives a map of the set truncations with $\pi_1(f)(\lvert q \rvert_0) \equiv \lvert \Omega(f)(q) \rvert_0$. To check that it respects products, it is enough to check elements $\lvert p \rvert_0$ and $\lvert q \rvert_0$, as in part 1. Part 1 of @prop:pths-ap-laws and @thm:idty-groupoid give
$$ \begin{aligned} \Omega(f)(p \bullet q) &= f_0^{-1} \bullet \mathrm{ap}_f(p) \bullet \mathrm{ap}_f(q) \bullet f_0 \\ &= \bigl(f_0^{-1} \bullet \mathrm{ap}_f(p) \bullet f_0\bigr) \bullet \bigl(f_0^{-1} \bullet \mathrm{ap}_f(q) \bullet f_0\bigr) . \end{aligned} $$
The second line is $\Omega(f)(p) \bullet \Omega(f)(q)$, since $f_0 \bullet f_0^{-1} = \mathrm{refl}$. For the identity map with $f_0 \equiv \mathrm{refl}$, part 4 of @prop:pths-ap-laws gives $\Omega(\mathrm{id})(q) \equiv \mathrm{refl}^{-1} \bullet \mathrm{ap}_{\mathrm{id}}(q) \bullet \mathrm{refl} = q$.

Part 4, composites. We show $\Omega(g \circ f) = \Omega(g) \circ \Omega(f)$ as pointed maps. By based path induction on $f_0$ with $b$ free, for all $g$ and $g_0$, and then on $g_0$ with $c$ free, we may take both to be $\mathrm{refl}$. Then the path of $g \circ f$ is $\mathrm{refl}$ too. For $q : a = x$ with $x$ free there is a path
$$ \mathrm{refl}^{-1} \bullet \mathrm{ap}_g(\mathrm{refl}^{-1} \bullet \mathrm{ap}_f(q)) = \mathrm{refl}^{-1} \bullet \mathrm{ap}_{g \circ f}(q), $$
by path induction on $q$, and it is $\mathrm{refl}$ for $q \equiv \mathrm{refl}$. A concatenation with $\mathrm{refl}$ on the right is a judgement. So for $x \equiv a$ this is a homotopy between the two maps of loops. At the base point it is $\mathrm{refl}$, and the base paths of both maps are $\mathrm{refl}$. Function extensionality then gives a path of pointed maps. For a loop $q$ we get $\pi_1(g \circ f)(\lvert q \rvert_0) = \lvert \Omega(g)(\Omega(f)(q)) \rvert_0 = \pi_1(g)(\pi_1(f)(\lvert q \rvert_0))$, and induction out of the truncation gives the claim.

Part 5. In the same way $\Omega(\mathrm{id}) = \mathrm{id}$ as pointed maps. By induction on $m$, for all pointed types and maps, $\Omega^m$ sends the identity to the identity and a composite to the composite. For the step,
$$ \Omega^{m+1}(g \circ f) \equiv \Omega^m(\Omega(g \circ f)) = \Omega^m(\Omega(g) \circ \Omega(f)) = \Omega^{m+1}(g) \circ \Omega^{m+1}(f) . $$
By part 4 the map $\pi_1(\Omega^{n-1}(f))$ is a homomorphism, and it respects the identity and composites. The map $\pi_n(f)$ is this map between two fixed isomorphisms of groups, so it has the same properties.
:::

For $n = 1$ part 5 gives the map of part 4 again, since $\lambda_0 \equiv \mathrm{refl}$.

::: pitfall pit:scir-truncate (Why the truncation)
The loop type $a = a$ has concatenation and inverses, but it is not a group in the sense of @ex:ntyp-groups unless it is a set. Take the universe $\mathcal{U}_0$ with the point $S^1$. By univalence its loop type $S^1 = S^1$ is equivalent to $S^1 \simeq S^1$, and @exr:scir-auto shows that this type is $S^1 + S^1$. It is not a set, since $\mathrm{loop} \neq \mathrm{refl}$ by @prop:hits-loop-nontrivial. So the truncation is not a detail. It forgets which path proves a law and keeps only that the law holds.
:::

## When the groups vanish

Two facts make many homotopy groups trivial. A type with no paths above a level has no homotopy groups above it. A type that is connected up to a level has no homotopy groups up to it.

::: proposition prop:scir-vanishing (Truncated and connected types) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so these levels have no counterpart there"}
Let $(A, a)$ be a pointed type and $k \ge 1$.

1. If $A$ is an $n$-type and $k > n$, then $\pi_k(A, a)$ is trivial.
2. If $A$ is $n$-connected and $k \le n$, then $\pi_k(A, a)$ is trivial.

Part 2 uses the univalence axioms for the universe of $A$ and the next one.
:::

::: proof
We first show that $\Omega^m(C, c)$ is contractible for each $m : \mathbb{N}$ if $C$ is contractible. We use induction on $m$ for all contractible pointed types. For $m = 0$ there is nothing to prove. A contractible type is a $(-2)$-type, so it is a $(-1)$-type by @prop:ntyp-cumulative. By @def:ntyp-n-type its path types are $(-2)$-types, so $\Omega(C, c)$ is contractible. Then $\Omega^{m+1}(C, c) \equiv \Omega^m(\Omega(C, c))$ is contractible by the hypothesis.

Part 1. We show by induction on $k$, for all pointed types, that $\Omega^k(A, a)$ is contractible if $A$ is a $(k-1)$-type. For $k = 0$, $A$ is a proposition with the element $a$, so it is contractible by @prop:ntyp-prop-characterization. For the step, let $A$ be a $k$-type. By @def:ntyp-n-type its loop type $a = a$ is a $(k-1)$-type. So $\Omega^{k+1}(A, a) \equiv \Omega^k(\Omega(A, a))$ is contractible by the hypothesis.

Now let $A$ be an $n$-type and $k > n$. Then $A$ is a $(k-1)$-type by @prop:ntyp-cumulative, so $\Omega^k(A, a)$ is contractible. A contractible type is a set, so $\lvert \cdot \rvert_0$ is an equivalence $\Omega^k(A, a) \simeq \pi_k(A, a)$ by @cor:trnc-of-ntype. Part 2 of @thm:ntyp-closure makes $\pi_k(A, a)$ contractible.

Part 2. By @cor:trnc-homotopy-groups, $\pi_k(A, a) \simeq \pi_k(\lVert A \rVert_n, \lvert a \rvert_n)$. The type $\lVert A \rVert_n$ is contractible, so $\Omega^k(\lVert A \rVert_n, \lvert a \rvert_n)$ is contractible by the first step. Its set truncation is then contractible, as at the end of part 1. So $\pi_k(A, a)$ is contractible by part 2 of @thm:ntyp-closure.
:::

::: example ex:scir-small-groups (First values)
The type $\mathbf{1}$ is contractible, so all its homotopy groups are trivial by part 1 at $n = -2$. The type $\mathbb{Z}$ is a set, so $\pi_k(\mathbb{Z}, z)$ is trivial for each $k \ge 1$ by part 1 at $n = 0$. The circle is $0$-connected by @ex:trnc-circle-truncations, so part 2 says nothing about $\pi_1(S^1, \mathrm{base})$: the bound $k \le 0$ excludes $k = 1$. We compute this group in @sec:scir-encode.
:::

## Powers of a loop

Let $p : a = a$ be a loop. Its powers $p^z$ for $z : \mathbb{Z}$ are defined by the eliminator of $\mathbb{Z}$, with recursion on $\mathbb{N}$ inside $\mathrm{pos}$ and $\mathrm{neg}$:
$$ \begin{aligned} p^{\mathrm{zero}} &:= \mathrm{refl}_a, & p^{\mathrm{pos}(0)} &:= p, & p^{\mathrm{pos}(n+1)} &:= p^{\mathrm{pos}(n)} \bullet p, \\ & & p^{\mathrm{neg}(0)} &:= p^{-1}, & p^{\mathrm{neg}(n+1)} &:= p^{\mathrm{neg}(n)} \bullet p^{-1} . \end{aligned} $$ {#eq:scir-powers}
Here $n + 1$ is $\mathrm{succ}(n)$ in $\mathbb{N}$. We also use the addition of @exr:mltt-int-add, by recursion on the second argument:
$$ \begin{aligned} z + \mathrm{zero} &:= z, & z + \mathrm{pos}(0) &:= \mathrm{succ}(z), & z + \mathrm{pos}(n+1) &:= \mathrm{succ}(z + \mathrm{pos}(n)), \\ & & z + \mathrm{neg}(0) &:= \mathrm{pred}(z), & z + \mathrm{neg}(n+1) &:= \mathrm{pred}(z + \mathrm{neg}(n)) . \end{aligned} $$ {#eq:scir-add}
Induction on $w$ gives a path $\mathrm{zero} + w = w$. The cases $\mathrm{zero}$, $\mathrm{pos}(0)$ and $\mathrm{neg}(0)$ hold by computation. In the case $\mathrm{pos}(n+1)$, apply $\mathrm{succ}$ to the hypothesis $\mathrm{zero} + \mathrm{pos}(n) = \mathrm{pos}(n)$, and use $\mathrm{succ}(\mathrm{pos}(n)) \equiv \mathrm{pos}(n+1)$. The case $\mathrm{neg}(n+1)$ is the same with $\mathrm{pred}$.

::: lemma lem:scir-powers (Laws of powers) {lean="none: Lean's Eq is a Prop with proof irrelevance, so the loop types of this section have no content there"}
Let $p : a = a$, $z, w : \mathbb{Z}$ and $f : A \to B$. There are paths

1. $p^{\mathrm{succ}(z)} = p^z \bullet p$ and $p^{\mathrm{pred}(z)} = p^z \bullet p^{-1}$, hence $p^{\mathrm{pred}(z)} \bullet p = p^z$;
2. $p^{z + w} = p^z \bullet p^w$;
3. $p \bullet p^w = p^w \bullet p$;
4. $\mathrm{ap}_f(p^w) = \mathrm{ap}_f(p)^w$.
:::

::: proof
Part 1. We split $z$ into four cases for each path. For $p^{\mathrm{succ}(z)} = p^z \bullet p$:

- $z \equiv \mathrm{zero}$: the left side is $p$ and the right side is $\mathrm{refl} \bullet p$, which is $p$ by @thm:idty-groupoid;
- $z \equiv \mathrm{pos}(n)$: both sides are $p^{\mathrm{pos}(n)} \bullet p$ by computation;
- $z \equiv \mathrm{neg}(0)$: the left side is $\mathrm{refl}$ and the right side is $p^{-1} \bullet p = \mathrm{refl}$;
- $z \equiv \mathrm{neg}(n+1)$: the left side is $p^{\mathrm{neg}(n)}$ and the right side is $(p^{\mathrm{neg}(n)} \bullet p^{-1}) \bullet p$, which is $p^{\mathrm{neg}(n)}$ by the groupoid laws.

The second path has the mirror cases $\mathrm{zero}$, $\mathrm{pos}(0)$, $\mathrm{pos}(n+1)$ and $\mathrm{neg}(n)$, and the same proofs. For the third path, concatenate the second one with $p$ on the right and use $p^{-1} \bullet p = \mathrm{refl}$.

Part 2. Fix $z$ and use induction on $w$. For $w \equiv \mathrm{zero}$ both sides are $p^z$, since $q \bullet \mathrm{refl} \equiv q$. For $\mathrm{pos}(0)$ and $\mathrm{neg}(0)$ the claim is part 1. For $\mathrm{pos}(n+1)$, part 1 and the hypothesis give
$$ p^{\mathrm{succ}(z + \mathrm{pos}(n))} = p^{z + \mathrm{pos}(n)} \bullet p = (p^z \bullet p^{\mathrm{pos}(n)}) \bullet p = p^z \bullet p^{\mathrm{pos}(n+1)} . $$
The case $\mathrm{neg}(n+1)$ is the same, with $\mathrm{pred}$ and $p^{-1}$.

Part 3. We use induction on $w$. The cases $\mathrm{zero}$, $\mathrm{pos}(0)$ and $\mathrm{neg}(0)$ follow from the unit and inverse laws. For $\mathrm{pos}(n+1)$ we get $p \bullet (p^{\mathrm{pos}(n)} \bullet p) = (p \bullet p^{\mathrm{pos}(n)}) \bullet p = (p^{\mathrm{pos}(n)} \bullet p) \bullet p$ by the hypothesis. For $\mathrm{neg}(n+1)$, the hypothesis and the groupoid laws give
$$ p \bullet (p^{\mathrm{neg}(n)} \bullet p^{-1}) = (p^{\mathrm{neg}(n)} \bullet p) \bullet p^{-1} = p^{\mathrm{neg}(n)} = (p^{\mathrm{neg}(n)} \bullet p^{-1}) \bullet p . $$

Part 4. We use induction on $w$. For $\mathrm{zero}$ and $\mathrm{pos}(0)$ both sides agree by computation. For $\mathrm{neg}(0)$ use part 2 of @prop:pths-ap-laws. For $\mathrm{pos}(n+1)$ and $\mathrm{neg}(n+1)$ use part 1 of @prop:pths-ap-laws, then the hypothesis, and for the second case also part 2.
:::

Part 2 says that $z \mapsto p^z$ takes $+$ to $\bullet$. We do not need the group laws of $+$ on $\mathbb{Z}$ here. For the loops of the circle they will come for free in @sec:scir-encode.

::: check chk:scir-homotopy-groups

1. Why is $\pi_1(A, a)$ a set even if $a = a$ is not?
2. Let $A$ be a $1$-type. Which of its homotopy groups can be nontrivial?
3. Compute $p^{\mathrm{neg}(1)}$ from @eq:scir-powers, and give a path from it to $(p \bullet p)^{-1}$.
:::
