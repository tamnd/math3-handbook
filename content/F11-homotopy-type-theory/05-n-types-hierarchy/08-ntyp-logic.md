---
title: Logic with propositions
---

In @sec:mltt-logic a type is read as a statement, and an element of the type is a proof of it. With univalence this reading needs care. A type such as $\mathbf{2}$ has two different proofs, and a function on all types must treat the two the same way. This section shows the effect: no function picks an element of $A$ from a proof of $\neg\neg A$ for all types $A$ at once. Then we state excluded middle and resizing for propositions only, as hypotheses that a theorem names.

## No choice from a double negation

Recall that $\neg B := B \to \mathbf{0}$. For every type $A$ there is a map $A \to \neg\neg A$, namely $a \mapsto \lambda n.\, n(a)$. The map in the other direction is the problem.

::: theorem thm:ntyp-no-naive-negation (No uniform double negation elimination) {lean="none: the proof uses univalence, which contradicts proof irrelevance in Lean, and the statement is false there, since classical logic gives such a function"}
The type
$$ \Bigl(\prod_{A : \mathcal{U}_i} \neg\neg A \to A\Bigr) \to \mathbf{0} $$
has an element. The proof uses the axiom for $\mathcal{U}_i$.
:::

::: proof
Let $f : \prod_{A : \mathcal{U}_i} \neg\neg A \to A$. We construct an element of $\mathbf{0}$ in eight steps.

1. The type $\mathbf{2}$ lies in $\mathcal{U}_0$ and so in $\mathcal{U}_i$. Let $\mathrm{exch} : \mathbf{2} \simeq \mathbf{2}$ be the exchange of @ex:uafe-exchange, and put $p := \mathrm{ua}(\mathrm{exch}) : \mathbf{2} = \mathbf{2}$ in $\mathcal{U}_i$.
2. Let $P(X) := \neg\neg X \to X$ for $X : \mathcal{U}_i$. Then $f(\mathbf{2}) : P(\mathbf{2})$, and @def:pths-apd gives the path $\mathrm{apd}_f(p) : \mathrm{transport}^P(p, f(\mathbf{2})) = f(\mathbf{2})$.
3. The family $P$ is a family of function types, from $X \mapsto \neg\neg X$ to $X \mapsto X$. So @prop:pths-transport-functions gives a path from the left side of step 2 to the function
$$ \lambda v.\, \mathrm{transport}^{X \mapsto X}\bigl(p, f(\mathbf{2})(\mathrm{transport}^{X \mapsto \neg\neg X}(p^{-1}, v))\bigr). $$
Inversion and concatenation with $\mathrm{apd}_f(p)$ give a path $h$ from this function to $f(\mathbf{2})$.
4. Let $u : \neg\neg\mathbf{2}$ be any element. The function $\mathrm{ev}_u(k) := k(u)$ gives $\mathrm{ap}_{\mathrm{ev}_u}(h)$, which is a path
$$ \mathrm{transport}^{X \mapsto X}\bigl(p, f(\mathbf{2})(\mathrm{transport}^{X \mapsto \neg\neg X}(p^{-1}, u))\bigr) = f(\mathbf{2})(u). $$
This step needs no function extensionality, since $\mathrm{ap}$ of an evaluation is always available.
5. The type $\neg\neg\mathbf{2}$ is a proposition, since $\neg B$ is a proposition for every $B : \mathcal{U}_i$ (@exr:ntyp-negation-prop). So there is a path $\mathrm{transport}^{X \mapsto \neg\neg X}(p^{-1}, u) = u$. This is the one step that uses @thm:uafe-funext. Apply $\mathrm{ap}$ of $w \mapsto \mathrm{transport}^{X \mapsto X}(p, f(\mathbf{2})(w))$ to this path, and concatenate its inverse with step 4. Put $b := f(\mathbf{2})(u)$. We get a path $\mathrm{transport}^{X \mapsto X}(p, b) = b$.
6. By @lem:uafe-transport-ua, $\mathrm{transport}^{X \mapsto X}(\mathrm{ua}(\mathrm{exch}), b) = \mathrm{exch}(b)$. So there is a path $\mathrm{exch}(b) = b$.
7. No element of $\mathbf{2}$ is fixed by the exchange: $\prod_{c : \mathbf{2}} (\mathrm{exch}(c) = c) \to \mathbf{0}$ has an element. We use induction on $c$. For $c \equiv 0_{\mathbf{2}}$ we have $\mathrm{exch}(c) \equiv 1_{\mathbf{2}}$, so a path $1_{\mathbf{2}} = 0_{\mathbf{2}}$ is given. Its inverse goes into $\mathbf{0}$ by @prop:mltt-true-false. For $c \equiv 1_{\mathbf{2}}$ the given path has the type $0_{\mathbf{2}} = 1_{\mathbf{2}}$, and @prop:mltt-true-false applies directly.
8. It remains to choose $u$. Put $u := \lambda w.\, w(0_{\mathbf{2}})$, an element of $\neg\neg\mathbf{2}$. Step 7 at $c := b$, applied to the path of step 6, gives an element of $\mathbf{0}$.
:::

