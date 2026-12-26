---
title: "Isomorphism, Bernoulli shifts and Ornstein's theorem"
---

One source sends one of four symbols at each time, each with the probability $\frac14$. A second source sends one of five symbols, with the probabilities $\frac12, \frac18, \frac18, \frac18, \frac18$. Each symbol of the first source carries $2$ bits. For the second source the frequent symbol carries $1$ bit and the others $3$ bits, and the mean is again $2$ bits (@fig:orn-opening). Is there a dictionary from the texts of the first source to those of the second, without any loss?

::: figure fig:orn-opening {fig=n16-orn-opening width=0.95}
The two laws. The width of a bar is the probability of a symbol, and its height is the information in bits. The area is the mean information of one symbol, and it is $2$ bits on both sides.
:::

In 1959 Meshalkin found such a dictionary for these two sources. In 1970 Ornstein proved that there is one for any two sources of this kind with the same mean information. So the entropy decides when two two-sided Bernoulli shifts are the same system. This chapter gives the first dictionary in full, and proves the second theorem from one lemma that we state with its source.

## Goals

After this chapter you can:

- decide with invariants that two systems are not isomorphic;
- turn a map of σ-algebras into a map of points;
- code one Bernoulli shift into another with matched brackets, and undo the code;
- measure how far two stationary processes are from each other;
- find an isomorphism as a point of a compact space of joinings;
- place a system between the ergodic systems and the Bernoulli shifts.

## Prerequisites

From this volume you need factors and standard spaces (@def:mps-factor, @def:mps-standard, @lem:mps-inverse), weak mixing (@thm:wmx-forms), the space of the invariant measures (@prop:uqe-set), and entropy (@thm:kse-entropy-rules, @prop:kse-rate, @thm:kse-kolmogorov-sinai). From P3 you need the reflection principle for a walk (@thm:brown-walk-reflection), and from N3 the theorem of Baire (@cor:baire-category).

All shifts in this chapter are two-sided, unless we say otherwise. For a finite set $A$ the shift $\sigma$ acts on $A^{\mathbb{Z}}$, and $p^{\mathbb{Z}}$ is the measure on $A^{\mathbb{Z}}$ that makes the symbols independent with the law $p$. We call the system $(A^{\mathbb{Z}}, p^{\mathbb{Z}}, \sigma)$ the shift of $p$. For $A = \{0, \dots, k - 1\}$ this is the measure $\mu_p$ on $\Sigma_k^{\pm}$ of @def:mps-bernoulli. Laws of symbols have positive probabilities, so no symbol is void. Logarithms are natural, and "bits" means that we divide by $\log 2$. A first reading can take @thm:orn-sinai as a fact.
