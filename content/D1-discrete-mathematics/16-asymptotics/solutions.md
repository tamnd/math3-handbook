---
title: Solutions
---

## Check yourself

::: answer chk:asy-cost
1. In the best case one comparison, when $x = a_0$. If $x$ is in the list, the worst case is $n$ comparisons, when $x$ occurs only at the last position.
2. It compares 40 with 29 (at position 8), 50 (position 12), 41 (position 10) and 37 (position 9). Then $\mathit{lo} = \mathit{hi} = 10$, and it returns "not found" after 4 rounds.
3. The right part has the length $L - \lfloor L/2 \rfloor - 1 = \lceil L/2 \rceil - 1$, and this is at most $\lfloor L/2 \rfloor$, since $\lceil L/2 \rceil \le \lfloor L/2 \rfloor + 1$.
:::

::: answer chk:asy-big-o
1. $2n^3 + 10 n^2 \le 2n^3 + 10 n^3 = 12 n^3$ for $n \ge 1$, so $C = 12$ and $n_0 = 1$ work. With $C = 5/2$, we need $10 n^2 \le \frac{1}{2} n^3$, which holds for $n \ge 20$.
2. Yes: $2^{n+1} = 2 \cdot 2^n$, so $C = 2$ works. No: $2^{2n} \le C \, 2^n$ would give $2^n \le C$ for all large $n$, which is false.
3. If $c \, |g(n)| \le |f(n)| \le C \, |g(n)|$ for $n \ge n_0$, then $\frac{1}{C} |f(n)| \le |g(n)| \le \frac{1}{c} |f(n)|$ for $n \ge n_0$. So $g(n) = \Theta(f(n))$, and the converse is the same argument with $f$ and $g$ exchanged.
:::

::: answer chk:asy-growth
1. $\log_2 n$, $\sqrt{n}$, $n^2$, $n^{100}$, $(1.01)^n$, $n!$. Part 1 of @prop:growth-hierarchy with $c = 1.01$ puts $n^{100}$ before $(1.01)^n$, although $(1.01)^n$ is smaller for all $n$ from 2 up to about $10^5$.
2. One second is $10^9$ steps. So $n^2 \le 10^9$ gives $n \le 31\,622$, and $2^n \le 10^9$ gives $n \le 29$.
3. For $n = 1$: $0.693 \le 1 \le 1$. For $n = 2$: $1.099 \le 1.5 \le 1.693$. For $n = 3$: $1.386 \le 1.833 \le 2.099$.
:::

::: answer chk:asy-sorting
1. The inversions are the pairs $(3, 1)$, $(3, 2)$ and $(5, 4)$, so $I = 3$. Insertion sort makes $1 + 2 + 1 + 2 = 6$ comparisons, between $I = 3$ and $I + n - 1 = 7$.
2. On the sorted lists, $a_0 \le a_1 \le \dots \le a_{n-1}$, since these are the lists with no inversion. Each pass makes one comparison, so there are $n - 1$ comparisons.
3. The result is $1, 2, 3, 4, 9, 10, 12$. The comparisons are $1 : 2$, $4 : 2$, $4 : 3$, $4 : 10$ and $9 : 10$, so 5 comparisons. Then the first list is used up, and $10, 12$ follow with no comparison.
:::

::: answer chk:asy-master
1. $a = 4 = 2^2$: $\Theta(n^2 \log n)$. $a = 8 > 2^2$: $\Theta(n^{\log_2 8}) = \Theta(n^3)$. $a = 1 < 2^1$: $\Theta(n)$.
2. The deepest levels. The work $c \, n^d r^j$ of level $j$ grows with $j$, so level $k - 1$ does the most work among the inner levels, and the $a^k$ leaves do work of the same order.
3. $T(n) = 9 T(n/3) + c n^2$ has $a = 9 = 3^2 = b^d$, so the running time is $\Theta(n^2 \log n)$.
:::

::: answer chk:asy-dijkstra
1. Finishing $b$ now sets $D(c) = 1 + 4 = 5$. The algorithm finishes $s$ (0), $b$ (1), $a$ (3), $c$ (5), $d$ (7), $t$ (10), in the same order as before. The distances of $c$, $d$ and $t$ drop by 3, and $D(a) = 3$ does not change.
2. Line 4 only looks at edges $uv$ with $v \notin F$. By @thm:dijkstra-correct, the value is correct already, so no smaller value could exist.
3. In the order of the distance from $s$, layer by layer, as breadth-first search does. Within one layer the order depends on how the algorithm breaks ties.
:::

