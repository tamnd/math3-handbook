---
title: Propositional truncation and logic
---

This section adds the propositional truncation $\lVert A \rVert$ to the type theory, as the case $n = -1$ of the third scheme of @sec:mltt-axioms. Then we use it for logic: "there merely exists" and "merely or". The section ends with three facts on choice. A function that is unique up to paths can be taken out of a truncation. A choice of an element from $\lVert A \rVert$ for all $A$ at once contradicts univalence. The axiom of choice for sets is a named hypothesis, and this chapter does not assume it.

## The rules

::: definition def:trnc-propositional (Propositional truncation) {lean="none: Lean's Nonempty is a Prop with a proof irrelevant equality, so the induction rule into families of propositions in all universes and the judgement on points have no content there"}
Let $A : \mathcal{U}_i$. The **propositional truncation** of $A$ is a type $\lVert A \rVert$ with these rules.

1. Formation: $\lVert A \rVert$ is a type of $\mathcal{U}_i$.
2. Constructors: a point $\lvert a \rvert : \lVert A \rVert$ for each $a : A$, and an element $\tau_A : \mathrm{isProp}(\lVert A \rVert)$.
3. Induction: let $P : \lVert A \rVert \to \mathcal{U}_j$, for any universe $\mathcal{U}_j$, with $\sigma : \prod_{z : \lVert A \rVert} \mathrm{isProp}(P(z))$, and let $d : \prod_{a : A} P(\lvert a \rvert)$. Then there is a function $\mathrm{ind}_{\lVert \cdot \rVert}(P, \sigma, d) : \prod_{z : \lVert A \rVert} P(z)$.
4. Computation: $\mathrm{ind}_{\lVert \cdot \rVert}(P, \sigma, d)(\lvert a \rvert) \equiv d(a)$ for each $a : A$, by a judgement.

We call $\lvert a \rvert$ the truncation of $a$, and we say that $A$ is merely inhabited if we have an element of $\lVert A \rVert$.
:::

The rules belong to the case $n = -1$ of the scheme for $\lVert A \rVert_n$ in @sec:mltt-axioms, which @def:trnc-n states in full. We write $\lVert A \rVert$ for $\lVert A \rVert_{-1}$ and $\lvert a \rvert$ for $\lvert a \rvert_{-1}$, and the rules above come from the rules of @def:trnc-n at $n = -1$. The two forms differ in one point. The scheme uses $\mathrm{isTrunc}_{-1}$ where the rules above use $\mathrm{isProp}$. By @prop:ntyp-prop-characterization there are maps both ways between $\mathrm{isTrunc}_{-1}(X)$ and $\mathrm{isProp}(X)$ for each type $X$, with no axiom. So put $\tau_A(u, v) := \mathrm{pr}_1(\tau^{-1}_A(u, v))$, where $\tau^{-1}_A$ is the constructor of @def:trnc-n at level $-1$. For the induction, turn $\sigma$ into a proof that each $P(z)$ is a $(-1)$-type, and use the rule of the scheme. The computation rule stays a judgement. So the volume has one theory of truncations, not two.

There is no computation rule for $\tau_A$. Its values are paths in $\lVert A \rVert$, and any two paths between two points of a proposition are equal, by @prop:ntyp-prop-characterization. So a rule for them would say nothing new. The proof $\sigma$ is part of the data of the induction rule. @sec:mltt-axioms shows that the rule fails without it: with the family $\mathbf{2}$ it would give $0_{\mathbf{2}} = 1_{\mathbf{2}}$.

The most common use of the rule has a constant family.

::: corollary cor:trnc-recursion (Maps into a proposition) {lean="none: Lean's Nonempty.elim does this for a Prop, whose equality is proof irrelevant, so the judgement on points has no content there"}
Let $A : \mathcal{U}_i$, let $B : \mathcal{U}_j$ be a proposition, and let $f : A \to B$. Then there is a map $\bar f : \lVert A \rVert \to B$ with $\bar f(\lvert a \rvert) \equiv f(a)$ for each $a : A$.
:::

