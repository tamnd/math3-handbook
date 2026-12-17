---
title: Solutions
---

## Check yourself

::: answer chk:dyp-subproblems
1. `FibNaive` makes $2F_{11} - 1 = 177$ calls for $n = 10$. `FibTable` makes 10 additions, one in each turn of its loop.
2. With $T_0$, $T_1$ and $T_2$ given, the vertices are $T_0, \dots, T_5$. Each of $T_3$, $T_4$ and $T_5$ has three arcs, so there are 9 arcs.
3. The subproblems are the $\binom{m}{i}$ with $m \le n$ and $i \le k$. There are $O(nk)$ of them, each found by one addition, so the table takes $O(nk)$ steps. This is Pascal's triangle, cut at the column $k$.
:::

::: answer chk:dyp-intervals
1. The requests are already in order of finish time. Then $p = (0, 0, 1, 2)$ and the table is $M = (0, 2, 5, 5, 10)$. The walk back takes 4, goes to $p(4) = 2$, takes 2 and stops. The best set is $\{[2, 5), [6, 9)\}$, of value 10.
2. The proof needs that the requests before $j$ that fit with $j$ form a prefix $1, \dots, p(j)$. This holds when the finish times increase. With an order by start time, the requests that end by $s_j$ need not form a prefix.
3. It gives a largest set, but not always the same one. For $[0, 2)$, $[1, 3)$, $[3, 4)$ the greedy rule takes $[0, 2)$ and $[3, 4)$. The walk back takes $[3, 4)$, and then $[1, 3)$, since $1 + M[0] \ge M[1]$.
:::

::: answer chk:dyp-sequences
1. $\ell = (1, 2, 1, 3, 2, 3)$. The table $T$ is $[2]$, $[2, 7]$, $[1, 7]$, $[1, 7, 8]$, $[1, 2, 8]$, $[1, 2, 8]$. So $L = 3$, for example $2, 7, 8$.
2. $\operatorname{lcs}(\text{ABCB}, \text{BACB}) = 3$, with the last column $0, 1, 2, 2, 3$. ACB is a longest common subsequence, and so is BCB.
3. $d(\text{cat}, \text{act}) = 2$. The alignment of c, a, t over a, c, t costs 2. One change is not enough, since the words have the same length and differ in two places.
:::

::: answer chk:dyp-knapsack
1. The rows are $0, 0, 0, 0, 0, 0$; then $0, 0, 3, 3, 3, 3$; then $0, 0, 3, 4, 4, 7$; then $0, 0, 3, 4, 5, 7$. The best value is 7, with the first two items.
2. Upwards, the entry $s - a_i$ may already hold the new row, so an item can be used twice. With $a_1 = 2$, the loop sets $s = 2$ and then $s = 4$ from $s = 2$, so it reports the sum 4.
3. No. The input $n$ has about $\log_2 n$ bits, and the table takes $n$ steps, which is exponential in that length. The table is pseudo-polynomial.
:::

::: answer chk:dyp-chains
1. The best order is $(A_1 A_2)(A_3 A_4)$, with the cost $150 + 180 + 75 = 405$.
2. $C_5 = 42$.
3. The root 3, with key 1 or key 2 below it and the other key below that, costs $0.6 + 2 \cdot 0.2 + 3 \cdot 0.2 = 1.6$. The balanced tree costs $0.2 + 2 \cdot 0.8 = 1.8$.
:::

::: answer chk:dyp-trees-subsets
1. From the far end, the pairs $\operatorname{in}/\operatorname{out}$ are $1/0$, $1/1$, $2/1$, $2/2$, $3/2$. The answer is 3.
2. $(n - 1) 2^{n-2}$: each of the $n - 1$ cities $j$ lies in $2^{n-2}$ sets $S$.
3. The next arc of the path starts at the last city, so its length depends on $j$. Two paths through the same set that end at different cities extend in different ways.
:::

