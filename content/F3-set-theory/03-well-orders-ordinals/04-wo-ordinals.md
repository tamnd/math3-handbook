---
title: Von Neumann ordinals
---

The comparison theorem puts all well-orders in one line, up to isomorphism. We want a set to stand for each place on that line, in the way that the natural number 3 stands for each set of three elements. Chapter 2 built the natural numbers as sets: $0 = \varnothing$, and $n + 1 = n \cup \{n\}$, so that each natural number is the set of the smaller ones. This section takes that idea past $\omega$.

## Transitive sets

Recall from Chapter 2 that a set $x$ is *transitive* if each element of an element of $x$ is an element of $x$: if $z \in y$ and $y \in x$, then $z \in x$. In other words, $y \in x$ implies $y \subseteq x$. The natural numbers are transitive sets, and so is $\omega$. The set $\{\{\varnothing\}\}$ is not: $\varnothing$ is an element of its element $\{\varnothing\}$ and not an element of it.

The word "transitive" has a second meaning in this chapter: a relation $R$ is transitive (@def:transitive) when $x \mathrel{R} y$ and $y \mathrel{R} z$ give $x \mathrel{R} z$. The two meanings meet. If $x$ is a transitive set whose elements are transitive sets, then the relation $\in$ on $x$ is transitive: if $u \in v$ and $v \in w$ with $w \in x$, then $u \in w$, as $w$ is a transitive set.

## Ordinals

::: definition def:wo-ordinal (Ordinal)
An **ordinal** is a transitive set $\alpha$ that is well-ordered by the relation $\in$, in the strict sense: the relation $\{(x, y) \in \alpha \times \alpha : x \in y\}$ is a well-order of $\alpha$. We use lowercase Greek letters $\alpha, \beta, \gamma, \dots$ for ordinals, and write $\alpha < \beta$ for $\alpha \in \beta$.
:::

::: lean def:wo-ordinal
:::

This is von Neumann's definition, in the form of later books. Von Neumann's paper of 1923 starts from the principle that each ordinal is the set of the ordinals before it. The next proposition shows that the two forms agree.

::: example ex:wo-ordinal-examples (Ordinals)
1. The empty set $0 = \varnothing$ is an ordinal: it is transitive, and the empty relation well-orders it.
2. Each natural number is an ordinal. For example $3 = \{0, 1, 2\}$ is transitive, and $\in$ on it is $0 \in 1 \in 2$, with $0 \in 2$. The order is $0 < 1 < 2$.
3. The set $\omega$ of the natural numbers is an ordinal. It is transitive, and on it $m \in n$ holds exactly when $m < n$ in the order of $\mathbb{N}$, by the work of Chapter 2. So $\in$ well-orders $\omega$ by the well-ordering principle (@thm:well-ordering).
4. The set $\omega + 1 = \omega \cup \{\omega\} = \{0, 1, 2, \dots, \omega\}$ is an ordinal. Its order is a copy of $\mathbb{N}$ with one more point, $\omega$, after all of it: the order of $\mathbb{N} \cup \{\infty\}$.
5. The set $\{1\} = \{\{0\}\}$ is not an ordinal, since it is not transitive. The set $\{0, 2\}$ is not transitive either: $1 \in 2$ and $1 \notin \{0, 2\}$.
:::

@fig:wo-von-neumann draws the first of them, with the relation $\in$ as arcs.

::: figure fig:wo-von-neumann {fig=f3-wo-von-neumann width=0.95}
The ordinals $0$ to $4$ and $\omega$. An arc from a point to a point on its left means "is an element of". Each ordinal is joined to all the ordinals before it, and to nothing else: it is the set of the smaller ordinals.
:::

The definition has no clause that says "$\alpha$ has no element $x$ with $x \in x$". It does not need one. The relation $\in$ on $\alpha$ is a strict order, so it is irreflexive on $\alpha$: no $x \in \alpha$ has $x \in x$. Also $\alpha \notin \alpha$, for if $\alpha \in \alpha$, then $\alpha$ is an element $x$ of $\alpha$ with $x \in x$. So the definition gives this part of foundation for free.

## The elements of an ordinal

::: proposition prop:wo-ordinal-elements (Elements of ordinals)
Let $\alpha$ be an ordinal.

1. Each element $\beta$ of $\alpha$ is an ordinal, and $\beta = \alpha_\beta$, the segment of $\alpha$ below $\beta$.
2. If $\beta$ is an ordinal and $\beta \cong \alpha$, then $\beta = \alpha$.
:::

::: proof
1. Let $\beta \in \alpha$. As $\alpha$ is transitive, $\beta \subseteq \alpha$. The segment below $\beta$ is $\alpha_\beta = \{x \in \alpha : x \in \beta\} = \beta \cap \alpha = \beta$. So $\beta$ is well-ordered by $\in$, as a subset of $\alpha$. It remains to see that $\beta$ is transitive. Let $z \in y$ and $y \in \beta$. Then $y \in \alpha$, and $z \in \alpha$, as $\alpha$ is transitive. Now $z \in y$ and $y \in \beta$ are relations between elements of $\alpha$, and $\in$ is a transitive relation on $\alpha$. So $z \in \beta$.
2. Let $f : \alpha \to \beta$ be an isomorphism. The set $S = \{x \in \alpha : f(x) \ne x\}$ is a subset of $\alpha$. If it is nonempty, let $x$ be its least element. Then $f(y) = y$ for each $y \in x$. As $f$ is an isomorphism, the elements of $\beta$ below $f(x)$ are the images of the elements of $\alpha$ below $x$. By part 1, applied to $\alpha$ and to $\beta$,
$$ f(x) = \beta_{f(x)} = \{f(y) : y \in x\} = \{y : y \in x\} = x , $$
which is false. So $S$ is empty, $f$ is the identity, and $\alpha = \beta$.
:::