::: proof
Apply @def:trnc-propositional to the constant family $P(z) := B$, with $\sigma(z)$ the given proof that $B$ is a proposition and $d := f$. The computation rule gives the judgement.
:::

The volume takes the rules of @def:trnc-propositional as a scheme, as it does for the circle and the pushout. Two constructions from other rules are known, and we cite them without proof. The first is the hub and spoke construction, which builds $\lVert A \rVert_n$ from spheres and pushouts [@hottbook2013, Sections 6.7 and 7.3]. The second is the join construction of Rijke. It builds the image of a map, and from it the $n$-truncation for each $n \ge -1$, in a univalent universe that is closed under coequalizers [@rijke2017]. No proof in this volume uses either construction.

## Logic with truncations

In @sec:mltt-logic a statement is a type, and its proof is an element. For "there is" this reading gives a $\Sigma$-type, and an element of it names a witness. The truncation gives a second reading that names no witness.

::: definition def:trnc-logic (Mere existence and merely or) {lean="none: Lean's Exists and Or are Props with a proof irrelevant equality; the truncation of a Σ-type in a univalent universe has no counterpart there"}
Let $A : \mathcal{U}_i$, $P : A \to \mathcal{U}_j$ and $B : \mathcal{U}_j$.

1. The **mere existence** of an $x$ with $P(x)$ is the type
$$ \exists_{x : A} P(x) := \Bigl\lVert \sum_{x : A} P(x) \Bigr\rVert. $$
We read it as "there merely is an $x : A$ with $P(x)$".
2. The type $A \lor B := \lVert A + B \rVert$ is read "merely $A$ or $B$".

Both are propositions, by the constructor $\tau$.
:::

From now on we fix the words. "There is an $x$ with $P(x)$" and "some $x$ has $P(x)$" mean an element of $\sum_{x : A} P(x)$. "There merely is" means an element of $\exists_{x : A} P(x)$. "$A$ or $B$" means an element of $A + B$, and "merely $A$ or $B$" means an element of $A \lor B$. "$A$ exactly when $B$" means maps $A \to B$ and $B \to A$. When $A$ and $B$ are propositions, these maps form an equivalence by @lem:ntyp-logical-equivalence.

The table lists the logic of propositions. Let $P$ and $Q$ be propositions, and let $R : A \to \mathcal{U}_j$ be a family of propositions.

| Statement | Type | Why it is a proposition |
| --- | --- | --- |
| true | $\mathbf{1}$ | @prop:ntyp-prop-characterization |
| false | $\mathbf{0}$ | @prop:ntyp-prop-characterization |
| $P$ and $Q$ | $P \times Q$ | part 3 of @thm:ntyp-closure |
| $P$ implies $Q$ | $P \to Q$ | part 4 of @thm:ntyp-closure |
| for all $x$, $R(x)$ | $\prod_{x : A} R(x)$ | part 4 of @thm:ntyp-closure |
| merely $P$ or $Q$ | $\lVert P + Q \rVert$ | the constructor $\tau$ |
| there merely is $x$ with $R(x)$ | $\lVert \sum_{x : A} R(x) \rVert$ | the constructor $\tau$ |

Only the last two rows need the truncation. The sum $P + Q$ is a proposition only if $P$ and $Q$ exclude each other (@exr:ntyp-sum-prop). The $\Sigma$-type is not a proposition in general, as the next example shows.

