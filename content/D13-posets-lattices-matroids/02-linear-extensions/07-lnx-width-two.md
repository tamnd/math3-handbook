---
title: The conjecture and width two
---

This section states the $1/3$-$2/3$ conjecture and proves it for posets of width $2$. The proof follows one element of one chain as it moves along the other chain. Its shares form a walk from $1$ down to $0$ with small steps, and a walk with small steps cannot jump over the band from $1/3$ to $2/3$.

::: remark rem:lnx-one-third (The $1/3$-$2/3$ conjecture)
The **1/3-2/3 conjecture** says: each finite poset that is not a chain has a balanced pair. In other words, $\delta(P) \ge 1/3$ for each finite poset $P$ that is not a chain.
:::

The constant $1/3$ cannot be raised, since $\delta(2 + 1) = 1/3$ by @ex:lnx-shares. The same holds for each ordinal sum of copies of $2 + 1$ and single elements with at least one copy of $2 + 1$ (@exr:lnx-sums-of-two-one). If the conjecture holds, then each poset is sorted with at most $\log_{3/2} e(P)$ questions (@exr:lnx-sorting). This is a constant times the bound of @prop:lnx-information.

The proof for width $2$ starts with a reduction. An element that is comparable to all others cuts the poset into an ordinal sum, and the shares inside each part do not change.

::: lemma lem:lnx-reduction (A cut element) {lean="none: planned for Math3/D13/Ch02LinearExtensions.lean, which is not written yet"}
Let $z$ be an element of a finite poset $P$ that is comparable to all other elements. Let $P_1 = \{x : x < z\}$ and $P_2 = \{x : x > z\}$. Then $P = P_1 \oplus \{z\} \oplus P_2$. If $x$ and $y$ both lie in $P_1$, then $p(x, y)$ in $P$ equals $p(x, y)$ in $P_1$. The same holds for $P_2$.
:::

::: proof
Each element other than $z$ lies in $P_1$ or in $P_2$. If $x \in P_1$ and $y \in P_2$, then $x < z < y$, so $x < y$. So $P$ is the ordinal sum. By @prop:lnx-sums, each linear extension of $P$ is $L_1$, then $z$, then $L_2$, for linear extensions $L_1$ of $P_1$ and $L_2$ of $P_2$, and each such pair occurs once. Let $x, y \in P_1$, and let $N_1$ be the number of the $L_1$ with $x$ before $y$. Then the number of linear extensions of $P$ with $x$ before $y$ is $N_1 \, e(P_2)$. Divide by $e(P) = e(P_1) \, e(P_2)$. For $P_2$ the argument is the same.
:::

