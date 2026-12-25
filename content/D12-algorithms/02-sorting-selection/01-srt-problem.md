---
title: The sorting problem
---

A list of students sorted by their marks, a list of files sorted by their dates, the words of a dictionary sorted in alphabetical order: each is a list of records sorted by a key. This section fixes the words for the problem and recalls the two sorting methods of D1.

## Keys, records and comparisons

The input is a sequence of $n$ records $a_0, a_1, \dots, a_{n-1}$ in an array. Each record has a [key]{.idx}, and the keys come from a totally ordered set, such as the integers or the words in alphabetical order. The record can hold more data, which moves with its key. To sort the sequence is to permute the records so that the keys are in nondecreasing order. Two records can have equal keys, and then either order is correct.

A [comparison sort]{.idx} learns about the keys only by comparing two of them: it asks whether $a_i \le a_j$ and gets the answer yes or no. Insertion sort and merge sort from D1 are comparison sorts. The cost of a comparison sort is counted in comparisons, and the other steps of the word RAM (@def:amz-word-ram) are at most a constant times the comparisons for each method of this chapter. @sec:srt-linear leaves this model: it uses the keys as integers, as indices into an array.

Besides the number of steps, two properties of a sorting method matter in practice.

::: definition def:srt-stable (Stable and in-place sorts)
A sorting method is a **stable sort** if records with equal keys appear in the output in the same order as in the input. An algorithm is an **in-place algorithm** if it uses, besides its input array, only $O(1)$ extra words of memory, or $O(\log n)$ words for a stack of recursive calls.
:::

::: lean def:srt-stable
:::

Stability matters when records are sorted twice. Sort a class list by name and then, with a stable sort, by mark. Then the students with equal marks stay in alphabetical order. Radix sort in @sec:srt-linear uses this idea for each digit of the keys. Memory matters when the data barely fit into the memory of the machine. A method that needs a second array of $n$ records then fails, while an in-place method still works.

::: example ex:srt-stable-sorts
Insertion sort (@alg:insertion-sort) is stable and in place. It moves a record $x$ to the left only past larger keys, since the loop stops at a key $a_{j-1} \le x$, so it never moves a record past an equal key. It uses two extra words, $x$ and $j$. Merge sort (@alg:merge-sort) is stable if the merge takes the record of the left half when the two keys are equal, as @lem:asy-merge does. It is not in place: the merge writes into a second array of $n$ records. Heapsort and quicksort in @sec:srt-heapsort and @sec:srt-quicksort are in place but not stable.
:::

Any sort can be made stable at a cost. Replace each key $k_i$ by the pair $(k_i, i)$, and compare pairs in lexicographic order. Then no two keys are equal, and the output order of equal keys is the input order. This needs $n$ extra words for the indices, so the sort is no longer in place.

## Inversions

How far is a sequence from being sorted? One measure counts the pairs in the wrong order.

::: definition def:srt-inversion (Inversion)
Let $a_0, \dots, a_{n-1}$ be a sequence of keys. An **inversion of a sequence** is a pair of indices $(i, j)$ with $i < j$ and $a_i > a_j$. The number of inversions of $a$ is written $\operatorname{inv}(a)$.
:::

::: lean def:srt-inversion
:::

The sequence $5, 2, 4, 6, 1, 3$ has 9 inversions: $(5, 2)$, $(5, 4)$, $(5, 1)$, $(5, 3)$, $(2, 1)$, $(4, 1)$, $(4, 3)$, $(6, 1)$ and $(6, 3)$, written by their keys. A sorted sequence has no inversions, and a sequence of $n$ distinct keys in decreasing order has all $\binom{n}{2} = n(n-1)/2$ pairs as inversions. For a permutation of $\{1, \dots, n\}$ this is the inversion of a permutation that D2 uses to define the sign.

An exchange of two neighbours $a_k$ and $a_{k+1}$ with $a_k > a_{k+1}$ removes exactly one inversion, the pair $(k, k+1)$. The other pairs keep their order. A third key that was left of both or right of both stays so, and its pairs with the two keys keep their order. Insertion sort shifts a record $x$ past each larger key to its left, and each shift is such an exchange.

::: proposition prop:srt-insertion-inversions (Inversions and local exchanges)
1. A sorting method that changes the order of the records only by exchanges of neighbours makes at least $\operatorname{inv}(a)$ exchanges on the input $a$. Insertion sort makes exactly $\operatorname{inv}(a)$ shifts and at most $n - 1 + \operatorname{inv}(a)$ comparisons.
2. If $a$ is a uniformly random permutation of $n$ distinct keys, then $\mathbb{E}[\operatorname{inv}(a)] = n(n-1)/4$.
:::

::: proof
1. Each exchange of neighbours changes the number of inversions by exactly 1, up or down, as shown above. The output has no inversions, so at least $\operatorname{inv}(a)$ exchanges are needed. The statement on insertion sort is @prop:asy-insertion-cost.
2. For $i < j$ let $X_{ij}$ be the indicator variable (@def:indicator-variable) of the event $a_i > a_j$. Then $\operatorname{inv}(a) = \sum_{i < j} X_{ij}$. Exchange the keys in the positions $i$ and $j$. This is a bijection of the permutations, and it maps those with $a_i > a_j$ to those with $a_i < a_j$. So $\mathbb{P}(a_i > a_j) = \frac12$, and $\mathbb{E}[X_{ij}] = \frac12$. By the linearity of expectation (@thm:linearity-expectation-finite),
$$
\mathbb{E}[\operatorname{inv}(a)] = \sum_{i < j} \mathbb{E}[X_{ij}] = \binom{n}{2} \cdot \frac12 = \frac{n(n-1)}{4} .
$$
:::

::: lean prop:srt-insertion-inversions
:::

So insertion sort makes between $n(n-1)/4$ and $n(n-1)/4 + n - 1$ comparisons on average. Its average cost is $\Theta(n^2)$, the same order as its worst case. Part 1 says more: each method that moves records only by exchanges of neighbours, such as [bubble sort]{.idx}, has average cost $\Omega(n^2)$. A fast sort must move records over long distances. Merge sort moves them into a second array, heapsort moves them between the root and the leaves of a tree, and quicksort moves them across a pivot.

Insertion sort is fast when $\operatorname{inv}(a)$ is small. On a list that is sorted except for $k$ records out of place, it makes $O(nk)$ comparisons. For this reason fast sorts in practice often finish short pieces of the array with insertion sort. The sort of the Go library, for example, uses it for pieces of at most 12 records.

::: pitfall pit:srt-random-input (Random inputs are not given)
The average cost of @prop:srt-insertion-inversions is a mean over random inputs. Real inputs are often far from random: they are often almost sorted, or sorted in reverse. A method that is fast on average can then be slow on every input that occurs. @sec:srt-quicksort puts the randomness into the algorithm instead, so that its bound holds for each input.
:::

::: check chk:srt-problem
1. Count the inversions of $3, 1, 4, 1, 5, 9, 2, 6$.
2. Sort the records $(2, a), (1, b), (2, c), (1, d)$ by their numbers with a stable sort. Which outputs are correct for an unstable sort?
3. A permutation of $\{1, \dots, n\}$ and its reverse together have how many inversions?
:::
