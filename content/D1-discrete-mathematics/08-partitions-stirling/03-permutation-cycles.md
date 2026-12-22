---
title: Permutations by cycles
---

Chapter 2 wrote a permutation $\sigma$ of $[n]$ as the word $\sigma(1) \sigma(2) \cdots \sigma(n)$ (@def:permutation). Take $\sigma = 4\,7\,1\,3\,8\,6\,2\,5$, a permutation of $[8]$, and follow the arrows $i \to \sigma(i)$. From 1 we go to 4, then to 3, and then back to 1. From 2 we go to 7 and back to 2. From 5 we go to 8 and back, and 6 goes to itself. So $\sigma$ moves the elements around four closed loops, as in @fig:ptn-cycles. This section proves that each permutation of a finite set splits the set into such loops, and it counts the permutations by their number of loops.

::: figure fig:ptn-cycles {fig=d1-permutation-cycles width=0.9}
Left: the permutation $\sigma = 4\,7\,1\,3\,8\,6\,2\,5$ of $[8]$, with $\sigma(i)$ under each $i$. Right: the arrows $i \to \sigma(i)$ form four cycles, $(1\,4\,3)$, $(2\,7)$, $(5\,8)$ and the fixed point $(6)$.
:::

## Cycles

Let $\sigma$ be a permutation of a finite set $A$, and write $\sigma^i$ for $\sigma$ applied $i$ times, with $\sigma^0$ the identity. Let $a \in A$. The elements $a, \sigma(a), \sigma^2(a), \dots$ all lie in the finite set $A$, so two of them are equal, say $\sigma^i(a) = \sigma^j(a)$ with $i < j$. Since $\sigma$ is injective, we may cancel $\sigma$ on the left $i$ times, and we get $\sigma^{j-i}(a) = a$. So there is a least integer $\ell \ge 1$ with $\sigma^\ell(a) = a$. The elements $a, \sigma(a), \dots, \sigma^{\ell-1}(a)$ are all different: if $\sigma^i(a) = \sigma^j(a)$ with $0 \le i < j < \ell$, the same cancellation gives $\sigma^{j-i}(a) = a$ with $0 < j - i < \ell$, against the choice of $\ell$.

::: definition def:cycle-decomposition (Cycles and the cycle decomposition)
Let $\sigma$ be a permutation of a finite set $A$, let $a \in A$, and let $\ell \ge 1$ be the least integer with $\sigma^\ell(a) = a$. The cycle of $\sigma$ through $a$ is the list $(a \; \sigma(a) \; \cdots \; \sigma^{\ell-1}(a))$, and $\ell$ is its length. A cycle of length 1 is a fixed point of $\sigma$. The **cycle decomposition** of $\sigma$ is the list of its different cycles, written next to each other.
:::

::: lean def:cycle-decomposition
:::

The cycle decomposition of the $\sigma$ of @fig:ptn-cycles is $(1\,4\,3)(2\,7)(5\,8)(6)$. The cycle through 4 is $(4\,3\,1)$, the same loop with another start. We count two cycles as the same when one is a rotation of the other. To get one word for each $\sigma$, start each cycle with its least element and order the cycles by their first elements. This is the standard form, and the example above is in it.

::: theorem thm:cycle-decomposition-unique (Cycle decompositions are unique)
Let $\sigma$ be a permutation of a finite set $A$.

1. The sets of elements of the cycles of $\sigma$ form a partition of $A$. On each cycle $(a_1 \; a_2 \; \cdots \; a_\ell)$, the permutation $\sigma$ maps each $a_i$ to $a_{i+1}$ and $a_\ell$ to $a_1$.
2. The cycle decomposition of $\sigma$ is unique up to the order of the cycles and a rotation of each cycle.
3. Conversely, for each partition of $A$ and each choice of a cyclic order on each block, there is exactly one permutation of $A$ whose cycles are these blocks in these orders.
:::

