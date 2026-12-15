---
title: "Three sets and more"
---

How many of the numbers from 1 to 300 are divisible by 2, by 3 or by 5? Let $A$, $B$ and $C$ be the sets of the multiples of 2, of 3 and of 5. Then $|A| = 150$, $|B| = 100$ and $|C| = 60$. The sum $150 + 100 + 60 = 310$ is more than 300, so it counts some numbers more than once. Subtract the numbers in two of the sets: the multiples of 6, of 10 and of 15, which number 50, 30 and 20. This gives $310 - 100 = 210$. But now the multiples of 30, which are in all three sets, are lost. Each of them was added three times and subtracted three times. So we add them back once. There are 10 of them, and the answer is $210 + 10 = 220$.

## The rule for three sets

::: theorem thm:inx-three (Inclusion-exclusion for three sets)
Let $A$, $B$ and $C$ be finite sets. Then
$$ |A \cup B \cup C| = |A| + |B| + |C| - |A \cap B| - |A \cap C| - |B \cap C| + |A \cap B \cap C|. $$
:::

::: proof
Take an element $x$ of $A \cup B \cup C$, and count how many times the right side counts it. The element $x$ is in one, two or three of the sets.

If $x$ is in exactly one set, it is counted once in $|A| + |B| + |C|$, and it is in no intersection. So it is counted once.

If $x$ is in exactly two sets, say $A$ and $B$, it is counted twice in $|A| + |B| + |C|$. It is in one of the three intersections of two sets, $A \cap B$, so it is subtracted once. It is not in $A \cap B \cap C$. So it is counted $2 - 1 = 1$ time.

If $x$ is in all three sets, it is counted 3 times in $|A| + |B| + |C|$, subtracted 3 times for the three intersections of two sets, and added once for $A \cap B \cap C$. So it is counted $3 - 3 + 1 = 1$ time.

An element that is in none of the sets is counted 0 times. So the right side counts each element of $A \cup B \cup C$ exactly once, and it is equal to $|A \cup B \cup C|$.
:::

@fig:inx-three writes these counts in the seven regions of a Venn diagram of three sets.

::: figure fig:inx-three {fig=s21-inx-three width=0.75}
A Venn diagram of three sets. In each region, the sum shows how many times the right side of @thm:inx-three counts an element of the region. It is $1$ in the regions of one set, $2 - 1$ in the regions of two sets, and $3 - 3 + 1$ in the middle. Each sum is 1.
:::

::: example ex:inx-onto (Each letter at least once)
How many strings of 5 letters, made from the letters A, B and C, use each of the three letters at least once?

There are $3^5 = 243$ strings in all. We count the strings that miss a letter. Let $A$ be the set of the strings with no letter A, and in the same way $B$ and $C$ for the letters B and C. A string in $A$ uses only B and C, so $|A| = 2^5 = 32$, and also $|B| = |C| = 32$. A string in $A \cap B$ uses only C, so $|A \cap B| = 1$, and the same is true for the other two intersections. No string misses all three letters, so $|A \cap B \cap C| = 0$. By @thm:inx-three,
$$ |A \cup B \cup C| = 3 \cdot 32 - 3 \cdot 1 + 0 = 93. $$
So $243 - 93 = 150$ strings use all three letters.
:::

## Any number of sets

The same idea works for any number of sets. For sets $A_1, A_2, \dots, A_n$, let $S_k$ be the sum of the numbers of elements of all the intersections of $k$ of the sets. So $S_1 = |A_1| + |A_2| + \dots + |A_n|$, and $S_2$ is the sum of $|A_i \cap A_j|$ over all pairs $i < j$. The sum $S_k$ has $\binom{n}{k}$ terms, one for each choice of $k$ sets. The signs in front of $S_1, S_2, S_3, \dots$ are $+, -, +, \dots$.

::: theorem thm:inx-principle (Inclusion-exclusion for $n$ sets)
Let $A_1, A_2, \dots, A_n$ be finite sets. Then
$$ |A_1 \cup A_2 \cup \dots \cup A_n| = S_1 - S_2 + S_3 - \dots + (-1)^{n-1} S_n. $$
:::

This rule is the **inclusion-exclusion principle**. For $n = 2$ and $n = 3$ it is @thm:inx-two and @thm:inx-three.

::: proof
Take an element $x$ that is in exactly $m$ of the sets, with $m \ge 1$. In $S_k$, the element $x$ is counted once for each intersection of $k$ sets that contains it. Such an intersection contains $x$ exactly when its $k$ sets are among the $m$ sets that contain $x$. So $x$ is counted $\binom{m}{k}$ times in $S_k$, and 0 times when $k > m$. On the right side, $x$ is counted
$$ \binom{m}{1} - \binom{m}{2} + \binom{m}{3} - \dots + (-1)^{m-1}\binom{m}{m} $$
times. Now use the binomial theorem, @thm:bnt-binomial, with $a = 1$ and $b = -1$:
$$ 0 = (1 - 1)^m = \binom{m}{0} - \binom{m}{1} + \binom{m}{2} - \dots + (-1)^m \binom{m}{m}. $$
Since $\binom{m}{0} = 1$, the sum above is equal to 1. So each element of the union is counted exactly once, and the right side is equal to the number of elements of the union.
:::

Often all the intersections of $k$ sets have the same number of elements $N_k$. Then $S_k = \binom{n}{k} N_k$, and the rule becomes
$$ |A_1 \cup \dots \cup A_n| = \binom{n}{1} N_1 - \binom{n}{2} N_2 + \binom{n}{3} N_3 - \dots + (-1)^{n-1}\binom{n}{n} N_n. $$

::: example ex:inx-four-letters (Four letters in six places)
How many strings of 6 letters, made from A, B, C and D, use all four letters?

Let $A_i$ be the set of the strings that miss the letter number $i$. The strings that miss $k$ given letters use the other $4 - k$ letters, so $N_k = (4 - k)^6$. The strings that miss at least one letter number
$$ 4 \cdot 3^6 - 6 \cdot 2^6 + 4 \cdot 1^6 - 1 \cdot 0^6 = 2916 - 384 + 4 - 0 = 2536. $$
There are $4^6 = 4096$ strings in all, so $4096 - 2536 = 1560$ strings use all four letters.
:::

::: pitfall pit:inx-stop (Stopping too early)
Kim counts the numbers from 1 to 300 that are divisible by 2, 3 or 5 as $150 + 100 + 60 - 50 - 30 - 20 = 210$. She forgets the last term. The multiples of 30 were added three times and subtracted three times, so her count misses them. The rule has one term for each size of intersection, from 1 set up to all the sets, and the signs alternate to the end.
:::

::: check chk:inx-three
1. How many of the numbers from 1 to 120 are divisible by none of 2, 3 and 5?
2. In a group of 60 people, 30 speak English, 25 speak French and 20 speak German. Of them, 10 speak English and French, 8 speak English and German, 6 speak French and German, and 3 speak all three. How many speak none of the three languages?
3. How many strings of 4 letters, made from A, B and C, use each of the three letters at least once?
4. Write the inclusion-exclusion principle for four sets in full. How many terms does it have?
:::