The proof is short because the value $f(\mathbf{2})(u)$ is a fixed element of $\mathbf{2}$, but $\mathrm{apd}_f$ forces it to be equal to its own exchange. Without univalence the path $p$ is not available, and the argument fails at step 1. @prop:mltt-double-negation is no contradiction: for each single type $A$ the type $\neg\neg(A + \neg A)$ has an element. What univalence refutes is one function that works uniformly for all types.

The same conclusion holds for the unrestricted excluded middle, since it gives a double negation elimination.

::: corollary cor:ntyp-no-naive-lem (No excluded middle for all types) {lean="none: the proof uses univalence, which contradicts proof irrelevance in Lean, and the statement is false there, since classical logic gives excluded middle for all types"}
The type $\bigl(\prod_{A : \mathcal{U}_i} A + \neg A\bigr) \to \mathbf{0}$ has an element. The proof uses the axiom for $\mathcal{U}_i$.
:::

::: proof
Let $g : \prod_{A : \mathcal{U}_i} A + \neg A$. For $A : \mathcal{U}_i$ and $w : \neg\neg A$, define $f(A)(w)$ by induction on $g(A)$. In the case $\mathrm{inl}(a)$ put $f(A)(w) := a$. In the case $\mathrm{inr}(n)$ we have $w(n) : \mathbf{0}$, and we put $f(A)(w) := \mathrm{ind}_{\mathbf{0}}(w(n))$. Now @thm:ntyp-no-naive-negation applied to $f$ gives an element of $\mathbf{0}$.
:::

## Excluded middle as a hypothesis

The trouble in the proof came from a type with two different elements. For a proposition, any two elements are equal, so every map from it to itself fixes each element up to a path. Then step 7 gives no contradiction. This is why excluded middle is stated for propositions only.

::: definition def:ntyp-lem (Excluded middle for propositions) {lean="none: Lean's excluded middle is a theorem about its own universe of propositions, which is another notion, and math3-lean has no tie yet"}
In the universe $\mathcal{U}_i$, **excluded middle for propositions** is the type
$$ \mathrm{LEM}_i := \prod_{P : \mathcal{U}_i} \mathrm{isProp}(P) \to P + \neg P. $$
It is a type of $\mathcal{U}_{i+1}$, since it quantifies over $\mathcal{U}_i$.
:::

$\mathrm{LEM}_i$ is a proposition. For a proposition $P$, the type $P + \neg P$ is a proposition by @exr:ntyp-sum-prop, since $\neg P$ is a proposition and $P \times \neg P$ is empty. Then part 4 of @thm:ntyp-closure, used twice, makes the product over $P$ a proposition. This uses the axiom for $\mathcal{U}_{i+1}$. So $\mathrm{LEM}_i$ asks for no choice of data: it is a property of the universe $\mathcal{U}_i$.

