---
title: Truth and the hierarchy
---

F2 proved that the set $\mathrm{Tr}$ of codes of true sentences is not definable in $\mathfrak{N}$ (@thm:inc-tarski). The hierarchy gives a second proof.

Let $n \ge 1$. A $\Sigma_n$ sentence is a sentence with $n$ alternating blocks of unbounded quantifiers, the first $\exists$, in front of a bounded formula. Let
$$ \mathrm{Tr}_{\Sigma_n} = \{ \ulcorner \sigma \urcorner : \sigma \text{ is a } \Sigma_n \text{ sentence and } \mathfrak{N} \models \sigma \} $$
with the Gödel numbering of @def:inc-godel-number.

::: proposition prop:ahier-truth (Truth by levels) {lean="none: the statement uses a numbering of the sentences of arithmetic, which Mathlib does not have"}
1. For every $n \ge 1$, $\mathrm{Tr}_{\Sigma_n}$ is $\Sigma_n$-complete.
2. A set is arithmetical if and only if it is definable in $\mathfrak{N}$ (@def:dfn-definable).
3. $\mathrm{Tr}$ is not arithmetical.
:::

::: proof
1. Whether $x$ codes a $\Sigma_n$ sentence is decidable. Let $\mathrm{Sat}(\sigma, a_1, \dots, a_n)$ say that the bounded part of $\sigma$ is true when the variables of block $i$ take the entries of the sequence coded by $a_i$ (@thm:rgm-sequence-coding). It is decidable by @alg:pa-delta-zero, and
$$ x \in \mathrm{Tr}_{\Sigma_n} \iff x \text{ codes a } \Sigma_n \text{ sentence } \sigma \wedge \exists a_1 \, \forall a_2 \cdots \mathsf{Q} a_n \, \mathrm{Sat}(\sigma, a_1, \dots, a_n), $$
which is $\Sigma_n$ by @thm:ahier-closure. Now let $B$ be $\Sigma_n$, defined by a formula $\beta(x)$ as in part 2 of @prop:ahier-contraction. Then $x \in B \iff \ulcorner \beta(\bar{x}) \urcorner \in \mathrm{Tr}_{\Sigma_n}$, and $x \mapsto \ulcorner \beta(\bar{x}) \urcorner$ is computable.
2. By part 2 of @prop:ahier-contraction a $\Sigma_n$ set is definable. Conversely, a defining formula is logically equivalent to a prenex formula (@thm:fol-prenex) with a quantifier-free matrix and some number $m$ of blocks. By part 2 of @prop:ahier-contraction it defines a $\Sigma_m$ or $\Pi_m$ set, hence a $\Sigma_{m + 1}$ set.
3. By part 2 this is @thm:inc-tarski. A proof without the diagonal lemma: suppose $\mathrm{Tr}$ is $\Sigma_n$. The map that sends the code of a $\Sigma_{n + 1}$ sentence to itself and every other number to $\ulcorner 0 = S(0) \urcorner$ reduces $\mathrm{Tr}_{\Sigma_{n + 1}}$ to $\mathrm{Tr}$. So $\mathrm{Tr}_{\Sigma_{n + 1}}$ is $\Sigma_n$ by @thm:ahier-closure. By part 1 so is $\emptyset^{(n + 1)}$, which is then $\Pi_{n + 1}$, against @thm:ahier-proper.
:::

@fig:ahier-truth sorts some true sentences.

::: figure fig:ahier-truth {fig=f5-ahier-truth width=1.0}
True sentences sorted by level by @alg:ahier-classify. Each $\mathrm{Tr}_{\Sigma_n}$ is arithmetical. The set $\mathrm{Tr}$ meets every level and lies in none.
:::

## Theories and levels

Every theory $T \supseteq \mathsf{Q}$ proves the true $\Sigma_1$ sentences (@thm:ginc-sigma-one-complete); theories differ on $\Pi_1$ and $\Pi_2$ sentences. $\mathsf{PA}$ proves the true $\Pi_1$ sentence $\forall x \, (\bar{0} + x = x)$, and $\mathsf{Q}$ does not (@exr:ginc-pi-one). The totality of the Ackermann function (@def:prec-ackermann) is equivalent to a true $\Pi_2$ sentence, via a $\Sigma_1$ formula for its graph (@thm:ginc-ce-sigma-one). For a natural such formula, $\mathsf{PA}$ proves it by a nested induction.

::: check chk:ahier-truth
1. Is $\mathrm{Tr}_{\Sigma_1}$ c.e.? Is its complement c.e.?
2. Why is the map $x \mapsto \ulcorner \beta(\bar{x}) \urcorner$ of the proof injective?
3. Is $\{ \ulcorner \sigma \urcorner : \sigma \text{ a true } \Pi_2 \text{ sentence} \}$ arithmetical?
:::
