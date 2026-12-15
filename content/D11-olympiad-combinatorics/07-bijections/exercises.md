---
title: Exercises
---

::: exercise exr:bij-compositions-k {level=1}
(a) How many compositions does 7 have into 3 parts? Which composition of 7 has its bars after the second and the sixth dot, in the picture of @ex:bij-compositions? (b) Show that the compositions of $n$ into $k$ parts, each at least 2, number $\binom{n - k - 1}{k - 1}$. Take 1 away from each part.
:::

::: exercise exr:bij-ones-twos {level=1}
Let $f_n$ be the number of compositions of $n$ into odd parts, and $g_n$ the number of compositions of $n$ into parts 1 and 2, with $g_0 = 1$. (a) Replace each odd part $2j + 1$ by a part 1 followed by $j$ parts 2. Show that this gives a bijection from the compositions of $n$ into odd parts to the compositions of $n$ into 1s and 2s that start with 1, and so $f_n = g_{n-1}$ for $n \ge 1$. (b) Show that $g_n = g_{n-1} + g_{n-2}$ for $n \ge 2$, so the $g_n$ are the Fibonacci numbers $1, 1, 2, 3, 5, 8, \dots$ Check $f_5 = 5$ by a list.
:::

::: exercise exr:bij-catalan-read {level=1}
Use the maps of @sec:bij-catalan for the Dyck word $UDUUDD$. Find its binary tree, its bracketing of $abcd$, and its triangulation of the pentagon with the corners $0, 1, 2, 3, 4$. Find its column in @fig:bij-catalan-family.
:::

::: exercise exr:bij-cycle-small {level=1}
Find the good starts of $1, 1, -1, 0, 1, -1, 1$ around a circle. Draw the walk of the partial sums, as in @fig:bij-cycle-lemma, and check that the number of good starts is the sum.
:::

::: exercise exr:bij-glaisher-small {level=1}
Use the map $g$ of @thm:bij-glaisher with $k = 2$. (a) Find $g(7 + 3 + 3 + 1 + 1 + 1 + 1)$. (b) Find the partition $\lambda$ into odd parts with $g(\lambda) = 8 + 4 + 3 + 2$.
:::

::: exercise exr:bij-franklin-eight {level=1}
List the partitions of 8 into distinct parts. Pair them by Franklin's move, and check that $e(8) = o(8)$, as @thm:bij-pentagonal says.
:::

::: exercise exr:bij-rotation-three {level=1}
Take $p = 3$ in the proof of @prop:bij-imo1995. (a) Find the orbits of $\{1, 2, 5\}$ and of $\{3, 4, 6\}$, with the sums modulo 3. (b) List the 8 subsets of $\{1, \dots, 6\}$ with 3 elements and a sum divisible by 3.
:::

::: exercise exr:bij-imo1989-small {level=1}
Take $n = 2$ in @prop:bij-imo1989, with the partners $1, 3$ and $2, 4$. List the 8 permutations of $\{1, 2, 3, 4\}$ without P, and find the image of each under the map $f$ of the proof. Check that the 8 images are different and that each has exactly one pair of partners next to each other.
:::

::: exercise exr:bij-ballot {level=2}
In an election, candidate A gets $a$ votes and candidate B gets $b$ votes, with $a > b$. The votes are counted one at a time, in a random order. (a) Use @prop:bij-good-words to show that A is strictly ahead during the whole count with the probability $(a - b)/(a + b)$. (b) List the orders for $a = 3$ and $b = 2$, and check the value $1/5$. (c) Compare the proof with the proof of @thm:ballot by reflection.
:::