::: example ex:trnc-ninety-one (A divisor of 91 with and without data)
For $d, n : \mathbb{N}$ put $(d \mid n) := \sum_{k : \mathbb{N}} (d \cdot k = n)$. Consider the statement "some number divides $91$ and is not $1$ or $91$". As data it is the type
$$ D := \sum_{d : \mathbb{N}} (d \mid 91) \times \neg(d = 1) \times \neg(d = 91). $$
Since $91 = 7 \cdot 13$, the type $D$ has an element $w_7$ with first component $7$ and an element $w_{13}$ with first component $13$. A path $w_7 = w_{13}$ would give $7 = 13$ by $\mathrm{ap}_{\mathrm{pr}_1}$, and @prop:pths-nat-codes refutes this path. So $D$ is not a proposition. A proof of $D$ names a divisor.

The mere statement is $\lVert D \rVert$. It has the points $\lvert w_7 \rvert$ and $\lvert w_{13} \rvert$, and $\tau_D$ makes them equal. A map $\lVert D \rVert \to \mathbb{N}$ that sends $\lvert w \rvert$ to $\mathrm{pr}_1(w)$ would send two equal points to $7$ and $13$. So @cor:trnc-recursion does not apply, and no map out of $\lVert D \rVert$ reads off the divisor of each $w$. The statement "$91$ is not prime" is a proposition, and it follows from $\lVert D \rVert$.
:::

The rule of a truncation gives maps only into propositions. So a proof that uses this rule to go from $\lVert D \rVert$ to a goal must first check that the goal is a proposition. For another goal one needs more: a unique witness, as in @prop:trnc-unique-choice below, or the results of @sec:trnc-known.

## Unique choice

