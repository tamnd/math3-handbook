---
title: Solutions
---

## Check yourself

::: answer chk:cho-choice-functions
1. Let $f(X)$ be the element of $X$ with the least absolute value, and the positive one if there are two.
2. Let $f((a, b)) = (a + b)/2$, the midpoint.
3. It picks a point from each set of a family, as in part 1. The axiom is not necessary: the rule "take the root $\sqrt{y} \ge 0$" gives the function.
:::

::: answer chk:cho-well-ordering
1. $a_0 = 3$, $a_1 = 2$, $a_2 = 1$ and $a_3 = A$. So $\theta = 3$, and the well-order is $3, 2, 1$.
2. The set $\emptyset$ may be an element of $A$, and then it could not mark the end. No set is an element of itself, by foundation, so $A \notin A$.
3. $a_n = n$ for each $n$, and $a_\omega = A$. So $\theta = \omega$.
:::

::: answer chk:cho-zorn
1. The maximal elements are $5$, $6$, $7$, $8$ and $9$. The set $\{2, 4, 8\}$ is a chain.
2. The finite chains have upper bounds, and the infinite chains do not. Zorn's lemma needs an upper bound for each chain, and $\omega$ has no maximal element.
3. The chain of the sets $\{0, 1, \dots, n\}$ has no upper bound in $P$, since an upper bound contains $\omega$.
:::

::: answer chk:cho-equivalence
1. Of any two members of the chain, one contains the other, so they agree where both are defined. A set of functions that agree on their common domains has a function as its union.
2. It needs well-orders on both sets, so it needs the well-ordering theorem, statement 2.
3. Let $f(X)$ be the least element of $X$ in the well-order.
:::

::: answer chk:cho-uses
1. The minimal points are $a$ and $b$. The algorithm lists $a$, $b$, $c$, $d$. There are $5$ linear extensions: $a b c d$, $a b d c$, $b a c d$, $b a d c$ and $b d a c$.
2. The finite subsets of $\omega$ do not form a family of finite character: each finite subset of $\omega$ is in it, but $\omega$ is not. The sets with at most $3$ elements do.
3. The chains $\emptyset \subseteq \{1\} \subseteq \{1, 2\} \subseteq \{1, 2, 3\}$ and $\emptyset \subseteq \{1\} \subseteq \{1, 3\} \subseteq \{1, 2, 3\}$.
:::

::: answer chk:cho-weak-forms
1. The first needs no axiom, by induction on $n$. The second needs countable choice. The third needs dependent choice, as each term depends on the one before.
2. No. The map $k \mapsto 2n + k$ for $k < 2$ lists $A_n$ for each $n$ by a rule, so no choice is necessary.
3. Let $f(A_n) = \sqrt{n + 2}$, the positive root.
:::

## Solutions to the exercises

::: solution exr:cho-finite-families
1. $\{(\{1, 2\}, 1), (\{3\}, 3), (\{2, 5, 7\}, 2)\}$.
2. There are $2 \cdot 1 \cdot 3 = 6$ choice functions.
3. There are $k_1 k_2 \cdots k_n$ choice functions. The sets are disjoint, so the range of a choice function is a transversal, and each transversal is the range of one choice function. So there are $k_1 k_2 \cdots k_n$ transversals too.
:::

::: solution exr:cho-maximal-small
1. The maximal elements are $6$, $7$, $8$, $9$ and $10$. There is no greatest element.
2. The maximal elements are $\{1, 2\}$, $\{1, 3\}$ and $\{2, 3\}$. There is no greatest element.
3. There are no maximal elements, and no greatest element.
:::

::: solution exr:cho-chains-bounds
1. An upper bound contains each $n$, so it is $\omega$. So $\omega$ is the only upper bound, and the least.
2. Each $x$ with $\tfrac{1}{2} \le x < 1$ is an upper bound of $(0, \tfrac{1}{2})$. The chain $(0, 1)$ has no upper bound in $(0, 1)$.
3. For $x \in (0, 1)$, the point $(x + 1)/2$ is larger and in $(0, 1)$. The hypothesis that fails is that each chain has an upper bound: the chain $(0, 1)$ has none.
:::