::: exercise exr:bij-ternary {level=2}
A ternary tree is a leaf, or an inner node with a left, a middle and a right subtree, each a ternary tree. (a) Show that a ternary tree with $n$ inner nodes has $2n + 1$ leaves. (b) Read the tree in preorder: the root, then the left, the middle and the right subtree. Write $1$ for a leaf and $-2$ for an inner node, and then reverse the word. Show that this is a bijection from the ternary trees with $n$ inner nodes to the words with $2n + 1$ letters $1$ and $n$ letters $-2$ whose partial sums are all positive. (c) Use @thm:bij-cycle-lemma to show that there are $\frac{1}{2n + 1} \binom{3n}{n}$ such trees. Check $n = 1$ and $n = 2$ by drawing the trees.
:::

::: exercise exr:bij-handshakes {level=2}
Around a round table sit $2n$ people, numbered $1, \dots, 2n$ in order. They shake hands in $n$ pairs at the same moment, and no two arms cross. Go around the table from person 1, and write $U$ for a person whose partner comes later and $D$ for a person whose partner comes earlier. Show that this gives a bijection to the Dyck words of length $2n$, so the number of ways is $C_n$. Draw the 5 ways for $n = 3$.
:::

::: exercise exr:bij-staircase {level=2}
(a) Let $k \ge 1$. Show that the partitions of $n$ into $k$ distinct parts are as many as the partitions of $n - \binom{k}{2}$ into exactly $k$ parts. Take $k - 1, k - 2, \dots, 1, 0$ cells away from the rows of the diagram. (b) Check this for $n = 10$ and $k = 3$ by two lists.
:::

::: exercise exr:bij-surjection-zero {level=2}
Let $m, n \ge 1$. Let $X$ be the set of pairs $(S, h)$, where $S \subseteq [n]$ and $h$ is a map from $[m]$ to $[n] \setminus S$, with the sign $(-1)^{\lvert S \rvert}$. (a) Show that the sum of the signs is $\sum_{k=0}^{n} (-1)^k \binom{n}{k} (n - k)^m$. (b) Let $\varphi$ put the least element of $[n]$ that is not a value of $h$ into $S$, or take it out of $S$. Show that $\varphi$ is a sign-reversing involution, and find its fixed points. (c) Deduce that the sum is 0 for $m < n$ and $n!$ for $m = n$.
:::

::: exercise exr:bij-subset-sums-p {level=2}
Let $p$ be an odd prime. Show that the number of subsets of $\{1, 2, \dots, p\}$, of any size, whose sum is divisible by $p$ is $(2^p - 2)/p + 2$. Use the shift that adds 1 to each element, with $p + 1$ read as 1. Check the values 4 and 8 for $p = 3$ and $p = 5$ by lists.
:::

::: exercise exr:bij-binary-partitions {level=2}
Let $b(n)$ be the number of partitions of $n$ into powers of 2, with $b(0) = 1$. (a) Show that $b(2m + 1) = b(2m)$ for $m \ge 0$. Use a part 1. (b) Show that $b(2m) = b(2m - 1) + b(m)$ for $m \ge 1$. Split by whether there is a part 1, and halve the parts when there is none. (c) Compute $b(n)$ for $n \le 10$, and list the 6 partitions of 6.
:::

::: exercise exr:bij-compute {level=2 compute=true}
Write a program that checks the counts of this chapter by brute force. (a) For the lamps of @prop:bij-lamps, compute $N$ and $M$ for $n = 2, 3$ and $k = n, n + 2, n + 4$, and check $N = 2^{k - n} M$. (b) For @prop:bij-imo1995, count the good subsets for $p = 3, 5, 7$. (c) Count the Dyck words of length $2n$ for $n \le 10$, and compare with $\binom{2n}{n}/(n + 1)$.
:::

::: exercise exr:bij-chung-feller {level=3}
A word with $n$ letters $U$ and $n$ letters $D$ is a path from height 0 to height 0. A step is below the axis when it goes below height 0 at either end. Show that for each $j = 0, 1, \dots, n$, exactly $C_n$ of the $\binom{2n}{n}$ words have $2j$ steps below the axis.
:::

