---
title: Sigma-one formulas
---

F2 showed that $\mathsf{Q}$ decides each bounded sentence (@prop:pa-delta-zero-absolute). One unbounded $\exists$ in front of a bounded formula keeps half of this: $\mathsf{Q}$ proves the sentence whenever it is true. This half is what the proofs of this chapter use.

::: definition def:ginc-sigma-one ($\Sigma_1$ formula)
A **$\Sigma_1$ formula** of $\mathcal{L}_A$ is a formula $\exists y_1 \cdots \exists y_n \, \varphi$ with $\varphi$ bounded (@def:pa-delta-zero). A $\Pi_1$ formula is one of the form $\forall y_1 \cdots \forall y_n \, \varphi$ with $\varphi$ bounded. A relation $R \subseteq \mathbb{N}^k$ is $\Sigma_1$ when a $\Sigma_1$ formula defines it in $\mathfrak{N}$.
:::

::: lean def:ginc-sigma-one
:::

The negation of a $\Sigma_1$ formula is equivalent to a $\Pi_1$ formula. The formula $\exists a \, \exists b \, (x = a \cdot a + b \cdot b)$ defines the sums of two squares. It is $\Sigma_1$, and also equivalent to a bounded formula, since $a$ and $b$ are at most $x$. The formula $\exists x \, (x \cdot x = \overline{49})$ is a $\Sigma_1$ sentence. @fig:ginc-sigma-one checks its instances $x = 0, 1, 2, \dots$ until the witness $7$.

::: figure fig:ginc-sigma-one {fig=f5-ginc-sigma-one width=1.0}
A $\Sigma_1$ sentence is checked by a search. For $\exists x \, (x \cdot x = \overline{49})$ the bounded part $x \cdot x = \overline{49}$ is decided for $x = 0, 1, 2, \dots$, and the search stops at the witness $7$. For $\exists x \, (x \cdot x = \overline{50})$ it never stops.
:::

::: theorem thm:ginc-sigma-one-complete ($\Sigma_1$-completeness) {lean="none: Mathlib has no proof system for first order logic"}
Every $\Sigma_1$ sentence that is true in $\mathfrak{N}$ is provable in $\mathsf{Q}$.
:::

::: proof
Let $\exists y_1 \cdots \exists y_n \, \varphi$ be true, with $\varphi$ bounded. Then $\mathfrak{N} \models \varphi[m_1, \dots, m_n]$ for some $m_1, \dots, m_n$. By @prop:pa-delta-zero-absolute, $\mathsf{Q} \vdash \varphi(\bar{m}_1, \dots, \bar{m}_n)$. Now ${\exists}\mathrm{I}$, used $n$ times, gives $\mathsf{Q} \vdash \exists y_1 \cdots \exists y_n \, \varphi$.
:::

This property is **$\Sigma_1$-completeness**. Since $\mathfrak{N} \models \mathsf{Q}$, the converse holds too: a $\Sigma_1$ sentence is provable in $\mathsf{Q}$ exactly when it is true. The same holds for each consistent theory $T \supseteq \mathsf{Q}$ whose theorems are true, for example $\mathsf{PA}$.

Nothing of the kind holds for $\Pi_1$ sentences. A true $\Pi_1$ sentence $\forall y \, \varphi(y)$ has infinitely many true instances, and each has a proof, but these proofs do not add up to one proof. @sec:ginc-halting shows that every consistent theory $T \supseteq \mathsf{Q}$ with c.e. axioms misses some true sentence that is equivalent to a $\Pi_1$ sentence. The asymmetry is that of @thm:cenum-complement: the true $\Sigma_1$ sentences are c.e., and their negations will turn out not to be.

The proof of @thm:ginc-sigma-one-complete is itself an algorithm. A search through the tuples $(m_1, \dots, m_n)$ in the order of the pairing finds a witness, and @alg:pa-delta-zero confirms it. The package `examples/F5/arith` does this in `Search`. For the sentence $\exists x \, \exists y \, (x \cdot y = \overline{91} \wedge \bar{1} < x \wedge \bar{1} < y)$ it reaches the pair $(13, 7)$ at the code $217$.

::: check chk:ginc-sigma-one
1. Is $\forall x < \bar{5} \, \exists y \, (x + y = \bar{5})$ a $\Sigma_1$ formula? Is it equivalent to one?
2. Does $\mathsf{Q}$ prove $\exists x \, (S(x) = \bar{3})$?
3. The sentence $\exists x \, (S(x) = 0)$ is $\Sigma_1$. Does $\mathsf{Q}$ prove it?
:::
