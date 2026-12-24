---
title: L is a model
---

Is the axiom of the power set true in $\mathbf{L}$? A new subset of $\omega$ appears in $L_{\omega + 1}$, another one in $L_{\omega + 2}$, and we do not know when this ends. But we do not need to know it. The subsets of $\omega$ that are in $\mathbf{L}$ form a set in $\mathbf{V}$. Each of them has a first stage, and by replacement these stages have a supremum $\gamma$. So $L_\gamma$ contains them all, and $L_\gamma$ is an element of $\mathbf{L}$. This is the pattern of most proofs in this section: we find one stage that contains all that we need.

The axiom of separation needs a second idea. Let $A \in \mathbf{L}$, and let $\varphi(x)$ be a formula. Is $\{x \in A : \varphi^{\mathbf{L}}(x)\}$ in $\mathbf{L}$? The quantifiers of $\varphi^{\mathbf{L}}$ run over all of $\mathbf{L}$, and a new stage gets only subsets that are definable over the stage before. So we want a stage $L_\beta$ in which $\varphi$ has the same truth values as in $\mathbf{L}$.

## Reflection for the stages of L

F3 proves this for the stages $V_\alpha$ (@thm:cum-reflection). The proof uses only that the stages grow, and that a limit stage is the union of the earlier ones. We repeat it for $L_\alpha$, and also for a regular cardinal in the place of $\mathbf{Ord}$, since Section 2.6 needs this case. For the class $\mathbf{Ord}$ itself we write $L_{\mathbf{Ord}} = \mathbf{L}$.

