---
title: The c.e. degrees
---

The c.e. degrees lie between $\mathbf{0}$ and $\mathbf{0}'$. If $A$ and $B$ are c.e., so is $A \oplus B$, so the join of two c.e. degrees is c.e. Friedberg and Muchnik showed that the order is not linear. Their method, with more care, gives much more. We state three results without proof.

::: theorem thm:tdeg-sacks (Sacks's density theorem; stated) {lean="none: the book states this result without a proof"}
For c.e. degrees $\mathbf{a} < \mathbf{b}$ there is a c.e. degree $\mathbf{c}$ with $\mathbf{a} < \mathbf{c} < \mathbf{b}$ [@sacks1964].
:::

So there is no least c.e. degree above $\mathbf{0}$, and between any two c.e. degrees $\mathbf{a} < \mathbf{b}$ there are infinitely many. The proof uses requirements that may be injured infinitely often. A year before, Sacks proved the *splitting theorem*: every c.e. degree $\mathbf{b} > \mathbf{0}$ is the join of two incomparable c.e. degrees below $\mathbf{b}$ [@sacks1963].

::: theorem thm:tdeg-minimal-pair (Minimal pairs; stated) {lean="none: the book states this result without a proof"}
There are c.e. degrees $\mathbf{a}, \mathbf{b} > \mathbf{0}$ such that $\mathbf{0}$ is the only degree below both [@lachlan1966; @yates1966].
:::

Such $\mathbf{a}$ and $\mathbf{b}$ form a *minimal pair*. In a minimal pair, a set computable from a set of degree $\mathbf{a}$ and from a set of degree $\mathbf{b}$ is decidable. Lachlan and Yates found the result independently. Many questions about the c.e. degrees remain open, and the graduate volume on computability takes up the infinite-injury method.

::: check chk:tdeg-structure
1. Is there a c.e. degree $\mathbf{c}$ with $\mathbf{0} < \mathbf{c} < \mathbf{a}$, for $\mathbf{a} = \deg(A)$ with $A$ of @thm:tdeg-friedberg-muchnik?
2. Can a minimal pair contain $\mathbf{0}'$?
3. Is $\mathbf{0}'$ the join of two incomparable c.e. degrees? Do they lie strictly below $\mathbf{0}'$?
:::
