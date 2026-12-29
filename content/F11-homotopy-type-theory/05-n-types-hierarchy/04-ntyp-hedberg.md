---
title: How to prove that a type is a set
---

@ex:ntyp-nat-codes proved that $\mathbb{N}$ is a set by computing all its path types. For most types such a computation is long. This section gives a shorter way: find a relation that implies equality and has propositions as values. A decision procedure for equality gives such a relation, and this is the theorem of Hedberg.

## A relation that implies equality

::: theorem thm:ntyp-relation-set (A reflexive relation that implies equality) {lean="none: every type of Lean is a set, so the first conclusion holds there for every type, and math3-lean has no tie yet"}
Let $A$ be a type and $R : A \to A \to \mathcal{U}$ a relation. Assume the data

1. $\rho : \prod_{x : A} R(x, x)$,
2. $f : \prod_{x, y : A} R(x, y) \to (x = y)$,

and the property that each $R(x, y)$ is a proposition. Then $A$ is a set, and each $f(x, y)$ is an equivalence. In particular $R(x, y) \simeq (x = y)$ for all $x, y : A$.
:::

The theorem has two kinds of hypotheses. The maps $\rho$ and $f$ are data: the proof uses them as terms, and two different choices could build different terms. The hypothesis $\prod_{x, y} \mathrm{isProp}(R(x, y))$ is a property: by @lem:ntyp-isprop-prop and function extensionality it is itself a proposition, so it has at most one proof. The conclusion "$A$ is a set" is a property too, so it does not depend on the choice of $\rho$ and $f$.

The plan: fix $x$. The pairs $(y, r)$ with $r : R(x, y)$ form a contractible type, since $f$ moves each such pair to the center $(x, \rho(x))$. The fundamental theorem then turns $R(x, -)$ into the family $x = -$.

::: proof
Fix $x : A$ and put $T := \sum_{y : A} R(x, y)$. We show that $T$ is contractible with the center $(x, \rho(x))$. Let $(y, r) : T$. By @thm:pths-sigma-paths a path $(x, \rho(x)) = (y, r)$ comes from a path $p : x = y$ and a path $\mathrm{transport}^{R(x, -)}(p, \rho(x)) = r$ in $R(x, y)$. Take $p := f(x, y, r)$. The second path exists because $R(x, y)$ is a proposition. Let $c_{y, r}$ be this second path. Then $(y, r) \mapsto \mathrm{pair}^{=}(f(x, y, r), c_{y, r})$ is a contraction of $T$.

Define $h_y : (x = y) \to R(x, y)$ by based path induction with $h_x(\mathrm{refl}_x) := \rho(x)$. This family sends $\mathrm{refl}_x$ to $\rho(x)$. By statement 2 implies statement 1 of @thm:eqvt-fundamental-identity, with $B := R(x, -)$ and $b := \rho(x)$, each $h_y$ is an equivalence.

So $x = y$ is equivalent to the proposition $R(x, y)$, and is a proposition by the remark after @lem:ntyp-logical-equivalence. This holds for all $x$ and $y$, so $A$ is a set. Now $f(x, y) : R(x, y) \to (x = y)$ and $h_y : (x = y) \to R(x, y)$ are maps both ways between propositions, so $f(x, y)$ is an equivalence by @lem:ntyp-logical-equivalence.
:::

The proof does not use function extensionality. It also never compares $f$ with $h$ directly. Once both sides are propositions, any map is an equivalence.

## Decidable equality

A type $A$ has decidable equality if there is an element
$$ d : \prod_{x, y : A} (x = y) + \neg(x = y). $$
This is data: for each pair it gives a path or a refutation. Recall that $\neg B := B \to \mathbf{0}$ (@sec:mltt-logic).

