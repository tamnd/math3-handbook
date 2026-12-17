---
title: Measures
---

A measure gives each measurable set a size, and the size of a countable disjoint union is the sum of the sizes. This section starts with weights on a finite set, gives the definition and the main examples, and proves the rules that limits of sets obey.

## Weights on a finite set

Put a weight on each point of $X = \{a, b, c, d, e\}$:
$$ w(a) = 0.10, \quad w(b) = 0.30, \quad w(c) = 0.15, \quad w(d) = 0.25, \quad w(e) = 0.20 . $$
For $E \subseteq X$ let $\mu(E)$ be the sum of the weights of the points of $E$, as in @fig:salg-weights. So $\mu(\{b, d\}) = 0.30 + 0.25 = 0.55$, $\mu(\emptyset) = 0$ and $\mu(X) = 1$. If $E$ and $F$ are disjoint, the points of $E \cup F$ are the points of $E$ together with those of $F$, so $\mu(E \cup F) = \mu(E) + \mu(F)$. For example $\mu(\{a, c\}) + \mu(\{b, d\}) = 0.25 + 0.55 = 0.80 = \mu(\{a, b, c, d\})$. If $E$ and $F$ overlap, the weights of $E \cap F$ are counted twice in $\mu(E) + \mu(F)$, so $\mu(E \cup F) \le \mu(E) + \mu(F)$.

::: figure fig:salg-weights {fig=n6-salg-weights width=0.7}
A measure on the five points $a, \dots, e$, drawn as stems of the heights $0.10$, $0.30$, $0.15$, $0.25$ and $0.20$. The measure of a set is the total height of its stems. The stems over $b$ and $d$ are marked: $\mu(\{b, d\}) = 0.55$.
:::

On an infinite set we ask for the same rule with countably many sets. Sizes may be infinite, so a measure takes values in $[0, \infty]$, the numbers $t \ge 0$ and a symbol $\infty$ larger than all of them, with $t + \infty = \infty + t = \infty$. A series of terms in $[0, \infty]$ always has a sum: $\infty$ if a term is $\infty$ or the partial sums are not bounded, and the limit of the partial sums otherwise. We can sum such a series in any order. We can also sum a double series $\sum_{m, n} t_{mn}$ first over $m$ or first over $n$, since every partial sum in one order is at most the full sum in the other order.

::: definition def:salg-measure (Measure)
Let $(X, \mathcal{A})$ be a measurable space. A **measure** on $\mathcal{A}$ is a function $\mu : \mathcal{A} \to [0, \infty]$ with

1. $\mu(\emptyset) = 0$;
2. $\mu\left(\bigcup_{n=1}^\infty E_n\right) = \sum_{n=1}^\infty \mu(E_n)$ whenever $E_1, E_2, \dots \in \mathcal{A}$ are disjoint.

The triple $(X, \mathcal{A}, \mu)$ is a **measure space**. The measure $\mu$ is a **finite measure** if $\mu(X) < \infty$, and a **σ-finite measure** if $X = \bigcup_n X_n$ for sets $X_n \in \mathcal{A}$ with $\mu(X_n) < \infty$.
:::

Rule 2 is countable additivity, the third rule of Lebesgue from Chapter 1. Taking $E_n = \emptyset$ for $n > N$ gives finite additivity: $\mu(E_1 \cup \dots \cup E_N) = \mu(E_1) + \dots + \mu(E_N)$ for disjoint $E_1, \dots, E_N$. A measure with $\mu(X) = 1$ is the probability of P1, and the measure of @fig:salg-weights is one.

## Examples

::: example ex:salg-measure-examples (Counting, Dirac and point masses)
Let $X$ be a set with the σ-algebra $\mathcal{P}(X)$.

1. The **counting measure** gives a finite set $E$ its number of points $\#E$, and an infinite set the value $\infty$. Let $E_1, E_2, \dots$ be disjoint. If all are finite and only finitely many are not empty, the number of points of the union is the sum of the numbers. Otherwise the union is infinite and the sum of the numbers is $\infty$, since either some $E_n$ is infinite or infinitely many terms are at least $1$.
2. Fix $a \in X$. The **Dirac measure** at $a$ is $\delta_a(E) = 1$ if $a \in E$ and $\delta_a(E) = 0$ if $a \notin E$. For disjoint sets $E_n$, the point $a$ lies in at most one of them, so exactly one term of $\sum \delta_a(E_n)$ is $1$ if $a$ lies in the union, and none if not.
3. Let $x_1, x_2, \dots$ be points of $X$ and $w_1, w_2, \dots \ge 0$. Then $\mu = \sum_i w_i \delta_{x_i}$, that is $\mu(E) = \sum_{i : x_i \in E} w_i$, is a measure. Countable additivity is the exchange of the two sums in $\sum_n \sum_i w_i \delta_{x_i}(E_n)$. The weights of @fig:salg-weights are the case of five points.
:::

The counting measure on $\mathbb{N}$ is σ-finite, since $\mathbb{N}$ is the union of the sets $\{n\}$ of measure $1$. The counting measure on $\mathbb{R}$ is not: a set of finite counting measure is finite, and a countable union of finite sets is countable, while $\mathbb{R}$ is not. Lebesgue measure on $\mathbb{R}$ (Chapter 3) is σ-finite, since $\mathbb{R} = \bigcup_n [-n, n]$.

## Rules for measures

::: proposition prop:salg-subadditive (Monotone and countably subadditive)
Let $(X, \mathcal{A}, \mu)$ be a measure space and let $E, F, E_1, E_2, \dots \in \mathcal{A}$.

