---
title: Cut elimination again
---

Each theorem of $\mathsf{PA}(X)$ now has an infinite derivation, and the rule of induction is gone. So the method of Chapter 2 works again. We go through its proof once more, with ordinals in the place of numbers, and we watch which operations on ordinals the proof needs.

## Which sum?

In @lem:focl-reduction two derivations of the heights $a$ and $b$ were put together, and the result had the height $a + b$. The proof used two facts: $a + b' < a + b$ for $b' < b$, and $a < a + b$ for $b > 0$. In Chapter 2 the right and the left derivation could also change their places. So we need a sum of ordinals that is commutative and grows strictly in both arguments. The ordinary sum is not of this kind, since $1 + \omega = \omega$. The natural sum of @sec:onot-natural-sum was made for this.

From here on, heights are ordinals below $\varepsilon_0$, and we write them as codes. The proofs hold for all ordinals, but we do not need more.

::: lemma lem:gent-reduction (Reduction) {lean="none: planned in math3-lean for a calculus as an inductive type"}
Let $C$ be a formula with $\operatorname{rk}(C) = \rho$. If $\vdash^{\alpha}_{\rho} \Gamma, C$ and $\vdash^{\beta}_{\rho} \Gamma, \neg C$, then $\vdash^{\alpha \oplus \beta}_{\rho} \Gamma$.
:::

::: proof
If $C$ is a literal without $X$, then $C$ or $\neg C$ is false. Part 5 of @lem:gent-inversion removes it, and $\Gamma$ has a derivation of the height $\alpha$ or $\beta$. Both are at most $\alpha \oplus \beta$.

In the other cases the lemma is symmetric in $C$ and $\neg C$, because $\alpha \oplus \beta = \beta \oplus \alpha$. So we can assume that $\neg C$ is a formula $\neg X(n)$, a disjunction or a formula $\exists x \, \neg B(x)$. We use induction on $\beta$, for all $\Gamma$ at once.

*Case 1: $\Gamma, \neg C$ is an axiom.* If $\neg C$ is not needed for this, then $\Gamma$ is an axiom. If it is needed, then $\neg C = \neg X(n)$, and $X(n)$ is in $\Gamma$. This is the formula $C$. So $\Gamma, C$ is the sequent $\Gamma$, and it has the height $\alpha \le \alpha \oplus \beta$.

*Case 2: the main formula of the last rule is not $\neg C$, or the last rule is a cut.* By weakening we can write its premises as $\Gamma, \Delta_i, \neg C$. Here $\Delta_i$ has the minor formula or the cut formula. The premises have the heights $\beta_i < \beta$. By weakening of the other derivation $\vdash^{\alpha}_{\rho} \Gamma, \Delta_i, C$. The hypothesis gives $\vdash^{\alpha \oplus \beta_i}_{\rho} \Gamma, \Delta_i$. Now use the same rule. The conclusion is $\Gamma$. The height is $\alpha \oplus \beta$, because $\alpha \oplus \beta_i < \alpha \oplus \beta$ for each $i$ (part 2 of @prop:onot-natural-sum). If the rule is the ω-rule, there are infinitely many premises, and this argument works for each of them.

