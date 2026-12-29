---
title: Function extensionality
---

Two functions that agree at each point are equal. In set theory this follows at once, since a function is its set of pairs. In the type theory of Chapter 1 it is not a rule: a path $f = g$ gives a homotopy $f \sim g$, but no rule goes back. This section derives the converse from univalence. F7 stated the result without proof (@thm:idty-ua-funext), and Chapters 1 to 3 used it only as a named hypothesis.

## What the proofs may use

We must not assume what we want to prove. Every result up to @thm:uafe-funext is proved from the following, and from nothing else:

- from Chapter 1: its types and rules, with the judgmental rules β and η for functions, @thm:mltt-based-induction, @prop:mltt-sigma-eta, @prop:mltt-true-false and the choice map @thm:mltt-choice-map;
- from F7: the identity type with J, transport and $\mathrm{ap}$, the groupoid laws (@thm:idty-groupoid), the equivalences of @def:idty-equivalence and the map $\mathrm{idtoeqv}$ of @def:idty-univalence;
- from Chapter 2, with proofs by path induction: homotopies (@def:pths-homotopy), loop spaces (@def:pths-loops), the laws of $\mathrm{ap}$ (@prop:pths-ap-laws) and the laws of transport (@prop:pths-transport-laws);
- from Chapter 2 also: the groupoid laws of @sec:pths-concatenation and naturality (@prop:pths-naturality, @cor:pths-homotopy-id);
- from Chapter 3: @lem:eqvt-biinv-inverse, @prop:eqvt-singleton, @prop:eqvt-retract-contractible, @thm:eqvt-adjointify, @thm:eqvt-contractible-fibres, @thm:eqvt-total and @thm:eqvt-fundamental-identity, with @lem:eqvt-fibre-paths, @lem:eqvt-fibres-agree and @lem:eqvt-homotopic-equivalence, which their proofs cite;
- the axiom and @thm:uafe-equivalence-induction from this chapter.

None of these needs function extensionality. The results of Chapters 1 to 3 that need it carry it as a hypothesis (@sec:mltt-axioms), and the results in the list do not. Equivalence induction uses only the axiom and Chapters 1 to 3. The examples of @sec:uafe-univalence also use the exchange of @ex:eqvt-swap and the composite of @prop:eqvt-two-of-three, which need nothing more. Where a proof below needs a path between functions, it gets one from the rule η or from $\mathrm{refl}$, never from a homotopy.

Let $A : \mathcal{U}_i$ and $P : A \to \mathcal{U}_j$. Then $\prod_{x : A} P(x)$ and $\sum_{x : A} P(x)$ are types of $\mathcal{U}_m$ with $m := \max(i, j)$, by cumulativity (@sec:mltt-universes). We use univalence for $\mathcal{U}_m$, and we say so at each step. For $f, g : \prod_{x : A} P(x)$, @def:pths-homotopy turns a path into a homotopy. We give this map a name:

$$ \mathrm{happly} : (f = g) \to (f \sim g), \qquad \mathrm{happly}(h) := \lambda x.\, \mathrm{ap}_{\mathrm{ev}_x}(h), $$

with $\mathrm{ev}_x(k) := k(x)$. Since $\mathrm{ap}$ computes on $\mathrm{refl}$, we have $\mathrm{happly}(\mathrm{refl}_f) \equiv \lambda x.\, \mathrm{refl}_{f(x)}$.

## Composition with an equivalence

::: lemma lem:uafe-postcompose (Composing with an equivalence afterwards) {lean="none: univalence is false in Lean, so the statement in Lean is empty"}
Let $A, B : \mathcal{U}_i$, $X : \mathcal{U}_j$ and $e : A \simeq B$. Then the map
$$ e \circ - : (X \to A) \to (X \to B), \qquad h \mapsto \lambda x.\, e(h(x)), $$
is an equivalence. The proof uses the axiom for $\mathcal{U}_i$.
:::

::: proof
We use @thm:uafe-equivalence-induction on the pair $(B, e)$, with the family $P(B, e) := \mathrm{biinv}(e \circ -)$. It lies in $\mathcal{U}_{\max(i, j)}$, and the theorem allows a family in any universe. So we need an element of $P(A, \mathrm{id}_A)$. Here $\mathrm{id}_A(h(x)) \equiv (\lambda y.\, y)(h(x)) \equiv h(x)$ by β, and $\lambda x.\, h(x) \equiv h$ by η. So $\mathrm{id}_A \circ - \equiv \lambda h.\, h$, and
$$ \bigl((\lambda h.\, h, \lambda h.\, \mathrm{refl}_h), (\lambda h.\, h, \lambda h.\, \mathrm{refl}_h)\bigr) : \mathrm{biinv}(\mathrm{id}_A \circ -) $$
is the element we need. Its homotopies are the paths $\mathrm{refl}_h$, so no path between functions is assumed.
:::

