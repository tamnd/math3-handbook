---
title: Types of one formula and their rank
---

A complete type decides each formula. In this section we fix one formula $\varphi(x, y)$ and look at the part of a type that speaks about $\varphi$ only. This part has its own count, its own rank and its own definition. All three turn out to be the same condition: $\varphi$ is stable.

::: definition def:stbl-phi-type (Types of one formula)
Let $\mathfrak{M} \models T$ and $A \subseteq M$. A **φ-type** over $A$ is a maximal set $p(x)$ of formulas $\varphi(x, b)$ and $\neg \varphi(x, b)$, with tuples $b$ in $A$, such that each finite subset of $p$ has a solution in $\mathfrak{M}$. The set of the φ-types over $A$ is $S_\varphi(A)$.
:::

By @prop:mtyp-realize a φ-type is realized by some tuple $a$ in an elementary extension. So for each $b$ in $A$ it contains exactly one of $\varphi(x, b)$ and $\neg \varphi(x, b)$. To know $p$ is to know the set of the tuples $b$ in $A$ with $\varphi(x, b) \in p$. Each complete type over $A$ contains one φ-type over $A$, and each φ-type lies in a complete type.

::: example ex:stbl-phi-types (Counting two kinds of φ-types)
Let $\varphi$ be the formula $x = y$ and let $A$ be a subset of an infinite set. For each $b \in A$ there is the φ-type that contains $x = b$. One more φ-type contains $x \neq b$ for all $b \in A$. So $\lvert S_\varphi(A) \rvert = \lvert A \rvert + 1$.

Let $\varphi$ be $x < y$ and $A = \mathbb{Q}$. A φ-type tells for each rational number $b$ if $x < b$. So it is a cut of $\mathbb{Q}$, and $\lvert S_\varphi(\mathbb{Q}) \rvert = 2^{\aleph_0}$.
:::

## The rank of a formula

Write $\varphi^0$ for $\varphi$ and $\varphi^1$ for $\neg \varphi$. We use the trees from the proof of @lem:morr-type-definable. Let $\theta(x)$ be a formula with parameters in $\mathfrak{M}$, and let $h \in \mathbb{N}$. A *φ-tree of height* $h$ for $\theta$ consists of tuples $b_s$ in $\mathfrak{M}$ for the binary strings $s$ of length less than $h$, such that for each binary string $t = t_0 t_1 \cdots t_{h-1}$ the formula
$$ \theta(x) \wedge \bigwedge_{i < h} \varphi^{t_i}(x, b_{t_0 \cdots t_{i-1}}) $$
has a solution in $\mathfrak{M}$. So each $b_s$ is a question. At the string $s$ we ask if $\varphi(x, b_s)$ is true, and go to $s0$ for "yes" and to $s1$ for "no". Each of the $2^h$ ways to answer must be possible.

The rank $R_\varphi(\theta)$ is the largest $h$ such that $\theta$ has a φ-tree of height $h$. It is $\infty$ if there is one for each $h$, and $-\infty$ if $\theta$ has no solution. A tree of height $h + 1$ for $\theta$ is a tuple $b$ for the root and two trees of height $h$, one for $\theta \wedge \varphi(x, b)$ and one for $\theta \wedge \neg \varphi(x, b)$. For a fixed $h$ the condition "$\theta(x, c)$ has a φ-tree of height $h$" is a first-order formula in $c$, since it speaks about finitely many tuples. So $R_\varphi(x = x)$ is the same in all models of $T$.

::: figure fig:stbl-tree {fig=f8-stbl-tree width=0.9}
A φ-tree of height $3$ for the formula $x < y$ in $(\mathbb{Z}, <)$. Below each question the left edge means "yes" and the right edge means "no". The last row shows one solution for each path. The marked path belongs to $x = 6$. The picture shows one tree. There are others, with other questions.
:::