::: answer chk:dyp-shortest-paths
1. For $k = 0$ only $d_0(s) = 0$ is finite. Each round adds one vertex: $d_k(a) = 1$ for $k \ge 1$, $d_k(b) = 2$ for $k \ge 2$, and $d_3(c) = 3$.
2. In the step that removes a cycle from the walk $P_1 Q P_3$. A negative cycle would make the walk lighter than any path through the same ends.
:::

## Exercises

::: solution exr:dyp-lcs-hand
The last row of the table is $0, 0, 1, 2, 2, 3, 3, 3$, so $\operatorname{lcs} = 3$. The walk back finds ONE, and it is the only common subsequence of length 3.
:::

::: solution exr:dyp-knapsack-hand
The last row is $0, 1, 3, 4, 5, 7, 8, 9$, so the best value is 9. The walk back skips items 4 and 3, and takes items 2 and 1. The set $\{2, 3, 4\}$ is also best.
:::

::: solution exr:dyp-edit-hand
The distance is 5. One optimal alignment is inte-ntion over -execution, with a deletion, three substitutions and an insertion.
:::

::: solution exr:dyp-stairs
The last move is one step or two, so the number $s_n$ of ways satisfies $s_n = s_{n-1} + s_{n-2}$ with $s_1 = 1$ and $s_2 = 2$. This is the recurrence of $F_{n+1}$ with the same start. With moves of three steps, $t_n = t_{n-1} + t_{n-2} + t_{n-3}$ with $t_0 = 1$, and $t_0, \dots, t_{10}$ are $1, 1, 2, 4, 7, 13, 24, 44, 81, 149, 274$.
:::

::: solution exr:dyp-rod-cutting
The first piece has some length $i$, and the rest is a rod of length $n - i$. So $r_n = \max_{1 \le i \le n} (p_i + r_{n-i})$ with $r_0 = 0$, and the table takes $\sum_n n = O(n^2)$ steps. The values are $1, 5, 8, 10, 13, 17, 18, 22$. So $r_8 = 22$, from the pieces 2 and 6.
:::

::: solution exr:dyp-palindrome
Let $P(i, j)$ be the answer for $x_i \cdots x_j$. Then $P(i, i) = 1$, $P(i, i - 1) = 0$, and $P(i, j) = P(i + 1, j - 1) + 2$ if $x_i = x_j$, else $\max(P(i + 1, j), P(i, j - 1))$. The proof is that of @thm:dyp-lcs. There are $O(n^2)$ intervals. For "character" the answer is 5, from "carac". A palindromic subsequence of $x$ is also a subsequence of $x^R$, so the answer is at most $\operatorname{lcs}(x, x^R)$. Conversely, let $z$ of length $L$ be common, at the positions $i_1 < \dots < i_L$ in $x$ and, read in $x^R$, at the positions $j_1 > \dots > j_L$ of $x$. Let $k$ be the last index with $i_k \le j_k$, or 0. Then $z_1 \cdots z_k z_k \cdots z_1$ at the positions $i_1, \dots, i_k, j_k, \dots, j_1$ is a palindrome of length $2k$, or $2k - 1$ if $i_k = j_k$. Also $z_L \cdots z_{k+1} z_{k+1} \cdots z_L$ at the positions $j_L, \dots, j_{k+1}, i_{k+1}, \dots, i_L$ is one of length $2(L - k)$. One of the two has length at least $L$.
:::

::: solution exr:dyp-coin-change
$N(0) = 0$ and $N(W) = 1 + \min\{N(W - c_i) : c_i \le W\}$, since the last coin is one of the values. There are $W$ entries with $k$ terms each. For the coins $1, 3, 4$, $N(0), \dots, N(6)$ are $0, 1, 2, 1, 1, 2, 2$, so $N(6) = 2$, from $3 + 3$. To count the ways without order, take the coins one value at a time: for each $c_i$ and each $w \ge c_i$ in increasing order, add the count at $w - c_i$ to the count at $w$. For the coins $1, 3, 4$ and $W = 6$ there are 4 ways.
:::

