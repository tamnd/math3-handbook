---
title: Arrangements
---

An arrangement puts some objects in a row, and two rows with the same objects in a different order count as different. The podium of the opening is an arrangement of 3 runners out of 8. This section counts arrangements with the product rule of Chapter 1, and it gives a program that lists them.

## Permutations and falling factorials

::: definition def:permutation (Permutation)
Let $A$ be a finite set. A **permutation** of $A$ is a bijection from $A$ to $A$. For $A = [n]$ we write the permutation $\sigma$ as the word $\sigma(1)\sigma(2)\cdots\sigma(n)$, which contains each element of $[n]$ exactly once. More generally, for $0 \le k \le \lvert A \rvert$, a $k$-[arrangement]{.idx} of $A$ is a word of length $k$ over $A$ whose $k$ letters are all different.
:::

::: lean def:permutation
:::

The permutations of $[3]$ are the six words 123, 132, 213, 231, 312 and 321, the leaves of @fig:permutations-tree with $a, b, c$ for $1, 2, 3$. The word 121 is a word of length 3 over $[3]$ but not a permutation: the letter 1 appears twice and the letter 3 not at all. A $k$-arrangement is the same as an injective function from $[k]$ to $A$, by the bijection of Chapter 1 between words and functions.

::: definition def:falling-factorial (Falling factorial)
For integers $n$ and $k \ge 0$, the **falling factorial** is
$$ n^{\underline{k}} = n (n - 1) (n - 2) \cdots (n - k + 1) , $$
the product of $k$ factors that start at $n$ and go down by 1. For $k = 0$ the product is empty and $n^{\underline{0}} = 1$.
:::

::: lean def:falling-factorial
:::

For example, $8^{\underline{3}} = 8 \cdot 7 \cdot 6 = 336$, $5^{\underline{5}} = 120$ and $3^{\underline{5}} = 3 \cdot 2 \cdot 1 \cdot 0 \cdot (-1) = 0$. In general $n^{\underline{n}} = n!$, and $n^{\underline{k}} = 0$ when $0 \le n < k$, since then one of the factors is 0. The notation with the line under the exponent comes from [@graham1994]; other books write $(n)_k$ or $P(n, k)$.

::: theorem thm:count-injections (Counting injections)
Let $A$ and $B$ be finite sets with $\lvert A \rvert = k$ and $\lvert B \rvert = n$. The number of injective functions from $A$ to $B$ is $n^{\underline{k}}$. In particular $B$ has $n^{\underline{k}}$ arrangements of length $k$.
:::

::: proof
List the elements of $A$ as $a_1, \dots, a_k$. As in the proof of @thm:count-functions, a function $f$ is the list $(f(a_1), \dots, f(a_k))$, and $f$ is injective exactly when the entries of the list are all different. Choose the entries from left to right. After $i - 1$ different entries, the entry $f(a_i)$ may be any element of $B$ except these $i - 1$, so it has $n - (i - 1)$ options, whatever the earlier entries were. If $k \le n$, all these numbers are at least 1, and the product rule (@thm:product-rule) gives $n (n - 1) \cdots (n - k + 1) = n^{\underline{k}}$ lists. If $k > n$, then step $n + 1$ has no option at all, and the count is 0, which is again $n^{\underline{k}}$.
:::

::: lean thm:count-injections
:::

The case $k > n$ says that there is no injection from a larger finite set to a smaller one. This is the pigeonhole principle, the subject of Chapter 4, here as a count of zero.

::: theorem thm:count-permutations (Counting permutations)
A finite set with $n$ elements has exactly $n!$ permutations.
:::

::: proof
Let $\lvert A \rvert = n$. A bijection from $A$ to $A$ is injective, so there are at most $n^{\underline{n}} = n!$ of them by @thm:count-injections. Conversely, let $f \colon A \to A$ be injective. Then $f$ is a bijection from $A$ onto its image $f(A)$, so $\lvert f(A) \rvert = n$ by @prop:cnt-same-size. The sets $f(A)$ and $A \setminus f(A)$ are disjoint with union $A$, so the sum rule gives $\lvert A \setminus f(A) \rvert = n - n = 0$. Thus $f(A) = A$, and $f$ is onto. So the permutations of $A$ are exactly the injections from $A$ to $A$, and there are $n!$ of them.
:::

