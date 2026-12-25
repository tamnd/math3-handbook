---
title: Choice functions
---

The axiom of choice says that some function exists, and it does not say which. This section names those functions and gives three other forms of the axiom. Each form appears in a different part of mathematics, and you can use whichever one fits the proof in front of you.

::: definition def:cho-choice-function (Choice function)
Let $\mathcal{F}$ be a set of nonempty sets. A **choice function** for $\mathcal{F}$ is a function $f$ with domain $\mathcal{F}$ such that $f(X) \in X$ for each $X \in \mathcal{F}$.
:::

::: lean def:cho-choice-function
:::

The axiom of choice (@def:zfc-choice) says that each set of nonempty sets has a choice function. @fig:cho-choice-function shows one for a family of five sets. For many families there is a rule, and no axiom is necessary. A family of nonempty sets of natural numbers has the choice function that picks the least element. A finite family has a choice function by induction on its size, one choice at a time. The axiom matters for infinite families with no rule, such as the family of all nonempty subsets of $\mathbb{R}$.

::: figure fig:cho-choice-function {fig=f3-cho-choice-function width=0.85}
A family of five nonempty sets $X_1, \dots, X_5$ and a choice function $f$. The point $f(X_i)$, in colour, is the point that $f$ picks from $X_i$.
:::

::: proposition prop:cho-forms (Forms of the axiom of choice) {lean="none: Lean always has the axiom of choice, so an equivalence over ZF has no Lean form, and each form is a theorem of Lean"}
Over ZF, these statements are equivalent.

1. Each set of nonempty sets has a choice function.
2. For each family $(A_i)_{i \in I}$ of nonempty sets, the product $\prod_{i \in I} A_i$ is nonempty.
3. Each surjection $f \colon A \to B$ has a right inverse: a function $g \colon B \to A$ with $f(g(b)) = b$ for each $b \in B$.
4. For each set $\mathcal{F}$ of nonempty sets that are pairwise disjoint, there is a set $S$ such that $S \cap X$ has exactly one element for each $X \in \mathcal{F}$.
:::

::: proof
1 implies 2. Let $c$ be a choice function for the set $\{A_i : i \in I\}$. Then $i \mapsto c(A_i)$ is in the product.

2 implies 3. For $b \in B$, the fibre $f^{-1}[\{b\}]$ is nonempty, as $f$ is a surjection. An element $g$ of the product $\prod_{b \in B} f^{-1}[\{b\}]$ is a function with $g(b) \in f^{-1}[\{b\}]$, that is, $f(g(b)) = b$.

3 implies 4. Let $A = \bigcup \mathcal{F}$. Each $x \in A$ lies in exactly one $X \in \mathcal{F}$, as the sets are disjoint. Let $f(x)$ be that $X$. Then $f \colon A \to \mathcal{F}$ is a surjection, as each $X$ is nonempty. Let $g$ be a right inverse, and let $S$ be the range of $g$. For $X \in \mathcal{F}$, the point $g(X)$ is in $S \cap X$. If $y = g(Y)$ is in $S \cap X$, then $Y = f(y) = X$, so $y = g(X)$.

4 implies 1. Let $\mathcal{F}$ be a set of nonempty sets. The sets $\{X\} \times X$ for $X \in \mathcal{F}$ are nonempty and pairwise disjoint. Let $S$ meet each of them in one pair. Then $S$ is a set of pairs, and it is a function with domain $\mathcal{F}$ and $S(X) \in X$.
:::

A set $S$ as in part 4 is a transversal of $\mathcal{F}$. Part 3 was an exercise of F1, Chapter 5, which proved it with choice (@exr:fun-right-inverse-choice). The proof of 2 implies 3 is that exercise. In the words of Chapter 6, part 2 says that a product of nonzero cardinals is nonzero.

::: pitfall
A proof that picks one element from one nonempty set uses no axiom of choice. It uses the rule of logic that lets you name a witness of an existential statement. Choice enters when a proof picks elements from infinitely many sets at once, with no rule that tells which.
:::

::: check chk:cho-choice-functions
1. Give a choice function for the family of the nonempty subsets of $\mathbb{Z}$, with no axiom of choice.
2. Give a choice function for the family of the nonempty open intervals $(a, b)$ of $\mathbb{R}$, with no axiom of choice.
3. Which form of @prop:cho-forms does this proof use: "each $y \in \mathbb{R}$ with $y \ge 0$ has a square root, so pick one for each $y$"? Is the axiom necessary here?
:::