::: answer chk:asy-beyond
1. $6! = 720$ and $2^9 = 512 < 720 \le 1024 = 2^{10}$, so the bound is 10. Merge sort makes up to $6 \cdot 3 - 8 + 1 = 11$ comparisons, one more than the bound. The method of Ford and Johnson needs 10.
2. Merge sort compares the second and the third element, then merges the first element with the sorted pair, with 1 or 2 more comparisons. The tree has height 3 and 6 leaves at depths 2 and 3.
3. It is in P: by @prop:tree-forest-edges, a graph has a cycle exactly when $m > n - c$, and breadth-first search finds the number $c$ of components in $O(n + m)$ steps. So it is also in NP. A certificate is a cycle: check that its vertices are distinct and that consecutive vertices are adjacent.
:::

## Exercises

::: solution exr:asy-order
The order is
$$ (\log_2 n)^{10}, \quad 10^6 n, \quad n \log_2 n, \quad n^{3/2}, \quad \frac{n^2}{\log_2 n}, \quad 2^{n/2}, \quad 3^n, \quad n! . $$
Each quotient of a function by the next tends to 0. First, $(\log_2 n)^{10}/(10^6 n) \to 0$ by part 3 of @prop:growth-hierarchy. Next, $10^6 n / (n \log_2 n) = 10^6 / \log_2 n \to 0$. Both $n \log_2 n / n^{3/2}$ and $n^{3/2} / (n^2 / \log_2 n)$ equal $\log_2 n / \sqrt{n}$, which tends to 0 by the remark after @prop:growth-hierarchy with $\varepsilon = 1/2$. Then $(n^2/\log_2 n) / 2^{n/2} \le n^2 / (\sqrt{2})^n \to 0$ by part 1 with $c = \sqrt{2}$. Next, $2^{n/2} / 3^n = (\sqrt{2}/3)^n \le 2^{-n} \to 0$. Finally, $3^n / n! \to 0$ by part 2. The constant $10^6$ does not change the place of $10^6 n$ (rule 1 of @thm:big-o-rules), although $10^6 n$ is larger than $n \log_2 n$ until $n = 2^{10^6}$.
:::

::: solution exr:asy-constants
1. For $n \ge 1$, $|5n^3 - 2n^2 + 100| \le 5n^3 + 2n^3 + 100 n^3 = 107 n^3$, so $C = 107$ and $n_0 = 1$.
2. For $n \ge 20$, $10 n \le n^2/2$, so $n^2 - 10 n \ge n^2/2$. Take $c = 1/2$ and $n_0 = 20$.
3. Let $4^j \le n < 4^{j+1}$ with $j \ge 3$. Then $\log_2 n < 2j + 2$ and $\sqrt{n} \ge 2^j$. By induction on $j$, $2j + 2 \le 2^j$ for $j \ge 3$: it holds for $j = 3$ ($8 \le 8$), and $2j + 2 \le 2^j$ gives $2(j+1) + 2 \le 2^j + 2 \le 2^{j+1}$. So $\log_2 n \le \sqrt{n}$ for $n \ge 64$. Then $\sqrt{n} + \log_2 n \le 2 \sqrt{n}$, so $C = 2$ and $n_0 = 64$.
4. For $n \ge 1$, $n^5 \le (n + 1)^5 \le (2n)^5 = 32 n^5$. Take $c = 1$, $C = 32$ and $n_0 = 1$.
5. $2^{n+10} = 1024 \cdot 2^n$, so $C = 1024$. If $4^n \le C \, 2^n$ for $n \ge n_0$, then $2^n \le C$ for all these $n$, which is false.
:::

::: solution exr:asy-count-loops
(a) The count is $\sum_{i=1}^{n} \sum_{j=1}^{i} j = \sum_{i=1}^{n} \frac{i(i+1)}{2} = \frac{n(n+1)(n+2)}{6}$, so $\Theta(n^3)$ by @cor:asy-polynomial. The last equality follows by induction on $n$.

