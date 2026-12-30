---
title: Conditional probability given a σ-algebra
---

An event is a variable with the values $0$ and $1$, so conditioning events is a special case of conditioning variables. The new point is a question about all events at once: is $A \mapsto \mathbb{P}(A \mid \mathcal{G})(\omega)$ a probability for a fixed $\omega$?

::: definition def:cexp-conditional-probability (Conditional probability given a σ-algebra)
For $A \in \mathcal{F}$, the **conditional probability given a σ-algebra** $\mathcal{G}$ is $\mathbb{P}(A \mid \mathcal{G}) = \mathbb{E}[\mathbf{1}_A \mid \mathcal{G}]$. For a random element $Z$ we write $\mathbb{P}(A \mid Z) = \mathbb{P}(A \mid \sigma(Z))$.
:::

::: lean def:cexp-conditional-probability
:::

So $\mathbb{P}(A \mid \mathcal{G})$ is a $\mathcal{G}$-measurable variable with $\mathbb{P}(A \cap G) = \mathbb{E}[\mathbb{P}(A \mid \mathcal{G}) \mathbf{1}_G]$ for all $G \in \mathcal{G}$. For a partition with cells $B_i$ of positive probability, @prop:cexp-partition gives the elementary formula: on $B_i$, $\mathbb{P}(A \mid \mathcal{G}) = \mathbb{P}(A \cap B_i)/\mathbb{P}(B_i)$. For the die and the partition into odd and even outcomes, $\mathbb{P}(X \le 2 \mid \mathcal{G})$ is $\frac13$ on each cell.

The rules of @thm:cexp-properties and @prop:cexp-convergence give the axioms of probability, each almost surely:

1. $0 \le \mathbb{P}(A \mid \mathcal{G}) \le 1$, and $\mathbb{P}(\Omega \mid \mathcal{G}) = 1$, $\mathbb{P}(\emptyset \mid \mathcal{G}) = 0$;
2. if $A_1, A_2, \ldots$ are disjoint, then $\mathbb{P}\big(\bigcup_n A_n \bigm| \mathcal{G}\big) = \sum_n \mathbb{P}(A_n \mid \mathcal{G})$.

For part 2, the indicators of $A_1 \cup \cdots \cup A_n$ increase to the indicator of the union, and conditional monotone convergence applies.

## The null sets do not fit together

Each statement above holds outside a null set, and the null set in part 2 depends on the sequence $(A_n)$. There are in general uncountably many sequences, so the exceptional sets may cover all of $\Omega$. This happens already for $\mathcal{G} = \mathcal{F}$, where $\mathbf{1}_A$ is the obvious answer.

::: example ex:cexp-bad-versions (Versions that are never a probability)
Let $\Omega = [0, 1)$ with the Borel sets and the uniform probability, and $\mathcal{G} = \mathcal{F}$. Then $\mathbf{1}_A$ is a version of $\mathbb{P}(A \mid \mathcal{G})$ for each $A$. Each variable that equals $\mathbf{1}_A$ almost surely is another version. Choose the version $0$ for each one-point set $A = \{x\}$, and $\mathbf{1}_A$ for each other $A$. Fix $\omega$, and look at the disjoint sets $\{\omega\}$ and $(\omega, 1)$. Their union $[\omega, 1)$ has the version $1$ at $\omega$, and the two pieces have the versions $0$ and $0$ at $\omega$. So $A \mapsto \mathbb{P}(A \mid \mathcal{G})(\omega)$ is not additive, for any $\omega$.
:::

Each version in the example is correct, and only the joint choice is bad. A good joint choice is $\mathbb{P}(A \mid \mathcal{G})(\omega) = \mathbf{1}_A(\omega)$ for all $A$, which is the point mass at $\omega$. @sec:cexp-regular shows that for real random variables a good joint choice always exists. There are σ-algebras on large spaces for which none exists, but they do not arise in this book.

## Conditioning on an event of probability zero

A conditional probability given $\mathcal{G}$ does not divide by $\mathbb{P}(G)$, so it does not care whether events of $\mathcal{G}$ have probability $0$. This is its strength. P1 met the price in the paradox of Borel and Kolmogorov (@rem:ce-borel-kolmogorov). A point uniform on a sphere, conditioned to lie on a great circle, has different laws on the circle for different descriptions of the circle. In the present language $\mathbb{P}(\cdot \mid \Phi)$ and $\mathbb{P}(\cdot \mid \Lambda)$ are two different conditional probabilities. Their values on the null event of the great circle can be changed at will. @sec:cexp-regular shows which values are natural.

::: check chk:cexp-probability
1. For the die, find $\mathbb{P}(X \ge 4 \mid \mathcal{G})$ for the partition $\{1, 2\}, \{3, 4, 5, 6\}$.
2. Show that $\mathbb{E}\big[\mathbb{P}(A \mid \mathcal{G})\big] = \mathbb{P}(A)$.
3. Let $A$ be independent of $\mathcal{G}$. Find $\mathbb{P}(A \mid \mathcal{G})$.
:::
