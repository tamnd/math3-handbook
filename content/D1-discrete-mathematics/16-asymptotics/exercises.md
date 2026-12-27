---
title: Exercises
---

::: exercise exr:asy-order {level=1}
Put the following functions in order of growth, from the slowest to the fastest. Justify each step with @prop:growth-hierarchy and @thm:big-o-rules.
$$ n \log_2 n, \quad 10^6 n, \quad 2^{n/2}, \quad (\log_2 n)^{10}, \quad n^{3/2}, \quad 3^n, \quad \frac{n^2}{\log_2 n}, \quad n! $$
:::

::: exercise exr:asy-constants {level=1}
Prove each statement with explicit constants $C$ (or $c$) and $n_0$.

1. $5n^3 - 2n^2 + 100 = O(n^3)$.
2. $n^2 - 10 n = \Omega(n^2)$.
3. $\sqrt{n} + \log_2 n = O(\sqrt{n})$. (Show first that $\log_2 n \le \sqrt{n}$ for $n \ge 64$.)
4. $(n + 1)^5 = \Theta(n^5)$.
5. $2^{n+10} = O(2^n)$, but $4^n$ is not $O(2^n)$.
:::

::: exercise exr:asy-count-loops {level=1}
Count the passes through the innermost line of each program exactly, as a function of $n$, and give the result with $\Theta$.

```text
(a) for i = 1, ..., n:
        for j = 1, ..., i:
            for k = 1, ..., j:
                count
(b) m = n
    while m > 1:
        m = floor(m / 2)
        count
(c) for i = 1, ..., n:
        j = 1
        while j < i:
            j = 2 * j
            count
```

For (c), a bound $O(n \log n)$ is enough; then show that it is also $\Omega(n \log n)$.
:::

::: exercise exr:asy-dijkstra-run {level=1}
Run Dijkstra's algorithm from $s$ on the graph with the vertices $s, a, b, c, d$ and the weights $w(sa) = 7$, $w(sb) = 2$, $w(sc) = 6$, $w(ab) = 3$, $w(bc) = 4$, $w(ad) = 2$, $w(cd) = 5$. List the vertices in the order in which they are finished, with $D$ and $P$ for each, and draw the tree of shortest paths.
:::

::: exercise exr:asy-big-o-rules {level=1}
Prove @thm:big-o-rules from @def:big-o. Start from constants $C_1, n_1$ for $f_1$ and $C_2, n_2$ for $f_2$, and use $N = \max(n_1, n_2)$. In rule 1, why is the constant $|a|$ not always enough?
:::

::: exercise exr:asy-binary-cost {level=2}
Let $R(n)$ be the largest number of rounds that binary search makes on a sorted list of length $n$.

1. Show that a search for a number $x < a_0$ takes exactly $\lfloor \log_2 n \rfloor + 1$ rounds. So $R(n) = \lfloor \log_2 n \rfloor + 1$, and the bound of @prop:asy-binary-search is exact.
2. Let $n = 2^k - 1$. Show that every search for a number that is not in the list takes exactly $k$ rounds.
3. For $n = 16$, how many rounds does a search for a number $x$ larger than all elements take? Explain why the two sides behave differently.
:::

::: exercise exr:asy-insertion-invariant {level=2}
Consider the pass of insertion sort for a fixed $i$, and let $b_0 \le b_1 \le \dots \le b_{i-1}$ be the values of $a_0, \dots, a_{i-1}$ before the pass. Prove that the inner loop of lines 3 and 4 has the invariant: before each test of line 3,

- $a_0, \dots, a_{j-1}$ are $b_0, \dots, b_{j-1}$,
- $a_{j+1}, \dots, a_i$ are $b_j, \dots, b_{i-1}$, and each of them is larger than $x$.

Deduce that, when the loop stops, all of $a_0, \dots, a_{j-1}$ are at most $x$, and that line 5 makes $a_0, \dots, a_i$ sorted. Why does the inner loop stop?
:::

::: exercise exr:asy-merge-proof {level=2}
Prove @lem:asy-merge. Show that the loop keeps this invariant: the output is sorted, and its last element is at most $x_i$ (if $i < p$) and at most $y_j$ (if $j < q$). Then count the comparisons.
:::