## Products of contractible types

::: theorem thm:uafe-weak-funext (Weak function extensionality) {lean="none: univalence is false in Lean, so the statement in Lean is empty"}
Let $A : \mathcal{U}_i$ and $P : A \to \mathcal{U}_j$, and let each $P(x)$ be contractible. Then $\prod_{x : A} P(x)$ is contractible.
:::

This statement is **weak function extensionality**. A product of one-point types has one point. The plan of the proof has four lines.

1. The projection $\mathrm{pr}_1 : \sum_{x : A} P(x) \to A$ is an equivalence.
2. So composing with it afterwards, $\alpha : (A \to \sum_{x : A} P(x)) \to (A \to A)$, is an equivalence.
3. So the fiber of $\alpha$ over $\mathrm{id}_A$ is contractible.
4. The product $\prod_{x : A} P(x)$ is a retract of this fiber, so it is contractible.

::: proof
Let $(c_x, k_x)$ be the given center and contraction of $P(x)$, with $k_x(u) : c_x = u$. Write $\Sigma P := \sum_{x : A} P(x)$.

Line 1. Put $s(x) := (x, c_x)$. Then $\mathrm{pr}_1(s(x)) \equiv x$ by the computation rule of $\mathrm{pr}_1$, so $x \mapsto \mathrm{refl}_x$ is a homotopy $\mathrm{pr}_1 \circ s \sim \mathrm{id}_A$. For the other homotopy we use Σ-induction: at $(x, u)$ we need $s(\mathrm{pr}_1(x, u)) \equiv (x, c_x) = (x, u)$, and $\mathrm{ap}_{v \mapsto (x, v)}(k_x(u))$ is such a path. Part 2 of @lem:eqvt-biinv-inverse gives an element of $\mathrm{biinv}(\mathrm{pr}_1)$.

Line 2. Both $\Sigma P$ and $A$ are types of $\mathcal{U}_m$. @lem:uafe-postcompose, with $X := A$ and with the axiom for $\mathcal{U}_m$, shows that $\alpha := \mathrm{pr}_1 \circ -$ is an equivalence. Here $\alpha(g) \equiv \lambda x.\, \mathrm{pr}_1(g(x))$.

Line 3. Part 1 of @lem:eqvt-biinv-inverse gives an inverse with two homotopies for $\alpha$. @thm:eqvt-adjointify makes it half adjoint data, and part 1 of @thm:eqvt-contractible-fibres shows that each fiber of $\alpha$ is contractible. In particular
$$ F := \mathrm{fib}_\alpha(\mathrm{id}_A) \equiv \sum_{g : A \to \Sigma P} \bigl(\alpha(g) = \mathrm{id}_A\bigr) $$
is contractible.

Line 4. Define $\varphi : \prod_{x : A} P(x) \to F$ by $\varphi(f) := (\lambda x.\, (x, f(x)), \mathrm{refl}_{\mathrm{id}_A})$. This is well typed, since $\alpha(\lambda x.\, (x, f(x))) \equiv \lambda x.\, \mathrm{pr}_1((x, f(x))) \equiv \lambda x.\, x \equiv \mathrm{id}_A$ by β and the rule of $\mathrm{pr}_1$. Define $\psi : F \to \prod_{x : A} P(x)$ by
$$ \psi(g, p) := \lambda x.\, \mathrm{transport}^P\bigl(\mathrm{happly}(p)(x), \mathrm{pr}_2(g(x))\bigr). $$
This is well typed: $\mathrm{happly}(p)(x) : \mathrm{pr}_1(g(x)) = x$ by β, and $\mathrm{pr}_2(g(x)) : P(\mathrm{pr}_1(g(x)))$. Now compute $\psi(\varphi(f))$. First $\mathrm{happly}(\mathrm{refl}_{\mathrm{id}_A})(x) \equiv \mathrm{refl}_x$, since $\mathrm{ap}$ computes on $\mathrm{refl}$. Next $\mathrm{pr}_2((x, f(x))) \equiv f(x)$, and transport along $\mathrm{refl}_x$ computes. So $\psi(\varphi(f)) \equiv \lambda x.\, f(x) \equiv f$ by η, and $\mathrm{refl}_f$ is a path $\psi(\varphi(f)) = f$. So $\prod_{x : A} P(x)$ is a retract of $F$, with section $\varphi$ and retraction $\psi$. By @prop:eqvt-retract-contractible it is contractible.
:::

