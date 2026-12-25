---
title: Union-closed families in D7
---

## Entropy of a union {#sec:shea-link-union-entropy link=D7}

A [[union-closed-family|union-closed family]] is a finite family $\mathcal{F}$ of finite sets that contains $A \cup B$ for all $A, B \in \mathcal{F}$. Frankl's conjecture says that some element lies in at least half of the sets, if $\mathcal{F}$ contains a set that is not empty. In 2022 Justin Gilmer found the first bound that does not depend on the family: some element lies in at least 1 percent of the sets [@gilmer2022]. D7 proves this with the better constant $\psi = \frac{3 - \sqrt5}2 = 0.382$ (@thm:sunf-gilmer).

The proof is an inequality for one entropy. Let $A$ and $B$ be independent and uniform in $\mathcal{F}$. The union $A \cup B$ is again in $\mathcal{F}$, so $H(A \cup B) \le \log |\mathcal{F}| = H(A)$. Suppose that each element lies in less than the part $\psi$ of the sets. D7 then expands $H(A \cup B)$ with the chain rule, one element of the ground set after another. An element of $A \cup B$ is absent only if it is absent from both sets. For small chances this bit has more entropy than the bit of $A$, and D7 compares the two in @lem:sunf-two-variables. The sum of the terms gives $H(A \cup B) > H(A)$, which is a contradiction.

The chain rule has the same role here as in @sec:shea-shearer. A bound for a count becomes a bound for one bit under a condition, and for one bit the inequality can be proved by calculus.