::: proof
1. Write $a \approx b$ when $b = \sigma^i(a)$ for some $i \ge 0$. This relation is reflexive with $i = 0$, and transitive, since $\sigma^j(\sigma^i(a)) = \sigma^{i+j}(a)$. It is symmetric: let $b = \sigma^i(a)$ and let $\ell$ be the length of the cycle through $a$. Pick $m$ with $m \ell \ge i$. Then $\sigma^{m\ell - i}(b) = \sigma^{m\ell}(a) = a$. So $\approx$ is an equivalence relation, and the class of $a$ is the set $\{a, \sigma(a), \dots, \sigma^{\ell-1}(a)\}$ of its cycle. By @thm:equivalence-partition these sets form a partition of $A$. The rule for $\sigma$ on a cycle is the definition of the cycle.

2. The cycle through $a$ depends only on $\sigma$ and $a$. The cycle through another element $b$ of the same class is $(b \; \sigma(b) \; \cdots)$, a rotation of the cycle through $a$. So the set of cycles, each up to rotation, is fixed by $\sigma$.

3. Given the blocks with their cyclic orders, let $\sigma(a)$ be the element that follows $a$ in its block, with the first element after the last. The map that sends $a$ to the element before it is an inverse, so $\sigma$ is a permutation, and its cycles are the given blocks in the given orders. Any permutation with these cycles maps each $a$ to the element after it, by part 1, so it is this $\sigma$.
:::

::: lean thm:cycle-decomposition-unique
:::

A permutation is fixed by its cycles, so we may also write a permutation by its cycles. The word $3\,1\,2$ and the cycles $(1\,3\,2)$ name the same permutation of $[3]$. Cycles make some facts easy to read. The inverse of $\sigma$ runs each cycle backwards, so $\sigma^{-1} = (1\,3\,4)(2\,7)(5\,8)(6)$ for the $\sigma$ of @fig:ptn-cycles. The power $\sigma^m$ is the identity exactly when $m$ is a multiple of each cycle length; for our $\sigma$ the least such $m$ is 6.

The lengths of the cycles of $\sigma$ add up to $n$. Listed in decreasing order, they form an integer partition of $n$ (@def:integer-partition), the cycle type of $\sigma$. The $\sigma$ of @fig:ptn-cycles has the cycle type $3 + 2 + 2 + 1$.

## Stirling numbers of the first kind

::: definition def:stirling-first (Stirling numbers of the first kind)
Let $n, k \ge 0$ be integers. The **Stirling number of the first kind** $c(n, k)$ is the number of permutations of $[n]$ with exactly $k$ cycles.
:::

::: lean def:stirling-first
:::

The empty permutation of $[0]$ has no cycles, so $c(0, 0) = 1$, and $c(n, 0) = 0$ for $n \ge 1$. The identity is the only permutation with $n$ cycles, so $c(n, n) = 1$. Each permutation has some number of cycles, so the sum rule and @thm:count-permutations give
$$ \sum_{k=0}^{n} c(n, k) = n! . $$
Other books call $c(n, k)$ the unsigned Stirling number of the first kind, and they write $(-1)^{n-k} c(n, k)$ for the signed one. We use only the unsigned numbers.

