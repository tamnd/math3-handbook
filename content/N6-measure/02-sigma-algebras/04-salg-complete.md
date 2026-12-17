---
title: Null sets and completion
---

Sets of measure zero do not change integrals, and many theorems of this book hold "except on a set of measure zero". This section defines such sets for any measure and asks a question that sounds harmless: is a subset of a set of measure zero measurable? The answer can be no, and the completion of a measure repairs this.

## Null sets

N3 called a set of reals a [[measure-zero|set of measure zero]] if it lies in unions of intervals of total length as small as we like (@def:leb-measure-zero). For a general measure we use the measure itself.

::: definition def:salg-null-set (Null set of a measure)
Let $(X, \mathcal{A}, \mu)$ be a measure space. A set $Z \in \mathcal{A}$ with $\mu(Z) = 0$ is a **null set of the measure** $\mu$, or a $\mu$-null set. A property of the points of $X$ holds $\mu$-almost everywhere, written $\mu$-a.e., if the set of the points where it fails lies in a $\mu$-null set.
:::

With Lebesgue measure this is the [[almost-everywhere|almost everywhere]] of N3 (@def:leb-almost-everywhere). By part 3 of @prop:salg-subadditive a countable union of null sets is a null set, so countably many properties that each hold a.e. hold together a.e. For the Dirac measure $\delta_a$, a set is null exactly when it does not contain $a$, and a property holds $\delta_a$-a.e. exactly when it holds at $a$. For the counting measure only the empty set is null.

The definition says "lies in a null set", since the set where a property fails need not be measurable. The next example shows this on three points.

## Complete measures

::: definition def:salg-complete (Complete measure)
A measure space $(X, \mathcal{A}, \mu)$, and the measure $\mu$, are a **complete measure** if every subset of a $\mu$-null set lies in $\mathcal{A}$.
:::

A subset $N$ of a null set $Z$ then has measure $0$ too, since $\mu(N) \le \mu(Z) = 0$. Every measure on a power set is complete, since every set is measurable.

::: example ex:salg-not-complete (A measure that is not complete)
Let $X = \{1, 2, 3\}$ with the σ-algebra $\mathcal{A} = \{\emptyset, \{1\}, \{2, 3\}, X\}$, the unions of the cells $\{1\}$ and $\{2, 3\}$, and let $\mu = \delta_1$. The set $\{2, 3\}$ is null, but its subset $\{2\}$ is not in $\mathcal{A}$. So $\mu$ is not complete. The function $f$ with $f(1) = f(2) = 0$ and $f(3) = 1$ is $0$ almost everywhere, and still the set $\{f = 0\} = \{1, 2\}$ is not measurable.
:::

This is the trouble. In Chapter 4 a function is measurable when its sets $\{f > t\}$ are measurable. If $f$ is measurable and $g = f$ almost everywhere, we would like $g$ to be measurable too. This holds for a complete measure, and fails for $\mu$ above.

## The completion

The repair is to add every subset of a null set, and every set that differs from a measurable set by such a subset, as in @fig:salg-completion.

::: figure fig:salg-completion {fig=n6-salg-completion width=0.7}
A measurable set $A$ and a null set $Z$, drawn as a thin curve. The marked part $N$ of the curve need not be measurable. The completion adds the set $A \cup N$ and gives it the measure $\mu(A)$.
:::

::: theorem thm:salg-completion (Completion of a measure)
Let $(X, \mathcal{A}, \mu)$ be a measure space. Let $\overline{\mathcal{A}}$ be the family of the sets $A \cup N$ with $A \in \mathcal{A}$ and $N \subseteq Z$ for some $\mu$-null set $Z$. Then

1. $\overline{\mathcal{A}}$ is a σ-algebra that contains $\mathcal{A}$;
2. $\bar\mu(A \cup N) = \mu(A)$ defines a function on $\overline{\mathcal{A}}$, that is, the value does not depend on the choice of $A$ and $N$;
3. $\bar\mu$ is a complete measure on $\overline{\mathcal{A}}$ equal to $\mu$ on $\mathcal{A}$;
4. if $\nu$ is a complete measure on a σ-algebra $\mathcal{B} \supseteq \mathcal{A}$ equal to $\mu$ on $\mathcal{A}$, then $\overline{\mathcal{A}} \subseteq \mathcal{B}$ and $\nu = \bar\mu$ on $\overline{\mathcal{A}}$.
:::

