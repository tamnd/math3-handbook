---
title: Less and less extra
---

A town wants to open shops. Each shop serves the 16 blocks of a square of four by four blocks around it. How many new blocks does the shop $e$ in @fig:subm-diminishing bring? That depends on what is there already. If only the shop $p$ is open, $e$ brings 13 new blocks. If $p$ and $q$ are open, it brings 9.

::: figure fig:subm-diminishing {fig=c7-subm-diminishing width=0.95}
The shop $e$ serves the 16 blocks of the thick square. The points mark the blocks that are new. (a) If only the shop $p$ is open, 13 blocks are new. (b) If $p$ and $q$ are open, 9 blocks are new.
:::

Let $f(S)$ be the number of blocks that the shops of $S$ serve together. Take two sets of shops, $S = \{p, e\}$ and $T = \{p, q\}$. The sum $f(S) + f(T)$ is $29 + 32 = 61$. For the union and the intersection we get $f(S \cup T) + f(S \cap T) = 41 + 16 = 57$. The first sum is larger, and it always is, as we show now.

::: definition def:subm-submodular (Submodular function)
Let $E$ be a finite set, and let $f$ be a function from the subsets of $E$ to $\mathbb{R}$. It is a **submodular function** if
$$ f(S \cup T) + f(S \cap T) \le f(S) + f(T) \qquad \text{for all } S, T \subseteq E . $$ {#eq:subm-submodular}
The function $f$ is *supermodular* if $-f$ is submodular, and *modular* if it is both.
:::

The value $f(\emptyset)$ can be any number. You have met the inequality before, without its name: for cuts in @lem:fcut-cut-submodular, and for the rank of a matroid in @thm:mati-rank-axioms. The definition compares two sets. The table of the last section compares the extra value of one element at two places. Both say the same.

::: proposition prop:subm-diminishing (The extra value falls) {lean="none: exercise exr:subm-lean-forms proves that parts 1 and 2 are equivalent"}
Let $E$ be a finite set, and let $f$ be a function from its subsets to $\mathbb{R}$. The following are equivalent.

1. $f$ is submodular.
2. For all $A \subseteq B \subseteq E$ and each $e \in E \setminus B$ we have $f(A + e) - f(A) \ge f(B + e) - f(B)$.
3. For each $A \subseteq E$ and all $a \neq b$ in $E \setminus A$ we have $f(A + a) + f(A + b) \ge f(A + a + b) + f(A)$.
:::

::: proof
*From 1 to 2.* Take $S = A + e$ and $T = B$. Then $S \cup T = B + e$ and $S \cap T = A$. The inequality @eq:subm-submodular is $f(B + e) + f(A) \le f(A + e) + f(B)$.

*From 2 to 3.* Take $B = A + b$ and $e = a$.

*From 3 to 2.* Let $B = A + b_1 + \dots + b_m$. By part 3 the extra value of $e$ for $A + b_1 + \dots + b_i$ is at most its extra value for $A + b_1 + \dots + b_{i-1}$. Go through $i = 1, \dots, m$.

*From 2 to 1.* Let $S \setminus T = \{e_1, \dots, e_m\}$ and $A_i = (S \cap T) + e_1 + \dots + e_i$, $B_i = T + e_1 + \dots + e_i$. Then $A_i \subseteq B_i$, and $e_{i+1}$ is not in $B_i$. By part 2
$$ f(S) - f(S \cap T) = \sum_{i=1}^{m} \bigl( f(A_i) - f(A_{i-1}) \bigr) \ge \sum_{i=1}^{m} \bigl( f(B_i) - f(B_{i-1}) \bigr) = f(S \cup T) - f(T) . $$
:::

Part 3 is the test for small examples. For $n$ elements it has $\binom{n}{2} 2^{n-2}$ inequalities, and the definition has one for each of the $2^n \cdot 2^n$ pairs. If $E$ has at most one element, there is nothing to test, and each function is submodular.

For a modular function there is equality in part 3. So the extra value of $e$ is the same for each set, and
$$ f(S) = c + x(S) \quad \text{with} \quad c = f(\emptyset), \quad x_e = f(\{e\}) - f(\emptyset), \quad x(S) = \sum_{e \in S} x_e . $$ {#eq:subm-modular}
A modular function is given by $n + 1$ numbers. In this chapter we identify a vector $x \in \mathbb{R}^E$ with the modular function $x(S)$.

## Where they come from

::: example ex:subm-families (Five families of submodular functions)
*Cuts.* Let $G$ be a graph with capacities $u \ge 0$. The function $f(U) = u(\delta(U))$ on the sets of vertices is submodular by @lem:fcut-cut-submodular.

*Coverage.* Let each $e \in E$ have a finite set $C_e$ of points, and give each point a weight of at least 0. Let $f(S)$ be the weight of the points in $\bigcup_{e \in S} C_e$. The extra value of $e$ is the weight of the points of $C_e$ that are not covered yet. It falls when the set grows. Shops and blocks are such a function, and so are projects and the cost of their machines.

*Rank.* The rank function of a matroid is submodular by @thm:mati-rank-axioms.

*Entropy.* Let $X_e$ for $e \in E$ be random variables with finitely many values on one probability space. Let $H(S)$ be the *entropy* of the variables in $S$ together: the sum of $-p \log p$ over the probabilities $p$ of all their joint values, where $0 \log 0 = 0$. It measures how uncertain the variables of $S$ are. A variable tells us less that is new when we know more others. The proof is @exr:subm-entropy.

*The largest entry.* Give each $e$ a number $w_e$, and let $f(S)$ be the largest $w_e$ with $e \in S$. What is $f(\emptyset)$? For $A \neq \emptyset$ the extra value of $e$ is $w_e - f(A)$ or 0, whichever is larger, and it falls when $A$ grows. For $A = \emptyset$ part 3 of @prop:subm-diminishing says that $f(\emptyset) \le w_a + w_b - \max(w_a, w_b) = \min(w_a, w_b)$. So with two or more elements, $f$ is submodular exactly if $f(\emptyset)$ is at most the smallest entry. If no entry is negative, $f(\emptyset) = 0$ is a good choice. For the entries $4, -3, 2, -1$ it is not.
:::

The function $f(S) = \lvert S \rvert^2$ is not submodular, since $1 + 1 < 4 + 0$ for two sets with one element. It is supermodular. In general the growth of $g$ decides for a function $g(\lvert S \rvert)$, see @exr:subm-concave-size.

New submodular functions come from old ones. If $f_1$ and $f_2$ are submodular, then so are $f_1 + f_2$ and $cf_1$ for $c \ge 0$. The sum of $f$ and a modular function is submodular. So the loss of the workshop is submodular: it is a coverage function minus the gains. And $S \mapsto f(E \setminus S)$ is submodular, since the complement exchanges union and intersection. But the maximum of two submodular functions, and also the minimum, can fail the inequality.

A function $f$ is *monotone* if $f(S) \le f(T)$ for $S \subseteq T$. Coverage, rank and entropy are monotone. Cuts are not: the cut of all vertices is empty.

::: remark rem:subm-lattice (Not all sets)
Sometimes only some sets are allowed, for example sets of tasks that contain with each task all tasks before it. If the union and the intersection of two allowed sets are allowed, then @eq:subm-submodular makes sense for the allowed sets. One speaks of a submodular function on a lattice of sets. In this chapter all sets are allowed. How to come from few sets to a lattice is @exr:subm-lattice.
:::

The table of $f$ has $2^n$ values. An algorithm for large $n$ cannot read it. So we suppose that $f$ is given by a routine that returns $f(S)$ for a set $S$. One call of the routine is one *question*, and we count the questions of each algorithm next to its other steps.

::: check chk:subm-submodular
1. Let $f(S)$ be 0 if $\lvert S \rvert$ is even and 1 if it is odd. For which $n$ is $f$ submodular?
2. Let $f$ be submodular. Which of these functions are always submodular: $f(S) + 7$, $-f(S)$, $2f(S) - \lvert S \rvert$?
3. Let $f(\emptyset) \ge 0$, and let $S$ and $T$ be disjoint. Show that $f(S \cup T) \le f(S) + f(T)$ for a submodular $f$.
4. Give two submodular functions on two elements whose minimum is not submodular.
:::
