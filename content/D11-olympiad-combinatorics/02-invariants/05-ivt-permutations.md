---
title: The parity of a permutation
---

Many processes move objects between places: tiles in a box, cards in a deck, people in a queue. A state is then a [[permutation]], and a move changes the permutation. This section finds an invariant that works for all such processes, the parity of the number of inversions, and uses it to settle the fifteen puzzle.

## Inversions

Write a permutation of $1, 2, \dots, n$ as the list $p_1 p_2 \dots p_n$ of its values. An inversion of $p$ is a pair of places $i < j$ with $p_i > p_j$: two entries that stand in the wrong order. We write $\operatorname{inv}(p)$ for the number of inversions. The identity $1 2 \dots n$ has no inversions, and the reversed list $n \dots 2 1$ has all $\binom{n}{2}$ pairs as inversions.

For example, $p = 3\,6\,1\,5\,2\,4$ has the inversions
$$ (3,1),\ (3,2),\ (6,1),\ (6,5),\ (6,2),\ (6,4),\ (5,2),\ (5,4) , $$
written here as pairs of values, so $\operatorname{inv}(p) = 8$. @fig:ivt-inversions draws $p$ as strings, and each inversion is a crossing of two strings. Inversions are studied for their own sake in D2. Here we need only their parity.

::: figure fig:ivt-inversions {fig=d11-ivt-inversions}
The permutation $3\,6\,1\,5\,2\,4$ as strings. A string joins each number in the top row to its place in the bottom row. Two strings cross exactly when their numbers form an inversion, and there are 8 crossings.
:::

## A swap changes the parity

A swap, or transposition, exchanges two entries of the list and leaves the others in place. The two entries need not be neighbours.

::: theorem thm:ivt-swap-parity (A swap changes the parity of the inversions)
If $q$ is made from the permutation $p$ by swapping two entries, then $\operatorname{inv}(q) - \operatorname{inv}(p)$ is odd.
:::

::: proof
Let the swapped entries stand in the places $i < j$, with values $a = p_i$ and $b = p_j$. A pair of places that contains neither $i$ nor $j$ has the same two values in the same order in $p$ and in $q$. Take a place $k < i$. In both lists the entry $p_k$ stands before both $a$ and $b$, so the two pairs $\{k, i\}$ and $\{k, j\}$ together hold the same number of inversions in $p$ and in $q$. The case $k > j$ is alike. So only two kinds of pairs can change the count.

The pair $\{i, j\}$ itself holds $a, b$ in $p$ and $b, a$ in $q$. It is an inversion in exactly one of the two lists, so it changes the count by $\pm 1$.

Take a place $k$ with $i < k < j$ and value $c = p_k$. In $p$ the pairs $\{i, k\}$ and $\{k, j\}$ compare $a$ before $c$ and $c$ before $b$. In $q$ they compare $b$ before $c$ and $c$ before $a$. If $c$ lies between $a$ and $b$ in size, both pairs are inversions in one list and neither is in the other, so the count changes by $\pm 2$. If $c$ is less than both or greater than both, exactly one of the two pairs is an inversion in each list, and the count does not change.

The total change is $\pm 1$ plus a sum of terms in $\{-2, 0, 2\}$, so it is odd.
:::

::: lean thm:ivt-swap-parity
:::

@fig:ivt-swap shows the count of the proof for one swap.

::: figure fig:ivt-swap {fig=d11-ivt-swap}
Swapping the entries 5 and 1 of $2\,5\,3\,6\,1\,4$ gives $2\,1\,3\,6\,5\,4$, and the count of inversions falls from 7 to 4. The swapped pair loses 1 inversion, the middle entry 3 loses 2, and the middle entry 6 neither loses nor gains.
:::

Two facts follow. Every permutation can be sorted into the identity by swaps, and each swap changes $\operatorname{inv}$ by an odd number. So if $k$ swaps take $p$ to the identity, then $k \equiv \operatorname{inv}(p) \pmod 2$.

::: corollary cor:ivt-swap-count (The number of swaps has a fixed parity)
If a permutation $p$ is written as a product of $k$ swaps in one way and of $l$ swaps in another, then $k \equiv l \equiv \operatorname{inv}(p) \pmod 2$.
:::

::: lean cor:ivt-swap-count
:::

A permutation is even if $\operatorname{inv}(p)$ is even and odd otherwise. The sign of a permutation in linear algebra, $+1$ for even and $-1$ for odd, rests on this corollary. In terms of the [[cycle-decomposition|cycle decomposition]], a cycle of length $m$ is a product of $m - 1$ swaps, so a permutation of $n$ items with $c$ cycles, fixed points included, is a product of $n - c$ swaps.

## The fifteen puzzle

Number the cells of the four by four box from 1 to 16, row by row from the top left, and call the empty cell the blank. Read a position as a list of 16 entries, the tiles in the order of the cells, with the blank as the entry 16. The solved position is the identity $1\,2 \dots 16$, with the blank in the bottom-right corner.

A move slides a tile into the blank. In the list, it swaps the entry 16 with the entry of a neighbouring cell. That is one swap, so by @thm:ivt-swap-parity every move changes the parity of $\operatorname{inv}$. At the same time the blank moves one cell up, down, left or right. Let $d$ be the number of rows plus the number of columns between the blank and the bottom-right corner. Each move changes $d$ by exactly 1, so it changes the parity of $d$ too.

::: theorem thm:ivt-fifteen (The fifteen puzzle)
For a position of the fifteen puzzle, let $\operatorname{inv}$ be the number of inversions of its list and $d$ the distance of the blank from the bottom-right corner, as above. The parity of $\operatorname{inv} + d$ is an invariant. A position with $\operatorname{inv} + d$ odd cannot be solved.
:::

::: proof
A move changes $\operatorname{inv}$ by an odd number and $d$ by $\pm 1$, so it changes $\operatorname{inv} + d$ by an even number. The solved position has $\operatorname{inv} = 0$ and $d = 0$. By the invariant test, @prop:ivt-unreachable, a position with $\operatorname{inv} + d$ odd cannot reach it.
:::

The position of 1880, on the right of @fig:ivt-opening, has the tiles 14 and 15 swapped and the blank in its corner. Its list has one inversion, the pair $(15, 14)$, and $d = 0$, so $\operatorname{inv} + d = 1$ is odd. No sequence of moves solves it.

The theorem is the first half of the paper of W. W. Johnson and W. E. Story from 1879 [@johnson1879]. The second half shows that every position with $\operatorname{inv} + d$ even can be solved. So the invariant splits the $16!$ positions into two classes of equal size, and inside each class every position reaches every other. Section 6 proves such a statement for the smaller 8-puzzle by a computer search, and @exr:ivt-fifteen-solvable asks for the proof for the fifteen puzzle.

::: check chk:ivt-permutations
1. Count the inversions of $2\,4\,1\,3$ and of $4\,3\,2\,1$.
2. A fifteen puzzle shows the tiles in the order 15, 14, $\dots$, 1, row by row, with the blank in the bottom-right corner. Can it be solved?
3. Write the permutation $2\,3\,1$ as a product of swaps. How many swaps do you need, and what is the parity of its inversions?
:::
