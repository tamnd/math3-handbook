---
title: Exercises
---

::: exercise exr:dyp-lcs-hand {level=1}
Fill the table $c(i, j)$ of @thm:dyp-lcs for $x = \text{STONE}$ and $y = \text{LONGEST}$. Walk back from the corner to find a longest common subsequence. Is it unique?
:::

::: exercise exr:dyp-knapsack-hand {level=1}
Fill the table of @thm:dyp-knapsack for the capacity 7 and the items $(3, 4)$, $(4, 5)$, $(2, 3)$, $(1, 1)$, written as (weight, value). Find a best set by the walk back of @alg:dyp-knapsack.
:::

::: exercise exr:dyp-edit-hand {level=1}
Compute $d(\text{intention}, \text{execution})$ by @alg:dyp-edit-distance, and write an optimal alignment.
:::

::: exercise exr:dyp-stairs {level=2}
A child climbs a stair of $n$ steps, one or two steps at a time. Show that the number of ways is the Fibonacci number $F_{n+1}$. How many ways are there if the child may also take three steps at a time? Give the table for $n \le 10$.
:::

::: exercise exr:dyp-rod-cutting {level=2}
A rod of length $n$ can be cut into pieces of integer lengths, and a piece of length $i$ sells for $p_i$. Write a recurrence for the best revenue $r_n$, and show that it takes $O(n^2)$ steps. Compute $r_1, \dots, r_8$ for the prices $1, 5, 8, 9, 10, 17, 17, 20$.
:::

::: exercise exr:dyp-palindrome {level=2}
A palindrome reads the same from both ends. Give a dynamic program over the intervals $x_i \cdots x_j$ that finds a longest subsequence of $x$ that is a palindrome in $O(n^2)$ steps. Apply it to "character". Show that the answer equals $\operatorname{lcs}(x, x^R)$, where $x^R$ is $x$ reversed.
:::

::: exercise exr:dyp-coin-change {level=2}
For coins of the values $c_1, \dots, c_k$, each in any number, let $N(W)$ be the fewest coins that pay $W$ exactly. Give a recurrence for $N(W)$ that takes $O(kW)$ steps. Compute $N(6)$ for the coins $1, 3, 4$ of @sec:grd-failures. Also count the ways to pay $W$, where the order of the coins does not matter.
:::

::: exercise exr:dyp-path-independent {level=2}
1. Find the largest size of an independent set of a path of $n$ vertices.
2. The vertices $1, \dots, n$ of a path have weights $w_i \ge 0$. Show that the largest weight $M_j$ of an independent set among $1, \dots, j$ satisfies $M_j = \max(M_{j-1}, w_j + M_{j-2})$.
3. Show by an example that the set of the vertices with odd numbers, or with even numbers, need not be optimal.
4. Extend @prop:dyp-tree-independent to find a least vertex cover of a tree.
:::

::: exercise exr:dyp-longest-path {level=2}
In the cycle $a, b, c, d$ of four vertices, find a longest simple path from $a$ to $b$ and from $a$ to $d$. Show that a part of a longest simple path need not be a longest simple path, and that two longest simple paths need not join into a simple path. What does this mean for a table indexed by the end vertices, as in @prop:dyp-optimality?
:::

::: exercise exr:dyp-bst-weights {level=3}
In the problem of Knuth, the searches that fail have weights too. Give a binary search tree on the keys $i, \dots, j$ its $j - i + 2$ empty places as leaves, numbered $i - 1, \dots, j$, where leaf $t$ stands for the values between the keys $t$ and $t + 1$. A failed search for such a value makes $\operatorname{depth}(\text{leaf } t) - 1$ comparisons. With weights $q_{i-1}, \dots, q_j \ge 0$ for the leaves, let the cost be $\sum_k p_k \operatorname{depth}(k) + \sum_t q_t (\operatorname{depth}(\text{leaf } t) - 1)$. Prove the analogue of @thm:dyp-optimal-bst with $w(i, j) = q_{i-1} + p_i + q_i + \dots + p_j + q_j$ and $e(i, i - 1) = 0$.
:::