::: proposition prop:trnc-unique-choice (Unique choice) {lean="none: Lean's Classical.choose gives this from an axiom; here the proof uses no axiom, and Lean's Exists is a Prop with a proof irrelevant equality"}
Let $A$ and $B$ be types and $R : A \to B \to \mathcal{U}_j$ a family with each $R(a, b)$ a proposition. Let
$$ e : \prod_{a : A} \Bigl\lVert \sum_{b : B} R(a, b) \Bigr\rVert, \qquad u : \prod_{a : A} \prod_{b, b' : B} R(a, b) \to R(a, b') \to (b = b'). $$
Then there is a function $g : A \to B$ with an element of $\prod_{a : A} R(a, g(a))$. The proof uses no axiom.
:::

::: proof
Fix $a : A$ and put $S(a) := \sum_{b : B} R(a, b)$. First, $S(a)$ is a proposition. Let $(b, r), (b', r') : S(a)$. Then $p := u(a, b, b', r, r') : b = b'$. The elements $\mathrm{transport}^{R(a, -)}(p, r)$ and $r'$ of $R(a, b')$ are equal, since $R(a, b')$ is a proposition. So @thm:pths-sigma-paths gives a path $(b, r) = (b', r')$.

Now @cor:trnc-recursion with the identity of $S(a)$ gives a map $\lVert S(a) \rVert \to S(a)$. Apply it to $e(a)$ and call the result $c(a)$. Put $g(a) := \mathrm{pr}_1(c(a))$. Then $\mathrm{pr}_2(c(a)) : R(a, g(a))$, which is the second claim.
:::

Each hypothesis is needed. Without $u$, let $A := \mathbf{1}$, let $B := Y$ for a type $Y$, and let $R(\star, y) := \mathbf{1}$. Then $e$ comes from an element of $\lVert Y \rVert$, and the conclusion would give $g(\star) : Y$. So we would have a map $\lVert Y \rVert \to Y$ for every type $Y$, and the next result refutes that. The hypothesis that each $R(a, b)$ is a proposition is also needed. Let $A := \mathbf{1}$, $B := \mathbf{1}$ and $R(\star, \star) := Y$ for a type $Y$. Then $u$ exists, since $\mathbf{1}$ is contractible. The conclusion would again give $Y$ from $\lVert Y \rVert$ for every type $Y$.

## No choice for all types

For one type $A$ a map $\lVert A \rVert \to A$ can exist. It exists if $A$ has an element $a$: take the constant map at $a$. It exists if $A$ is a proposition, by @cor:trnc-recursion. What fails is one function that works for all types at once. The proof follows that of @thm:ntyp-no-naive-negation.

::: proposition prop:trnc-no-global-choice (No choice for all types) {lean="none: univalence is false in Lean, so the statement in Lean is empty"}
The type
$$ \Bigl(\prod_{A : \mathcal{U}_i} \lVert A \rVert \to A\Bigr) \to \mathbf{0} $$
has an element. The proof uses the univalence axiom for $\mathcal{U}_i$, and no function extensionality.
:::

::: proof
Let $f : \prod_{A : \mathcal{U}_i} \lVert A \rVert \to A$. We construct an element of $\mathbf{0}$ in seven steps.

1. The type $\mathbf{2}$ lies in $\mathcal{U}_0$ and so in $\mathcal{U}_i$. Let $\mathrm{exch} : \mathbf{2} \simeq \mathbf{2}$ be the exchange of @ex:uafe-exchange. The axiom for $\mathcal{U}_i$ gives $p := \mathrm{ua}(\mathrm{exch}) : \mathbf{2} = \mathbf{2}$ in $\mathcal{U}_i$.
2. Put $P(X) := \lVert X \rVert \to X$ for $X : \mathcal{U}_i$. Then $f(\mathbf{2}) : P(\mathbf{2})$, and @def:pths-apd gives $\mathrm{apd}_f(p) : \mathrm{transport}^P(p, f(\mathbf{2})) = f(\mathbf{2})$.
3. The transport of a function. The family $P$ has the function types from $X \mapsto \lVert X \rVert$ to $X \mapsto X$. By @prop:pths-transport-functions the left side of step 2 is equal to
$$ \lambda v.\, \mathrm{transport}^{X \mapsto X}\bigl(p, f(\mathbf{2})(\mathrm{transport}^{X \mapsto \lVert X \rVert}(p^{-1}, v))\bigr). $$
With $\mathrm{apd}_f(p)$ we get a path $h$ from this function to $f(\mathbf{2})$.
4. The transport of a point $\lvert x \rvert$. For every path $q : X = Y$ in $\mathcal{U}_i$ and $x : X$ there is a path
$$ \mathrm{transport}^{X \mapsto \lVert X \rVert}(q, \lvert x \rvert) = \lvert \mathrm{transport}^{X \mapsto X}(q, x) \rvert, $$
by based path induction on $q$: at $\mathrm{refl}$ both sides compute to $\lvert x \rvert$. With $q := p^{-1}$ and part 2 of @lem:uafe-transport-ua, the transport of $\lvert x \rvert$ along $p^{-1}$ is $\lvert \mathrm{exch}^{-1}(x) \rvert$. Here $\mathrm{exch}^{-1}(x) = \mathrm{exch}(x)$, which differs from $x$. But $\lVert \mathbf{2} \rVert$ is a proposition by $\tau_{\mathbf{2}}$, so $\lvert \mathrm{exch}(x) \rvert = \lvert x \rvert$, and the transport of $\lvert x \rvert$ along $p^{-1}$ is equal to $\lvert x \rvert$. For this last path $\tau_{\mathbf{2}}$ is enough. The computation shows what the transport does.
5. Put $u := \lvert 0_{\mathbf{2}} \rvert$ and $\mathrm{ev}_u(k) := k(u)$. Then $\mathrm{ap}_{\mathrm{ev}_u}(h)$ is a path
$$ \mathrm{transport}^{X \mapsto X}\bigl(p, f(\mathbf{2})(\mathrm{transport}^{X \mapsto \lVert X \rVert}(p^{-1}, u))\bigr) = f(\mathbf{2})(u). $$
This needs no function extensionality, since $\mathrm{ap}$ of an evaluation always exists. Step 4 and $\mathrm{ap}$ of $w \mapsto \mathrm{transport}^{X \mapsto X}(p, f(\mathbf{2})(w))$ replace the inner transport by $u$. With $b := f(\mathbf{2})(u)$ we get a path $\mathrm{transport}^{X \mapsto X}(p, b) = b$.
6. By part 1 of @lem:uafe-transport-ua, $\mathrm{transport}^{X \mapsto X}(\mathrm{ua}(\mathrm{exch}), b) = \mathrm{exch}(b)$. So there is a path $\mathrm{exch}(b) = b$.
7. No element of $\mathbf{2}$ is fixed by $\mathrm{exch}$, by step 7 of the proof of @thm:ntyp-no-naive-negation, which uses @prop:mltt-true-false. Applied to $c := b$ and the path of step 6, it gives an element of $\mathbf{0}$.
:::

Where does the proof use that the codomain is $A$ and not a proposition? In step 7. If $f(A)$ went into a proposition, the fixed point $b$ would be no contradiction. The proof also shows what goes wrong for $\neg\neg A \to A$ in @thm:ntyp-no-naive-negation. There step 5 needed function extensionality to see that $\neg\neg\mathbf{2}$ is a proposition. Here the constructor $\tau$ gives this for free.

## Choice for sets as a hypothesis

The axiom of choice says that a family of merely inhabited sets has a merely existing choice function. We state it with its universe levels. Recall that a set is a $0$-type.

::: definition def:trnc-ac (Axiom of choice for sets) {lean="none: Lean's Classical.choice is an axiom on Nonempty, a Prop with a proof irrelevant equality, so the restriction to sets and the truncated conclusion have no content there"}
For universes $\mathcal{U}_i$ and $\mathcal{U}_j$, the axiom of choice $\mathrm{AC}_{i, j}$ is the type of functions that give, for each set $X : \mathcal{U}_i$ and each family $Y : X \to \mathcal{U}_j$ of sets, a map
$$ \Bigl(\prod_{x : X} \lVert Y(x) \rVert\Bigr) \to \Bigl\lVert \prod_{x : X} Y(x) \Bigr\rVert. $$
It quantifies over $\mathcal{U}_i$ and over $X \to \mathcal{U}_j$. So it is a type of $\mathcal{U}_{\max(i, j) + 1}$.
:::

The conclusion is truncated. It asks for a choice function that merely exists, not for a named one. Both the index $X$ and the fibers $Y(x)$ are sets. The 2013 book shows that the axiom fails for some type $X$ that is not a set, with sets as fibers [@hottbook2013, Lemma 3.8.5]. The book also says that $\mathrm{AC}$ for sets and $\mathrm{LEM}$ of @def:ntyp-lem can be assumed without contradiction [@hottbook2013, Sections 3.4 and 3.8]. We do not use these claims.

This chapter assumes neither $\mathrm{AC}_{i, j}$ nor $\mathrm{LEM}_i$ nor $\mathrm{PR}_i$ of @def:ntyp-resizing. A proof that needs one of them names it as a hypothesis. @exr:trnc-diaconescu proves that $\mathrm{AC}_{i, i}$ gives $\mathrm{LEM}_i$, which is the theorem of Diaconescu in a new setting. F7 proves [[diaconescu-theorem|Diaconescu's theorem]] in the type theory of Lean (@thm:lkern-diaconescu) [@diaconescu1975].

::: check chk:trnc-propositional

1. Let $B$ be a type that is not a proposition. Why does @cor:trnc-recursion not give a map $\lVert B \rVert \to B$ from the identity of $B$?
2. In step 4 of the proof of @prop:trnc-no-global-choice, the transport of $\lvert 0_{\mathbf{2}} \rvert$ is $\lvert 1_{\mathbf{2}} \rvert$. Why is this equal to $\lvert 0_{\mathbf{2}} \rvert$?
3. Is $\exists_{d : \mathbb{N}} (d \mid 91) \times \neg(d = 1) \times \neg(d = 91)$ a proposition? Is there a map from it to $\mathbb{N}$ that sends $\lvert w \rvert$ to the divisor $\mathrm{pr}_1(w)$ for each $w : D$?
:::
