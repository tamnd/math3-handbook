---
title: Summary
---

1. If $A$ is a part of a finite set $U$, then $|A^{c}| = |U| - |A|$. To count the things that you want, count all things and subtract the things that you do not want. This is complementary counting, and it is the usual way to count with the words "at least one".
2. "First choose one of the special objects, then choose the rest" counts the same thing many times. Cure it with the complement, or split the count by the exact number of special objects.
3. The union $A \cup B$ holds the elements in $A$ or in $B$ or in both, and the intersection $A \cap B$ holds the elements in both. A Venn diagram shows the sets as overlapping closed curves inside a box for $U$.
4. For two finite sets, $|A \cup B| = |A| + |B| - |A \cap B|$. The sum $|A| + |B|$ counts the elements in both sets twice, so we subtract them once.
5. For three sets, $|A \cup B \cup C| = |A| + |B| + |C| - |A \cap B| - |A \cap C| - |B \cap C| + |A \cap B \cap C|$. To prove such a rule, count how many times the right side counts each element.
6. The inclusion-exclusion principle: $|A_1 \cup \dots \cup A_n| = S_1 - S_2 + S_3 - \dots + (-1)^{n-1} S_n$, where $S_k$ is the sum of the sizes of the intersections of $k$ of the sets. When all intersections of $k$ sets have the same size $N_k$, then $S_k = \binom{n}{k} N_k$.
7. A derangement of $n$ objects is an arrangement in which no object is in its own place. There are $D_n = n!\left(1 - \frac{1}{1!} + \frac{1}{2!} - \dots + (-1)^n \frac{1}{n!}\right)$ of them, and $D_1, D_2, \dots, D_6$ are 0, 1, 2, 9, 44 and 265.
8. The fraction $\frac{D_n}{n!}$ of the arrangements that are derangements is close to $\frac{1}{e} \approx 0.368$ for $n$ from about 5. In a Secret Santa with 5 or more friends, a draw fails about 63 times in 100.
9. Exactly $k$ objects stay in their own places in $\binom{n}{k} D_{n-k}$ arrangements, with $D_0 = 1$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\lvert A \rvert$ | the number of elements of a finite set $A$ | @sec:inx-complement |
| $A^{c}$ | the complement of $A$: the elements of $U$ that are not in $A$ | @sec:inx-complement |
| $A \cup B$ | the union of $A$ and $B$ | @sec:inx-two |
| $A \cap B$ | the intersection of $A$ and $B$ | @sec:inx-two |
| $D_n$ | the number of derangements of $n$ objects | @sec:inx-derange |