(b) After $t$ passes, $m = \lfloor n / 2^t \rfloor$, since halving and rounding down twice is the same as dividing by 4 and rounding down. The loop stops at the first $t$ with $\lfloor n / 2^t \rfloor \le 1$, that is, $n < 2^{t+1}$. For $n \ge 1$ this is $t = \lfloor \log_2 n \rfloor$. So the count is $\lfloor \log_2 n \rfloor = \Theta(\log n)$.

(c) For a fixed $i$, after $t$ passes $j = 2^t$, and the loop stops at the first $t$ with $2^t \ge i$. So the inner count is $\lceil \log_2 i \rceil$, and the total is $\sum_{i=1}^{n} \lceil \log_2 i \rceil$. Each term is at most $\log_2 n + 1$, so the total is at most $n (\log_2 n + 1) = O(n \log n)$. For the lower bound, keep the terms with $i \ge n/2$: there are at least $n/2$ of them, each at least $\log_2 (n/2) = \log_2 n - 1$. So the total is at least $\frac{n}{2} (\log_2 n - 1) \ge \frac{n}{4} \log_2 n$ for $n \ge 4$.
:::

::: solution exr:asy-dijkstra-run
At the start $D(s) = 0$. Finishing $s$ gives $D(a) = 7$, $D(b) = 2$, $D(c) = 6$, all with $P = s$. Finishing $b$ (2) lowers $D(a)$ to $2 + 3 = 5$ with $P(a) = b$; for $c$, $2 + 4 = 6$ is not smaller, so $D(c) = 6$ stays. Finishing $a$ (5) gives $D(d) = 5 + 2 = 7$ with $P(d) = a$. Finishing $c$ (6) leaves $D(d) = 7$, since $6 + 5 = 11$. Last, $d$ is finished with 7.

| vertex | $s$ | $b$ | $a$ | $c$ | $d$ |
| --- | --- | --- | --- | --- | --- |
| $D$ | 0 | 2 | 5 | 6 | 7 |
| $P$ | | $s$ | $b$ | $s$ | $a$ |

The tree of shortest paths has the edges $sb$, $ba$, $sc$ and $ad$.
:::

::: solution exr:asy-big-o-rules
Let $|f_1(n)| \le C_1 |g_1(n)|$ for $n \ge n_1$, and $|f_2(n)| \le C_2 |g_2(n)|$ for $n \ge n_2$. Let $N = \max(n_1, n_2)$.

1. $|a f_1(n)| \le (|a| + 1) C_1 |g_1(n)|$ for $n \ge n_1$. We use $|a| + 1$ and not $|a|$, since the constant must be positive.
2. By the triangle inequality, $|f_1(n) + f_2(n)| \le C_1 |g_1(n)| + C_2 |g_2(n)| \le \max(C_1, C_2) (|g_1(n)| + |g_2(n)|)$ for $n \ge N$. If also $|g_1(n)| \le |g_2(n)|$, the right side is at most $2 \max(C_1, C_2) |g_2(n)|$.
3. $|f_1(n) f_2(n)| \le C_1 C_2 |g_1(n) g_2(n)|$ for $n \ge N$.
4. Let $|g_1(n)| \le C_3 |h(n)|$ for $n \ge n_3$. Then $|f_1(n)| \le C_1 C_3 |h(n)|$ for $n \ge \max(n_1, n_3)$.
5. $\bigl| \sum_{k=1}^{n} u(k) \bigr| \le \sum_{k=1}^{n} |u(k)| \le C \sum_{k=1}^{n} v(k)$ for all $n \ge 1$, and the right side is nonnegative.
:::