@fig:stbl-tree shows how to look for a number between $1$ and $8$ by halving. The same method works for each staircase. Let $a_1, \dots, a_n$ and $b_1, \dots, b_n$ be a staircase of length $n = 2^h$. Ask first about $b_{n/2 + 1}$. The answer is "yes" for the first half of the $a_i$ and "no" for the second half. Go on in the halves. So a formula with the order property has rank $\infty$. The other direction is part of the next theorem.

::: example ex:stbl-local-ranks (Small ranks)
Let $\varphi$ be $x = y$ in an infinite set. One question can have both answers, so $R_\varphi(x = x) \geq 1$. After the answer $x = b$ no further question has two possible answers. So the rank is $1$. The same argument gives the rank $1$ for an equivalence relation with at least two classes: after $x \mathrel{E} b$ the class of $x$ is known.

Let $\varphi$ say that the point $x$ lies on the line $y$ in the plane $K^2$ over an infinite field $K$. Ask about a line $b$. If the answer is "yes", ask about a line that meets $b$ in one point. If it is "no", ask about any other line. All four paths are possible, so the rank is at least $2$. After two answers "yes" to different lines the point is known. So there is no tree of height $3$, and the rank is $2$.
:::

## Many types give an order

The next lemma is a statement on sets only. It finds an order in a large family of subsets.

::: lemma lem:stbl-erdos-makkai (Erdős and Makkai)
Let $B$ be an infinite set and let $\mathcal{S}$ be a set of subsets of $B$ with $\lvert \mathcal{S} \rvert > \lvert B \rvert$. Then there are $b_0, b_1, \dots$ in $B$ and $S_0, S_1, \dots$ in $\mathcal{S}$ such that one of the following holds for all $i, j$:

1. $b_i \in S_j$ if and only if $j < i$;
2. $b_i \in S_j$ if and only if $i < j$.
:::

::: proof
*A small part of* $\mathcal{S}$. Say that $S$ *separates* a pair $(F, G)$ of disjoint finite subsets of $B$ if $F \subseteq S$ and $G \cap S = \emptyset$. For each pair that some member of $\mathcal{S}$ separates choose one such member. Let $\mathcal{S}'$ be the set of the chosen members. An infinite set $B$ has $\lvert B \rvert$ finite subsets, so $\lvert \mathcal{S}' \rvert \leq \lvert B \rvert$. The sets that we get from finitely many members of $\mathcal{S}'$ by unions, intersections and complements, together with $\emptyset$ and $B$, are again at most $\lvert B \rvert$ many. So we can fix a set $S^* \in \mathcal{S}$ that is not one of them.

*The construction.* We choose $b'_n \in S^*$, $b''_n \in B \setminus S^*$ and $S_n \in \mathcal{S}'$ for $n = 0, 1, 2, \dots$ such that

1. for each $i < n$ the set $S_i$ contains both $b'_n$ and $b''_n$, or neither of them;
2. $b'_0, \dots, b'_n \in S_n$ and $b''_0, \dots, b''_n \notin S_n$.

Let $S_0, \dots, S_{n-1}$ be given. Call two elements of $B$ equivalent if they lie in the same ones of these sets. There are finitely many classes, and each class is a Boolean combination of $S_0, \dots, S_{n-1}$. If each class were contained in $S^*$ or disjoint from it, then $S^*$ would be a union of classes, against the choice of $S^*$. So some class contains an element $b'_n \in S^*$ and an element $b''_n \notin S^*$. This is condition 1. Now $S^*$ separates the pair of $\{b'_0, \dots, b'_n\}$ and $\{b''_0, \dots, b''_n\}$. So some $S_n \in \mathcal{S}'$ separates it too. This is condition 2.

*One color.* Color $\{i, n\}$ with $i < n$ red if $b'_n \in S_i$, and blue otherwise. By @thm:cpct-infinite-ramsey there is an infinite set of indices on which all pairs have the same color. Both conditions remain true if we keep only these indices and number them again.