::: exercise exr:asy-merge-count {level=2}
1. Show that merging sorted lists of lengths $p$ and $q$ takes at least $\min(p, q)$ comparisons, and find lists for which it takes exactly $\min(p, q)$.
2. Deduce that merge sort makes at least $\frac{n}{2} \log_2 n$ comparisons on every list of length $n = 2^k$. So its number of comparisons is $\Theta(n \log n)$ for every input, not only in the worst case.
3. Find a list of length 4 on which merge sort makes 5 comparisons, and one on which it makes 4.
:::

::: exercise exr:asy-harmonic {level=2}
1. Show that $\frac{1}{2} \le H_{2n} - H_n \le 1$ for $n \ge 1$, by comparing each term with $1/(2n)$ and $1/n$.
2. Use @prop:harmonic-log to show that $H_n \ge 10$ for $n \ge 22\,026$, and that $H_n < 10$ for $n \le 8103$. Use $e^9 \approx 8103.1$ and $e^{10} \approx 22\,026.5$.
3. A program runs `for k = 1, ..., n: for j = k, 2k, 3k, ... up to n: count`. Show that the count is $\sum_{k=1}^{n} \lfloor n/k \rfloor$, and that this is $\Theta(n \log n)$.
:::

::: exercise exr:asy-master-apply {level=2}
Solve each recurrence with @thm:master-theorem, for $n$ a power of $b$, or explain why the theorem does not apply.

1. $T(n) = 3 T(n/3) + n$.
2. $T(n) = 2 T(n/4) + 1$.
3. $T(n) = 2 T(n/4) + \sqrt{n}$.
4. $T(n) = 16 T(n/4) + n$.
5. $T(n) = 2 T(n/2) + n^3$.
6. $T(n) = T(n - 1) + n$.

For part 3, the exponent $d = 1/2$ is not an integer; check that the proof of the theorem still works.
:::

::: exercise exr:asy-dijkstra-negative {level=2}
1. In the graph of @pit:asy-negative-weights, add 2 to each weight, so that all weights are nonnegative. Find the shortest paths from $s$ in the new graph. Are they shortest paths in the old graph?
2. Show by an example that adding the same constant to all weights can change which path from $s$ to $t$ is the shortest, even when all weights are positive.
3. Show that Dijkstra's algorithm finishes the vertices in the order of their distances: if $u$ is finished before $v$, then $d_w(s, u) \le d_w(s, v)$.
:::

::: exercise exr:asy-growth-proof {level=2}
Prove @prop:growth-hierarchy.

1. Write $c = 1 + h$ with $h > 0$, and bound $c^n$ from below by the term $\binom{n}{k+1} h^{k+1}$ of the binomial expansion.
2. For an integer $m \ge 2c$, compare $c^n / n!$ with $(1/2)^{n-m}$.
3. Put $m = \lfloor \log_2 n \rfloor$ and use part 1 with $c = 2$.

Then show that each function of the list grows faster than the one before it.
:::

::: exercise exr:asy-master-all-n {level=2}
Prove @cor:asy-master-all-n. Let $g$ be the function of the conclusion, and find a constant $M$ with $g(bn) \le M g(n)$ for $n \ge b$. Then compare $T(n)$ with $T(b^k)$ and $T(b^{k+1})$, where $b^k \le n < b^{k+1}$.
:::

::: exercise exr:asy-dijkstra-invariant {level=2}
Complete the proof of @thm:dijkstra-correct.

1. Show that (I3) holds after the round in which $u$ is added to $F$. Take a shortest $(F \cup \{u\})$-walk $W$ from $s$ to $v$, and look at the vertex before $v$ on $W$.
2. Show that $D(v) = d_w(s, v)$ for every vertex $v$ when the loop stops, and that the walk back from $v$ along $P$ reaches $s$ and gives a shortest path.
:::

::: exercise exr:asy-timing {level=2 compute=true}
The test `TestTiming` in `examples/D1/sorting` times both sorts on random lists. Run it with `go test -run TestTiming -v ./D1/sorting` on your computer.

1. Record the times, and fit the exponents with `FitExponent`. Compare them with the slopes 2.09 and 0.98 of @fig:timing-plot.
2. From your time for insertion sort at $n = 128\,000$, predict its time at $n = 10^6$ with the growth $n^2$. Then measure it. Our server took 6 minutes and 54 seconds. What could cause a difference between prediction and measurement?
3. Change the input to a list in increasing order, and to a list in decreasing order, and time both sorts again. Explain the results with @prop:asy-insertion-cost.
:::

::: exercise exr:asy-lean {level=2 lean=true}
Lean's library defines merge sort on lists as `List.mergeSort`, which takes a list and a comparison function `le : α → α → Bool`. Prove that merge sort on natural numbers sorts a list and keeps its elements:

```lean
example (l : List ℕ) :
    (l.mergeSort fun x y => decide (x ≤ y)).SortedLE ∧
    (l.mergeSort fun x y => decide (x ≤ y)).Perm l := by
  sorry
```

Use `List.sortedLE_mergeSort` and `List.mergeSort_perm`. Then evaluate `#eval [5, 2, 4, 6, 1, 3].mergeSort (fun x y => decide (x ≤ y))`. Which part of @thm:merge-sort-correct does each of the two library facts state?
:::

::: lean exr:asy-lean
:::

::: exercise exr:asy-master-general {level=3}
Let $a \ge 1$ and $b \ge 2$ be integers and $d \ge 0$ a real number. Let $T(1) \ge 0$ and $T(n) = a \, T(n/b) + f(n)$ for the powers $n$ of $b$, where $c_1 n^d \le f(n) \le c_2 n^d$ for all $n \ge 1$, with constants $0 < c_1 \le c_2$. Prove that the three conclusions of @thm:master-theorem still hold. (Compare $T$ with the solutions $T_1$ and $T_2$ of the recurrences with $f$ replaced by $c_1 n^d$ and by $c_2 n^d$.)
:::

::: exercise exr:asy-sorting-average {level=3}
1. Let a binary tree have $N \ge 1$ leaves, and let $S$ be the sum of the depths of its leaves. Prove that $S \ge N \log_2 N$. (Use induction on the number of vertices of the tree. If the root has subtrees with $N_1$ and $N_2$ leaves, then $S = S_1 + S_2 + N$. Use that $x \log_2 x + (N - x) \log_2 (N - x) \ge N \log_2 (N/2)$ for $0 < x < N$, which follows from the convexity of $x \log_2 x$.)
2. Deduce that every comparison sort makes at least $\log_2 n!$ comparisons on average over the $n!$ orders of $n$ distinct numbers, so $\Omega(n \log n)$ on average.
3. For $n = 3$, the bound is $\log_2 6 \approx 2.58$. Find the average number of comparisons of insertion sort over the 6 orders, using @fig:decision-tree.
:::

::: exercise exr:asy-akra-bazzi {level=4}
The theorem of Akra and Bazzi [@akra1998] solves recurrences with parts of different sizes. In a simple form: let $T(n) = \sum_{i=1}^{k} a_i \, T(b_i n) + g(n)$ with $a_i > 0$, $0 < b_i < 1$ and $g(n) = \Theta(n^d)$, $d \ge 0$, with suitable rounding and starting values. Let $p$ be the real number with $\sum_i a_i b_i^p = 1$. Then
$$ T(n) = \Theta\Bigl( n^p \Bigl( 1 + \int_1^n \frac{g(u)}{u^{p+1}} \, du \Bigr) \Bigr) . $$

1. Show that the master theorem, for $k = 1$, $a_1 = a$ and $b_1 = 1/b$, is a special case: compute $p$ and the integral in the three cases.
2. Apply the theorem to $T(n) = T(n/3) + T(2n/3) + n$. Show that $p = 1$, and deduce $T(n) = \Theta(n \log n)$.
3. Without the theorem, prove $T(n) = O(n \log n)$ for this recurrence by strong induction, for the version $T(n) = T(\lfloor n/3 \rfloor) + T(n - \lfloor n/3 \rfloor) + n$ with $T(1) = T(2) = 1$. Try the bound $T(n) \le C n \log_2 n$ for $n \ge 2$. Check it directly for $n \le 7$, and for $n \ge 8$ use $\lfloor n/3 \rfloor \ge 2$ and $n - \lfloor n/3 \rfloor \le 3n/4$. Which values of $C$ work?
4. Draw the tree of calls of $T(n)$ to depth 3, with the work of each level. Why does each level do at most $n$ work, and why are there about $\log_{3/2} n$ levels?
:::

## Talk about it

- The table of @sec:comparing-growth shows that $2^n$ steps are useless for $n = 100$ on any machine. Discuss whether a faster computer or a better algorithm helps more, with insertion sort and merge sort as examples.
- The worst case is a guarantee, but most inputs are not the worst. Discuss when the average case is the better measure, and why it needs a probability on the inputs.
- Most researchers believe that P is not NP, but nobody has proved it. Discuss what it would mean for a field of mathematics to accept a conjecture as a working assumption, and what could change if it were false.