$\mathrm{LEM}_i$ is not a theorem of our type theory. But it is not refuted either. The HoTT book says that it "may be consistently assumed as an axiom" [@hottbook2013, Section 3.4], and the book adds that the form for all types is not. In this handbook, $\mathrm{LEM}_i$ is never used silently. A result that needs it carries it as a hypothesis, as in "if $\mathrm{LEM}_0$ has an element, then ...". Such a result is a function out of $\mathrm{LEM}_0$, and it says nothing when $\mathrm{LEM}_0$ is empty.

Because $\mathrm{LEM}_{i+1}$ quantifies over $\mathcal{U}_{i+1}$, and $\mathcal{U}_i$ is part of $\mathcal{U}_{i+1}$ by cumulativity, an element of $\mathrm{LEM}_{i+1}$ gives an element of $\mathrm{LEM}_i$. We never use a map in the other direction.

## Resizing as a hypothesis

Write $\mathrm{hProp}_{\mathcal{U}_i} := \sum_{P : \mathcal{U}_i} \mathrm{isProp}(P)$, a type of $\mathcal{U}_{i+1}$, as in @sec:ntyp-propositions. By cumulativity each $P : \mathcal{U}_i$ is also an element of $\mathcal{U}_{i+1}$, with the same type $\mathrm{isProp}(P)$. So there is a map
$$ \iota_i : \mathrm{hProp}_{\mathcal{U}_i} \to \mathrm{hProp}_{\mathcal{U}_{i+1}}, \qquad \iota_i(P, s) := (P, s). $$

::: definition def:ntyp-resizing (Propositional resizing) {lean="none: Lean's universe of propositions is impredicative by a rule of its kernel, which is another notion, and math3-lean has no tie yet"}
For the universe $\mathcal{U}_i$, **propositional resizing** is the type $\mathrm{PR}_i := \mathrm{biinv}(\iota_i)$, which says that the inclusion $\iota_i$ is an equivalence. It is a type of $\mathcal{U}_{i+2}$.
:::

Each part of an element of $\mathrm{PR}_i$ is plain data: a map back from $\mathrm{hProp}_{\mathcal{U}_{i+1}}$ and two homotopies. By part 2 of @thm:uafe-equivalence-property, $\mathrm{biinv}(\iota_i)$ is contractible as soon as it has an element. This uses the axiom for $\mathcal{U}_{i+2}$. A contractible type is a proposition (@prop:ntyp-cumulative), so @lem:ntyp-level-inhabited with $n = -1$ makes $\mathrm{biinv}(\iota_i)$ a proposition. So $\mathrm{PR}_i$ is again a property. With $\mathrm{PR}_i$, every proposition of $\mathcal{U}_{i+1}$ is equal to one of $\mathcal{U}_i$. For example the type $\mathrm{LEM}_i$, which lives in $\mathcal{U}_{i+1}$, then has a copy in $\mathcal{U}_i$. The HoTT book says that it "is consistent to suppose" this [@hottbook2013, Section 3.5]. We treat $\mathrm{PR}_i$ as we treat $\mathrm{LEM}_i$: as a named hypothesis, at an exact universe level. @exr:ntyp-lem-two shows that $\mathrm{LEM}_{i+1}$ gives $\mathrm{PR}_i$.

## What comes next: types with a loop

In this chapter, every type that we proved is not a set is built from a universe. Chapter 6 adds a new kind of type, given by points and paths: the circle $S^1$, with one point and one loop. Chapter 6 shows that this loop is not $\mathrm{refl}$, so the circle is not a set. The circle is built without a universe, but the proof that its loop is not trivial uses the axiom for $\mathcal{U}_0$. Chapter 7 then builds the truncations, which turn any type into a proposition, a set or an $n$-type. With them, "there is" no longer needs to mean data.

::: check chk:ntyp-logic

1. In step 5 of the proof of @thm:ntyp-no-naive-negation, why is it important that $\neg\neg\mathbf{2}$ is a proposition?
2. Why does $\mathrm{LEM}_i$ live in $\mathcal{U}_{i+1}$ and not in $\mathcal{U}_i$?
3. Is $\neg\neg A \to A$ a theorem for each proposition $A$ if $\mathrm{LEM}_i$ has an element?
:::