If the color is red, then $b'_n \in S_i$ for all $i < n$, and so $b''_n \in S_i$ for all $i < n$ by condition 1. For $i \geq n$ we have $b''_n \notin S_i$ by condition 2. So $b''_n \in S_i$ if and only if $i < n$, and the $b''_n$ satisfy the first case.

If the color is blue, then $b'_n \notin S_i$ for all $i < n$, and $b'_n \in S_i$ for all $i \geq n$. Put $b_n = b'_{n+1}$. Then $b_n \in S_i$ if and only if $n + 1 \leq i$, so if and only if $n < i$. This is the second case.
:::

## Five equivalent conditions

::: theorem thm:stbl-equivalents (Stable formulas)
Let $T$ be a complete theory with infinite models and let $\varphi(x, y)$ be a formula. The following are equivalent.

1. $\varphi$ is stable.
2. $\lvert S_\varphi(A) \rvert \leq \lvert A \rvert$ for each infinite subset $A$ of each model of $T$.
3. No model of $T$ has an infinite φ-tree, that is, tuples $b_s$ for all finite binary strings $s$ whose parts of each finite height $h$ are φ-trees for $x = x$.
4. $R_\varphi(x = x)$ is finite.
5. For each model $\mathfrak{M}$ of $T$, each $A \subseteq M$ and each $p \in S_\varphi(A)$ there is an $\mathcal{L}(A)$-formula $\delta(y)$ such that for all tuples $b$ in $A$
$$ \varphi(x, b) \in p \quad \text{if and only if} \quad \mathfrak{M} \models \delta(b) . $$
:::

The formula $\delta$ is a *definition* of $p$. We prove the theorem by going round a circle. @fig:stbl-circle shows the way and names the tool for each step.

::: figure fig:stbl-circle {fig=f8-stbl-circle width=0.95}
The proof of @thm:stbl-equivalents. Each arrow carries the tool of its step. The picture does not show the direct way from the order property to a tree by halving.
:::

::: proof {of=thm:stbl-equivalents}
*From 1 to 2.* Let $A \subseteq M$ be infinite with $\lvert S_\varphi(A) \rvert > \lvert A \rvert$. Let $B$ be the set of the tuples in $A$ of the length of $y$. Then $\lvert B \rvert = \lvert A \rvert$. By @prop:mtyp-realize some elementary extension $\mathfrak{N}$ realizes each $p \in S_\varphi(A)$ by a tuple $e_p$. The sets $\{b \in B : \mathfrak{N} \models \varphi(e_p, b)\}$ are different for different $p$. So @lem:stbl-erdos-makkai applies to them. It gives $b_i$ in $B$ and $e_i$ in $\mathfrak{N}$ for $i \in \mathbb{N}$. In the first case $\varphi(e_j, b_i)$ is true if and only if $j < i$. This is an infinite staircase for $\varphi$. In the second case $\varphi(e_j, b_i)$ is true if and only if $i < j$. This is one for the opposite formula $\varphi^*$, with the objects $b_i$ and the parameters $e_j$. In both cases $\varphi$ is not stable, by @lem:stbl-staircases and part 1 of @prop:stbl-boolean.

*From 2 to 3.* Let $(b_s)$ be an infinite φ-tree in $\mathfrak{M}$. Let $A$ be a countable infinite subset of $M$ that contains all entries of the $b_s$. For an infinite binary sequence $f = f_0 f_1 \cdots$ consider the set of the formulas $\varphi^{f_i}(x, b_{f_0 \cdots f_{i-1}})$ with $i \in \mathbb{N}$. Each finite subset has a solution, so the set lies in a φ-type $p_f$ over $A$. If $f \neq g$, let $i$ be the first place where they differ. Then $p_f$ and $p_g$ give different answers to the same question. So $\lvert S_\varphi(A) \rvert \geq 2^{\aleph_0} > \lvert A \rvert$.

