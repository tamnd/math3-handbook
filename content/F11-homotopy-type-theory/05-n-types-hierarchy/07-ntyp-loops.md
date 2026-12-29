---
title: The level seen from loops
---

The definition of $\mathrm{isTrunc}_{n+1}$ asks about all path types $x = y$. This section shows that loops are enough. A type is an $n$-type when its loop spaces of dimension $n + 1$ are contractible, at every point. So a type of level $n$ has no information in loops of dimension above $n$.

## Two lemmas

::: lemma lem:ntyp-level-inhabited (A level from an element) {lean="none: every type of Lean is a set, so only the levels below 0 say something there, and math3-lean has no tie yet"}
Let $n \ge -1$. If $A \to \mathrm{isTrunc}_n(A)$ has an element, then $A$ is an $n$-type.
:::

::: proof
Write $n = m + 1$ and let $h : A \to \mathrm{isTrunc}_{m+1}(A)$. For $x, y : A$ the term $h(x)(x, y)$ is an element of $\mathrm{isTrunc}_m(x = y)$. So $\lambda x\, y.\, h(x)(x, y)$ is an element of $\mathrm{isTrunc}_{m+1}(A)$.
:::

The bound is needed: $\mathbf{0} \to \mathrm{isContr}(\mathbf{0})$ has an element, by $\mathbf{0}$-induction, but $\mathbf{0}$ is not contractible.

::: lemma lem:ntyp-loops-level (One level up by loops) {lean="none: every type of Lean is a set, so both sides of the statement hold there, and math3-lean has no tie yet"}
Let $n \ge -1$. A type $A$ is an $(n + 1)$-type exactly when each loop type $a = a$, for $a : A$, is an $n$-type.
:::

::: proof
If $A$ is an $(n + 1)$-type, then its path types are $n$-types by the definition, and $a = a$ is one of them. Conversely, let each $a = a$ be an $n$-type, and let $y, z : A$. We give a map $(y = z) \to \mathrm{isTrunc}_n(y = z)$, and then @lem:ntyp-level-inhabited applies, since $n \ge -1$. Let $p : y = z$. The map $q \mapsto q \bullet p^{-1}$ from $y = z$ to $y = y$ has the inverse $q' \mapsto q' \bullet p$, with the homotopies from the laws of @thm:idty-groupoid. So $y = z$ is equivalent to the $n$-type $y = y$, and it is an $n$-type by part 2 of @thm:ntyp-closure.
:::

The bound is needed here too. In $\mathbf{2}$ every loop type is contractible, since $\mathbf{2}$ is a set (@lem:ntyp-decidable-closure and @thm:ntyp-hedberg), so every loop type is a $(-2)$-type. But $\mathbf{2}$ is not a $(-1)$-type, since $0_{\mathbf{2}} = 1_{\mathbf{2}}$ is empty (@prop:mltt-true-false). The loops cannot see that two points are not joined.

## All loop spaces look alike

For a pointed type $(A, a)$ and a loop $p : a = a$, the pointed types $(a = a, p)$ and $(a = a, \mathrm{refl}_a)$ have the same underlying type but different base points. They are equal as pointed types.

::: lemma lem:ntyp-loops-homogeneous (Homogeneity of loop types) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $A : \mathcal{U}_i$, $a : A$ and $p : a = a$. There is a path $(a = a, p) = (a = a, \mathrm{refl}_a)$ in the type $\mathcal{U}_{i,\bullet}$ of pointed types of $\mathcal{U}_i$. The proof uses the axiom for $\mathcal{U}_i$.
:::

::: proof
Let $\varphi(q) := q \bullet p^{-1}$, an equivalence from $a = a$ to itself, as in the proof of @lem:ntyp-loops-level. By @thm:pths-sigma-paths, a path in $\mathcal{U}_{i,\bullet} \equiv \sum_{X : \mathcal{U}_i} X$ comes from a path $e : (a = a) = (a = a)$ in $\mathcal{U}_i$ and a path $\mathrm{transport}^{X \mapsto X}(e, p) = \mathrm{refl}_a$. Take $e := \mathrm{ua}(\varphi)$. By @lem:uafe-transport-ua, $\mathrm{transport}^{X \mapsto X}(e, p) = \varphi(p) \equiv p \bullet p^{-1}$, and the law $p \bullet p^{-1} = \mathrm{refl}_a$ of @thm:idty-groupoid finishes the proof.
:::