::: solution exr:dyp-path-independent
1. $\lceil n/2 \rceil$, by the odd vertices. Each edge $\{2i - 1, 2i\}$ holds at most one vertex of the set.
2. A best set among $1, \dots, j$ either avoids $j$, or contains $j$, avoids $j - 1$, and is best among $1, \dots, j - 2$ for the rest.
3. For the weights $3, 1, 1, 3$ the odd vertices weigh 4 and the even ones weigh 4, but $\{1, 4\}$ weighs 6.
4. Keep $\operatorname{in}(v)$ and $\operatorname{out}(v)$ for covers of $T_v$ that contain $v$ or not. Then $\operatorname{in}(v) = 1 + \sum \min(\operatorname{in}(u), \operatorname{out}(u))$ and $\operatorname{out}(v) = \sum \operatorname{in}(u)$, since each edge to a child must be covered by the child.
:::

::: solution exr:dyp-longest-path
The longest simple path from $a$ to $b$ is $a, d, c, b$, and from $a$ to $d$ it is $a, b, c, d$. The part $a, d$ of the first path is not the longest from $a$ to $d$. A longest path from $d$ to $b$ is $d, c, b$ or $d, a, b$. Each shares a vertex other than $d$ with $a, b, c, d$, so they do not join into a simple path. So a table indexed by the two ends cannot combine its entries: the best part depends on the vertices used outside it.
:::

::: solution exr:dyp-bst-weights
In a tree with root $r$, the left subtree holds the keys $i, \dots, r - 1$ and the leaves $i - 1, \dots, r - 1$, and the right subtree the keys $r + 1, \dots, j$ and the leaves $r, \dots, j$. Each key and each leaf of a subtree is one level deeper in the whole tree. So the cost is $p_r$ plus the costs of the subtrees plus the weights of all their keys and leaves, which is $w(i, j)$ plus the costs of the subtrees. The empty tree on $i, \dots, i - 1$ is the leaf $i - 1$ at depth 1, of cost 0. The rest of the proof is that of @thm:dyp-optimal-bst.
:::

::: solution exr:dyp-hirschberg
1. Split a common subsequence $z$ after the terms that come from $x_{\le h}$, and let $j$ be the position in $y$ of the last of these terms. Then $|z| \le c^{+}(j) + c^{-}(j)$. Conversely, two common subsequences for the halves join into one for $x$ and $y$.
2. The row $c^{+}$ is the last row of the table for $x_{\le h}$ and $y$, computed with two rows. The row $c^{-}$ is the same for the two words read backwards.
3. The halves have the sizes $h \times j$ and $(m - h) \times (n - j)$. Their products $mn$ sum to at most $mn/2$, then $mn/4$ and so on, at each level of the recursion. So the total is at most $2 c\, mn$. The space is that of two rows plus the stack of depth $O(\log m)$ and the output.
:::

::: solution exr:dyp-lis-fast
When $a_j$ enters $T[k]$, store the index of the term in $T[k - 1]$, or none if $k = 1$. This term comes before $a_j$ and is smaller, so the stored indices form an increasing subsequence back from each term. By @prop:dyp-lis-patience the term that $a_j$ points to ends a subsequence of length $k - 1$, so the chain from $T[L]$ has length $L$ by induction. Each step adds $O(1)$ work to the binary search.
:::

::: solution exr:dyp-tsp-table
1. Each of the $n - 1$ cities $j$ lies in $2^{n-2}$ subsets of $\{1, \dots, n-1\}$.
2. For $n = 30$ there are $29 \cdot 2^{28}$ states, so $8 \cdot 29 \cdot 2^{28}$ bytes, which is 58 GiB.
3. With the best $i$ stored at each state, start at the $j$ that gives the minimum for the full set, and step back to $(S \setminus \{j\}, i)$ until $S$ has one city.
4. $2^n n^2$ is about $10^5$, $4 \cdot 10^8$ and $10^{12}$ for $n = 10, 20, 30$. $(n - 1)!$ is about $3.6 \cdot 10^5$, $1.2 \cdot 10^{17}$ and $8.8 \cdot 10^{30}$.
:::