::: theorem thm:stirling-first-recurrence (The recurrence for $c(n, k)$)
For all integers $n, k \ge 1$,
$$ c(n, k) = (n - 1) \, c(n - 1, k) + c(n - 1, k - 1) . $$ {#eq:ptn-first-rule}
:::

::: proof
Sort the permutations of $[n]$ with $k$ cycles by the cycle that contains $n$.

If $n$ is a fixed point, remove the cycle $(n)$. What remains is a permutation of $[n - 1]$ with $k - 1$ cycles, and each such permutation arises once. This gives $c(n - 1, k - 1)$ permutations.

If $n$ lies on a cycle of length at least 2, remove $n$ from its cycle: the element before $n$ now goes to the element after $n$. The result $\tau$ is a permutation of $[n - 1]$ with $k$ cycles. Conversely, from such a $\tau$ we get a permutation of this kind by putting $n$ into a cycle right after some $i \in [n - 1]$, that is, by setting $\sigma(i) = n$ and $\sigma(n) = \tau(i)$. The $n - 1$ choices of $i$ give $n - 1$ different permutations. Each $\sigma$ of this kind arises exactly once, from its own $\tau$ with $i$ the element before $n$. This gives $(n - 1) \, c(n - 1, k)$ permutations, and the sum rule adds the two cases.
:::

::: lean thm:stirling-first-recurrence
:::

The rule differs from @eq:ptn-second-rule in one place: the weight is the row number $n - 1$, not the column number $k$. The rows $n \le 7$ are:

| $n$ | $c(n, 1)$ | $c(n, 2)$ | $c(n, 3)$ | $c(n, 4)$ | $c(n, 5)$ | $c(n, 6)$ | $c(n, 7)$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | | | | | | |
| 2 | 1 | 1 | | | | | |
| 3 | 2 | 3 | 1 | | | | |
| 4 | 6 | 11 | 6 | 1 | | | |
| 5 | 24 | 50 | 35 | 10 | 1 | | |
| 6 | 120 | 274 | 225 | 85 | 15 | 1 | |
| 7 | 720 | 1764 | 1624 | 735 | 175 | 21 | 1 |

The first column is $(n - 1)!$, the number of permutations with one cycle (@exr:ptn-one-cycle).

## The rising factorial

::: definition def:rising-factorial (Rising factorial)
For a number $x$ and an integer $n \ge 0$, the **rising factorial** is $x^{\overline{n}} = x (x + 1) \cdots (x + n - 1)$, the product of $n$ factors that start at $x$ and go up by 1, with $x^{\overline{0}} = 1$.
:::

::: lean def:rising-factorial
:::

::: proposition prop:ptn-rising-expansion (The rising factorial and the cycles)
For each integer $n \ge 0$,
$$ x^{\overline{n}} = \sum_{k=0}^{n} c(n, k) \, x^k . $$ {#eq:ptn-rising}
:::

::: proof
Use induction on $n$. For $n = 0$ both sides are 1. Let $n \ge 1$ and assume the formula for $n - 1$. Then
$$ x^{\overline{n}} = x^{\overline{n-1}} \, (x + n - 1) = \sum_{k} c(n - 1, k) \, x^{k+1} + (n - 1) \sum_{k} c(n - 1, k) \, x^k . $$
The coefficient of $x^k$ on the right is $c(n - 1, k - 1) + (n - 1) \, c(n - 1, k)$, which is $c(n, k)$ by @eq:ptn-first-rule for $k \ge 1$. For $k = 0$ it is $(n - 1) \, c(n - 1, 0) = 0 = c(n, 0)$.
:::

::: lean prop:ptn-rising-expansion
:::

For example, $x (x + 1) (x + 2) = x^3 + 3x^2 + 2x$ gives row 3 of the table. With $x = 1$, @eq:ptn-rising gives the sum $\sum_k c(n, k) = n!$ again.

::: remark rem:ptn-two-kinds (The two kinds together)
Replace $x$ by $-x$ in @eq:ptn-rising. Since $(-x)^{\overline{n}} = (-1)^n x^{\underline{n}}$, we get $x^{\underline{n}} = \sum_k (-1)^{n-k} c(n, k) \, x^k$. So the signed numbers of the first kind turn falling factorials into powers, and by @prop:powers-by-falling-factorials the numbers of the second kind turn powers into falling factorials. The two triangles, as matrices, are inverse to each other: $\sum_k S(n, k) \, (-1)^{k-m} c(k, m)$ is 1 for $m = n$ and 0 otherwise.
:::

::: check chk:ptn-cycles
1. Write the permutation $3\,1\,2\,5\,4$ of $[5]$ in cycles, in the standard form.
2. Use row 4 of the table to compute $c(5, 2)$.
3. Expand $x^{\overline{4}}$ and compare with row 4 of the table.
:::