The proof never compares two functions by their values. The only paths between functions that the proof builds are $\mathrm{refl}$, and the judgements β and η do the rest. @fig:uafe-funext shows the retract of line 4.

::: figure fig:uafe-funext {fig=f11-uafe-funext width=0.85}
The retract in the proof of @thm:uafe-weak-funext. A dependent function $f$ goes to its graph $x \mapsto (x, f(x))$, which lies over the identity of $A$. A point $(g, p)$ of the fiber goes back by transport of the second components along the paths $\mathrm{pr}_1(g(x)) = x$. The composite from the product to itself is the identity by computation.
:::

## Function extensionality

::: theorem thm:uafe-funext (Function extensionality) {lean="none: univalence is false in Lean, so the statement in Lean is empty"}
Let $A : \mathcal{U}_i$, $P : A \to \mathcal{U}_j$ and $f, g : \prod_{x : A} P(x)$. Then $\mathrm{happly} : (f = g) \to (f \sim g)$ is an equivalence. The proof uses the axiom for $\mathcal{U}_{\max(i, j)}$.
:::

The plan: fix $f$ and let $g$ vary. The maps $\mathrm{happly}$ form a family over $g$ that sends $\mathrm{refl}_f$ to $\lambda x.\, \mathrm{refl}_{f(x)}$. By the fundamental theorem it is enough to show that the type of all pairs $(g, H)$ with $H : f \sim g$ is contractible. The choice map turns this type into a product of singleton types.

::: proof
We work in $\mathcal{U}_m$, $m := \max(i, j)$, and apply the results of Chapter 3 with $\mathcal{U}_m$ as their universe. The base type is $\prod_{x : A} P(x)$ with the point $f$, and the family is $B(g) := f \sim g$ with $b := \lambda x.\, \mathrm{refl}_{f(x)}$. The family of maps $\mathrm{happly}$ sends $\mathrm{refl}_f$ to $b$ judgmentally, so $\mathrm{refl}_b$ is the path that the theorem asks for. By statement 2 implies statement 1 of @thm:eqvt-fundamental-identity, it is enough to prove that
$$ T := \sum_{g : \prod_{x : A} P(x)} \prod_{x : A} \bigl(f(x) = g(x)\bigr) $$
is contractible. Apply @thm:mltt-choice-map with $B(x) := P(x)$ and $R(x, u) := (f(x) = u)$. It gives maps
$$ \mathrm{back} : T \to \prod_{x : A} \sum_{u : P(x)} \bigl(f(x) = u\bigr), \qquad \mathrm{ac} : \prod_{x : A} \sum_{u : P(x)} \bigl(f(x) = u\bigr) \to T, $$
and a path $\mathrm{ac}(\mathrm{back}(w)) = w$ for each $w : T$. So $T$ is a retract of the product, with section $\mathrm{back}$ and retraction $\mathrm{ac}$. Each factor $\sum_{u : P(x)} (f(x) = u)$ is $\mathrm{singl}(f(x))$, which is contractible by @prop:eqvt-singleton and lies in $\mathcal{U}_j$. By @thm:uafe-weak-funext, with the axiom for $\mathcal{U}_m$, the product is contractible. By @prop:eqvt-retract-contractible, $T$ is contractible.
:::

The proof uses only the half of the choice map that has a path, $\mathrm{ac}(\mathrm{back}(w)) = w$. The other half gives only a homotopy before this theorem, and @sec:uafe-universal turns it into a path.

We call the inverse of $\mathrm{happly}$ given by part 1 of @lem:eqvt-biinv-inverse
$$ \mathrm{funext} : (f \sim g) \to (f = g), $$
with paths $\mathrm{happly}(\mathrm{funext}(H)) = H$ and $\mathrm{funext}(\mathrm{happly}(h)) = h$. So the named hypothesis of Chapters 1 to 3 is now discharged. In particular, part 3 of @prop:eqvt-type-formers gives an equivalence.