::: solution exr:cho-forms-proof
Part 2 implies part 1. Let $\mathcal{F}$ be a set of nonempty sets, and index it by itself: $A_X = X$ for $X \in \mathcal{F}$. An element of $\prod_{X \in \mathcal{F}} X$ is a function $f$ on $\mathcal{F}$ with $f(X) \in X$, a choice function.

Part 3 implies part 2. Let $A = \{(i, a) : i \in I, a \in A_i\}$, and let $p(i, a) = i$. Each $A_i$ is nonempty, so $p$ is a surjection onto $I$. Let $g$ be a right inverse. Then $g(i) = (i, a_i)$ for some $a_i \in A_i$, and $i \mapsto a_i$ is in the product.
:::

::: solution exr:cho-independent-graph
1. Let $P$ be the set of the independent sets, ordered by inclusion. It contains $\emptyset$. Let $C$ be a nonempty chain, and let $U = \bigcup C$. Two vertices of $U$ lie in members $X$ and $Y$ of $C$, and one of these contains the other. So both lie in one independent set, and they are not adjacent. So $U \in P$ is an upper bound of $C$. Zorn's lemma gives a maximal element.
2. No two even numbers are adjacent. Each odd $n$ is adjacent to the even $n - 1$, so no odd number can be added. The set $\{1, 4, 6, 8, 10, \dots\}$ is independent, and maximal: $0$ and $2$ are adjacent to $1$, $3$ and $5$ are adjacent to $4$, and each odd $n \ge 7$ is adjacent to $n - 1$.
:::

::: solution exr:cho-finite-extension
Let $(A, \le)$ be finite. If $A$ is empty, the empty list works. Otherwise $A$ has a minimal element $m$: start at any point and step down while you can, which stops as $A$ is finite. By induction, $A \setminus \{m\}$ has a linear extension $L$. Put $m$ before $L$. If $x < y$, then $y \ne m$, as $m$ is minimal. If $x = m$, then $x$ comes first. Otherwise $x$ comes before $y$ in $L$.

If $\le$ is not total, take incomparable $a$ and $b$. The order $M'$ of @thm:cho-szpilrajn with $a$ before $b$ is a partial order (@exr:cho-szpilrajn-step), and it has a linear extension, with $a$ before $b$. In the same way there is one with $b$ before $a$. So there are two linear extensions.
:::

::: solution exr:cho-count-extensions
1. $1$, $2$, $6$, $24$, $120$. Each order of the points is an extension, so there are $n!$.
2. $2$. The point $(0, 0)$ comes first and $(1, 1)$ last, and $(0, 1)$ and $(1, 0)$ come in either order.
3. $48$.
4. $5$, as in @fig:cho-szpilrajn and the test of the package.
:::

::: solution exr:cho-szpilrajn-step
$M'$ contains $M$, so it is reflexive.

Antisymmetry. Let $(x, y)$ and $(y, x)$ be in $M'$. If both are in $M$, then $x = y$. If $(x, y)$ is new and $(y, x) \in M$, then $b \mathrel{M} y \mathrel{M} x \mathrel{M} a$, so $b \mathrel{M} a$, which is false. If both are new, then $b \mathrel{M} x$ and $x \mathrel{M} a$, so $b \mathrel{M} a$ again.

Transitivity. Let $(x, y)$ and $(y, z)$ be in $M'$. If both are in $M$, so is $(x, z)$. If $(x, y)$ is new and $(y, z) \in M$, then $x \mathrel{M} a$ and $b \mathrel{M} y \mathrel{M} z$, so $(x, z)$ is new. If $(x, y) \in M$ and $(y, z)$ is new, then $x \mathrel{M} y \mathrel{M} a$ and $b \mathrel{M} z$, so $(x, z)$ is new. Both new would give $b \mathrel{M} y$ and $y \mathrel{M} a$, which is false.
:::