::: lean prop:wo-ordinal-elements
:::

Part 1 is von Neumann's form of the definition: an ordinal is the set of the ordinals below it, $\alpha = \{\beta : \beta \in \alpha\}$, and each of these is the segment it marks. Part 2 says that an isomorphism type of well-orders has at most one ordinal in it. @sec:wo-order-types shows that it has exactly one.

## Any two ordinals are comparable

::: proposition prop:wo-ordinal-trichotomy (Ordinals are linearly ordered)
For ordinals $\alpha$ and $\beta$, exactly one of $\alpha \in \beta$, $\alpha = \beta$ and $\beta \in \alpha$ holds. Moreover $\alpha \in \beta$ holds exactly when $\alpha \subsetneq \beta$.
:::

::: proof
By @thm:wo-comparison, $\alpha \cong \beta$, or $\alpha \cong \beta_\gamma$ for some $\gamma \in \beta$, or $\alpha_\delta \cong \beta$ for some $\delta \in \alpha$. By @prop:wo-ordinal-elements, $\beta_\gamma = \gamma$ is an ordinal, so in the second case $\alpha = \gamma \in \beta$, by part 2 of the same proposition. In the same way, the first case gives $\alpha = \beta$ and the third gives $\beta \in \alpha$. At most one holds: $\alpha \in \alpha$ is false, and $\alpha \in \beta \in \alpha$ gives $\alpha \in \alpha$ by transitivity of $\alpha$.

If $\alpha \in \beta$, then $\alpha \subseteq \beta$ as $\beta$ is transitive, and $\alpha \ne \beta$. Conversely, if $\alpha \subsetneq \beta$, then $\alpha = \beta$ is false, and $\beta \in \alpha$ gives $\beta \in \beta$, as $\alpha \subseteq \beta$. So $\alpha \in \beta$.
:::

::: lean prop:wo-ordinal-trichotomy
:::

So the order $<$ on ordinals is $\in$, and $\le$ is $\subseteq$. You can read $\alpha \le \beta$ in three ways: $\alpha$ comes before or at $\beta$, $\alpha$ is a part of $\beta$, and the well-order $\alpha$ is isomorphic to an initial segment of $\beta$ or to $\beta$.

## Sets of ordinals

::: proposition prop:wo-sup (Sets of ordinals)
1. Each nonempty set $S$ of ordinals has a least element, namely $\bigcap S$.
2. A transitive set of ordinals is an ordinal.
3. For each set $S$ of ordinals, $\bigcup S$ is an ordinal, and it is the least upper bound of $S$: the least ordinal $\gamma$ with $\alpha \le \gamma$ for each $\alpha \in S$.
:::

::: proof
1. Take $\alpha \in S$. If $\alpha \cap S$ is empty, then no element of $S$ is below $\alpha$, and $\alpha$ is the least element of $S$ by @prop:wo-ordinal-trichotomy. If not, $\alpha \cap S$ is a nonempty subset of $\alpha$, and it has a least element $\beta$ in the order of $\alpha$. Then $\beta$ is the least element of $S$: an element $\gamma \in S$ with $\gamma \in \beta$ is in $\alpha$, as $\alpha$ is transitive, so it is in $\alpha \cap S$ below $\beta$. The least element $\mu$ is a subset of each element of $S$, so $\mu \subseteq \bigcap S$, and $\bigcap S \subseteq \mu$ as $\mu \in S$.
2. Let $T$ be a transitive set of ordinals. By @prop:wo-ordinal-trichotomy the relation $\in$ is a strict linear order on $T$: it is irreflexive, transitive since the elements of $T$ are transitive sets, and any two elements are comparable. By part 1 each nonempty subset of $T$ has a least element. So $T$ is an ordinal.
3. The set $\bigcup S$ is a set of ordinals, by @prop:wo-ordinal-elements. It is transitive: if $y \in x \in \bigcup S$, then $x \in \alpha$ for some $\alpha \in S$, and $y \in \alpha$ as $\alpha$ is transitive. By part 2 it is an ordinal. Each $\alpha \in S$ has $\alpha \subseteq \bigcup S$, so $\alpha \le \bigcup S$. If $\alpha \le \gamma$ for each $\alpha \in S$, then $\alpha \subseteq \gamma$ for each $\alpha$, so $\bigcup S \subseteq \gamma$, that is, $\bigcup S \le \gamma$.
:::

::: lean prop:wo-sup
:::

We write $\sup S$ for $\bigcup S$, the supremum of $S$. If $S$ has a greatest element, $\sup S$ is that element. For example $\sup \{2, 5, 3\} = 2 \cup 5 \cup 3 = 5$. If not, $\sup S$ is a new ordinal: $\sup \{0, 2, 4, 6, \dots\} = \omega$, which is not in the set.

The union axiom (@def:zfc-union) makes $\bigcup S$ a set. Part 3 needs $S$ to be a set. The next sections show that it cannot be dropped: the ordinals do not form a set, and the "supremum of all ordinals" does not exist.

::: check chk:wo-ordinals
1. Which of these sets are ordinals: $\{0, 1, 3\}$, $\{0, 1, 2, 3\}$, $\{0, \{0\}, \{\{0\}\}\}$, $\omega \setminus \{0\}$?
2. What are $\sup \{1, 4\}$, $\sup \omega$ and $\sup (\omega + 1)$?
3. Show that $\alpha \cap \beta$ is an ordinal for any ordinals $\alpha$ and $\beta$, and say which one.
:::