::: lean thm:count-permutations
:::

::: example ex:sel-podium (Podiums and line-ups)
The podium of the opening is an injection from the set {gold, silver, bronze} to the 8 runners, so there are $8^{\underline{3}} = 336$ podiums. The runners can cross the line in $8! = 40\,320$ orders, if there are no ties. A line-up of 5 children for a photo is a permutation of the 5 children, so there are $5! = 120$ line-ups.
:::

::: example ex:sel-distinct-letters (Words with different letters)
The word MATHS has 5 different letters, so it has $5! = 120$ anagrams, including itself. The words of length 3 over the 26 letters with three different letters number $26^{\underline{3}} = 15\,600$, the count of @ex:cnt-plates without the digits.
:::

The numbers $n!$ grow fast: $10! = 3\,628\,800$, and $20!$ is about $2.4 \cdot 10^{18}$. A program that tries all orders of 20 objects, at a billion orders per second, runs for about 77 years. A count tells us in advance whether a search over all cases is possible.

::: pitfall pit:sel-repetition (With or without repetition)
"Words of length $k$ over $n$ letters" and "arrangements of $k$ out of $n$" sound alike but differ. Repeated letters are allowed in the first, and the count is $n^k$. They are not allowed in the second, and the count is $n^{\underline{k}}$. For $n = 26$ and $k = 3$ the counts are 17,576 and 15,600. Before you multiply, ask whether an option used once may be used again.
:::

## Listing the permutations

Lexicographic order compares two words as a dictionary does: at the first place where they differ, the word with the smaller letter comes first. The leaves of @fig:permutations-tree are in this order. To list all permutations of $[n]$ in this order, start with $12 \cdots n$ and pass from each permutation to the next one by the rule below.

::: algorithm alg:next-permutation (The next permutation in lexicographic order)
Input: a permutation $a_1 a_2 \cdots a_n$.

1. Find the largest $i$ with $a_i < a_{i+1}$. If there is none, the permutation is $n \cdots 21$, the last one: stop.
2. Find the largest $j$ with $a_j > a_i$.
3. Swap $a_i$ and $a_j$.
4. Reverse the order of $a_{i+1}, \dots, a_n$.
:::

::: lean alg:next-permutation
:::

For 2431 the step 1 finds $i = 1$, since $2 < 4$ and the tail 431 decreases. Step 2 finds $a_3 = 3$, the last entry larger than 2. The swap gives 3421, and the reversal of the tail gives 3124. No permutation lies between 2431 and 3124 in lexicographic order: the permutations that begin with 2 end at 2431, the largest of them, and 3124 is the smallest one that begins with 3.

The argument of this example shows that the rule is correct for every permutation. The tail $a_{i+1} \cdots a_n$ decreases, so it is the largest arrangement of its letters, and the beginning $a_1 \cdots a_i$ must change. The smallest change puts at place $i$ the next larger letter of the tail, and then puts the rest in increasing order, the smallest arrangement. Swapping $a_i$ with $a_j$ keeps the tail decreasing, so reversing it makes it increasing.

```go file=examples/D1/permutations/permutations.go region=next
n := len(a)
i := n - 2
for i >= 0 && a[i] >= a[i+1] { // find the last ascent a[i] < a[i+1]
    i--
}
if i < 0 {
    return false // a is decreasing: the last permutation
}
j := n - 1
for a[j] <= a[i] { // the rightmost entry larger than a[i]
    j--
}
a[i], a[j] = a[j], a[i]
for l, r := i+1, n-1; l < r; l, r = l+1, r-1 { // reverse the tail
    a[l], a[r] = a[r], a[l]
}
return true
```

The tests of `examples/D1/permutations` check that the list for each $n \le 7$ has $n!$ entries, all different and in increasing order. The same package has Heap's method [@heap1963], which lists the permutations so that each one comes from the one before by a single swap of two entries. It also lists the $k$-subsets of $[n]$ in lexicographic order. [@knuth2011, Section 7.2.1.2] studies these and many other methods.

::: check chk:sel-arrangements
1. In how many ways can a club of 10 members choose a president and a secretary, who must be different people?
2. Compute $6^{\underline{3}}$ and $7!/4!$. What does each count?
3. Which permutation follows 1432 in lexicographic order?
:::