::: lemma lem:cstr-reflection (Reflection for the stages of L)
Let $\theta$ be $\mathbf{Ord}$ or a regular uncountable cardinal, and let $\varphi_1, \dots, \varphi_k$ be formulas. For each $\alpha < \theta$ there is a limit ordinal $\beta$ with $\alpha < \beta < \theta$ such that, for each $i$ and all $\bar{a} \in L_\beta$,
$$ \varphi_i^{L_\beta}(\bar{a}) \iff \varphi_i^{L_\theta}(\bar{a}) . $$ {#eq:cstr-reflection}
:::

For $\theta = \mathbf{Ord}$ this is a schema of theorems of ZF, one for each list of formulas.

::: proof
We write the formulas with $\neg$, $\wedge$ and $\exists$ only, and we add all their subformulas to the list. For each formula $\exists y\, \psi(y, \bar{x})$ of the list and each $\bar{a} \in L_\theta$, let $w_\psi(\bar{a})$ be the least $\gamma < \theta$ such that some $b \in L_\gamma$ has $\psi^{L_\theta}(b, \bar{a})$. If there is no such $b$, let $w_\psi(\bar{a}) = 0$.

Let $\beta < \theta$. The set of the finite sequences in $L_\beta$ is a set, so by replacement the values $w_\psi(\bar{a})$ with $\bar{a} \in L_\beta$ have a supremum $h(\beta)$, taken over all $\psi$ of the list. We need $h(\beta) < \theta$. For $\theta = \mathbf{Ord}$ this is clear. For a cardinal $\theta$ we have $|L_\beta| < \theta$ by part 4 of @prop:cstr-levels, and the set of the finite sequences in $L_\beta$ has a size below $\theta$ too. As $\theta$ is regular, the supremum is below $\theta$.

Let $\beta_0 = \alpha + 1$, and let $\beta_{n+1}$ be the larger one of $\beta_n + 1$ and $h(\beta_n)$. Let $\beta = \sup_n \beta_n$. This is a limit ordinal, and $\beta < \theta$, since $\theta$ is regular and uncountable or is $\mathbf{Ord}$. By construction, if $\bar{a} \in L_\beta$ and some $b \in L_\theta$ has $\psi^{L_\theta}(b, \bar{a})$, then some $b \in L_\beta$ has it. Indeed the finitely many $\bar{a}$ are in one $L_{\beta_n}$, and then $b$ can be found in $L_{\beta_{n+1}}$.

Now we prove @eq:cstr-reflection by induction on the formula. For atomic formulas it is clear, and it goes through $\neg$ and $\wedge$. For $\exists y\, \psi$ with $\bar{a} \in L_\beta$: if it is true in $L_\beta$, then the witness $b \in L_\beta$ has $\psi^{L_\beta}(b, \bar{a})$, so $\psi^{L_\theta}(b, \bar{a})$ by induction. If it is true in $L_\theta$, then there is a witness in $L_\beta$, and we use the induction in the other direction.
:::

@fig:cstr-reflection shows the steps of the proof.

::: figure fig:cstr-reflection {fig=f9-cstr-reflection width=0.85}
A stage $L_\beta$ that reflects a formula $\exists y\, \psi(y, a)$. For each $a \in L_{\beta_n}$ that has a witness in $\mathbf{L}$, there is one in $L_{\beta_{n+1}}$. The union $L_\beta$ of these stages contains a witness for each of its elements that has one at all.
:::

No choice was made: we took the least ordinal with a witness, and never one witness.

## The axioms

::: theorem thm:cstr-zf (L is a model of ZF)
Let $\varphi$ be an axiom of ZF. Then ZF proves $\varphi^{\mathbf{L}}$.
:::

This is a schema, one theorem for each axiom. Since $\mathbf{L}$ is transitive and contains all ordinals, it says that $\mathbf{L}$ is an [[inner-model|inner model]].

::: proof
$\mathbf{L}$ is transitive and not empty, so @prop:absm-axiom-tests tells us what to show.

*Extensionality and foundation* are true in each transitive class.

*Pairing.* Let $a, b \in \mathbf{L}$. As the stages grow, both are in one $L_\alpha$. Then $\{a, b\} \in \operatorname{Def}(L_\alpha) = L_{\alpha + 1}$, by part 3 of @prop:cstr-def-basic.

*Union.* Let $A \in L_\alpha$. The elements of the elements of $A$ are in $L_\alpha$, since $L_\alpha$ is transitive. So
$$ \bigcup A = \{x \in L_\alpha : (L_\alpha, \in) \models \exists y\ (y \in A \wedge x \in y)\} \in L_{\alpha + 1} . $$

*Infinity.* $\omega \in L_{\omega + 1}$.

*Separation.* Let $A, \bar{p} \in \mathbf{L}$, and let $\varphi(x, \bar{z})$ be a formula. Take $\alpha$ with $A, \bar{p} \in L_\alpha$. By @lem:cstr-reflection there is $\beta > \alpha$ such that $\varphi^{L_\beta}(x, \bar{p})$ and $\varphi^{\mathbf{L}}(x, \bar{p})$ are equivalent for each $x \in L_\beta$. We have $A \subseteq L_\beta$. So by @lem:absm-two-readings
$$ \{x \in A : \varphi^{\mathbf{L}}(x, \bar{p})\} = \{x \in L_\beta : (L_\beta, \in) \models x \in A \wedge \varphi(x, \bar{p})\} \in L_{\beta + 1} . $$

*Power set.* Let $A \in \mathbf{L}$. In $\mathbf{V}$ the set $\mathcal{P}(A) \cap \mathbf{L}$ exists. For each $x$ in it let $s(x)$ be the least $\gamma$ with $x \in L_\gamma$. By replacement in $\mathbf{V}$ there is an ordinal $\gamma$ with $s(x) \le \gamma$ for all these $x$. So $\mathcal{P}(A) \cap \mathbf{L} \subseteq L_\gamma$, and $L_\gamma \in \mathbf{L}$.

*Replacement.* Let $A, \bar{p} \in \mathbf{L}$, and suppose that for each $x \in A$ there is exactly one $y \in \mathbf{L}$ with $\psi^{\mathbf{L}}(x, y, \bar{p})$. By replacement in $\mathbf{V}$ there is $\gamma$ such that all these $y$ are in $L_\gamma$, and $L_\gamma \in \mathbf{L}$.
:::

::: remark rem:cstr-power-set (Where the power set axiom is used)
The power set axiom in $\mathbf{V}$ is used for one axiom only, the power set axiom in $\mathbf{L}$. The axiom of choice is used nowhere. So ZF without the power set axiom proves that $\mathbf{L}$ satisfies the axioms of ZF without the power set axiom.
:::

::: example ex:cstr-separation (Why one stage is not enough)
Let $\varphi(x)$ say "$x$ is a set of natural numbers, and some ordinal $\alpha$ has $x \in L_\alpha$ and $x \notin L_{\omega + 1}$". For $x = \mathrm{Tr}$ this is true in $\mathbf{L}$. To see it we need an ordinal above $\omega + 1$ and the sequence of the stages up to it. So a stage such as $L_{\omega + 2}$, which contains $\mathrm{Tr}$, cannot see that $\varphi(\mathrm{Tr})$ is true: it has no ordinal above $\omega + 1$. The stage $L_\beta$ of the lemma lies far above the sets in the formula, so that it can answer the question.
:::

Two different things are called "reflection" in this proof, and one of them is not available. The lemma gives, for each formula, a stage that reflects this formula. It does not give one stage for all formulas at the same time. Such a stage would be a model of ZF, and ZF cannot prove that there is one, if it is consistent (@thm:inc-second).

::: check chk:cstr-zf
1. Let $a, b \in L_\alpha$. Find a stage that contains the ordered pair $(a, b)$.
2. In the case of the power set, why is $\mathcal{P}(A) \cap \mathbf{L}$ a set? Is it equal to $\mathcal{P}(A)$?
3. In the proof of @lem:cstr-reflection, why do we take infinitely many steps $\beta_0 < \beta_1 < \dots$ and not one step?
4. Which axioms of ZF are true in $L_{\omega + \omega}$? Try pairing, union, infinity and power set.
:::
