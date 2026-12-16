---
title: The principle
---

F1 Chapter 10 proved that there is no injection from a set of $n + 1$ elements into a set of $n$ elements, and drew from it the pigeonhole principle, @cor:card-pigeonhole. We state it again in the language of objects and boxes, and give a second proof that uses only the sum rule.

::: theorem thm:pigeonhole (The pigeonhole principle)
Let $A$ and $B$ be finite sets with $\lvert A \rvert > \lvert B \rvert$, and let $f \colon A \to B$ be a function. Then there are two elements $a \ne a'$ of $A$ with $f(a) = f(a')$. In words: if more than $n$ objects go into $n$ boxes, some box receives at least two objects.
:::

::: proof
For each $b \in B$ let $A_b = \{a \in A \mid f(a) = b\}$ be the set of objects in box $b$. Each $a \in A$ lies in exactly one set $A_b$, namely $A_{f(a)}$, so the sets $A_b$ are pairwise disjoint and their union is $A$. By the sum rule @thm:sum-rule,
$$ \lvert A \rvert = \sum_{b \in B} \lvert A_b \rvert . $$
If each box held at most one object, the sum would be at most $\lvert B \rvert$, which is less than $\lvert A \rvert$. So some $A_b$ has two elements $a \ne a'$, and $f(a) = f(a') = b$.
:::

::: lean thm:pigeonhole
:::

The sets $A_b$ are the fibers of $f$, and the identity $\lvert A \rvert = \sum_b \lvert A_b \rvert$ is the source of all forms of the principle in this chapter. In the contrapositive form, the theorem says that an [[injective]] function $f \colon A \to B$ between finite sets forces $\lvert A \rvert \le \lvert B \rvert$. Mathlib states the theorem as `Fintype.exists_ne_map_eq_of_card_lt`.

The principle tells us that some box holds two objects. It does not tell us which box, and it gives no way to find it except to look. This is its strength and its limit: it proves existence by counting only, so it applies when we know nothing about the function except the sizes of the two sets.

## Choosing the boxes

In a problem the objects are usually given, and the boxes are not. A proof by the pigeonhole principle has three steps: choose the boxes, check that there are fewer boxes than objects, and check that two objects in one box give what we want.

::: example ex:pig-consecutive (Two consecutive numbers)
Choose any $n + 1$ numbers from $\{1, 2, \dots, 2n\}$. Then two of the chosen numbers are consecutive. For the boxes, take the $n$ pairs
$$ \{1, 2\}, \ \{3, 4\}, \ \dots, \ \{2n - 1, 2n\} . $$
Each number lies in one pair, and $n + 1$ numbers in $n$ pairs put two numbers in one pair. The two numbers of a pair are consecutive. Since consecutive numbers have no common divisor larger than 1, we also get two chosen numbers that are coprime. The bound $n + 1$ is the best possible: the $n$ odd numbers $1, 3, \dots, 2n - 1$ contain no two consecutive numbers.
:::

::: example ex:pig-remainders (Remainders)
Among any $n + 1$ integers, two have a difference divisible by $n$. The boxes are the $n$ remainders $0, 1, \dots, n - 1$ on division by $n$, as in F1 Chapter 8. Two integers with the same remainder $r$ are $qn + r$ and $q'n + r$, and their difference $(q - q')n$ is divisible by $n$. F1 Chapter 10 gave the case $n = 5$.
:::

::: example ex:pig-hairs (Hairs on heads)
A head has fewer than one million hairs, so the number of hairs on a head is one of the one million numbers $0, 1, \dots, 999\,999$. A city of two million people has more people than there are such numbers. So two people of the city have the same number of hairs. The principle cannot name the two people. For a city of $3\,500\,000$ people, the general form of Section 2 gives more: some hair count is shared by at least 4 people.
:::

The last example is old: a book of 1622 already argued in this way [@rittaud2014]. The notes give more history.

::: check chk:pig-principle
1. A drawer holds socks of 5 colours. How many socks must you take in the dark to be sure of two of the same colour?
2. Choose 6 numbers from $\{1, \dots, 10\}$. Why do two of them have a sum of 11?
3. Give 5 numbers from $\{1, \dots, 10\}$ with no two consecutive, and explain why this does not contradict @ex:pig-consecutive.
:::