*From 3 to 4.* Let $R_\varphi(x = x) = \infty$ and $\mathfrak{M} \models T$. We use compactness. Take new constants for the entries of tuples $c_s$, for all finite binary strings $s$. Let $\Sigma$ consist of $T$ and, for each string $t$ of a finite length $h$, of the sentence
$$ \exists x \bigwedge_{i < h} \varphi^{t_i}(x, c_{t_0 \cdots t_{i-1}}) . $$
A finite part of $\Sigma$ uses strings $t$ of length at most some $h$. A φ-tree of height $h$ in $\mathfrak{M}$ satisfies it. So $\Sigma$ has a model, and this model has an infinite φ-tree.

*From 4 to 5.* Let $p \in S_\varphi(A)$. Consider the conjunctions $\theta$ of finitely many formulas of $p$. The formula $x = x$ is the conjunction of none. Each $\theta$ has a solution, and $R_\varphi(\theta) \leq R_\varphi(x = x)$ is finite. Choose $\theta$ such that $h = R_\varphi(\theta)$ is as small as possible, and let $\delta(y)$ be the $\mathcal{L}(A)$-formula "$\theta(x) \wedge \varphi(x, y)$ has a φ-tree of height $h$". Let $b$ be a tuple in $A$. If $\varphi(x, b) \in p$, then $\theta \wedge \varphi(x, b)$ is again a conjunction of formulas of $p$. So its rank is at least $h$, and $\delta(b)$ is true. If $\neg \varphi(x, b) \in p$, then $\theta \wedge \neg \varphi(x, b)$ has a φ-tree of height $h$ for the same reason. If $\delta(b)$ were true, then the two trees under the root $b$ would give a tree of height $h + 1$ for $\theta$. This is a contradiction, so $\delta(b)$ is false.

*From 5 to 1.* Let $\varphi$ have the order property. By @lem:stbl-staircases there are a model $\mathfrak{M}$ and an indiscernible sequence of tuples $a_q b_q$ for $q \in \mathbb{Q}$, with $\varphi(a_q, b_r)$ true if and only if $q < r$. Let $A$ be the set of the entries of all $b_q$. We take the φ-type of the cut at $\sqrt{2}$. The set
$$ \{\varphi(x, b_r) : r > \sqrt{2}\} \cup \{\neg \varphi(x, b_r) : r < \sqrt{2}\} $$
is finitely satisfiable: for finitely many $r$, take $a_q$ with a rational $q$ that is less than those $r$ above $\sqrt{2}$ and greater than those below. So the set lies in some $p \in S_\varphi(A)$. Suppose that $\delta(y)$ defines $p$. Its parameters are entries of finitely many tuples $b_{q_1}, \dots, b_{q_m}$. Choose rational numbers $r < \sqrt{2} < s$ such that no $q_i$ lies in the interval from $r$ to $s$. Then $r$ and $s$ have the same position relative to $q_1, \dots, q_m$. The sequence is indiscernible, so $\delta(b_r)$ is true if and only if $\delta(b_s)$ is true. But $\varphi(x, b_s) \in p$ and $\varphi(x, b_r) \notin p$. This is a contradiction.
:::

The step from 4 to 5 is the proof of @lem:morr-type-definable. There the theory was ω-stable, and the count of all types over a countable set gave the bound on the trees. Here the bound comes from the single formula $\varphi$. So the definition of a type does not need a theory with ranks. It needs only that the formulas are stable, one after the other.

::: check chk:stbl-local-rank

1. In a set $M$ with $5$ elements let $\varphi$ be $x = y$. How many φ-types over $M$ are there? (Such a set is not a model of a theory of this chapter, but the definition makes sense.)
2. Let $\varphi$ be $x < y$ in $(\mathbb{Q}, <)$ and $A = \{1, 2, 3\}$. List the φ-types over $A$.
3. Find $\delta$ for the φ-type over $\mathbb{Q}$ in $(\mathbb{Q}, <)$ of an element greater than all rational numbers, with $\varphi$ as in question 2. Why is this no contradiction to @thm:stbl-equivalents?
:::
