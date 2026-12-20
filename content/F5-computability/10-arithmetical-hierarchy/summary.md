---
title: Summary
---

- A $\Sigma_n$ relation has $n$ alternating blocks of unbounded quantifiers, the first $\exists$, in front of a decidable relation. Pairing contracts a block, and the classes are closed under $\wedge$, $\vee$ and bounded quantifiers (@def:ahier-sigma-n, @prop:ahier-contraction, @thm:ahier-closure).
- $\mathrm{Tot}$ is $\Pi_2$-complete, $\mathrm{Fin}$ is $\Sigma_2$-complete, and $\mathrm{Cof}$ is $\Sigma_3$-complete (@thm:ahier-tot, @prop:ahier-fin, @prop:ahier-cof).
- A halting oracle run depends on a finite part of the oracle. $\le_T$ is a preorder (@def:ahier-oracle, @prop:ahier-use, @prop:ahier-preorder).
- The jump $A'$ is c.e. in $A$, not computable in $A$, and $\le_1$-complete for the sets c.e. in $A$ (@thm:ahier-jump, @prop:ahier-jump-monotone).
- Post's theorem: the $\Sigma_{n + 1}$ sets are the sets c.e. in $\emptyset^{(n)}$, and the $\Delta_{n + 1}$ sets those computable in $\emptyset^{(n)}$. So $\Sigma_n \ne \Pi_n$ for $n \ge 1$ (@thm:ahier-post, @thm:ahier-proper).
- Limit lemma: $A$ is $\Delta_2$ exactly when a computable guess converges to $\chi_A$ (@thm:ahier-limit, @prop:ahier-expansionary).
- $\mathrm{Tr}_{\Sigma_n}$ is $\Sigma_n$-complete, and $\mathrm{Tr}$ is not arithmetical (@prop:ahier-truth).
- Link: the jump iterates along computable well-orders (@fig:ahier-ordinals).

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Sigma_n$ | the relations with $n$ alternating blocks of quantifiers, the first existential, in front of a decidable relation | @sec:ahier-classes |
| $\Pi_n$ | the relations with $n$ alternating blocks of quantifiers, the first universal, in front of a decidable relation | @sec:ahier-classes |
| $\Delta_n$ | the relations that are both $\Sigma_n$ and $\Pi_n$ | @sec:ahier-classes |
| $\mathrm{Cof}$ | the indices with a cofinite domain | @sec:ahier-index-sets |
| $\varphi^A_e$ | the partial function computed by oracle program $e$ with the oracle $A$ | @sec:ahier-oracles |
| $W^A_e$ | the domain of $\varphi^A_e$ | @sec:ahier-oracles |
| $A \le_T B$ | $A$ is Turing reducible to $B$ | @sec:ahier-oracles |
| $A \equiv_T B$ | $A \le_T B$ and $B \le_T A$, Turing equivalence | @sec:ahier-oracles |
| $A'$ | the jump of $A$, the numbers $e$ with $\varphi^A_e(e)$ defined | @sec:ahier-jump |
| $\emptyset^{(n)}$ | the $n$-th jump of the empty set | @sec:ahier-jump |
| $\mathrm{Tr}_{\Sigma_n}$ | the codes of the true $\Sigma_n$ sentences | @sec:ahier-truth |