::: solution exr:asy-binary-cost
1. If $x < a_0$, then $a_{\mathit{mid}} > x$ in every round, so the round sets $\mathit{hi} = \mathit{mid}$, and the new length is the left part, $\lfloor L/2 \rfloor$. So the lengths are $n, \lfloor n/2 \rfloor, \lfloor n/4 \rfloor, \dots$, and round $t + 1$ takes place exactly when $\lfloor n / 2^t \rfloor \ge 1$, that is, $2^t \le n$. These are the rounds for $t = 0, 1, \dots, \lfloor \log_2 n \rfloor$, so there are $\lfloor \log_2 n \rfloor + 1$ rounds. With @prop:asy-binary-search, $R(n) = \lfloor \log_2 n \rfloor + 1$.
2. If $L = 2^j - 1$ with $j \ge 1$, then $h = \lfloor L/2 \rfloor = 2^{j-1} - 1$, and the right part has the length $L - h - 1 = 2^{j-1} - 1$ as well. A search for a number not in the list never returns early. So the lengths are $2^k - 1, 2^{k-1} - 1, \dots, 1, 0$, and the search takes exactly $k$ rounds.
3. The lengths are $16, 7, 3, 1, 0$, so 4 rounds, one less than for $x < a_0$. For an even length $L$, the right part has the length $L/2 - 1$, one less than the left part, since the middle is chosen to the right of the centre.
:::

