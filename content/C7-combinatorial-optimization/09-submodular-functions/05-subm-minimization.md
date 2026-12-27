---
title: The smallest value
---

In the workshop the set $\{1, 2\}$ has the value $-3$. How can the owner convince a partner that no set is better, without the whole table? Consider the vector
$$ x = (-2, -1, 1) = \tfrac13 (2, -5, 1) + \tfrac23 (-4, 1, 1) . $$
It is a mean of two corners of $B(f)$, so $x \in B(f)$. For each set $S$ we have $f(S) \ge x(S)$. And $x(S)$ is at least the sum of all negative entries, which is $-2 - 1 = -3$. This proves that no value is below $-3$. The partner checks two greedy vectors with three questions each, one mean and one sum.

For a vector $x \in \mathbb{R}^E$ and a set $S$ let $x^-(S) = \sum_{e \in S} \min(x_e, 0)$ be the sum of the negative entries in $S$. Let $f$ be submodular with $f(\emptyset) = 0$. For each $x \in B(f)$ and each $S \subseteq E$,
$$ x^-(E) \le x^-(S) \le x(S) \le f(S) . $$ {#eq:subm-easy-half}
So each point of the base polytope gives a lower bound for all values of $f$. The task to find a set with the smallest value is **submodular function minimization**. The next theorem says that the best lower bound is exact.

::: theorem thm:subm-min-max (The smallest value and the base polytope) {lean="none: Mathlib has no base polytopes; checked by the Go tests"}
Let $f$ be a submodular function on the subsets of a finite set $E$ with $f(\emptyset) = 0$. Then
$$ \min \{f(S) : S \subseteq E\} = \max \{x^-(E) : x \in B(f)\} . $$ {#eq:subm-min-max}
If all values of $f$ are integers, then the maximum is attained by an integer point $x$.
:::

The proof looks at the sets for which $x$ leaves no room. For $x \in P(f)$ we call $S$ *tight* if $x(S) = f(S)$.

::: lemma lem:subm-tight (Tight sets) {lean="none: serves the proofs of this chapter"}
Let $f$ be submodular with $f(\emptyset) = 0$, and let $x \in B(f)$.

1. If $S$ and $T$ are tight, then so are $S \cup T$ and $S \cap T$.
2. Let $A \subseteq E$. If for each $e \in A$ and each $a \in E \setminus A$ some tight set contains $e$ and not $a$, then $A$ is tight.
3. Let $e \neq a$, and let no tight set contain $e$ and not $a$. Then the vector $x + \delta (\chi^{\{e\}} - \chi^{\{a\}})$ is in $B(f)$ for each small enough $\delta > 0$. If $f$ and $x$ are integer, then $\delta = 1$ is small enough.
:::

::: proof
*Part 1.* We have $x(S) + x(T) = f(S) + f(T) \ge f(S \cup T) + f(S \cap T) \ge x(S \cup T) + x(S \cap T)$. The first and the last sum are equal, so there is equality everywhere.

*Part 2.* The sets $\emptyset$ and $E$ are tight. Fix $e \in A$. Intersect the given tight sets for all $a \in E \setminus A$, or take $E$ if there is no such $a$. By part 1 we get a tight set $T_e$ with $e \in T_e \subseteq A$. The union of the $T_e$ over all $e \in A$ is $A$, and it is tight.

*Part 3.* The new vector has the same sum over $E$. Its sum over $S$ is larger than $x(S)$ only if $e \in S$ and $a \notin S$, and then it is larger by $\delta$. For each of these sets $f(S) - x(S) > 0$. So $\delta$ can be the smallest of these differences. In the integer case each difference is at least 1.
:::

::: proof {of="thm:subm-min-max"}
By @eq:subm-easy-half the maximum is at most the minimum. For the other half choose $x \in B(f)$ with the largest $x^-(E)$. It exists, because $x^-(E)$ is continuous in $x$, and $B(f)$ is closed, bounded and not empty. If $f$ is integer, choose $x$ instead among the integer points of $B(f)$. There are finitely many of them, and at least one by @thm:subm-greedy.

Let $x_e < 0$ and $x_a > 0$. If no tight set contained $e$ and not $a$, then by part 3 of @lem:subm-tight we could move an amount $\delta$ from $a$ to $e$, with $\delta \le -x_e$ and $\delta \le x_a$. In the integer case $\delta = 1$ is possible. This would raise $x^-(E)$ by $\delta$. But $x$ was the best choice, so there is a tight set that contains $e$ and not $a$.

Fix $e$ with $x_e < 0$. The intersection of these tight sets for all $a$ with $x_a > 0$ (or $E$, if no entry is positive) is a tight set $T_e$ that contains $e$ and no positive entry. Let $S$ be the union of the $T_e$, with $S = \emptyset$ if no entry is negative. Then $S$ is tight, it contains all negative entries and no positive one. So $f(S) = x(S) = x^-(E)$, and the minimum is at most the maximum.
:::

::: example ex:subm-certificate (Reading a certificate)
Take the path of Section 9.4, and add the modular function with the entries $1, -3, 1$. The values for $\emptyset$, 1, 2, 3 are $0, 2, -1, 2$, and for 12, 13, 23, 123 they are $-1, 4, -1, -1$. The vector $x = (0, -1, 0)$ has the sum $-1 = f(E)$, and you can check that $x(S) \le f(S)$ for all eight sets. So $x \in B(f)$, and $x^-(E) = -1$ is the smallest value.

Where is there equality in @eq:subm-easy-half? A set $S$ has the smallest value exactly if it contains all negative entries of $x$, contains no positive entry, and is tight. Here these are the four sets $\{2\}$, $\{1, 2\}$, $\{2, 3\}$ and $\{1, 2, 3\}$. They are closed under union and intersection, and so are the smallest sets of each submodular function (@exr:subm-minimizers).
:::

How long is a certificate? A point of $B(f)$ is a mean of corners. The polytope lies in a hyperplane, so $n$ corners are enough by Carathéodory's theorem (@thm:cvxs-caratheodory). So $n$ orders with their factors prove the lower bound, and $n^2$ questions check them.

## Polynomial time

A certificate is one thing, and a fast way to find the set is another. The first polynomial algorithm came from the ellipsoid method [@grotschellovaszschrijver1981]. We derive it from @thm:pldy-gls, which Section 2.8 states without a proof.

::: proposition prop:subm-polynomial (A smallest set in polynomial time) {lean="none: rests on a theorem that is stated with its source"}
Let $f$ be a submodular function with integer values on the subsets of $E$, with $f(\emptyset) = 0$. Let $F \ge 1$ be a known integer with $\lvert f(S) \rvert \le F$ for all $S$. If one question counts as one step, then a set with the smallest value can be found in time polynomial in $\lvert E \rvert$ and in the number of digits of $F$.
:::

::: proof
*A family of polyhedra.* For an integer $q$ with $0 \le q \le F$ let $f_q(\emptyset) = 0$ and $f_q(S) = f(S) + q$ for $S \neq \emptyset$. This function is submodular. If $S$ and $T$ are not empty, the right side of @eq:subm-submodular grows by $2q$ and the left side by at most $2q$. If one of them is empty, there is equality. The inequalities of $P(f_q)$ have entries 0 and 1 and integer right sides of size at most $2F$.

*Optimization.* Let $c$ be a rational row. If $c_e < 0$ for some $e$, then $cx$ has no maximum over $P(f_q)$, because $x_e$ can fall without end. Otherwise the greedy vector is optimal by @thm:subm-greedy. So part 2 of @thm:pldy-gls holds for this class of polyhedra. By the theorem part 1 holds too: we can test in polynomial time if a rational point $y$ lies in $P(f_q)$.

*The smallest value.* Take $y = 0$. It lies in $P(f_q)$ if and only if $f(S) \ge -q$ for all $S \neq \emptyset$. Since $f(\emptyset) = 0$, the least such $q$ is $-\min f$. A binary search over $0, \dots, F$ finds it with at most $\log_2 F + 2$ tests. The answers of these tests are exact, so the value is exact.

*The set.* Go through the elements $e$ of $E$. If the smallest value over the subsets of $E - e$ is still the same, delete $e$ from $E$ for good. At the end no element can be deleted. So each smallest set that is left contains all elements that are left, and the set of these elements is a smallest set.
:::

So the problem is easy in theory. But the ellipsoid method is slow, and it does not work with sets and exchanges, as the algorithms for flows and matroids do. Schrijver found an algorithm of that kind in 2000 [@schrijver2000], and Iwata, Fleischer and Fujishige found another one [@iwatafleischerfujishige2001]. The number of their steps and questions is bounded by a polynomial in $n$ that does not depend on the values of $f$. We state this without a proof; for an algorithm of this kind with its proof see [@schrijver2003, Chapter 45]. The next section shows another way, which is short to program.

::: check chk:subm-minimization
1. The corner $(2, -5, 1)$ of the workshop also gives a lower bound for all values. Which one? How far is it from the smallest value?
2. Let $f$ be monotone with $f(\emptyset) = 0$. What is the maximum in @eq:subm-min-max, and which points $x$ attain it?
3. Let $f(\emptyset) = 4$. How do you use the theorem for this $f$?
4. In the proof of @prop:subm-polynomial, why do we put $f_q(\emptyset) = 0$, and not $f_q(\emptyset) = q$?
:::
