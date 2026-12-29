---
title: Coverings and actions
---

In @ex:scir-double of Chapter 8 a family over $S^1$ has the fiber $\mathbf{2}$, and transport along $\mathrm{loop}$ swaps the two points. The family is fixed by these two data: the fiber over $\mathrm{base}$, and what the loop does to it. In this section we show the same for each family of sets over a pointed $0$-connected type $A$. The fiber over the base point is a set, and each loop acts on it by transport. Conversely, a set with an action of $\pi_1(A)$ gives a family of sets over $A$.

## Coverings and actions

Recall from @thm:ntyp-type-of-types that $\mathcal{U}_i^{\leq 0} := \sum_{X : \mathcal{U}_i} \mathrm{isSet}(X)$ is the type of sets in $\mathcal{U}_i$. We write $X$ for an element $(X, \sigma)$.

::: definition def:hfib-covering (Covering of a type) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so a family of sets over a higher type has no counterpart there"}
Let $A : \mathcal{U}_i$. A **covering of a type** $A$ is a family $P : A \to \mathcal{U}_i^{\leq 0}$ of sets. The type of coverings of $A$ is $\mathrm{Cov}(A) := (A \to \mathcal{U}_i^{\leq 0})$, a type of $\mathcal{U}_{i+1}$. A map of coverings $P \to P'$ is a family $h : \prod_{a : A} (P(a) \to P'(a))$.
:::

In Volume G5 a covering is a map $p : \tilde X \to X$ with a local condition (@def:covr-covering). Here no condition is needed: the total space $\sum_{a : A} P(a)$ with its first projection plays the part of $p$, and the fibers are sets.

Let $G$ be a group in $\mathcal{U}_i$, that is, a set with a product, a unit and inverses that satisfy the laws of a group. A $G$-set is a set $X : \mathcal{U}_i$ with an action $m : G \to X \to X$ in the sense of @def:act-action of Volume A3. We write $g \cdot x := m(g, x)$, and the laws are $1 \cdot x = x$ and $(gh) \cdot x = g \cdot (h \cdot x)$. The type of $G$-sets is
$$ \mathrm{Act}(G) := \sum_{X : \mathcal{U}_i} \mathrm{isSet}(X) \times \sum_{m : G \to X \to X} L(X, m), $$
where $L(X, m)$ is the product of the two laws over all $g, h : G$ and $x : X$. Each $L(X, m)$ is a proposition, by parts 4 and 3 of @thm:ntyp-closure, since $X$ is a set. A map $e : X \to Y$ of $G$-sets is equivariant if $e(g \cdot x) = g \cdot e(x)$ for all $g$ and $x$.

The next lemma describes the paths in $\mathrm{Act}(G)$. We state it for each type $G$ and each family of propositions $L$, since @sec:hfib-universal uses it with $G := \mathbf{1}$.

::: lemma lem:hfib-action-paths (Paths between sets with structure) {lean="none: univalence is false in Lean, so this description of paths in a type of structures has no counterpart there"}
Let $G : \mathcal{U}_i$, and let $L(X, m)$ be a proposition for each $X : \mathcal{U}_i$ and $m : G \to X \to X$. Define $\mathrm{Act}(G)$ with this $L$ as above. For $\mathbf{X} \equiv (X, \sigma, m, l)$ and $\mathbf{Y} \equiv (Y, \sigma', n, l')$ in $\mathrm{Act}(G)$ there is an equivalence
$$ (\mathbf{X} = \mathbf{Y}) \ \simeq \ \sum_{e : X \simeq Y} \ \prod_{g : G} \prod_{x : X} e(m(g, x)) = n(g, e(x)) $$
that sends $\mathrm{refl}$ to $(\mathrm{id}, \lambda g.\, \lambda x.\, \mathrm{refl})$. The proof uses the univalence axiom for $\mathcal{U}_i$ and function extensionality.
:::

