---
title: What PA(X) cannot prove
---

Suppose that $\mathsf{PA}(X)$ proves that an order is a well-order. Then a derivation without cuts of a height $\alpha < \varepsilon_0$ exists. Can a derivation of a small height show that a long order is a well-order? A derivation without cuts can put a number into $X$ only after it has put all predecessors into $X$, and each such step costs some height. So one expects that a small height reaches only numbers with a small place in the order. This section makes that precise.

## Places in an order

Let $y \sqsubset x$ be a formula without $X$ whose relation on $\mathbb{N}$ is well-founded. The *place* of a number is the ordinal
$$ |n| = \sup \, \{ |m| + 1 : m \sqsubset n \} . $$ {#eq:gent-place}
This is a recursion along $\sqsubset$. A number without predecessors has the place 0. The *type* of $\sqsubset$ is the least ordinal that is larger than all places. Let $\sqsubset$ be a well-order of a nonempty set $D$ of numbers, and let all other numbers have no relations. Then $|n|$ is the order type of the predecessors of $n \in D$, and the type of $\sqsubset$ is the order type of $D$ (@def:wo-order-type). For the relation $\prec_{\varepsilon_0}$ of @sec:gent-pax the place of a code is its value, and the type is $\varepsilon_0$, by @thm:onot-order-type.

For an ordinal $\gamma$ let
$$ M_\gamma = \{ n \in \mathbb{N} : |n| < \gamma \} . $$ {#eq:gent-reach}
If $\gamma \le \delta$, then $M_\gamma \subseteq M_\delta$. @fig:gent-boundedness shows such a set.

Which formulas can use that a set grows? A formula in negation normal form is *positive in $X$* if no literal $\neg X(t)$ occurs in it. All formulas without $X$ are positive in $X$. If a closed formula is positive in $X$ and true in $(\mathbb{N}, M)$, and if $M \subseteq M'$, then it is true in $(\mathbb{N}, M')$. This is an induction on the formula. It holds for the literals $X(n)$, a literal without $X$ does not depend on $M$, and $\wedge$, $\vee$, $\forall$ and $\exists$ keep the property.

## The boundedness theorem

We write $P$ for $\mathrm{Prog}_\sqsubset(X)$. By @eq:gent-prog-nnf
$$ \neg P = \exists x \, \bigl( F(x) \wedge \neg X(x) \bigr) \quad \text{with} \quad F(x) = \forall y \, \bigl( \neg (y \sqsubset x) \vee X(y) \bigr) . $$ {#eq:gent-not-prog}
The formula $F(n)$ is positive in $X$, although $y \sqsubset x$ may be a long formula with quantifiers. In $(\mathbb{N}, M)$ it says that all predecessors of $n$ are in $M$. The **boundedness theorem** says how far a derivation without cuts can reach.

::: theorem thm:gent-boundedness (Boundedness theorem) {lean="none: planned in math3-lean for a calculus as an inductive type"}
Let $\Delta$ be a finite set of closed formulas that are positive in $X$, and let $s_1, \dots, s_k$ be numbers whose places are at most $\beta$. If
$$ \vdash^{\alpha}_{0} \neg P, \; \neg X(s_1), \dots, \neg X(s_k), \; \Delta , $$ {#eq:gent-bounded-sequent}
then some formula of $\Delta$ is true in $(\mathbb{N}, M_{\beta + 2^\alpha})$. If $k = 0$, we can take $\beta = 0$.
:::

::: proof
We use induction on $\alpha$, for all $\beta$, $\Delta$ and $s_1, \dots, s_k$. Let $\Sigma$ be the set of the formulas $\neg X(s_i)$. In this proof "true up to $\gamma$" means true in $(\mathbb{N}, M_\gamma)$. By the remark on positive formulas, a formula of $\Delta$ that is true up to some $\gamma \le \beta + 2^\alpha$ is also true up to $\beta + 2^\alpha$. There are no cuts.

*Axioms.* If the sequent contains a true literal without $X$, this literal is in $\Delta$. In the other case it contains $X(n)$ and $\neg X(n)$. The formulas of $\Delta$ are positive and $\neg P$ is no literal, so $\neg X(n)$ is one of the $\neg X(s_i)$ and $X(n)$ is in $\Delta$. We have $|n| \le \beta < \beta + 2^\alpha$, since $2^\alpha \ge 1$. So $X(n)$ is true up to $\beta + 2^\alpha$.

*The main formula is in $\Delta$.* Then the minor formulas are positive too, and the hypothesis holds for each premise. We write out the ω-rule. Let $\forall y \, G(y)$ be the main formula, and let $\alpha_n < \alpha$ be the height of the premise number $n$. By the hypothesis, for each $n$ a formula of $\Delta, G(n)$ is true up to $\beta + 2^{\alpha_n}$, and so up to $\beta + 2^\alpha$. If one of them is in $\Delta$, we are done. If not, then $G(n)$ is true up to $\beta + 2^\alpha$ for each $n$, and so is $\forall y \, G(y)$, which is in $\Delta$. The rules for $\wedge$, $\vee$ and $\exists$ are the same with fewer premises. In particular a step inside $y \sqsubset x$ or its negation is of this kind. Formulas without $X$ that come from the order stay in $\Delta$, and for them the claim says only that one of them is true in $\mathbb{N}$.

*The main formula is $\neg P$.* By weakening the premise is $\neg P, \Sigma, \Delta, F(s) \wedge \neg X(s)$ for some number $s$, with a height $\alpha' < \alpha$. We use inversion for $\wedge$ and get two derivations of the height $\alpha'$. The first one is
$$ \vdash^{\alpha'}_{0} \neg P, \; \Sigma, \; \Delta, F(s) . $$
$F(s)$ is positive. By the hypothesis a formula of $\Delta$ is true up to $\beta + 2^{\alpha'}$, and then we are done, or $F(s)$ is true up to $\beta + 2^{\alpha'}$. In the second case each $m \sqsubset s$ has a place $|m| < \beta + 2^{\alpha'}$. So $|s| \le \beta'$ for $\beta' = \beta + 2^{\alpha'}$. The second derivation is
$$ \vdash^{\alpha'}_{0} \neg P, \; \Sigma, \neg X(s), \; \Delta . $$
All places of the numbers in $\Sigma, \neg X(s)$ are at most $\beta'$. By the hypothesis with $\beta'$ in the place of $\beta$, a formula of $\Delta$ is true up to
$$ \beta' + 2^{\alpha'} = \beta + 2^{\alpha'} + 2^{\alpha'} = \beta + 2^{\alpha' + 1} \le \beta + 2^\alpha . $$ {#eq:gent-two-halves}
:::

The last line shows where the exponential comes from. A step for $\neg P$ doubles the reach: the first half shows how far $s$ can lie, and the second half starts from there.

::: figure fig:gent-boundedness {fig=f13-gent-boundedness width=0.95}
The reach of a derivation without cuts. The numbers lie on a line by their places. A derivation of the height $\alpha$ reaches only the places below $2^\alpha$. A step for $\neg P$ has two parts of the height $\alpha'$. The first part reaches $2^{\alpha'}$, and the second part goes on from there by $2^{\alpha'}$ again.
:::

::: example ex:gent-small-reach (Small heights)
Let $y \sqsubset x$ be the literal $y < x$. Then $|n| = n$. To derive $\neg P, X(0)$ we use $\neg P$ with $s = 0$. The first part is $F(0) = \forall y \, (\neg (y < \bar{0}) \vee X(y))$. Each literal $\neg (\bar{m} < \bar{0})$ is an axiom, so $F(0)$ has the height 2. The second part $\neg X(0), X(0)$ is an axiom. A step for $\wedge$ and a step for $\exists$ give the height 4. The theorem says $0 = |0| < 2^4$. If derivations of $\neg P, X(m)$ with heights of at most $4n$ are given for all $m < n$, the same steps give $\neg P, X(n)$ with the height $4n + 4$. So $\neg P, X(n)$ has a derivation of the height $4(n + 1)$, and indeed $n < 2^{4(n + 1)}$. For $\alpha = 0$ the theorem says that an axiom $\neg P, X(n)$ has $|n| < 1$. There is no such axiom, so the claim holds.
:::

In the example the true height grows like the place, and the bound $2^\alpha$ is far too large. This does no harm. Below $\varepsilon_0$ one exponential more or less changes nothing.

## The bound for all provable well-orders

::: theorem thm:gent-ordinal (Provable well-orders are short) {lean="none: Mathlib has no Peano arithmetic with its proofs"}
Let $y \sqsubset x$ be a formula of $\mathcal{L}_A$ with no other free variables. If $\mathsf{PA}(X) \vdash \mathrm{TI}_\sqsubset(X)$, then the relation $\sqsubset$ on $\mathbb{N}$ is well-founded and its type is smaller than $\varepsilon_0$. In particular, $\mathsf{PA}(X)$ does not prove $\mathrm{TI}(\varepsilon_0, X)$.
:::

::: proof
The theorem $\mathrm{TI}_\sqsubset(X)$ is true in all structures $(\mathbb{N}, M)$. By @prop:gent-ti-truth the relation $\sqsubset$ is well-founded, so each number has a place. In negation normal form the theorem is $\neg P \vee \forall x \, X(x)$. By @cor:gent-below-epsilon there is an $\alpha < \varepsilon_0$ with $\vdash^{\alpha}_{0} \neg P \vee \forall x \, X(x)$. Two inversions (parts 4 and 3 of @lem:gent-inversion) give
$$ \vdash^{\alpha}_{0} \neg P, X(n) \quad \text{for each } n . $$
By @thm:gent-boundedness with $k = 0$, $\beta = 0$ and $\Delta = \{ X(n) \}$ the formula $X(n)$ is true up to $2^\alpha$. So $|n| < 2^\alpha$ for all $n$. The type of $\sqsubset$ is at most $2^\alpha$, and this is smaller than $\varepsilon_0$.

If $\mathsf{PA}(X)$ proved $\mathrm{TI}(\varepsilon_0, X)$, then it would prove $\mathrm{TI}_{\prec_{\varepsilon_0}}(X)$ by @lem:gent-two-forms. But the type of $\prec_{\varepsilon_0}$ is $\varepsilon_0$.
:::

The proof used only that the formula $y \sqsubset x$ defines the relation in truth. It does not matter which formula one takes and how much $\mathsf{PA}$ knows about it. The theorem says that a provable well-order is short. It does not say that a short well-order is provable. The strange order of @prop:onot-pathological has the type $\omega$, and $\mathsf{PA}(X)$ does not prove that it is a well-order.

## An ordinal for a theory

We can now measure a theory by its provable well-orders. The order should be given by a program, and for simplicity we take primitive recursive orders. Let $T$ contain $\mathsf{PRA}$ (@def:hilp-contains-pra). If a relation $\sqsubset$ on $\mathbb{N}$ is primitive recursive, then $\mathsf{PRA}$ has a function sign $\chi$ with $\chi(m, n) = 1$ if $m \sqsubset n$, and $\chi(m, n) = 0$ if not. In $T$ we take the translation of $\chi(y, x) = \bar{1}$ as the formula $y \sqsubset x$. It defines the right relation.

::: definition def:gent-proof-theoretic-ordinal (Proof-theoretic ordinal) {lean="none: Mathlib has no Peano arithmetic with its proofs"}
Let $T$ be a theory in the language $\mathcal{L}_A(X)$ that contains the axioms of $\mathsf{PA}(X)$, and suppose that all theorems of $T$ are true in $(\mathbb{N}, M)$ for each $M \subseteq \mathbb{N}$. The **proof-theoretic ordinal** of $T$ is the supremum of the types of all primitive recursive well-orders $\sqsubset$ of nonempty sets of numbers such that $T \vdash \mathrm{TI}_\sqsubset(X)$ for a function sign $\chi$ of $\sqsubset$.
:::

By @prop:gent-ti-truth and the condition on $T$, each order with $T \vdash \mathrm{TI}_\sqsubset(X)$ is well-founded in truth. The strange order does no harm here: if $T$ proves transfinite induction for it, it adds only the ordinal $\omega$ to the set. By the ordinal of $\mathsf{PA}$ we mean the ordinal of $\mathsf{PA}(X)$. @thm:gent-ordinal says that it is at most $\varepsilon_0$, and the next section shows that it is equal to $\varepsilon_0$.

What does the ordinal measure? Let $B$ be a sentence without $X$ that is true in $\mathbb{N}$, and add it as an axiom to $\mathsf{PA}(X)$. By @thm:gent-omega-complete $B$ has an infinite derivation of a finite height. So the proof of @thm:gent-embedding works for the new theory, and so do all theorems after it. The ordinal stays $\varepsilon_0$. This holds for a true $\Pi_1$ sentence such as $\mathrm{Con}_{\mathsf{PA}}$ and for a true sentence of any other form (@exr:gent-true-pi-one and @exr:gent-true-any). The new theory proves more about numbers, but not more about well-orders of arbitrary sets. So the ordinal does not say which sentences of arithmetic a theory proves. The functions of Chapter 5 give a finer measure.

::: pitfall pit:gent-free-variable (The free variable is needed)
Without $X$ there is no theorem of this kind. For the theory $\mathsf{PA}$ with all true sentences of arithmetic as axioms, $\mathrm{TI}(\varepsilon_0, A)$ is an axiom for each formula $A(x)$ without $X$ and without other free variables. But the ordinal of this theory together with $X$ and its induction is still $\varepsilon_0$. The sentence $\mathrm{TI}(\varepsilon_0, A)$ needs only finite heights, and $\mathrm{TI}(\varepsilon_0, X)$ needs $\varepsilon_0$. That $\mathsf{PA}$ does not prove all sentences $\mathrm{TI}(\varepsilon_0, A)$ has another proof, in @sec:gent-names.
:::

::: check chk:gent-boundedness

1. Compute the place of 5 for the relation $y \sqsubset x \leftrightarrow x = S(S(y))$, and the type of this relation.
2. Why is $\neg P$ not allowed to be in $\Delta$?
3. In the case of $\neg P$ the hypothesis is used twice. Which $\beta$ does it have each time?
4. $\mathsf{PA}(X)$ proves $\mathrm{TI}_<(X)$ for the usual order of the numbers. What does this say about the ordinal of $\mathsf{PA}$?
:::
