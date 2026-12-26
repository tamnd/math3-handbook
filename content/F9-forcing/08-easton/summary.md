---
title: Summary
---

- ZFC proves two laws for the continuum function: $2^\kappa$ does not decrease, and $\operatorname{cf}(2^\kappa) > \kappa$ (@prop:east-laws).
- Over a model of GCH, $\operatorname{Fn}(\lambda \times \kappa, 2, \kappa)$ gives $2^\kappa = \lambda$ if $\kappa$ is regular and $\operatorname{cf}(\lambda) > \kappa$. The other values are the least ones that the two laws allow (@thm:east-one).
- Two steps in the wrong order can remove cardinals, since the poset of the new model contains new conditions (@prop:east-order). With both posets from the ground model the order does not matter.
- Easton's lemma: let $\mathbb{P}$ have the $\lambda^+$-chain condition and let $\mathbb{Q}$ be $\lambda^+$-closed in $M$. Then $\mathbb{P}$ keeps its chain condition after $\mathbb{Q}$, and $\mathbb{Q}$ adds no function from $\lambda$ to the ordinals after $\mathbb{P}$ (@lem:east-easton).
- The Easton product has one coordinate for each cardinal in the domain of $E$, and its supports are bounded below each inaccessible cardinal (@def:east-product). It can be cut at each regular $\lambda$ into a part with the $\lambda^+$-chain condition and a $\lambda^+$-closed part (@lem:east-split).
- Easton's theorem: over a model of GCH, each Easton function $E$ that is a set gives a model with the same cardinals and with $2^\kappa = E(\kappa)$ (@thm:east-easton). The theorem is also true for a definable class (@thm:east-class), but not each class of conditions preserves the axioms of ZFC.
- In these models $2^\kappa$ for a singular $\kappa$ is $2^{<\kappa}$ or its successor (@prop:east-singular), and the singular cardinals hypothesis is true (@prop:east-sch-models).
- Silver's theorem: a singular cardinal of uncountable cofinality is never the first cardinal at which GCH fails (@thm:east-silver). For $\aleph_\omega$ this can be different, if certain large cardinals are consistent.
- Under SCH the values $2^\kappa$ at the regular cardinals determine all powers $\kappa^\lambda$ (@prop:east-powers).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $2^{<\kappa}$ | the supremum of $2^\mu$ for the cardinals $\mu < \kappa$ | @sec:east-opening |
| $E$ | an Easton function | @sec:east-product |
| $\mathbb{P}_E$ | the Easton product for $E$ | @sec:east-product |
| $\mathbb{P}_E^{\le \lambda}$, $\mathbb{P}_E^{> \lambda}$ | the lower part and the upper part of $\mathbb{P}_E$ at $\lambda$ | @sec:east-product |
| $G^{\le \lambda}$ | the part of the generic filter $G$ in $\mathbb{P}_E^{\le \lambda}$ | @sec:east-theorem |
