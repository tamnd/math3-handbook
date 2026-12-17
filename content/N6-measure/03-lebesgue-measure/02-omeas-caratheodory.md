---
title: The test of Carathéodory
---

Outer measure is defined on every set but is not additive. We keep it only on the sets that cut every other set cleanly. @fig:omeas-split shows the test. A test set $E$ is cut by a set $A$ into the piece inside $A$ and the piece outside $A$. The set $A$ passes the test for $E$ if the two pieces have outer measures that add up to the outer measure of $E$. It passes the test if it does so for every test set $E$.

::: figure fig:omeas-split {fig=n6-omeas-split width=0.95}
The test of Carathéodory. Left: an ellipse $E$ of area $1.44\pi$ is cut by a disc $A$ (dashed) into the dark piece $E \cap A$ and the light piece $E \setminus A$, and the two areas add up to the area of $E$. Right: on the line, $E = [0.3, 1.6]$ is cut by the half line $A = [1, \infty)$ into pieces of lengths $0.7$ and $0.6$, which add up to $1.3$.
:::

The right panel of @fig:omeas-split is a computation we can already do. By @thm:omeas-interval, $m^*([0.3, 1.6]) = 1.3$, $m^*([0.3, 1)) = 0.7$ and $m^*([1, 1.6]) = 0.6$, and $1.3 = 0.7 + 0.6$. So $A = [1, \infty)$ passes the test for this $E$. To pass it for every $E$ is much more, and @sec:omeas-lebesgue proves that half lines do.

## Measurable sets