::: proof
Call the right side $\mathrm{Eq}(\mathbf{X}, \mathbf{Y})$. By based path induction there is a map $(\mathbf{X} = \mathbf{Y}) \to \mathrm{Eq}(\mathbf{X}, \mathbf{Y})$ that sends $\mathrm{refl}$ to $(\mathrm{id}, \lambda g.\, \lambda x.\, \mathrm{refl})$. By @thm:eqvt-fundamental-identity it is enough to show that $T := \sum_{\mathbf{Y}} \mathrm{Eq}(\mathbf{X}, \mathbf{Y})$ is contractible. Reorder the components of $T$:
$$ T \ \simeq \ \sum_{(Y, e) : \sum_{Y} (X \simeq Y)} \ \sum_{\sigma' : \mathrm{isSet}(Y)} \ \sum_{n} \ L(Y, n) \times \prod_{g, x} e(m(g, x)) = n(g, e(x)) . $$
The base $\sum_{Y : \mathcal{U}_i} (X \simeq Y)$ is contractible with the center $(X, \mathrm{id})$, by @lem:uafe-equivalences-contractible. So part 1 of @lem:hits-contract-base gives
$$ T \ \simeq \ \mathrm{isSet}(X) \times \sum_{n : G \to X \to X} L(X, n) \times \prod_{g, x} m(g, x) = n(g, x) . $$
By function extensionality, $\prod_{g, x} (m(g, x) = n(g, x))$ is equivalent to $\prod_{g} (m(g) = n(g))$. So part 2 of @lem:hits-contract-base, with $E := G$, shows that the type of pairs of $n$ and this homotopy is contractible, with the center $(m, \mathrm{refl})$. Part 1 of the same lemma, applied once more, gives $T \simeq \mathrm{isSet}(X) \times L(X, m)$. Both factors are propositions (@lem:ntyp-isprop-prop) and have elements $\sigma$ and $l$, so $T$ is contractible.
:::

## The classification

Let $A : \mathcal{U}_i$ be $0$-connected with a point $a_0$, and put $G := \pi_1(A, a_0) \equiv \lVert a_0 = a_0 \rVert_0$, a group by part 1 of @prop:scir-groups. Its product is $\lvert p \rvert_0 \cdot \lvert q \rvert_0 = \lvert p \bullet q \rvert_0$ and its unit is $1 := \lvert \mathrm{refl}_{a_0} \rvert_0$.

Transport gives an action of loops on the fiber, but from the right. Part 1 of @prop:pths-transport-laws says that transport along $p \bullet q$ is transport along $p$ first and along $q$ second. We want a left action, so we transport along the inverse loop. We make this choice once, here, for the whole chapter.

To go back from an action to a family, we need a fiber over each $a : A$. A point of the fiber over $a$ should be a point $x$ of $X$ together with a way $s$ from $a_0$ to $a$. Two such pairs give the same point when the loop formed by their two ways moves one point to the other. For $s, t : \lVert a_0 = a \rVert_0$ let $c(s, t) : G$ be defined by truncation recursion into the set $G$, with
$$ c(\lvert p \rvert_0, \lvert q \rvert_0) := \lvert q \bullet p^{-1} \rvert_0 . $$

::: theorem thm:hfib-coverings (Classification of coverings) {lean="none: Mathlib has covering maps of spaces as IsCoveringMap but no classification; univalence is false in Lean, so families of types have no such description there"}
Let $A : \mathcal{U}_i$ be $0$-connected, let $a_0 : A$ and $G := \pi_1(A, a_0)$.

1. For a covering $P$ of $A$, the rule $\lvert p \rvert_0 \cdot x := \mathrm{transport}^P(p^{-1}, x)$ is an action of $G$ on $P(a_0)$. Let $\Phi(P) : \mathrm{Act}(G)$ be $P(a_0)$ with this action.
2. For a $G$-set $X$ and $a : A$, let $R_a((x, s), (y, t)) := (y = c(s, t) \cdot x)$, and let
$$ \Psi(X)(a) := \bigl(X \times \lVert a_0 = a \rVert_0\bigr) / R_a . $$
3. The map $\Phi : \mathrm{Cov}(A) \to \mathrm{Act}(G)$ is an equivalence, and $\Psi$ is an inverse.

The proof uses the univalence axioms for $\mathcal{U}_i$ and $\mathcal{U}_{i+1}$, and function extensionality.
:::

::: proof
The plan has five steps. Steps 1 and 2 show that $\Phi$ and $\Psi$ are well defined. Step 3 computes transport in $\Psi(X)$. Step 4 gives a path $\Phi(\Psi(X)) = X$ by @lem:hfib-action-paths. Step 5 gives a path $\Psi(\Phi(P)) = P$: we build a map of coverings, check that it is an equivalence over $a_0$, and use that $A$ is $0$-connected.

Step 1. The map $p \mapsto \mathrm{transport}^P(p^{-1}, -)$ goes from $a_0 = a_0$ to $P(a_0) \to P(a_0)$, a set by part 4 of @thm:ntyp-closure. So recursion out of the truncation (@def:trnc-n) defines the action, with $\lvert p \rvert_0 \cdot x \equiv \mathrm{transport}^P(p^{-1}, x)$. The unit law holds by a judgement, since $\mathrm{refl}^{-1} \equiv \mathrm{refl}$. For the product law, the laws of inverses and part 1 of @prop:pths-transport-laws give
$$ \mathrm{transport}^P\bigl((p \bullet q)^{-1}, x\bigr) = \mathrm{transport}^P\bigl(p^{-1}, \mathrm{transport}^P(q^{-1}, x)\bigr) . $$
A law for all elements of $G$ is a proposition, so the case $g \equiv \lvert p \rvert_0$, $h \equiv \lvert q \rvert_0$ is enough, by the induction rule of @def:trnc-n.

Step 2. Each $R_a(-, -)$ is a proposition, since $X$ is a set. So $\Psi(X)(a)$ is a set quotient in the sense of @def:trnc-quotient, and a set. The relation $R_a$ need not be an equivalence relation for this.

Step 3. Let $Q := \Psi(X)$. For $r : a = b$, $x : X$ and $p : a_0 = a$ there is a path
$$ \mathrm{transport}^Q\bigl(r, [(x, \lvert p \rvert_0)]\bigr) = [(x, \lvert p \bullet r \rvert_0)] . $$ {#eq:hfib-transport-quotient}
We use based path induction on $r$. For $r \equiv \mathrm{refl}_a$ both sides are $[(x, \lvert p \rvert_0)]$, since $p \bullet \mathrm{refl} \equiv p$.

Step 4. Over $a_0$ we have $c(s, t) = t \cdot s^{-1}$ in $G$, first for $s \equiv \lvert p \rvert_0$ and $t \equiv \lvert q \rvert_0$, and then for all $s, t$ by truncation induction. Define $u : X \to Q(a_0)$ by $u(x) := [(x, 1)]$. Define $v : Q(a_0) \to X$ by $v([(x, s)]) := s^{-1} \cdot x$, with part 2 of @prop:trnc-quotient-induction. It respects $R_{a_0}$: if $y = (t s^{-1}) \cdot x$, then $t^{-1} \cdot y = s^{-1} \cdot x$. Now $v(u(x)) = 1 \cdot x = x$. Also $u(v([(x, s)])) = [(s^{-1} \cdot x, 1)]$, and this is $[(x, s)]$ by the path $q$ of @def:trnc-quotient, since $s^{-1} \cdot x = (1 \cdot s^{-1}) \cdot x$ is an element of $R_{a_0}((x, s), (s^{-1} \cdot x, 1))$. The claim $u(v(z)) = z$ is a proposition, so part 1 of @prop:trnc-quotient-induction gives it for all $z$. So $u$ is an equivalence. It is equivariant: for $g \equiv \lvert p \rvert_0$, @eq:hfib-transport-quotient gives
$$ g \cdot u(x) \equiv \mathrm{transport}^Q\bigl(p^{-1}, [(x, 1)]\bigr) = [(x, \lvert \mathrm{refl} \bullet p^{-1} \rvert_0)] = [(x, g^{-1})] , $$
and $[(x, g^{-1})] = [(g \cdot x, 1)] \equiv u(g \cdot x)$, since $g \cdot x = (1 \cdot (g^{-1})^{-1}) \cdot x$. Truncation induction on $g$ gives the claim for all $g$. So @lem:hfib-action-paths gives a path $\Phi(\Psi(X)) = X$.

Step 5. Let $P$ be a covering, $X := \Phi(P)$ and $Q := \Psi(X)$. For $a : A$ define $\tau_a : Q(a) \to P(a)$ by $\tau_a([(x, \lvert p \rvert_0)]) := \mathrm{transport}^P(p, x)$. It is well defined: $P(a)$ is a set, and if $y = \lvert q \bullet p^{-1} \rvert_0 \cdot x$, then $y = \mathrm{transport}^P(p \bullet q^{-1}, x)$ by the laws of inverses. So part 1 of @prop:pths-transport-laws gives
$$ \mathrm{transport}^P(q, y) = \mathrm{transport}^P(p \bullet q^{-1} \bullet q, x) = \mathrm{transport}^P(p, x) . $$
Over $a_0$, the map $\tau_{a_0}$ agrees with the map $v$ of Step 4: $v([(x, \lvert p \rvert_0)]) = \lvert p^{-1} \rvert_0 \cdot x \equiv \mathrm{transport}^P((p^{-1})^{-1}, x)$, and $(p^{-1})^{-1} = p$. A path in the set $P(a_0)$ is a proposition, so $\tau_{a_0} \sim v$ by quotient induction. By Step 4 and @lem:eqvt-homotopic-equivalence, $\tau_{a_0}$ is an equivalence.

Now let $E(a) := \mathrm{biinv}(\tau_a)$, a family of propositions by part 2 of @thm:uafe-equivalence-property. The type $A$ is $0$-connected, so the map $\hat a_0 : \mathbf{1} \to A$ is $(-1)$-connected by @prop:trnc-point-connected. Part 1 of @thm:trnc-connected-induction with $n = -1$ turns the element of $E(a_0)$ into an element of $\prod_{a : A} E(a)$. So each $\tau_a$ is an equivalence. Univalence for $\mathcal{U}_i$ gives paths $Q(a) = P(a)$ in $\mathcal{U}_i$, @prop:ntyp-subtype-paths turns them into paths in $\mathcal{U}_i^{\leq 0}$, and function extensionality gives $\Psi(\Phi(P)) = P$.

Steps 4 and 5 show that $\Psi$ is an inverse of $\Phi$ with two homotopies, so $\Phi$ is an equivalence.
:::

Paths between coverings are therefore equivariant equivalences of their fibers over $a_0$, by the theorem and @lem:hfib-action-paths. In particular two coverings are merely equal exactly when their fibers are merely isomorphic as $G$-sets. The set of coverings up to this relation is $\lVert \mathrm{Cov}(A) \rVert_0$, by @thm:trnc-paths with $n = -1$.

::: check chk:hfib-coverings

1. Why does the action of part 1 use $p^{-1}$ and not $p$?
2. Over $a_0$, which element of $\Psi(X)(a_0)$ corresponds to $x : X$?
3. Where does the proof use that $A$ is $0$-connected?
:::