The iterated loop space $\Omega^k$ of @def:pths-loops is a function $\mathcal{U}_{i,\bullet} \to \mathcal{U}_{i,\bullet}$, defined by recursion on $k$. Apply $\mathrm{ap}$ of $\mathrm{pr}_1 \circ \Omega^k$ to the path of the lemma. This gives a path between the underlying types of $\Omega^k(a = a, p)$ and of $\Omega^k(a = a, \mathrm{refl}_a)$ in $\mathcal{U}_i$, and $\mathrm{idtoeqv}$ turns it into an equivalence. For $k := 0$ both sides are the type $a = a$. Recall that $\Omega^{k+1}(A, a) \equiv \Omega^k(a = a, \mathrm{refl}_a)$ by @def:pths-loops.

## The criterion

::: proposition prop:ntyp-loop-criterion (The loop criterion) {lean="none: every type of Lean is a set, so only the levels below 0 say something there, and math3-lean has no tie yet"}
Let $n \ge -1$ and $A : \mathcal{U}_i$. Then $A$ is an $n$-type exactly when the underlying type of $\Omega^{n+1}(A, a)$ is contractible for every $a : A$. The proof uses the axiom for $\mathcal{U}_i$ for $n \ge 0$.
:::

For $n = -1$ we have $\Omega^0(A, a) \equiv (A, a)$, and the statement says that $A$ is a proposition exactly when each $a : A$ makes $A$ contractible. For $n = 0$ it says that $A$ is a set exactly when each type $a = a$ is contractible, which is @lem:ntyp-set-loops in another form.

::: proof
Put $k := n + 1$, so $k \ge 0$ is a natural number and $n$ is the level with $n + 1 \equiv k$. We prove the statement for all types $A : \mathcal{U}_i$ at once, by induction on $k$.

For $k = 0$ the statement is that of @prop:ntyp-prop-characterization, the equivalence of 1 and 2.

For the step, let the statement hold for $k$, for all types, and let $A : \mathcal{U}_i$. Here $k \ge 0$, so $k$ is the level $n + 1$ with $n \ge -1$. By @lem:ntyp-loops-level, $A$ is a $k$-type exactly when each $a = a$ is an $n$-type, with $n + 1 \equiv k$. By the hypothesis of induction, applied to the type $a = a$, this holds exactly when the underlying type of $\Omega^k(a = a, p)$ is contractible for every $p : a = a$. By @lem:ntyp-loops-homogeneous and the remark after it, this type is equivalent to the underlying type of $\Omega^k(a = a, \mathrm{refl}_a) \equiv \Omega^{k+1}(A, a)$, for every $p$. So the condition holds for every $p$ exactly when $\Omega^{k+1}(A, a)$ is contractible, by part 2 of @thm:ntyp-closure. This is the statement for $k + 1$.
:::

@fig:ntyp-loops draws the criterion level by level.

::: figure fig:ntyp-loops {fig=f11-ntyp-loops width=0.85}
The loop criterion for the first levels. Column $n$ shows the types $\Omega^k(A, a)$ for a point $a$ of an $n$-type $A$. Shaded boxes are contractible, which is the case $k \ge n + 1$. A proposition is contractible at each of its points. A set has contractible types of loops. A $1$-type can have loops, as the circle has, but its loops between loops are contractible.
:::

::: example ex:ntyp-universe-not-set (The universe is not a set)
Apply the criterion to $\mathcal{U}_0$ with $n = 0$. If $\mathcal{U}_0$ were a set, then $\Omega(\mathcal{U}_0, \mathbf{2})$, whose underlying type is $\mathbf{2} = \mathbf{2}$, would be contractible. Then any two loops at $\mathbf{2}$ would be equal. But @prop:uafe-universe-not-set gives a map $(\mathrm{refl}_{\mathbf{2}} = \mathrm{ua}(\mathrm{exch})) \to \mathbf{0}$. So $\mathcal{U}_0$ is not a set, and one point with a nontrivial loop is enough to show this.

The point $\mathbf{2}$ gives nothing more. The type $\mathbf{2} = \mathbf{2}$ is equivalent to $\mathbf{2}$ (@ex:uafe-two-matchings), which is a set. So $\Omega^2(\mathcal{U}_0, \mathbf{2})$ is contractible by the criterion for $\mathbf{2} = \mathbf{2}$ with $n = 0$. The criterion for a $1$-type asks this at every point of $\mathcal{U}_0$, and one point does not decide it.
:::

::: check chk:ntyp-loops

1. State the criterion for $n = 1$ in words, with $\Omega^2$.
2. Why does @lem:ntyp-loops-level fail for $n = -2$? Give the type from the text.
3. In @ex:ntyp-universe-not-set, which loop space of $\mathcal{U}_0$ at $\mathbf{2}$ is contractible, and which is not?
:::