*Case 3: the main formula is $\neg C$.* Let $\neg C = \exists x \, \neg B(x)$, so $C = \forall x \, B(x)$. By weakening the premise is $\Gamma, \neg C, \neg B(n)$ for some $n$, with a height $\beta' < \beta$. The hypothesis gives
$$ \vdash^{\alpha \oplus \beta'}_{\rho} \Gamma, \neg B(n) . $$
By part 3 of @lem:gent-inversion we have $\vdash^{\alpha}_{\rho} \Gamma, B(n)$. A cut on $B(n)$ gives $\Gamma$. The rank of $B(n)$ is $\rho - 1$, so the cut is allowed. Both heights $\alpha$ and $\alpha \oplus \beta'$ are smaller than $\alpha \oplus \beta$, since $0 \le \beta' < \beta$. If $\neg C$ is a disjunction $\neg B_0 \vee \neg B_1$, the premise has $\neg B_0$ or $\neg B_1$, and part 2 of the inversion takes the place of part 3.
:::

::: example ex:gent-one-cut (A cut on $\forall x \, X(x)$)
Let $C = \forall x \, X(x)$ and $E = \exists x \, (X(x) \wedge \neg X(S(x)))$. The left premise of the cut is the comb of @ex:gent-teeth, and the right premise uses $C$ once, for the number 3.

| Line | Sequent | Rule | Height |
| --- | --- | --- | --- |
| 1 | $\neg X(0), \ E, \ \forall x \, X(x)$ | ω-rule, from the teeth | $\omega$ |
| 2 | $X(3), \ \exists x \, \neg X(x)$ | exists, from the axiom $X(3), \neg X(3)$ | $1$ |
| 3 | $\neg X(0), \ E, \ X(3)$ | cut on $\forall x \, X(x)$, from lines 1 and 2 | $\omega + 1$ |

The reduction is Case 3. Inversion of line 1 gives the tooth $\neg X(0), E, X(3)$. The cut on $X(3)$ with the axiom $X(3), \neg X(3)$ gives $\neg X(0), E, X(3)$. So one cut on a formula with a quantifier becomes one cut on $X(3)$. The other infinitely many teeth are not used.

This last cut has a literal as its cut formula, and Case 1 removes it: the conclusion is the left premise. What remains is the tooth of the height 6. The lemma promises only a height of at most $\omega \oplus 1 = \omega + 1$ after the first step.
:::

## One step costs one exponential

::: theorem thm:gent-cut-elimination (Cut elimination for the infinite calculus) {lean="none: planned in math3-lean for a calculus as an inductive type"}
Let $\alpha < \varepsilon_0$ and let $\rho$ be a natural number.

1. If $\vdash^{\alpha}_{\rho + 1} \Gamma$, then $\vdash^{2^\alpha}_{\rho} \Gamma$.
2. If $\vdash^{\alpha}_{\rho} \Gamma$, then $\vdash^{2_\rho(\alpha)}_{0} \Gamma$, where $2_0(\alpha) = \alpha$ and $2_{k + 1}(\alpha) = 2^{2_k(\alpha)}$.
:::

::: proof
*Part 1.* We use induction on $\alpha$. An axiom stays as it is. Suppose first that the last rule is not a cut on a formula of the rank $\rho$. By the hypothesis its premises have derivations of the heights $2^{\alpha_i}$ with the cut rank $\rho$. The same rule gives $\Gamma$, and $2^{\alpha_i} < 2^\alpha$ (@prop:oar-exp-laws). Now let the last rule be a cut on $C$ with $\operatorname{rk}(C) = \rho$, and let $\gamma < \alpha$ be the larger one of the two heights above it. The hypothesis and weakening give $\vdash^{2^\gamma}_{\rho} \Gamma, C$ and $\vdash^{2^\gamma}_{\rho} \Gamma, \neg C$. By @lem:gent-reduction $\Gamma$ has a derivation of the height
$$ 2^\gamma \oplus 2^\gamma = 2^{\gamma + 1} \le 2^\alpha . $$ {#eq:gent-double}
The equation is part 2 of @exr:onot-two-power: the code $2^\gamma$ is $\omega^{\gamma'} \cdot 2^n$ for some $\gamma'$ and $n$, and the natural sum of two copies has $2^{n + 1}$ terms $\omega^{\gamma'}$.

*Part 2.* Use part 1 for the cut ranks $\rho, \rho - 1, \dots, 1$ in turn.
:::

::: example ex:gent-heights (Two steps from $\omega + 5$)
Let a derivation have the height $\omega + 5$ and the cut rank 2. The first step gives the height
$$ 2^{\omega + 5} = 2^\omega \cdot 2^5 = \omega \cdot 32 $$
and the cut rank 1. The second step gives the cut rank 0 and the height
$$ 2^{\omega \cdot 32} = (2^\omega)^{32} = \omega^{32} . $$
For infinite ordinals a power of 2 is often smaller than one expects, because $2^\omega = \omega$. But a third step would give $2^{\omega^{32}} = \omega^{\omega^{31}}$, and then the towers grow. @fig:gent-elimination shows the first steps from $\omega + 5$ on the line of ordinals.
:::

::: figure fig:gent-elimination {fig=f13-gent-elimination width=1.0}
The heights in the elimination of cuts, for a derivation of the height $\omega + 5$. Each arrow removes the cuts of the largest rank and replaces $\alpha$ by $2^\alpha$. The picture is not to scale. Each step ends below $\varepsilon_0$, and finitely many steps never reach it.
:::

::: corollary cor:gent-below-epsilon (Derivations without cuts below $\varepsilon_0$) {lean="none: planned in math3-lean for a calculus as an inductive type"}
If $\mathsf{PA}(X)$ proves a sentence $A$, then there is an $\alpha < \varepsilon_0$ with $\vdash^{\alpha}_{0} A$. The theory $\mathsf{PA}(X)$ is consistent, and so $\mathsf{PA}$ is consistent.
:::

::: proof
By @thm:gent-embedding we have $\vdash^{\omega + m}_{\rho} A$. By @thm:gent-cut-elimination we can take $\alpha = 2_\rho(\omega + m)$. If $\gamma < \varepsilon_0$, then $2^\gamma \le \omega^\gamma < \omega^{\varepsilon_0} = \varepsilon_0$ (@prop:oar-exp-laws and @prop:oar-epsilon-zero). So $\alpha < \varepsilon_0$.

If $\mathsf{PA}(X)$ is not consistent, it proves $0 = 1$. Then $0 = 1$ has a derivation without cuts. But this sequent is not an axiom, since $\bar{0} = \bar{1}$ is a false literal. It is not the conclusion of a rule either: a cut is not allowed, and each other rule has a main formula in its conclusion that is not a literal.
:::

What did we use? The last argument looks only at the last rule of a derivation. The truth of a formula with quantifiers does not occur in it. It does not occur in the proof of @lem:gent-reduction or of @thm:gent-cut-elimination either. In the embedding the true sentences of $\mathsf{Q}$ occur, and they are simple. So two things remain that are not elementary. The derivations are infinite objects, and we use induction along the ordinals up to $\varepsilon_0$. Section 4.8 removes the infinite objects. The induction stays, and it has to.

::: pitfall pit:gent-shorter (Not a shorter proof)
As a proof in set theory, @cor:gent-below-epsilon is a long way to a fact that has a short proof. @prop:gent-omega-sound gave the consistency of $\mathsf{PA}(X)$ already. The gain is the bound $\alpha < \varepsilon_0$ and the form of the argument. The bound gives the theorems of the next section, and the form can be carried out in a weak theory.
:::

::: check chk:gent-elimination

1. A derivation has the height $\omega + 1$ and the cut rank 3. Which height does @thm:gent-cut-elimination give for a derivation without cuts?
2. In Case 3 the cut on $B(n)$ has the left height $\alpha$. Why is $\alpha < \alpha \oplus \beta$?
3. Which step of the proof of @lem:gent-reduction fails if we write $\alpha + \beta$ in the place of $\alpha \oplus \beta$ and still use that $C$ and $\neg C$ can change places?
4. Why can $\varepsilon_0$ itself not be the height $2_\rho(\omega + m)$?
:::