::: definition def:omeas-caratheodory (Carathéodory measurable set)
Let $\mu^*$ be an outer measure on $X$. A set $A \subseteq X$ is **Carathéodory measurable**, or $\mu^*$-measurable, if
$$ \mu^*(E) = \mu^*(E \cap A) + \mu^*(E \setminus A) \quad \text{for every } E \subseteq X. $$ {#eq:omeas-caratheodory}
We write $\mathcal{M}_{\mu^*}$ for the family of $\mu^*$-measurable sets.
:::

Two remarks make the test easier to use. First, $E = (E \cap A) \cup (E \setminus A)$, so subadditivity always gives $\mu^*(E) \le \mu^*(E \cap A) + \mu^*(E \setminus A)$. Only the inequality $\ge$ needs proof. Second, if $\mu^*(E) = \infty$ this inequality holds at once. So $A$ is measurable if and only if
$$ \mu^*(E \cap A) + \mu^*(E \setminus A) \le \mu^*(E) \quad \text{for every } E \text{ with } \mu^*(E) < \infty. $$ {#eq:omeas-caratheodory-half}

The test asks a lot: one bad test set is enough to fail it. Here are the outer measures of @ex:omeas-outer-examples again.

::: example ex:omeas-caratheodory-examples
1. For the counting outer measure every set passes the test: the number of points of $E$ is the number in $E \cap A$ plus the number in $E \setminus A$.
2. Let $\mu^*(E) = 1$ for nonempty $E$ on a set $X$ with at least two points. Take $A$ with $\varnothing \ne A \ne X$ and the test set $E = X$. Then $\mu^*(X \cap A) + \mu^*(X \setminus A) = 1 + 1 > 1 = \mu^*(X)$, so $A$ fails. Only $\varnothing$ and $X$ are measurable.
3. Let $\mu^*(E) = 0$ for countable $E \subseteq \mathbb{R}$ and $1$ otherwise. A countable set $A$ passes: $\mu^*(E \cap A) = 0$, and $E \setminus A$ is countable exactly when $E$ is, so $\mu^*(E \setminus A) = \mu^*(E)$. In the same way a set with a countable complement passes. A set $A$ such that $A$ and $\mathbb{R} \setminus A$ are both uncountable fails for the test set $E = \mathbb{R}$. So the measurable sets are the countable sets and their complements, a $\sigma$-algebra that Chapter 2 met.
:::

Sets of outer measure $0$ always pass.

::: proposition prop:omeas-null-measurable
If $\mu^*(N) = 0$, then $N$ is $\mu^*$-measurable, and so is every subset of $N$.
:::

::: proof
For a test set $E$, $\mu^*(E \cap N) \le \mu^*(N) = 0$ and $\mu^*(E \setminus N) \le \mu^*(E)$ by monotonicity. So @eq:omeas-caratheodory-half holds. A subset of $N$ also has outer measure $0$.
:::

## The theorem of Carathéodory

In each example of @ex:omeas-caratheodory-examples the measurable sets formed a $\sigma$-algebra, and $\mu^*$ was countably additive on it. This is always so.

::: theorem thm:omeas-caratheodory (Carathéodory)
Let $\mu^*$ be an outer measure on $X$. Then $\mathcal{M}_{\mu^*}$ is a $\sigma$-algebra, and the restriction $\mu$ of $\mu^*$ to $\mathcal{M}_{\mu^*}$ is a measure. The measure $\mu$ is complete: every subset of a set of measure $0$ is in $\mathcal{M}_{\mu^*}$.
:::

Before the proof, a small case shows the main step. On the line take $A = [0, 1]$, $B = [0.5, 2]$ and the test set $E = [-1, 3]$. Cut $E$ first by $A$ and then cut the piece outside $A$ by $B$. This gives three pieces, $[0, 1]$, $(1, 2]$ and $[-1, 0) \cup (2, 3]$, of lengths $1$, $1$ and $2$. The first two together are $E \cap (A \cup B) = [0, 2]$, and the last is $E \setminus (A \cup B)$. If $A$ and $B$ each cut cleanly, so does $A \cup B$. The proof does this with outer measures in place of lengths.

::: proof
We go in four steps.

*Step 1: complements.* @eq:omeas-caratheodory does not change if $A$ is replaced by $X \setminus A$, since $E \cap (X \setminus A) = E \setminus A$ and $E \setminus (X \setminus A) = E \cap A$. Also $\varnothing$ passes. So $\mathcal{M}_{\mu^*}$ contains $\varnothing$ and is closed under complements.

*Step 2: finite unions.* Let $A, B \in \mathcal{M}_{\mu^*}$ and let $E \subseteq X$. Use the test for $A$ with the test set $E$, and then the test for $B$ with the test set $E \setminus A$:
$$ \mu^*(E) = \mu^*(E \cap A) + \mu^*(E \setminus A) = \mu^*(E \cap A) + \mu^*((E \setminus A) \cap B) + \mu^*(E \setminus (A \cup B)). $$
The sets $E \cap A$ and $(E \setminus A) \cap B$ together make up $E \cap (A \cup B)$, so by subadditivity their outer measures add up to at least $\mu^*(E \cap (A \cup B))$. Hence $\mu^*(E) \ge \mu^*(E \cap (A \cup B)) + \mu^*(E \setminus (A \cup B))$, and $A \cup B$ passes. With Step 1, $A \cap B = X \setminus ((X \setminus A) \cup (X \setminus B))$ and $A \setminus B = A \cap (X \setminus B)$ pass too. So $\mathcal{M}_{\mu^*}$ is an algebra.

*Step 3: disjoint countable unions.* Let $A_1, A_2, \dots \in \mathcal{M}_{\mu^*}$ be pairwise disjoint, $B_n = A_1 \cup \dots \cup A_n$ and $B = \bigcup_j A_j$. We claim that for every $E$ and every $n$,
$$ \mu^*(E \cap B_n) = \sum_{j=1}^{n} \mu^*(E \cap A_j). $$ {#eq:omeas-finite-additive}
For $n = 1$ this is clear. If it holds for $n - 1$, test $A_n$ with the test set $E \cap B_n$. Since the $A_j$ are disjoint, $(E \cap B_n) \cap A_n = E \cap A_n$ and $(E \cap B_n) \setminus A_n = E \cap B_{n-1}$, so $\mu^*(E \cap B_n) = \mu^*(E \cap A_n) + \mu^*(E \cap B_{n-1})$, and the claim follows by induction.

By Step 2, $B_n \in \mathcal{M}_{\mu^*}$. Since $E \setminus B_n \supseteq E \setminus B$, monotonicity and @eq:omeas-finite-additive give
$$ \mu^*(E) = \mu^*(E \cap B_n) + \mu^*(E \setminus B_n) \ge \sum_{j=1}^{n} \mu^*(E \cap A_j) + \mu^*(E \setminus B). $$
This holds for every $n$, so we may let $n \to \infty$:
$$ \mu^*(E) \ge \sum_{j=1}^{\infty} \mu^*(E \cap A_j) + \mu^*(E \setminus B) \ge \mu^*(E \cap B) + \mu^*(E \setminus B), $$ {#eq:omeas-countable-step}
where the last step is subadditivity, since $E \cap B = \bigcup_j (E \cap A_j)$. So $B \in \mathcal{M}_{\mu^*}$.

A countable union of sets $C_1, C_2, \dots$ of an algebra is the disjoint union of the sets $A_j = C_j \setminus (C_1 \cup \dots \cup C_{j-1})$, which are in the algebra by Step 2. So $\mathcal{M}_{\mu^*}$ is closed under countable unions and is a $\sigma$-algebra.

*Step 4: the measure.* In @eq:omeas-countable-step take $E = B$. The two ends are equal, so every inequality in it is an equality:
$$ \mu^*(B) = \sum_{j=1}^{\infty} \mu^*(A_j). $$
So $\mu$ is countably additive on $\mathcal{M}_{\mu^*}$, and $\mu(\varnothing) = 0$. It is a measure. Completeness is @prop:omeas-null-measurable.
:::

The proof never asks what the sets look like. It uses only the three properties of an outer measure and the test. This is why the same theorem gives Lebesgue measure in @sec:omeas-lebesgue, the extension of premeasures in @sec:omeas-extension, and Hausdorff measures in Chapter 13.

## What the test means

The test of @def:omeas-caratheodory is not the first idea one has. Lebesgue's own definition was closer to the picture. For a set $A \subseteq [a, b]$ he compared the outer measure of $A$ with the inner measure $(b - a) - m^*([a, b] \setminus A)$, and called $A$ measurable if the two are equal, that is, if
$$ m^*(A) + m^*([a, b] \setminus A) = b - a. $$ {#eq:omeas-lebesgue-original}
This is the test of Carathéodory for the single test set $E = [a, b]$. For bounded sets the two definitions agree (@exr:omeas-lebesgue-original), but the test with every $E$ has a large advantage: it needs no interval $[a, b]$ and no inner measure, so it makes sense for any outer measure on any set. Carathéodory found it in 1914 when he built measures of curves and surfaces in $\mathbb{R}^n$, where there is no natural inner measure.

::: remark rem:omeas-vitali-fails
A Vitali set $V$ is not Lebesgue measurable: if it were, the disjoint translates $V + q$ of @sec:omeas-outer would be measurable too (@sec:omeas-lebesgue shows that translates of measurable sets are measurable), and @thm:omeas-caratheodory would make $m^*$ countably additive on them, which we saw is impossible. So the test really throws sets away. By @eq:omeas-lebesgue-original some interval $[a, b]$ is a test set that a Vitali set cuts badly.
:::

::: check chk:omeas-caratheodory
1. Let $\mu^*$ be the counting outer measure on $X$ multiplied by $\infty$: $\mu^*(\varnothing) = 0$ and $\mu^*(E) = \infty$ otherwise. Which sets are measurable?
2. Show from the definition that if $A$ is $\mu^*$-measurable and $\mu^*(A \triangle B) = 0$, then $B$ is $\mu^*$-measurable.
3. In Step 3, where does the proof use that the $A_j$ are disjoint?
:::