::: solution exr:dyp-subset-sum-pseudo
1. Each of the $n$ items runs once over $t + 1$ entries.
2. The numbers have at most $n$ bits each, so the input has $O(n^2)$ bits, but $t + 1 = 2^n$.
3. If all numbers are at most $n^3$, then $t$ may be cut at $n \cdot n^3$, and the table takes $O(n^5)$ steps. In unary the length of the input is at least $t$, so $O(nt)$ is a polynomial in the length.
4. In P, the time must be a polynomial in the number of bits of the input, and $t$ can be exponential in that number.
:::

::: solution exr:dyp-bellman-paper
The state of the knapsack is the remaining capacity $w$ and the number $i$ of items still to decide. The decision is to take item $i$ or not. The functional equation is $f_i(w) = \max\bigl(f_{i-1}(w), v_i + f_{i-1}(w - w_i)\bigr)$, the maximum over the decisions of the reward of the decision plus the best value from the new state. This is @thm:dyp-knapsack with $f_i(w) = K(i, w)$.
:::

::: solution exr:dyp-wagner-paper
With the costs $\gamma(a \to b)$, $\gamma(a \to -)$ and $\gamma(- \to b)$, the recurrence becomes $d(i, j) = \min\bigl(d(i - 1, j) + \gamma(x_i \to -), d(i, j - 1) + \gamma(- \to y_j), d(i - 1, j - 1) + \gamma(x_i \to y_j)\bigr)$, with $\gamma(a \to a) = 0$. The proof that the best sequence of edits costs as much as the best trace needs conditions on $\gamma$, which the paper states. Without a condition of the kind of the triangle inequality, two edits on one letter could cost less than one direct edit, and a trace could not record them.
:::

::: solution exr:dyp-needleman-paper
With a score $s(a, b)$ for a pair of letters and a penalty $g$ for a gap, the best score satisfies $S(i, j) = \max\bigl(S(i - 1, j - 1) + s(x_i, y_j), S(i - 1, j) - g, S(i, j - 1) - g\bigr)$. With $s(a, a) = 1$, $s(a, b) = 0$ for $a \ne b$ and $g = 0$, a mismatched column scores the same as two gap columns. Then $S(i, j)$ satisfies the recurrence of @thm:dyp-lcs, since a match is worth taking and otherwise one of the last letters can be dropped. So $S(m, n) = \operatorname{lcs}(x, y)$.
:::

::: solution exr:dyp-held-karp-paper
Both papers index the state by a set of cities and the city where the path ends, and both write the recurrence of @thm:dyp-held-karp. Held and Karp place it among other problems of sequencing. The main point of the exercise is to compare the notation and the counts of work with $(n - 1) 2^{n-2}$ states and $O(2^n n^2)$ steps.
:::

::: solution exr:dyp-knuth-paper
For a fixed $\ell$, the root $\rho(i, j)$ lies between $\rho(i, j - 1)$ and $\rho(i + 1, j)$, so step 4 tries $\rho(i + 1, j) - \rho(i, j - 1) + 1$ roots. With $j = i + \ell - 1$, the sum over $i$ telescopes: the term $\rho(i + 1, i + \ell - 1)$ cancels against the term $-\rho(i + 1, i + \ell - 1)$ of the next $i$. What remains is at most $\rho(n - \ell + 2, n) - \rho(1, \ell - 1) + n \le 2n$. Summed over the $n$ values of $\ell$, the work is $O(n^2)$.
:::

::: solution exr:dyp-edit-compute
There are $499{,}500$ pairs, each with a table of about $8.5^2 \approx 72$ entries, so about $3.6 \cdot 10^7$ entries in all. In Go this takes well under a second. When the lengths double, the time grows by about 4, as the table has $mn$ entries. Most pairs of random words have a distance close to the length of the longer word, and pairs at distance 1 or 2 are rare.
:::