::: theorem thm:lnx-width-two (Linial's theorem) {lean="none: planned for Math3/D13/Ch02LinearExtensions.lean, which is not written yet"}
Let $P$ be a finite poset of width at most $2$ that is not a chain. Then $P$ has a balanced pair, so $\delta(P) \ge 1/3$.
:::

::: proof
We use induction on the number of elements. Assume first that some element $z$ is comparable to all others. Take $P_1$ and $P_2$ as in @lem:lnx-reduction. Two incomparable elements of $P$ lie both in $P_1$ or both in $P_2$, since an element of $P_1$ is below each element of $P_2$. So $P_1$ or $P_2$ is not a chain, and it has width at most $2$ and fewer elements. By induction it has a balanced pair, and by @lem:lnx-reduction the pair is balanced in $P$ too.

So let no element be comparable to all others. By Dilworth's theorem (@thm:dlw-dilworth), $P$ is the union of two disjoint chains
$$ A : a_1 < a_2 < \dots < a_k \qquad \text{and} \qquad B : b_1 < b_2 < \dots < b_l , $$
and both are nonempty, since $P$ is not a chain. The element $a_1$ is minimal in $P$. Indeed, an element below $a_1$ would be some $b_j$, and then $b_1 \le b_j < a_1$. So $b_1$ would be below all of $A$ and all of $B$, which is excluded. In the same way, $b_1$ is minimal. So $a_1$ and $b_1$ are two different minimal elements, and they are incomparable.

Let $L$ be a uniformly random linear extension, and let $N$ be the number of elements of $B$ that come before $a_1$ in $L$. Since $B$ is a chain, $N \ge j$ holds exactly when $b_j$ comes before $a_1$. Put $q_j = \Pr(N \ge j)$ for $0 \le j \le l + 1$. Then $q_0 = 1$, $q_{l+1} = 0$, $q_j = p(b_j, a_1)$ for $1 \le j \le l$, and
$$ q_j - q_{j+1} = \Pr(N = j) . $$

*The steps decrease.* We show $\Pr(N = i + 1) \le \Pr(N = i)$ for $0 \le i < l$. Let $L$ have $N = i + 1$. Then $b_{i+1}$ comes before $a_1$, and $b_{i+2}$, if it exists, comes after $a_1$. No element lies between $b_{i+1}$ and $a_1$ in $L$. An element of $B$ there would be $b_{i+2}$ or a later one, and an element of $A$ there would come before $a_1$, the least element of $A$. So $b_{i+1}$ and $a_1$ are neighbours. They are incomparable: $a_1 < b_{i+1}$ is false since $b_{i+1}$ comes first, and $b_{i+1} < a_1$ is false since $a_1$ is minimal. Swap them. By @sec:lnx-extensions, the result is a linear extension, and it has $N = i$. Different $L$ give different results, so $\Pr(N = i + 1) \le \Pr(N = i)$. The argument uses only that $a_1$ is the least element of $A$ and minimal in $P$. The element $b_1$ is minimal in $P$ too, so the argument also holds with the names of $A$ and $B$ exchanged.

*The walk.* Exchange the names of $A$ and $B$ if needed, so that $p(a_1, b_1) \le 1/2$. Then $\Pr(N = 0) = p(a_1, b_1)$. If $p(a_1, b_1) \ge 1/3$, the pair $a_1, b_1$ is balanced. Otherwise all steps are small: $\Pr(N = i) \le \Pr(N = 0) < 1/3$ for each $i$. Also $q_1 = 1 - \Pr(N = 0) > 2/3$. Let $j$ be the least index with $q_j \le 2/3$. It exists, since $q_{l+1} = 0$, and $j \ge 2$. Then
$$ q_j = q_{j-1} - \Pr(N = j - 1) > \tfrac{2}{3} - \tfrac{1}{3} = \tfrac{1}{3} . $$
So $1/3 < q_j \le 2/3$. Since $q_{l+1} = 0$, the index $j$ is at most $l$, and $q_j = p(b_j, a_1)$. This share lies strictly between $0$ and $1$, so $b_j$ and $a_1$ are incomparable, and they form a balanced pair.
:::

The steps of the walk are all less than $1/3$, and the band $[1/3, 2/3]$ has length $1/3$. So the walk lands in the band. The last step, from $q_l$ to $0$, is also less than $1/3$, so the walk is already below $2/3$ before it. This is why $j \le l$, and why the pair uses an element $b_j$ of $B$.

N. Linial proved this theorem in 1984, in a paper on the merging of two sorted lists [@linial1984]. Merging two sorted lists is the case of a poset that is the union of two chains with no relation between them.

::: example ex:lnx-width-two-walk (The walk on six elements)
Let $A$ be $a_1 < a_2 < a_3$, let $B$ be $b_1 < b_2 < b_3$, and add the relation $b_2 < a_2$. No element is comparable to all others: $a_1$ is incomparable to each $b_j$, and $b_3$ is incomparable to each $a_i$. The elements $a_2$ and $a_3$ come after $a_1$ and $b_2$, and they mix freely with $b_3$.

Count by the place of $a_1$ among $b_1, b_2, b_3$. If $N = 0$, $1$ or $2$, then $a_1$ and $b_1, b_2$ are in a fixed order, and $a_2 < a_3$ mix with $b_3$ in $3$ ways. If $N = 3$, the extension is $b_1 b_2 b_3 a_1 a_2 a_3$. So $e(P) = 10$, and $\Pr(N = i) = 3/10, 3/10, 3/10, 1/10$ for $i = 0, 1, 2, 3$. The steps decrease, as the proof says.

Here $p(a_1, b_1) = 3/10 < 1/3$, so the first pair is not balanced. The walk is
$$ q_0 = 1, \quad q_1 = \tfrac{7}{10}, \quad q_2 = \tfrac{2}{5}, \quad q_3 = \tfrac{1}{10}, \quad q_4 = 0 . $$
@fig:lnx-ladder shows the walk. The first value at most $2/3$ is $q_2 = 2/5$. So $b_2, a_1$ is a balanced pair, with $p(b_2, a_1) = 2/5$. The program gives $\delta(P) = 2/5$, so no pair of $P$ is better.
:::

::: figure fig:lnx-ladder {fig=d13-lnx-ladder width=0.85}
The walk of @ex:lnx-width-two-walk on the line from $0$ to $1$. The shaded band is $[1/3, 2/3]$. The values $q_0 = 1$, $q_1 = 7/10$, $q_2 = 2/5$, $q_3 = 1/10$ and $q_4 = 0$ come one after another, and each arc is labelled with its step $\Pr(N = i)$. Each step is less than $1/3$, so the walk cannot jump over the band, and $q_2$ lands in it.
:::

::: check chk:lnx-width-two

1. Run the proof of @thm:lnx-width-two on $2 + 1$, with $A = \{a < b\}$ and $B = \{c\}$. Which names does the proof exchange, and which balanced pair does it find?
2. Find all elements of $(2 + 1) \oplus 1 \oplus (2 + 1)$ that are comparable to all others. To which part does the reduction lead?
3. Why does the proof need the reduction? Give a poset of width $2$ in which the least elements of the two chains of a chain partition are comparable.
:::