::: solution exr:cho-zorn-from-hausdorff
Let $P$ be a partial order in which each chain has an upper bound. By the Hausdorff maximal principle, the chain $\emptyset$ is a subset of a maximal chain $C$. Let $u$ be an upper bound of $C$. If $u < v$ for some $v \in P$, then $c \le u < v$ for each $c \in C$, so $v \notin C$ and $C \cup \{v\}$ is a larger chain. This is false, so $u$ is maximal.
:::

::: solution exr:cho-comparability-choice
Let $i \colon A \to \alpha$ be an injection into an ordinal. Then $a \prec b$ if and only if $i(a) < i(b)$ is a well-order on $A$, a copy of a subset of $\alpha$. So each set has a well-order, and the proof that statement 2 implies statement 1 of @thm:cho-equivalence gives a choice function. @prop:cho-comparability compares $A$ with the ordinal $h(A)$, and $h(A)$ cannot inject into $A$, so $A$ injects into $h(A)$. The proof of @thm:crd-hartogs uses replacement to collect the order types of the well-ordered subsets of $A$ into the set $h(A)$.
:::

::: solution exr:cho-tukey-choice
Let $\Phi$ be the set of the partial choice functions of $\mathcal{F}$. A set $g$ is in $\Phi$ if and only if two conditions hold. Each element of $g$ is a pair $(X, x)$ with $X \in \mathcal{F}$ and $x \in X$. No two pairs of $g$ have the same first entry and different second entries. Each condition is about one or two elements of $g$, so $g \in \Phi$ if and only if each finite subset of $g$ is in $\Phi$. And $\emptyset \in \Phi$. By Tukey's lemma, $\Phi$ has a maximal element $g$. As in the proof that 3 implies 1 of @thm:cho-equivalence, $\operatorname{dom} g = \mathcal{F}$.
:::

::: solution exr:cho-dc-cc
Let $S$ be the set of the finite sequences $(a_0, \dots, a_{n-1})$ with $a_i \in A_i$, with the empty sequence. Let $s \mathrel{R} t$ when $t$ extends $s$ by one term. A sequence of length $n$ has an extension, since $A_n$ is nonempty, and that is one choice. By $\mathsf{DC}$ there are $s_0 \mathrel{R} s_1 \mathrel{R} \cdots$. Each $s_{k+1}$ extends $s_k$, so the union of the $s_k$ is a function $f$ on $\omega$ with $f(n) \in A_n$. For the set $\{A_n : n \in \omega\}$, let $c(X) = f(n)$ for the least $n$ with $A_n = X$. Then $c$ is a choice function.
:::

::: solution exr:cho-total-order
1. The relation of equality on $A$ is a partial order. By @thm:cho-szpilrajn it has a linear extension, a total order on $A$.
2. A total order in which each nonempty subset has a least element is a well-order, by @def:wo-well-order. The function only names these least elements.
3. The total order of part 1 need not have least elements. On $\mathbb{R}$ it could be the usual order, in which $(0, 1)$ has no least element. The proof of @thm:cho-szpilrajn gives no control over least elements.
:::

::: solution exr:cho-zermelo-proofs
This is a reading exercise. Compare where each proof introduces the choice function, which sets it applies the function to, and how each proof concludes that each element of the set receives a place. Then compare with the recursion of @thm:cho-well-ordering, where the Hartogs number makes the list stop.
:::

::: solution exr:cho-zorn-paper
This is a reading exercise. Write the principle with the words chain, upper bound and maximal element of Section 7.3. For each application, find the family of sets, the chain, and the union that serves as an upper bound. The proof of Tukey's lemma (@prop:cho-tukey), which Section 7.5 uses for bases of vector spaces, is the model.
:::

::: solution exr:cho-kuratowski-paper
This is a reading exercise. Compare the hypothesis of the principle with "each chain has an upper bound" in Zorn's lemma and with finite character in Tukey's lemma. Note which earlier principle the paper uses for the proof, and compare it with the proof of @thm:cho-zorn.
:::

::: solution exr:cho-szpilrajn-paper
This is a reading exercise. Find the step where the paper adds a pair of incomparable points to the order, and compare the order it builds with $M'$ in @thm:cho-szpilrajn and @exr:cho-szpilrajn-step.
:::
