---
title: Gaps in the rational line and in the real field
---

The opening question asked where $\sqrt{2}$ sits in the rational line. This section writes the answer as a set of formulas, finds more sets of the same kind, and states the questions that the chapter answers. As in Chapter 1, we write $a$ for the constant $c_a$ of a parameter $a$.

## The gap at the square root of two

In the order $(\mathbb{Q}, <)$ let $\Sigma(x)$ be the set of the formulas
$$ q < x \quad \text{for } q \in \mathbb{Q} \text{ with } q \leq 0 \text{ or } q^2 < 2, \qquad x < r \quad \text{for } r \in \mathbb{Q} \text{ with } r > 0 \text{ and } r^2 > 2 . $$
Each formula has one parameter from $\mathbb{Q}$ and the free variable $x$.

*Each finite part of $\Sigma$ has a solution in $\mathbb{Q}$.* A finite part mentions finitely many lower bounds $q$ and upper bounds $r$. Let $q_0$ be the largest of the lower bounds and $r_0$ the smallest of the upper bounds. Then $q_0 < r_0$, since $q_0 < \sqrt{2} < r_0$. The order is dense, so a rational number lies between $q_0$ and $r_0$, and it satisfies the finite part. If the part has no lower bound or no upper bound, use that the order has no endpoints.

*No rational number satisfies all of $\Sigma$.* Let $s \in \mathbb{Q}$. Then $s^2 \neq 2$. If $s \leq 0$ or $s^2 < 2$, then $s < x$ is in $\Sigma$, and $s$ does not satisfy it. Otherwise $s > 0$ and $s^2 > 2$, so $x < s$ is in $\Sigma$, and again $s$ does not satisfy it.

So $\Sigma$ describes a place in the order that the order does not fill. In $(\mathbb{R}, <)$ the number $\sqrt{2}$ satisfies all of $\Sigma$. The inclusion of $(\mathbb{Q}, <)$ in $(\mathbb{R}, <)$ is elementary, since dense orders eliminate quantifiers (@thm:dfn-dlo-qe, @prop:qelm-elementary). So an elementary extension fills the gap.

## Gaps that the real line leaves open

The real line does not fill every gap of this kind. Let $\Sigma_0(x)$ be the set of the formulas
$$ 0 < x \qquad \text{and} \qquad x < r \quad \text{for } r \in \mathbb{Q} \text{ with } r > 0 . $$
Each finite part has a solution in $\mathbb{Q}$, a small positive number. No real number satisfies all of $\Sigma_0$, since a real number $s > 0$ is larger than some positive rational number $r$, and then it fails $x < r$.

An elementary extension of $(\mathbb{Q}, <)$ fills this gap too. Order $\mathbb{Q} \times \mathbb{Q}$ by the first coordinate, and by the second one when the first coordinates are equal. This order is dense and has no endpoints. The map $q \mapsto (q, 0)$ is an embedding, so it is elementary by the same two results. The element $(0, 1)$ is above $(0, 0)$ and below each $(r, 0)$ with $r > 0$. So it satisfies $\Sigma_0$.

In the ordered field $(\mathbb{R}, +, -, \cdot, 0, 1, <)$ we need no parameters at all. Write $\underline{n}$ for the term $1 + \dots + 1$ with $n$ terms $1$. Let
$$ \Pi(x) = \{\underline{n} < x : n \in \mathbb{N}\} . $$
Each finite part has a solution in $\mathbb{R}$, a number larger than the largest $n$. No real number satisfies all of $\Pi$, because the real numbers are Archimedean. Chapter 3 built elementary extensions of $\mathbb{R}$ with infinitely large elements as ultrapowers. Section 7.2 shows that compactness gives such an extension for each set of formulas of this kind.

## Gaps over all elements, and the questions

In each infinite structure $\mathfrak{M}$ each finite part of $\{x \neq a : a \in M\}$ has a solution, and the whole set has none in $M$. So we can ask a structure to fill only the gaps over fewer parameters than it has elements. The rational order fills the gaps over finite sets, and the real order fails over the countable set $\mathbb{Q}$, by $\Sigma_0$. Three questions follow.

1. Which sets of formulas describe an element of some elementary extension? Section 7.2 answers them.
2. Has each structure an elementary extension that fills all gaps over sets smaller than the extension? See Sections 7.5 and 7.7.
3. Are two such structures of the same size isomorphic? Section 7.6 proves it for elementarily equivalent ones, and this gives Cantor's theorem (@thm:dfn-cantor) again.

::: check chk:mtyp-opening

1. Write down a set of formulas over $\mathbb{Q}$ that describes the place of $\pi$ in $(\mathbb{Q}, <)$. You may use that $\pi$ is not rational.
2. Give a finite part of $\Pi$ and a real solution of it. Why does $\Pi$ have no solution in $\mathbb{R}$?
3. In $(\mathbb{Z}, <)$, does each finite part of $\{0 < x\} \cup \{x < n : n \in \mathbb{Z}, n > 0\}$ have a solution in $\mathbb{Z}$?
:::
