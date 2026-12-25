---
title: Summary
---

- $\mathrm{MA}(\kappa)$ gives, for each ccc poset and at most $\kappa$ dense sets, a filter that meets them all (@def:itma-ma). It is true for $\kappa = \aleph_0$ and false for $\kappa = 2^{\aleph_0}$ (@prop:itma-bounds). Posets of size at most $\kappa$ are enough (@lem:itma-small).
- Under $\mathrm{MA}(\kappa)$ a union of $\kappa$ null sets is null (@thm:itma-null), and a union of $\kappa$ meagre sets is meagre (@thm:itma-meager).
- Under $\mathrm{MA}(\aleph_1)$ there is no Suslin line (@thm:itma-suslin), and the product of two ccc posets has the ccc (@thm:itma-product).
- Under $\mathrm{MA}(\kappa)$ one subset of $\omega$ codes a subset of an almost disjoint family of size $\kappa$. So $2^\kappa = 2^{\aleph_0}$ (@thm:itma-almost-disjoint), and under MA the continuum is regular (@cor:itma-regular).
- Two steps of forcing are one step with $\mathbb{P} * \dot{\mathbb{Q}}$ (@thm:itma-two-step). The ccc of both steps gives the ccc (@thm:itma-ccc-two-step).
- Finite support iterations keep the ccc (@thm:itma-ccc-iteration). If the length is regular and uncountable, small sets appear before the last step (@lem:itma-reals-last-stage).
- With bookkeeping (@lem:itma-bookkeeping, @alg:itma-bookkeeping) an iteration gives a model of MA with $2^{\aleph_0} = \kappa$ (@thm:itma-solovay-tennenbaum). So ZFC, if consistent, does not decide Suslin's hypothesis (@cor:itma-suslin-independent).
- $\aleph_1 \le \mathfrak{p} \le \mathfrak{t} \le \mathfrak{b} \le \mathfrak{d} \le 2^{\aleph_0}$ (@thm:itma-inequalities), and under MA the last four signs are equalities (@prop:itma-ma-characteristics).
- PFA and MM ask for filters for more posets (@def:itma-pfa). Both imply $2^{\aleph_0} = \aleph_2$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathrm{MA}(\kappa)$, $\mathrm{MA}$ | Martin's axiom for $\kappa$ dense sets, and for all $\kappa < 2^{\aleph_0}$ | @sec:itma-axiom |
| $\mathbb{A}_\varepsilon$ | the poset of the open sets of measure less than $\varepsilon$ | @sec:itma-category-measure |
| $\mathbb{P}_T$ | the tree $T$ upside down, as a poset | @sec:itma-consequences |
| $A_x$ | the branch of the binary tree that $x \in 2^\omega$ makes | @sec:itma-consequences |
| $\dot{\mathbb{Q}}$ | a name for a poset | @sec:itma-two-step |
| $\mathbb{P} * \dot{\mathbb{Q}}$ | the two-step iteration | @sec:itma-two-step |
| $G * H$ | the generic filter of the two steps $G$ and $H$ | @sec:itma-two-step |
| $\operatorname{supp}(p)$ | the support of the condition $p$ | @sec:itma-iteration |
| $i_{\beta\alpha}$ | the embedding of $\mathbb{P}_\beta$ into $\mathbb{P}_\alpha$ | @sec:itma-iteration |
| $G_\beta$ | the restriction of $G$ to the first $\beta$ steps | @sec:itma-iteration |
| $f \le^* g$, $A \subseteq^* B$ | true up to finitely many exceptions | @sec:itma-characteristics |
| $\mathfrak{p}$, $\mathfrak{t}$ | the pseudo-intersection number and the tower number | @sec:itma-characteristics |
| $\mathfrak{b}$, $\mathfrak{d}$ | the bounding number and the dominating number | @sec:itma-characteristics |