::: solution exr:asy-insertion-invariant
Before the first test, $j = i$, the first part is $a_0, \dots, a_{i-1} = b_0, \dots, b_{i-1}$, and the second part is empty. Suppose the invariant holds and the test succeeds, so $j > 0$ and $a_{j-1} = b_{j-1} > x$. Line 4 writes $b_{j-1}$ into position $j$ and lowers $j$ by 1. With the new value $j' = j - 1$, the positions $0, \dots, j' - 1$ are unchanged and hold $b_0, \dots, b_{j'-1}$. The positions $j' + 1, \dots, i$ hold $b_{j'}, b_{j'+1}, \dots, b_{i-1}$, and $b_{j'} > x$ by the test, so the invariant holds again.

The loop stops, since $j$ goes down by 1 in each pass and the test fails for $j = 0$. When it stops, $j = 0$ or $a_{j-1} = b_{j-1} \le x$. In the second case, all of $b_0 \le \dots \le b_{j-1}$ are at most $x$, since the $b$'s are sorted. Line 5 puts $x$ at position $j$, so the list $a_0, \dots, a_i$ becomes $b_0, \dots, b_{j-1}, x, b_j, \dots, b_{i-1}$. It is sorted, since $b_{j-1} \le x < b_j$, and it holds the old elements and $x$.
:::

::: solution exr:asy-merge-proof
The invariant of the loop is: the output consists of $x_0, \dots, x_{i-1}$ and $y_0, \dots, y_{j-1}$, it is sorted, and its last element is at most $x_i$ (if $i < p$) and at most $y_j$ (if $j < q$). It holds at the start, with an empty output. Suppose that $x_i \le y_j$, so the algorithm appends $x_i$. The output stays sorted, since its last element was at most $x_i$. The new last element $x_i$ is at most $x_{i+1}$, since $x$ is sorted, and at most $y_j$. The case $x_i > y_j$ is the same with the roles exchanged. When the loop stops, one list is used up, and the rest of the other list is sorted and starts with an element at least the last output. So the final output is sorted and contains all $p + q$ elements.

Each comparison appends one element, and the last element is always appended without a comparison. So there are at most $p + q - 1$ comparisons.
:::

::: solution exr:asy-merge-count
1. Each round of the loop makes one comparison and appends one element. The loop stops only when one list is used up, so all elements of that list were appended by rounds of the loop, and there were at least $\min(p, q)$ rounds. If $p \le q$ and every element of $x$ is smaller than every element of $y$, the loop takes $x_0, \dots, x_{p-1}$ with $p$ comparisons and stops.
2. For $n = 2^k$, level $j$ of the tree, counted from the bottom with $j = 1, \dots, k$, merges $n/2^j$ pairs of lists of length $2^{j-1}$. Each merge makes at least $2^{j-1}$ comparisons, so the level makes at least $n/2$. There are $k = \log_2 n$ levels, so at least $\frac{n}{2} \log_2 n$ comparisons. With @prop:asy-merge-cost, the count is $\Theta(n \log n)$ on every input.
3. On $1, 3, 2, 4$ the halves need one comparison each, and merging $1, 3$ with $2, 4$ needs 3: in total 5. On $1, 2, 3, 4$ merging $1, 2$ with $3, 4$ needs only 2: in total 4.
:::

::: solution exr:asy-harmonic
1. $H_{2n} - H_n = \frac{1}{n+1} + \dots + \frac{1}{2n}$ has $n$ terms, each between $\frac{1}{2n}$ and $\frac{1}{n}$. So the sum lies between $\frac12$ and 1.
2. If $n \ge 22\,026$, then $n + 1 > e^{10}$, and $H_n \ge \ln(n + 1) > 10$. If $n \le 8103$, then $n < e^9$, and $H_n \le 1 + \ln n < 10$.
3. For a fixed $k$, the inner loop runs through the multiples $k, 2k, \dots$ of $k$ up to $n$, and there are $\lfloor n/k \rfloor$ of them. Since $n/k - 1 < \lfloor n/k \rfloor \le n/k$, the count lies between $n H_n - n$ and $n H_n$. By @prop:harmonic-log, $n \ln(n+1) - n \le \text{count} \le n + n \ln n$, so the count is $\Theta(n \log n)$. (The lower bound $n \ln(n+1) - n \ge \frac{1}{2} n \ln n$ holds for $n \ge e^2$, so for $n \ge 8$.)
:::

::: solution exr:asy-master-apply
1. $a = 3 = 3^1$: $\Theta(n \log n)$.
2. $a = 2 > 4^0 = 1$: $\Theta(n^{\log_4 2}) = \Theta(\sqrt{n})$.
3. $b^d = 4^{1/2} = 2 = a$: $\Theta(\sqrt{n} \log n)$. The proof only uses $b^{dk} = (b^k)^d$ and the geometric sum with $r = a/b^d$, which hold for a real $d \ge 0$ as well.
4. $a = 16 > 4^1$: $\Theta(n^{\log_4 16}) = \Theta(n^2)$.
5. $a = 2 < 2^3$: $\Theta(n^3)$.
6. The theorem does not apply: the input shrinks by 1, not by a factor $b$. Unfolding gives $T(n) = T(1) + 2 + 3 + \dots + n = T(1) + \frac{n(n+1)}{2} - 1 = \Theta(n^2)$.
:::

::: solution exr:asy-dijkstra-negative
1. The new weights are $w(sa) = 4$, $w(sb) = 5$ and $w(ab) = 0$. The shortest paths are $s, a$ of length 4 and $s, a, b$ of length 4. In the old graph, among the paths, $s, b, a$ of length 1 is shorter than $s, a$ of length 2. So the shortest path to $a$ changes.
2. Let $w(st) = 3$, $w(sx) = 1$ and $w(xt) = 1$. The shortest path from $s$ to $t$ is $s, x, t$ of length 2. Add 2 to each weight: now $s, t$ has the length 5, and $s, x, t$ has the length 6. Adding a constant favours paths with few edges.
3. When $u$ is finished, $D(u) \le D(v)$ for all unfinished $v$, by line 3. Line 5 sets new values $D(u) + w(uv) \ge D(u)$. So after the round all unfinished vertices still have $D \ge D(u)$, and the vertex finished next has a value at least $D(u)$. By induction the finished values never go down, and by @thm:dijkstra-correct they are the distances.
:::

::: solution exr:asy-growth-proof
1. Write $c = 1 + h$ with $h > 0$. By the binomial theorem (@prop:bin-expansion), all terms of $(1 + h)^n$ are nonnegative, so $c^n \ge \binom{n}{k+1} h^{k+1}$ for $n \ge k + 1$. For $n \ge 2k + 2$ each of the factors $n, n - 1, \dots, n - k$ of $\binom{n}{k+1} = \frac{n (n-1) \cdots (n-k)}{(k+1)!}$ is at least $n/2$. So
$$ \frac{n^k}{c^n} \le \frac{n^k \, (k+1)! \, 2^{k+1}}{n^{k+1} \, h^{k+1}} = \frac{D}{n} , \qquad D = \frac{(k+1)! \, 2^{k+1}}{h^{k+1}} . $$
Given $\delta > 0$, we have $D/n < \delta$ for $n > D/\delta$. So $n^k / c^n \to 0$.
2. Let $m$ be an integer with $m \ge 2c$. For $n > m$,
$$ \frac{c^n}{n!} = \frac{c^m}{m!} \cdot \frac{c}{m+1} \cdot \frac{c}{m+2} \cdots \frac{c}{n} \le \frac{c^m}{m!} \Bigl(\frac{1}{2}\Bigr)^{n-m} , $$
and the right side tends to 0. Next, $\frac{n!}{n^n} = \frac{1}{n} \cdot \frac{2}{n} \cdots \frac{n}{n} \le \frac{1}{n}$, since each factor after the first is at most 1.
3. Let $m = \lfloor \log_2 n \rfloor$, so that $2^m \le n$ and $\log_2 n < m + 1$. Then $(\log_2 n)^k / n < (m+1)^k / 2^m$. By part 1 with $c = 2$, and since $(m+1)^k \le 2^k m^k$ for $m \ge 1$, the right side tends to 0 as $m$ grows, and $m$ grows with $n$.

For the list: $\log_2 n / n \to 0$ is part 3 with $k = 1$. Next, $n / (n \log_2 n) = 1/\log_2 n \to 0$, since $\log_2 n > 1/\delta$ for $n > 2^{1/\delta}$. Then $n \log_2 n / n^2 = \log_2 n / n \to 0$ by part 3 again, and $n^2 / n^3 = 1/n \to 0$. Part 1 with $c = 2$ puts $n^3$ before $2^n$. Since $(2/3)^n \le n / (3/2)^n$, part 1 with $c = 3/2$ puts $2^n$ before $3^n$. Part 2 with $c = 3$ puts $3^n$ before $n!$, and $n!/n^n \to 0$ ends the list.
:::

::: solution exr:asy-master-all-n
Let $g$ be the function of the conclusion: $n^d$, or $n^d \log_b n$, or $a^{\log_b n}$. Each of them is nondecreasing, and multiplying $n$ by $b$ multiplies $g(n)$ by at most a constant $M$: by $b^d$, by at most $2 b^d$ for $n \ge b$, or by $a$. Let $b^k \le n < b^{k+1}$ with $k \ge 1$. The theorem gives $c_1$ and $C_1$ with $c_1 g(b^j) \le T(b^j) \le C_1 g(b^j)$ for all $j \ge 1$. Then
$$ T(n) \le T(b^{k+1}) \le C_1 \, g(b^{k+1}) \le C_1 M \, g(b^k) \le C_1 M \, g(n) , $$
and in the same way $T(n) \ge T(b^k) \ge c_1 g(b^k) \ge (c_1/M) \, g(b^{k+1}) \ge (c_1/M) \, g(n)$.
:::

::: solution exr:asy-dijkstra-invariant
Next, (I3) holds after the round. Let $v \notin F \cup \{u\}$, and let $W$ be a shortest $(F \cup \{u\})$-walk from $s$ to $v$. If $W$ does not pass through $u$, it is an $F$-walk, and its length is at least the old $D(v)$. If the vertex before $v$ on $W$ is $u$, its length is at least $d_w(s, u) + w(uv) = D(u) + w(uv)$. If $W$ passes through $u$ earlier, then the vertex $x$ before $v$ lies in $F$. Replace the part of $W$ up to $x$ by a shortest path from $s$ to $x$. By (I1) and (I2), applied when $x$ was finished, such a path runs along $P$ inside the vertices finished before $x$. The new walk is no longer and avoids $u$, so its length is again at least the old $D(v)$. So the smallest length of an $(F \cup \{u\})$-walk to $v$ is the minimum of the old $D(v)$ and $D(u) + w(uv)$, and this is the new $D(v)$ after lines 4 and 5. Line 5 also keeps (I1).

The loop runs at most once for each vertex, so it stops. Then $D(v) = d_w(s, v)$ for $v \in F$, by (I2). Let $v \notin F$. Then $D(v) = \infty$ by the condition of line 2. If some walk led from $s$ to $v$, its first vertex $y$ outside $F$ would have $D(y) < \infty$ by (I3), and the loop would not have stopped. So $d_w(s, v) = \infty = D(v)$. Finally, by (I1) the values $D(P(v)), D(P(P(v))), \dots$ go down, or stay the same along edges of weight 0, and each $P$-step goes to a vertex finished earlier. So the walk back along $P$ reaches $s$ without repeating a vertex. Its length is $D(v) = d_w(s, v)$, so it is a shortest path.
:::

::: solution exr:asy-timing
The numbers depend on the computer. Our server gave the times of @fig:timing-plot.

1. The fitted exponents should be close to 2 and 1. Short runs are disturbed most, so the largest values of $n$ decide the slopes.
2. From 3.89 seconds at $n = 128\,000$, the growth $n^2$ predicts $3.89 \cdot (10^6 / 128\,000)^2 \approx 237$ seconds, about 4 minutes. We measured 414 seconds. A million numbers take 8 megabytes, more than the fast cache memory of the processor, so each step reads slower memory; other programs also use the machine. The count of steps is right, but the time per step is not constant.
3. On a sorted list insertion sort makes $n - 1$ comparisons and no shift, so it is faster than merge sort. On a list in decreasing order it makes $\binom{n}{2}$ comparisons, about twice the $n^2/4$ of a random list, and it takes about twice as long. Merge sort changes little: on both lists each merge stops after $\min(p, q)$ comparisons, about half of its count on a random list.
:::

::: solution exr:asy-lean
The two library facts give the two parts:

```lean
example (l : List ℕ) :
    (l.mergeSort fun x y => decide (x ≤ y)).SortedLE ∧
    (l.mergeSort fun x y => decide (x ≤ y)).Perm l :=
  ⟨List.sortedLE_mergeSort, List.mergeSort_perm l _⟩
```

The evaluation gives `[1, 2, 3, 4, 5, 6]`. `List.sortedLE_mergeSort` says that the result is sorted, and `List.mergeSort_perm` says that the result is a permutation of `l`, that is, it has the same elements, each as often as in `l`. Together they are @thm:merge-sort-correct for lists of natural numbers.
:::

::: hint exr:asy-master-general
Let $T_1$ and $T_2$ have the same starting value $T(1)$ and the recurrences with $c_1 n^d$ and $c_2 n^d$. Show $T_1(b^k) \le T(b^k) \le T_2(b^k)$ by induction on $k$, using $a \ge 1$. Then apply @thm:master-theorem to $T_1$ and $T_2$; the proof works for a real $d \ge 0$, as in @exr:asy-master-apply. Both give the same order of growth, so $T$ has it too.
:::

::: hint exr:asy-sorting-average
1. For a single vertex, $N = 1$ and $S = 0$. If the root has one child, the subtree of the child has the same leaves, each one level higher, and fewer vertices. Otherwise $S = S_1 + S_2 + N \ge N_1 \log_2 N_1 + N_2 \log_2 N_2 + N \ge N \log_2 (N/2) + N = N \log_2 N$.
2. Different input orders reach different leaves. Remove the leaves that no input reaches, and replace each vertex with one child by its child; this does not increase the depths of the $n!$ leaves that remain. The average number of comparisons is $S / n! \ge \log_2 n!$.
3. Two orders need 2 comparisons and four need 3, so the average is $16/6 = 8/3 \approx 2.67$.
:::

::: hint exr:asy-akra-bazzi
1. $a \, b^{-p} = 1$ gives $p = \log_b a$. The integral of $u^{d - p - 1}$ from 1 to $n$ is bounded if $d < p$, is $\ln n$ if $d = p$, and is $\Theta(n^{d-p})$ if $d > p$.
2. $\frac13 + \frac23 = 1$, so $p = 1$, and $\int_1^n u / u^2 \, du = \ln n$. So $T(n) = \Theta(n (1 + \ln n)) = \Theta(n \log n)$.
3. The values $T(1), \dots, T(7)$ are $1, 1, 5, 10, 16, 17, 24$, and $C = 3$ works for $2 \le n \le 7$. For $n \ge 8$, let $m = \lfloor n/3 \rfloor$. Both $\log_2 m$ and $\log_2(n - m)$ are at most $\log_2 n - \log_2 \frac43$, so $T(n) \le C n \log_2 n - C n \log_2 \frac43 + n$. This is at most $C n \log_2 n$ when $C \log_2 \frac43 \ge 1$, that is, $C \ge 2.41$.
4. The sizes on one level add up to at most $n$. The shortest branch ends after about $\log_3 n$ levels and the longest after about $\log_{3/2} n$. So the total is between about $n \log_3 n$ and $n \log_{3/2} n$.
:::