::: exercise exr:bij-imo2002 {level=3}
Let $n \ge 1$, and let $S$ be the set of points $(h, k)$ with integers $h, k \ge 0$ and $h + k < n$. Each point of $S$ is red or blue, so that if $(h, k)$ is red and $h' \le h$, $k' \le k$, then $(h', k')$ is red. A type 1 set is a set of $n$ blue points with different first members, and a type 2 set is a set of $n$ blue points with different second members. Show that there are as many type 1 sets as type 2 sets [@imo2002].
:::

::: exercise exr:bij-even-derangements {level=3}
Let $d_n$ be the number of even derangements of $[n]$ minus the number of odd ones. (a) Follow the sign of a permutation through the proof of @prop:bij-derangement-recurrence, and show that $d_n = -(n - 1)(d_{n-1} + d_{n-2})$ for $n \ge 2$, with $d_0 = 1$ and $d_1 = 0$. (b) Deduce that $d_n = (-1)^{n-1} (n - 1)$ for $n \ge 1$. (c) Check $n = 4$ with the 9 derangements of $[4]$.
:::

::: exercise exr:bij-imo1989-bonferroni {level=3}
This exercise gives a second proof of @prop:bij-imo1989. Let $A_i$ be the set of permutations of $\{1, \dots, 2n\}$ in which $i$ and $i + n$ are next to each other. (a) Show that $\lvert \bigcup_i A_i \rvert \ge \sum_i \lvert A_i \rvert - \sum_{i < j} \lvert A_i \cap A_j \rvert$. Count how often a permutation in exactly $t$ of the sets is counted on the right. (b) Compute $\lvert A_i \rvert$ and $\lvert A_i \cap A_j \rvert$, and show that more than half of the $(2n)!$ permutations have P.
:::

::: exercise exr:bij-k-subsets-shift {level=3}
Let $n \ge 2$ and $1 \le k < n$, with $\gcd(k, n) = 1$. (a) Show that for each $r$, exactly $\binom{n}{k}/n$ of the $k$-element subsets of $\{0, 1, \dots, n - 1\}$ have a sum that leaves the remainder $r$ modulo $n$. Use the shift that adds 1 modulo $n$ to every element. (b) Show by the list of the 2-element subsets of $\{0, 1, 2, 3\}$ that the condition $\gcd(k, n) = 1$ cannot be dropped.
:::

::: exercise exr:bij-lamps-count {level=3}
Let $M$ be the number of sequences of $k$ switches of lamps $1, \dots, n$ in which each lamp is switched an odd number of times, as in @prop:bij-lamps. Show that
$$ M = \frac{1}{2^n} \sum_{j=0}^{n} (-1)^j \binom{n}{j} (n - 2j)^k . $$
Check the values $M = 8$ for $n = 2$, $k = 4$ and $M = 60$ for $n = 3$, $k = 5$.
:::

::: exercise exr:bij-hook {level=4 source=frame1954}
A partition $\lambda$ of $n$ has a diagram of $n$ cells. A standard filling writes the numbers $1, \dots, n$ in the cells, one in each, so that they increase along each row to the right and down each column. The hook of a cell is the cell, the cells to its right in its row and the cells below it in its column, and $h(c)$ is its number of cells. Prove that the number of standard fillings is $n! / \prod_c h(c)$. Check that the shape $n + n$, with two rows of $n$ cells, gives $C_n$.
:::

## Talk about it

- In this chapter a bijection proved an identity that a recurrence or a generating function had proved before. Discuss with a friend what the bijection gives that the other proof does not. Use the Catalan numbers and the pentagonal theorem as examples.
- Teach @thm:bij-cycle-lemma to a friend with a walk drawn on squared paper, as in @fig:bij-cycle-lemma. Let your friend find the good starts by eye before you give the proof.
- A small project: extend the program `examples/D11/catalan` with a map from Dyck words to the handshakes of @exr:bij-handshakes, and check it on all words with $n \le 8$. Then add Franklin's move, and check @thm:bij-pentagonal for $n \le 50$.