::: theorem thm:ntyp-hedberg (Hedberg's theorem) {lean="none: every type of Lean is a set, so the conclusion holds there for every type, and math3-lean has no tie yet"}
Every type with decidable equality is a set.
:::

This result is **Hedberg's theorem** [@hedberg1998]. We give two proofs. The first applies @thm:ntyp-relation-set and uses function extensionality. The second uses no function extensionality, so it works in the rules of Chapter 1 with no axiom.

::: proof
*First proof, with function extensionality.* Put $R(x, y) := \neg\neg(x = y)$. Then $\rho(x) := \lambda n.\, n(\mathrm{refl}_x)$ gives reflexivity. For $f$, let $w : \neg\neg(x = y)$ and look at $d(x, y)$. If it is $\mathrm{inl}(p)$, put $f(x, y, w) := p$. If it is $\mathrm{inr}(n)$, then $w(n) : \mathbf{0}$, and we put $f(x, y, w) := \mathrm{ind}_{\mathbf{0}}(w(n))$. Each $R(x, y)$ is a proposition: it is a type of maps into $\mathbf{0}$, and $\neg B$ is a proposition for every $B$ (@exr:ntyp-negation-prop). This is the step that uses @thm:uafe-funext, since two maps into $\mathbf{0}$ are equal only by their values. Now @thm:ntyp-relation-set shows that $A$ is a set.

*Second proof, without function extensionality.* For $x, y : A$ define $\kappa_{x, y} : (x = y) \to (x = y)$ by cases on $d(x, y)$:
$$ \kappa_{x, y}(p) := \begin{cases} q & \text{in the case } \mathrm{inl}(q) \text{ of } d(x, y), \\ \mathrm{ind}_{\mathbf{0}}(n(p)) & \text{in the case } \mathrm{inr}(n) \text{ of } d(x, y). \end{cases} $$
Formally $\kappa_{x, y}(p)$ is the eliminator of the sum applied to $d(x, y)$. First, $\kappa_{x, y}$ is constant: $\kappa_{x, y}(p) = \kappa_{x, y}(p')$ for all $p, p' : x = y$. We prove this by induction on the sum, for each element in the place of $d(x, y)$. In the case $\mathrm{inl}(q)$ both sides are $q$, and $\mathrm{refl}_q$ is the path. In the case $\mathrm{inr}(n)$ we have $n(p) : \mathbf{0}$, and $\mathrm{ind}_{\mathbf{0}}$ gives any type, in particular the required path.

Second, for all $y$ and $p : x = y$ there is a path
$$ p = \kappa_{x, x}(\mathrm{refl}_x)^{-1} \bullet \kappa_{x, y}(p). $$
By based path induction on $p$ it is enough to take $p \equiv \mathrm{refl}_x$. Then the goal is $\mathrm{refl}_x = \kappa_{x, x}(\mathrm{refl}_x)^{-1} \bullet \kappa_{x, x}(\mathrm{refl}_x)$, and the law $s^{-1} \bullet s = \mathrm{refl}$ of @thm:idty-groupoid gives it.

Now let $p, p' : x = y$. Then
$$ p = \kappa_{x, x}(\mathrm{refl}_x)^{-1} \bullet \kappa_{x, y}(p) = \kappa_{x, x}(\mathrm{refl}_x)^{-1} \bullet \kappa_{x, y}(p') = p', $$
with the second step from the constancy of $\kappa_{x, y}$, whiskered by $\mathrm{ap}$ of $s \mapsto \kappa_{x, x}(\mathrm{refl}_x)^{-1} \bullet s$. So $x = y$ is a proposition, and $A$ is a set.
:::

The second proof uses only that each path type has a constant map to itself. @fig:ntyp-hedberg shows why this is enough. Every path is a fixed path followed by the value of $\kappa$, and that value does not depend on the path. The same argument works for one point $a$ in place of all $x$ (@exr:ntyp-local-hedberg). The relation $\neg\neg(x = y)$ gives a stronger statement by the first proof: if each $\neg\neg(x = y)$ gives $x = y$, then $A$ is a set (@exr:ntyp-stable-set).

::: figure fig:ntyp-hedberg {fig=f11-ntyp-hedberg width=0.8}
The second proof of @thm:ntyp-hedberg. Paths $p$ and $p'$ from $x$ to $y$ go to one path $\kappa(p) = \kappa(p')$, since $\kappa$ is constant. Each path is the fixed loop $\kappa(\mathrm{refl}_x)^{-1}$ followed by its value under $\kappa$. So all paths from $x$ to $y$ are equal, and all loops at $x$ shrink to $\mathrm{refl}_x$.
:::

## Examples

Decidable equality passes along the type formers.

::: lemma lem:ntyp-decidable-closure (Decidable equality and type formers) {lean="none: Lean has these facts as instances of a decision type, and math3-lean has no tie yet"}
The types $\mathbf{0}$, $\mathbf{1}$, $\mathbf{2}$ and $\mathbb{N}$ have decidable equality. If $A$ and $B$ have decidable equality, then so do $A + B$ and $A \times B$. If $A$ has decidable equality and each $B(x)$ has decidable equality, then so does $\sum_{x : A} B(x)$.
:::

::: proof
For $\mathbf{0}$ there is nothing to decide. For $\mathbf{1}$ every path type has an element. For $\mathbf{2}$ use $\mathbf{2}$-induction on both elements. For equal constructors take $\mathrm{inl}(\mathrm{refl})$. For different constructors take $\mathrm{inr}$ of the map to $\mathbf{0}$ from @prop:mltt-true-false, after inverting the path if needed. For $A + B$ use @thm:pths-coproduct: two elements with the same constructor reduce to the summand, and two with different constructors give $\mathbf{0}$. For $\mathbb{N}$, @ex:ntyp-nat-hedberg below gives the decision.

The product is a $\Sigma$-type with constant fibers, so we treat $\Sigma$. Let $(x, u)$ and $(y, v)$ be given, and decide $x = y$. If $n : \neg(x = y)$, then $\lambda e.\, n(\mathrm{ap}_{\mathrm{pr}_1}(e))$ refutes $(x, u) = (y, v)$. If $p : x = y$, decide $\mathrm{transport}^B(p, u) = v$ in $B(y)$. A path $q$ gives $\mathrm{pair}^{=}(p, q)$ by @thm:pths-sigma-paths. A refutation $m$ gives a refutation of $(x, u) = (y, v)$, as follows. Let $e : (x, u) = (y, v)$, and let $\mathrm{split}(e) = (p', q')$ with $q' : \mathrm{transport}^B(p', u) = v$. The type $A$ is a set by @thm:ntyp-hedberg, so there is a path $\theta : p' = p$. Transport of $q'$ along $\theta$, in the family $s \mapsto (\mathrm{transport}^B(s, u) = v)$, gives a path $\mathrm{transport}^B(p, u) = v$, and $m$ of it is in $\mathbf{0}$.
:::

::: example ex:ntyp-nat-hedberg (The natural numbers form a set, by Hedberg)
We decide $m = n$ by induction on $m$ and $n$. For $(0, 0)$ take $\mathrm{inl}(\mathrm{refl}_0)$. For $(0, \mathrm{succ}(n))$ and $(\mathrm{succ}(m), 0)$ take $\mathrm{inr}$ of the map to $\mathbf{0}$ that @prop:pths-nat-codes gives. For $(\mathrm{succ}(m), \mathrm{succ}(n))$ use the decision for $(m, n)$. A path $p : m = n$ gives $\mathrm{inl}(\mathrm{ap}_{\mathrm{succ}}(p))$. A refutation $k : \neg(m = n)$ gives $\mathrm{inr}(\lambda q.\, k(g(q)))$, where $g : (\mathrm{succ}(m) = \mathrm{succ}(n)) \to (m = n)$ comes from @prop:pths-nat-codes. By @thm:ntyp-hedberg, with the second proof, $\mathbb{N}$ is a set. Compared with @ex:ntyp-nat-codes, we never needed to know that $m = n$ is equivalent to $\mathrm{code}(m, n)$: the map $g$ and the maps into $\mathbf{0}$ were enough.
:::

Many types of programs are sets by the lemma.

1. The integers $\mathbb{Z}$ of @def:mltt-integers, with the constructors $\mathrm{zero}$, $\mathrm{pos}$ and $\mathrm{neg}$, are equivalent to $\mathbf{1} + (\mathbb{N} + \mathbb{N})$. The maps send $\mathrm{zero}$ to $\mathrm{inl}(\star)$, $\mathrm{pos}(n)$ to $\mathrm{inr}(\mathrm{inl}(n))$ and $\mathrm{neg}(n)$ to $\mathrm{inr}(\mathrm{inr}(n))$, and back; both composites compute to the identity on constructors. A type equivalent to one with decidable equality has decidable equality (by @thm:eqvt-ap-equivalence), so $\mathbb{Z}$ is a set.
2. The finite types $\mathrm{Fin}(n)$ of @def:mltt-finite-types are sets, by induction on $n$, since $\mathrm{Fin}(0) := \mathbf{0}$ and $\mathrm{Fin}(n + 1) := \mathrm{Fin}(n) + \mathbf{1}$.
3. Lists. Define $\mathrm{Vec}(A, 0) := \mathbf{1}$ and $\mathrm{Vec}(A, n + 1) := A \times \mathrm{Vec}(A, n)$ by recursion into the universe, and $\mathrm{List}(A) := \sum_{n : \mathbb{N}} \mathrm{Vec}(A, n)$. If $A$ has decidable equality, then so does each $\mathrm{Vec}(A, n)$, by induction on $n$, and so does $\mathrm{List}(A)$, by the case of $\Sigma$. So the lists over $\mathbb{N}$, over $\mathbb{Z}$ and over $\mathrm{Fin}(n)$ form sets.

::: check chk:ntyp-hedberg

1. In @thm:ntyp-relation-set, take $R(x, y) := (x = y)$ with $\rho(x) := \mathrm{refl}_x$ and with the identity as $f$. Which hypothesis can fail?
2. Where does the second proof of @thm:ntyp-hedberg use the decision $d$, and where does it use based path induction?
3. Why does the refutation case of the $\Sigma$ step in @lem:ntyp-decidable-closure need $A$ to be a set?
:::