::: corollary cor:uafe-precompose (Composing with an equivalence first) {lean="none: the statement is about path types, and Lean's Eq is a Prop with proof irrelevance"}
Let $e : A \to A'$ be an equivalence and $B : A' \to \mathcal{U}$. Then $\Phi(s) := s \circ e$ is an equivalence from $\prod_{y : A'} B(y)$ to $\prod_{x : A} B(e(x))$.
:::

::: proof
@lem:eqvt-biinv-inverse and @thm:eqvt-adjointify give half adjoint data for $e$. Part 3 of @prop:eqvt-type-formers gives $\Psi$ and pointwise paths $\Psi(\Phi(s))(y) = s(y)$ and $\Phi(\Psi(t))(x) = t(x)$. @thm:uafe-funext turns them into paths $\Psi(\Phi(s)) = s$ and $\Phi(\Psi(t)) = t$. So $\Psi$ is an inverse with two homotopies, and part 2 of @lem:eqvt-biinv-inverse gives $\mathrm{biinv}(\Phi)$.
:::

The same method changes the family inside a product, one fiber at a time.

::: corollary cor:uafe-pi-fibrewise (A product of equivalences) {lean="none: the statement is about path types, and Lean's Eq is a Prop with proof irrelevance"}
Let $P, Q : A \to \mathcal{U}$, and let $e_x : P(x) \simeq Q(x)$ for each $x : A$. Then $\Phi(f) := \lambda x.\, e_x(f(x))$ is an equivalence from $\prod_{x : A} P(x)$ to $\prod_{x : A} Q(x)$.
:::

::: proof
For each $x$, part 1 of @lem:eqvt-biinv-inverse gives an inverse $(g_x, \eta_x, \varepsilon_x)$ of $e_x$ with two homotopies. Put $\Psi(k) := \lambda x.\, g_x(k(x))$. For $f : \prod_{x : A} P(x)$ and $x : A$, we have $\Psi(\Phi(f))(x) \equiv g_x(e_x(f(x)))$ by β, and $\eta_x(f(x))$ is a path from it to $f(x)$. In the same way, $\Phi(\Psi(k))(x) \equiv e_x(g_x(k(x)))$, and $\varepsilon_x(k(x))$ is a path to $k(x)$. @thm:uafe-funext turns both pointwise paths into paths $\Psi(\Phi(f)) = f$ and $\Phi(\Psi(k)) = k$. Part 2 of @lem:eqvt-biinv-inverse ends the proof.
:::

::: example ex:uafe-double (Two programs for doubling)
Define multiplication on $\mathbb{N}$ by recursion on the second argument, $m \cdot 0 := 0$ and $m \cdot \mathrm{succ}(n) := m \cdot n + m$, and put $2 := \mathrm{succ}(\mathrm{succ}(0))$. Let $d(n) := n + n$ and $t(n) := 2 \cdot n$. The rules do not compute $\lambda n.\, n + n$ to $\lambda n.\, 2 \cdot n$, since both bodies wait for the variable $n$. We build $H : d \sim t$ by induction on $n$.

First a lemma, $L(m, n) : \mathrm{succ}(m) + n = \mathrm{succ}(m + n)$, by induction on $n$. At $0$ both sides compute to $\mathrm{succ}(m)$, and $L(m, 0) := \mathrm{refl}$. At $\mathrm{succ}(n)$ the left side computes to $\mathrm{succ}(\mathrm{succ}(m) + n)$ and the right side to $\mathrm{succ}(\mathrm{succ}(m + n))$, and $L(m, \mathrm{succ}(n)) := \mathrm{ap}_{\mathrm{succ}}(L(m, n))$.

Now $d(0) \equiv 0 \equiv t(0)$, and $H(0) := \mathrm{refl}_0$. Addition computes on its second argument, so
$$ t(\mathrm{succ}(n)) \equiv 2 \cdot n + 2 \equiv \mathrm{succ}(\mathrm{succ}(2 \cdot n)), \qquad d(\mathrm{succ}(n)) \equiv \mathrm{succ}(\mathrm{succ}(n) + n). $$
Put $H(\mathrm{succ}(n)) := \mathrm{ap}_{\mathrm{succ}}(L(n, n)) \bullet \mathrm{ap}_{\mathrm{succ} \circ \mathrm{succ}}(H(n))$. The first path goes to $\mathrm{succ}(\mathrm{succ}(n + n))$, and the second one goes on to $\mathrm{succ}(\mathrm{succ}(2 \cdot n))$. So $\mathrm{funext}(H) : d = t$. Before this section the pointwise paths $H(n)$ were all we had.
:::

::: check chk:uafe-funext

1. In line 4 of the proof of @thm:uafe-weak-funext, which rules make $\psi(\varphi(f)) \equiv f$ a judgement?
2. Why does the proof of @lem:uafe-postcompose not need a path between functions?
3. Let $A : \mathcal{U}_0$ and $P : A \to \mathcal{U}_2$. Which universe has the axiom that @thm:uafe-funext uses for functions in $\prod_{x : A} P(x)$?
:::