::: proof
1. Each $A \in \mathcal{A}$ is $A \cup \emptyset$, so $\mathcal{A} \subseteq \overline{\mathcal{A}}$, and $X \in \overline{\mathcal{A}}$. Let $E = A \cup N$ with $N \subseteq Z$. Then
$$ E^c = A^c \cap N^c = (A^c \cap Z^c) \cup (A^c \cap Z \cap N^c) . $$
The first set is in $\mathcal{A}$ and the second lies in $Z$, so $E^c \in \overline{\mathcal{A}}$. Let $E_n = A_n \cup N_n$ with $N_n \subseteq Z_n$ and $\mu(Z_n) = 0$. Then $\bigcup_n E_n = \bigcup_n A_n \cup \bigcup_n N_n$, and $\bigcup_n N_n$ lies in $\bigcup_n Z_n$, which is null by part 3 of @prop:salg-subadditive. So $\bigcup_n E_n \in \overline{\mathcal{A}}$.
2. Let $A \cup N = A' \cup N'$ with null sets $Z \supseteq N$ and $Z' \supseteq N'$. Then $A \subseteq A' \cup N' \subseteq A' \cup Z'$, so $\mu(A) \le \mu(A') + \mu(Z') = \mu(A')$. In the same way $\mu(A') \le \mu(A)$.
3. We have $\bar\mu(\emptyset) = \mu(\emptyset) = 0$ and $\bar\mu = \mu$ on $\mathcal{A}$. Let $E_n = A_n \cup N_n$ be disjoint. Then the $A_n$ are disjoint, and by part 2,
$$ \bar\mu\left(\bigcup_n E_n\right) = \mu\left(\bigcup_n A_n\right) = \sum_n \mu(A_n) = \sum_n \bar\mu(E_n) . $$
So $\bar\mu$ is a measure. For completeness, let $S \subseteq E = A \cup N$ with $\bar\mu(E) = 0$, and $N \subseteq Z$. Then $\mu(A) = 0$, so $A \cup Z$ is a $\mu$-null set that contains $S$. So $S = \emptyset \cup S$ is in $\overline{\mathcal{A}}$.
4. Let $A \cup N \in \overline{\mathcal{A}}$ with $N \subseteq Z$. Then $\nu(Z) = \mu(Z) = 0$, and $\nu$ is complete, so $N \in \mathcal{B}$ and $\nu(N) = 0$. So $A \cup N \in \mathcal{B}$, and $\mu(A) = \nu(A) \le \nu(A \cup N) \le \nu(A) + \nu(N) = \mu(A)$.
:::

The measure space $(X, \overline{\mathcal{A}}, \bar\mu)$, and the measure $\bar\mu$, are the **completion of the measure** $\mu$. By part 4 it is the smallest complete measure that extends $\mu$. In @ex:salg-not-complete the completion adds $\{2\}$ and $\{3\}$, so $\overline{\mathcal{A}}$ is the power set of $\{1, 2, 3\}$ and $\bar\mu = \delta_1$ on all subsets.

Does completion matter for the measures we care about? Chapter 3 builds Lebesgue measure $m$ on the Borel sets of $\mathbb{R}$ and shows that the Cantor set $K$ has measure $0$ and as many points as $\mathbb{R}$. Then $K$ has more subsets than $\mathbb{R}$ has points (@thm:cantor-power-set), while there are only continuum many Borel sets, as stated in @sec:salg-generated. So some subset of $K$ is not a Borel set, and $m$ on $\mathcal{B}(\mathbb{R})$ is not complete. Its completion is Lebesgue measure on the Lebesgue measurable sets, and Chapter 3 meets it in this form.

::: check chk:salg-complete
1. Let $\mu = \delta_0$ on $\mathcal{B}(\mathbb{R})$. Which Borel sets are null? Does $x^2 > 0$ hold $\mu$-a.e.? Does $x^2 \ge 0$?
2. Let $X = \{1, 2, 3, 4\}$, $\mathcal{A} = \{\emptyset, \{1, 2\}, \{3, 4\}, X\}$ and $\mu(\{1, 2\}) = 0$, $\mu(\{3, 4\}) = 1$. List $\overline{\mathcal{A}}$.
3. Show that a measure space is complete if and only if $\overline{\mathcal{A}} = \mathcal{A}$.
:::