::: exercise exr:dyp-hirschberg {level=3}
Let $m \ge 2$ and $h = \lfloor m/2 \rfloor$. Let $c^{+}(j) = \operatorname{lcs}(x_{\le h}, y_{\le j})$, and let $c^{-}(j)$ be the lcs of $x_{h+1} \cdots x_m$ and $y_{j+1} \cdots y_n$.

1. Show that $\operatorname{lcs}(x, y) = \max_{0 \le j \le n} \bigl(c^{+}(j) + c^{-}(j)\bigr)$.
2. Show that both rows take $O(mn)$ steps and $O(n)$ space.
3. Recurse on the two halves at the best $j$, and show that the whole time is at most a constant times $mn$, while the space stays $O(m + n)$ [@hirschberg1975].
:::

::: exercise exr:dyp-lis-fast {level=3}
Extend @alg:dyp-lis so that it outputs a longest increasing subsequence, not only its length. Store, for each $a_j$, the index of the entry $T[k - 1]$ at the time when $a_j$ enters $T[k]$. Show that the time stays $O(n \log n)$, and that following these indices back from $T[L]$ gives an increasing subsequence of length $L$.
:::

::: exercise exr:dyp-tsp-table {level=3}
1. Show that the table of @thm:dyp-held-karp has $(n - 1) 2^{n-2}$ states.
2. With 8 bytes per entry, how much memory does it need for $n = 30$?
3. Store the best $i$ for each state, and show how to recover a best tour in $O(n)$ steps.
4. Compare $2^n n^2$ with $(n-1)!$ for $n = 10, 20, 30$.
:::

::: exercise exr:dyp-subset-sum-pseudo {level=3}
1. Show that the subset sum table takes $O(nt)$ steps.
2. For the numbers $a_i = 2^{i-1}$ with $i = 1, \dots, n$ and the target $t = 2^n - 1$, show that the input has $O(n^2)$ bits, while the table has $n 2^n$ entries.
3. Show that subset sum can be solved in polynomial time if all the numbers are at most $n^3$, and if the numbers are written in unary.
4. Explain why the table does not show that subset sum is in P.
:::

::: exercise exr:dyp-bellman-paper {level=4 source=bellman1954}
Bellman's survey [@bellman1954] treats processes in which a sequence of decisions is made, each one changing the state of a system. Find a functional equation that he derives for such a process, and name its state and its decision. Then write @thm:dyp-knapsack in the same form, with the remaining capacity as the state.
:::

::: exercise exr:dyp-wagner-paper {level=4 source=wagner1974}
Wagner and Fischer [@wagner1974] allow a separate cost for each insertion, deletion and change of a letter, and they define a trace between two words. Read how they prove that the cost of a best sequence of edits equals the cost of a best trace. Then extend @thm:dyp-edit-distance to these costs, and state the conditions on the costs that their proof uses.
:::

::: exercise exr:dyp-needleman-paper {level=4 source=needleman1970}
Needleman and Wunsch [@needleman1970] compare two proteins by a matrix of the pairs of their amino acids. Read their method and write it as a recurrence like @thm:dyp-lcs. Show that with the score 1 for a match, 0 for a mismatch and no penalty for a gap, it computes $\operatorname{lcs}(x, y)$.
:::

::: exercise exr:dyp-held-karp-paper {level=4 source=held1962}
Held and Karp [@held1962] and Bellman [@bellman1962] found the table of @thm:dyp-held-karp at about the same time. Read both papers. Write the recurrence in the notation of each, and say what each paper reports about the size of the problems that the table can solve.
:::

::: exercise exr:dyp-knuth-paper {level=4 source=knuth1971}
Knuth [@knuth1971] proves that the roots of optimal trees can be chosen with $\rho(i, j - 1) \le \rho(i, j) \le \rho(i + 1, j)$. Read the proof. Then show that with these bounds, the work for one length $\ell = j - i + 1$ is $\sum_i \bigl(\rho(i + 1, j) - \rho(i, j - 1) + 1\bigr)$, which is $O(n)$ by a telescoping sum, so that the table takes $O(n^2)$ steps.
:::

::: exercise exr:dyp-edit-compute {level=2 compute=true}
Make 1,000 random words over the letters a to z, with lengths from 5 to 12. Compute the edit distance of all pairs with `EditDistance`, and time it. How does the time change when the lengths double? Make a table of how often each distance occurs, and find the pairs at distance 1 or 2.
:::