1. If $E \subseteq F$, then $\mu(E) \le \mu(F)$, and $\mu(F \setminus E) = \mu(F) - \mu(E)$ when $\mu(E) < \infty$.
2. $\mu(E \cup F) + \mu(E \cap F) = \mu(E) + \mu(F)$.
3. $\mu\left(\bigcup_n E_n\right) \le \sum_n \mu(E_n)$.
:::

::: proof
1. The sets $E$ and $F \setminus E$ are disjoint with union $F$, so $\mu(F) = \mu(E) + \mu(F \setminus E) \ge \mu(E)$. If $\mu(E)$ is finite, subtract it.
2. The three disjoint sets $E \setminus F$, $E \cap F$ and $F \setminus E$ have the union $E \cup F$, so the left side is $\mu(E \setminus F) + 2 \mu(E \cap F) + \mu(F \setminus E)$. The right side is the same, since $\mu(E) = \mu(E \setminus F) + \mu(E \cap F)$ and in the same way for $F$.
3. Make the sets disjoint: let $F_1 = E_1$ and $F_n = E_n \setminus (E_1 \cup \dots \cup E_{n-1})$ for $n \ge 2$. A point of $\bigcup_n E_n$ lies in $F_n$ for the first $n$ with $x \in E_n$, and in no other $F_m$. So the $F_n$ are disjoint, with the same union as the $E_n$, and $F_n \subseteq E_n$. By rule 2 of @def:salg-measure and part 1, $\mu\left(\bigcup_n E_n\right) = \sum_n \mu(F_n) \le \sum_n \mu(E_n)$.
:::

## Continuity

Now the rule that limits need, drawn in @fig:salg-continuity. Suppose that length is a measure on a σ-algebra that contains the intervals, as Chapter 3 proves. The intervals $A_n = [0, 1 - 2^{-n})$ increase to $[0, 1)$, and their lengths $\frac12, \frac34, \frac78, \dots$ increase to $1$, the length of the union.

::: figure fig:salg-continuity {fig=n6-salg-continuity width=0.95}
Left: the increasing intervals $A_n = [0, 1 - 2^{-n})$ for $n = 1, \dots, 5$, with lengths rising to $1$, the length of their union $[0, 1)$. Right: the decreasing sets $A_n = \{n, n + 1, \dots\}$ of $\mathbb{N}$ for $n = 1, \dots, 4$. Each has counting measure $\infty$, and their intersection is empty.
:::

::: theorem thm:salg-continuity (Continuity of measures)
Let $(X, \mathcal{A}, \mu)$ be a measure space.

1. If $A_1 \subseteq A_2 \subseteq \dots$ are in $\mathcal{A}$, then $\mu\left(\bigcup_n A_n\right) = \lim_n \mu(A_n)$.
2. If $A_1 \supseteq A_2 \supseteq \dots$ are in $\mathcal{A}$ and $\mu(A_1) < \infty$, then $\mu\left(\bigcap_n A_n\right) = \lim_n \mu(A_n)$.
:::

::: proof
1. Cut the union into the rings $F_1 = A_1$ and $F_n = A_n \setminus A_{n-1}$ for $n \ge 2$. They are disjoint, and $A_n = F_1 \cup \dots \cup F_n$. So
$$ \mu\left(\bigcup_n A_n\right) = \sum_{n=1}^\infty \mu(F_n) = \lim_{N \to \infty} \sum_{n=1}^N \mu(F_n) = \lim_{N \to \infty} \mu(A_N) . $$
2. The sets $A_1 \setminus A_n$ increase, with union $A_1 \setminus \bigcap_n A_n$. By part 1 and part 1 of @prop:salg-subadditive, with all values finite,
$$ \mu(A_1) - \mu\left(\bigcap_n A_n\right) = \lim_n \left(\mu(A_1) - \mu(A_n)\right) = \mu(A_1) - \lim_n \mu(A_n) . $$
Cancel $\mu(A_1)$, which is finite.
:::

Part 2 needs a set of finite measure. Let $\mu$ be the counting measure on $\mathbb{N}$ and $A_n = \{n, n + 1, \dots\}$, the right panel of @fig:salg-continuity. Each $A_n$ is infinite, so $\mu(A_n) = \infty$ for all $n$. No number lies in every $A_n$, so $\bigcap_n A_n = \emptyset$ has measure $0$, and $0 \ne \lim \infty$. It is enough that some $A_m$ has finite measure, since we can start the sequence at $A_m$.

The theorem has a converse, useful in Chapter 3: a finitely additive $\mu$ with $\mu(\emptyset) = 0$ that is continuous along increasing sequences is a measure. Indeed for disjoint $E_n$ the finite unions $A_N = E_1 \cup \dots \cup E_N$ increase to $\bigcup_n E_n$, and $\mu(A_N) = \sum_{n \le N} \mu(E_n)$.

::: check chk:salg-measures
1. For the weights of @fig:salg-weights, compute $\mu(\{a, b, c\})$, $\mu(\{c, d, e\})$ and $\mu(\{a, b, c\} \cup \{c, d, e\})$, and check part 2 of @prop:salg-subadditive.
2. Let $\mu = 2 \delta_0 + 3 \delta_1$ on $\mathcal{P}(\mathbb{R})$. Find $\mu([0, 1])$, $\mu((0, 1))$ and $\mu(\{1, 2, 3\})$.
3. Let $\mu$ be the counting measure on $\mathbb{N}$ and $A_n = \{1, \dots, n\}$. What does part 1 of @thm:salg-continuity say?
:::
