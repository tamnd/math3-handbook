---
title: Cuckoo hashing
---

**Cuckoo hashing** stores each key $x$ in cell $h_1(x)$ of $T_1$ or in cell $h_2(x)$ of $T_2$, as in @sec:hash-cuckoo-graph. A new key takes its cell in $T_1$ at once. If the cell was full, its old key is pushed out and moves to its cell in the other table, where it may push out another key, and so on. The name comes from the cuckoo bird, whose young push the other eggs out of the nest.

::: algorithm alg:hash-cuckoo-insert (Insertion into a cuckoo table)
Input: tables $T_1$ and $T_2$ of $r$ cells that hold a valid placement, functions $h_1$ and $h_2$, a key $x$ that is not in the table, and a bound $L \ge 1$.

1. Set $j = 1$.
2. Repeat at most $L$ times:
3. $\quad$ put $x$ into cell $h_j(x)$ of $T_j$; if that cell was empty, stop;
4. $\quad$ otherwise let $x$ be the key that was in the cell, and set $j = 3 - j$.
5. If the loop ended without a stop, rehash: draw new functions $h_1$ and $h_2$, and clear both tables. Then insert again, in their old order, all keys that the tables held at the start, and then the input key. A rehash may itself rehash.
:::

Each execution of step 3 is one placement. A deletion clears the cell of $x$. Here is the loop in Go, with the tables `T[0]` and `T[1]` and the empty cell $-1$.

```go file=examples/D15/hashing/hashing.go region=insert
side := 0
for i := 1; i <= maxLoop; i++ {
    pos := c.cell(side, x)
    x, c.T[side][pos] = c.T[side][pos], x // place x, and take out the old key
    c.Moves++
    if x == -1 {
        return i, true
    }
    side = 1 - side // the old key goes to its cell in the other table
}
return maxLoop, false
```

::: example ex:hash-cuckoo-insert (Moves in a small table)
Take $r = 5$ and the keys of @fig:hash-cuckoo-graph, inserted in the order $A, B, C, D, E$. The key $A$ goes into cell $0$ of $T_1$, with $1$ placement. The key $B$ takes cell $0$ of $T_1$ and pushes $A$ into cell $h_2(A) = 1$ of $T_2$, with $2$ placements. The key $C$ finds cell $1$ of $T_1$ empty. Now $T_1$ holds $B$ and $C$ in cells $0$ and $1$, and $T_2$ holds $A$ in cell $1$.

The key $D$ takes cell $1$ of $T_1$ and pushes out $C$. Then $C$ goes to cell $1$ of $T_2$ and pushes out $A$. Then $A$ goes to cell $0$ of $T_1$ and pushes out $B$. Then $B$ goes to cell $2$ of $T_2$, which is empty. This makes $4$ placements, as @fig:hash-cuckoo-moves shows. The key $E$ also makes $4$ placements, so the five keys cost $12$ placements in all.

Now insert $F$, with $h_1(F) = 1$ and $h_2(F) = 2$. The moves are $F, C, A, E, C, F, B, A, E, B$ into the cells $1, 1, 0, 1, 1, 2, 0, 1, 0, 2$, alternately of $T_1$ and $T_2$. After these $10$ moves the tables are as they were before the first move, with $F$ again in hand, so the moves repeat with period $10$. It ends after $L$ placements with a rehash. No algorithm could do better with these functions: by @prop:hash-cuckoo-placeable the six keys cannot be placed, since their component has $6$ edges and $5$ vertices.
:::

::: figure fig:hash-cuckoo-moves {fig=d15-hash-cuckoo-moves width=0.8}
The insertion of $D$ in @ex:hash-cuckoo-insert. Left: the tables before, with $B$ and $C$ in cells $0$ and $1$ of $T_1$ and $A$ in cell $1$ of $T_2$. Right: the tables after, with the four moves in order. $D$ goes into cell $1$ of $T_1$, $C$ to cell $1$ of $T_2$, $A$ to cell $0$ of $T_1$, and $B$ to cell $2$ of $T_2$.
:::

The next lemma shows that a long insertion either meets a component with two cycles, or leaves a long path that starts at a cell of $x$. Both are rare by @lem:hash-cuckoo-paths.

::: lemma lem:hash-cuckoo-walk (The walk of an insertion) {lean="none: planned for Math3/D15/Ch03Hashing.lean, which is not written yet"}
Run @alg:hash-cuckoo-insert for a key $x$ on tables that hold a valid placement of a set $S'$. Let $K$ be the component of the edge of $x$ in the cuckoo graph of $S' \cup \{x\}$, and assume that $K$ has at most as many edges as vertices. Assume that the loop makes at least $t$ placements. Then the cuckoo graph of $S' \cup \{x\}$ has a path of length at least $\lceil (t - 3)/3 \rceil$ that does not use the edge of $x$. This path starts at $(1, h_1(x))$ or at $(2, h_2(x))$.
:::

::: proof
Write $z_0 = x$ and $c_0 = (1, h_1(x))$. The placement number $k + 1$ puts $z_k$ into the vertex $c_k$. If $c_k$ was full, its key $z_{k+1}$ is pushed out, and $c_{k+1}$ is the other end of the edge of $z_{k+1}$. So the edge of $z_{k+1}$ joins $c_k$ and $c_{k+1}$. Let $j$ be the first index with $c_j \in \{c_0, \dots, c_{j-1}\}$, say $c_j = c_i$ with $i < j$, if such an index occurs. Before that, the vertices $c_0, \dots, c_{j-1}$ are distinct. Each $z_k$ with $1 \le k \le j$ was the key of the cell $c_{k-1}$ before the insertion, so these keys are distinct.

*Phase 1.* If no repeat occurs, the walk stops at an empty cell. After $t$ placements, the vertices $c_0, \dots, c_{t-1}$ and the keys $z_1, \dots, z_{t-1}$ form a path of length $t - 1$ from $c_0$ that does not use $x$. Since $t - 1 \ge (t - 3)/3$, the claim holds.

*Phase 2.* Let the repeat $c_j = c_i$ occur. The key $z_j$ enters $c_i$, which now holds $z_i$ if $i \ge 1$, and $z_0 = x$ if $i = 0$. The key $z_i$ goes back to $c_{i-1}$ and pushes out $z_{i-1}$, and so on, until $z_1$ goes back to $c_0$ and pushes out $x$. These are $i$ placements. Then $x$ goes to $d_0 = (2, h_2(x))$. So far there were $j + i + 2$ placements, with $i \le j - 1$. The path $c_0, \dots, c_{j-1}$ has length $j - 1$ and does not use $x$.

*Phase 3.* From $d_0$ a second walk starts, through vertices $d_0, d_1, \dots$ with pushed-out keys $y_1, y_2, \dots$, in the same way. The edges $z_{i+1}, \dots, z_j$ form a cycle $Z$ through $c_i$, and $x$ is not on $Z$. If $d_0$ were one of $c_0, \dots, c_{j-1}$, the edge of $x$ and the first path would close a second cycle, through $x$. If a later vertex $d_k$ were equal to some $c_l$ or to some earlier $d_{k'}$, the second walk would close a cycle through $x$ or a cycle of keys $y$ that is not $Z$. A second cycle in $K$ would give $K$ more edges than vertices. So the vertices $d_0, d_1, \dots$ are new and distinct, and they form a path that does not use $x$. Since $K$ is finite, the walk stops at an empty cell.

*Counting.* Suppose $t$ placements are made, and the second walk has reached $d_m$, so that $t \le j + i + 2 + m$. Let $M = \max(j - 1, m)$. Then
$$ t \le 2j + m + 1 = 2(j - 1) + m + 3 \le 3M + 3 , $$
so $M \ge (t - 3)/3$. If the insertion stops during phase 2, then $t \le 2j \le 3(j - 1) + 3$, and the same holds with $M = j - 1$. Since $M$ is an integer, one of the two paths has length at least $\lceil (t - 3)/3 \rceil$.
:::

The proof also shows that the loop stops after at most $2v$ placements if $K$ has $v$ vertices and at most one cycle. In the next theorem, "expected time $O(1)$ per insertion" means that all $n$ insertions, with all rehashes, make at most $C(\varepsilon)n$ placements in expectation. Here $C(\varepsilon)$ depends on neither $n$ nor the keys.

::: theorem thm:hash-cuckoo (Cuckoo hashing) {lean="none: planned for Math3/D15/Ch03Hashing.lean, which is not written yet"}
Let $\varepsilon > 0$, let $n \ge 1$ and $r \ge (1 + \varepsilon)n$, and let $L = 3\lceil 2\log_{1+\varepsilon} r \rceil + 3$. Insert $n$ distinct keys $x_1, \dots, x_n$, fixed in advance, into empty tables by @alg:hash-cuckoo-insert with the bound $L$. Let $h_1$ and $h_2$ be fully random, and let each rehash draw fully random functions independent of all earlier ones. Let
$$ c_\varepsilon = 2 + \frac{48(1 + \varepsilon)^5}{\varepsilon^5} . $$

1. A lookup reads two cells, in the worst case.
2. With the functions in use, the insertion of $x_k$ starts a rehash with probability at most $c_\varepsilon/r^2 \le c_\varepsilon/n^2$. So all $n$ insertions succeed with the first pair of functions with probability at least $1 - c_\varepsilon/n$.
3. With the functions in use, the expected number of placements of the insertion of $x_k$ is at most $3 + 6/\varepsilon + Lc_\varepsilon/r^2$.
4. If $n \ge 2c_\varepsilon$, the expected number of placements of all $n$ insertions, with all rehashes, is at most $2n(3 + 6/\varepsilon + Lc_\varepsilon/r^2)$.
:::

::: proof
Part 1 holds since every key is in one of its two cells at all times.

Fix $k$ and the functions in use, and assume that $x_1, \dots, x_{k-1}$ were placed without a rehash. Let $G_k$ be the cuckoo graph of $x_1, \dots, x_k$, with $k \le n$ keys, so its ratio of keys to cells is at most $q = n/r \le 1/(1 + \varepsilon)$. Let $B_k$ be the event that the component of the edge of $x_k$ in $G_k$ has more edges than vertices. By part 4 of @lem:hash-cuckoo-paths, $\mathbb{P}(B_k) \le 48(1 + \varepsilon)^5/(\varepsilon^5 r^2)$. Let $P_\ell$ be the event that $G_k$ has a path of length at least $\ell$ that starts at $(1, h_1(x_k))$ or $(2, h_2(x_k))$ and does not use $x_k$. Such a path begins with a path of length exactly $\ell$. By part 2 of @lem:hash-cuckoo-paths for each of the two start vertices, and then averaging over $h_1(x_k)$ and $h_2(x_k)$, we get $\mathbb{P}(P_\ell) \le 2q^\ell$. Let $t_k$ be the number of placements of the insertion of $x_k$. By @lem:hash-cuckoo-walk, outside $B_k$ the event $t_k \ge t$ implies $P_\ell$ with $\ell = \lceil (t - 3)/3 \rceil$.

*Part 2.* A rehash starts when $t_k$ reaches $L$ without a stop. Since $\lceil (L - 3)/3 \rceil = \lceil 2\log_{1+\varepsilon} r \rceil =: \ell^*$, this needs $B_k$ or $P_{\ell^*}$. Now $q^{\ell^*} \le (1 + \varepsilon)^{-2\log_{1+\varepsilon} r} = r^{-2}$, so
$$ \mathbb{P}(\text{rehash at } x_k) \le \frac{48(1 + \varepsilon)^5}{\varepsilon^5 r^2} + \frac{2}{r^2} = \frac{c_\varepsilon}{r^2} . $$
By the union bound over $k$, some insertion rehashes with probability at most $nc_\varepsilon/r^2 \le c_\varepsilon/n$.

*Part 3.* Always $t_k \le L$. Outside $B_k$ we use the tail sum $\mathbb{E}Y = \sum_{t \ge 1}\mathbb{P}(Y \ge t)$ for $Y = t_k\mathbf{1}_{B_k^c}$:
$$ \mathbb{E}[t_k] \le L\,\mathbb{P}(B_k) + \sum_{t \ge 1} \min\bigl(1, 2q^{\lceil (t-3)/3 \rceil}\bigr) \le L\,\mathbb{P}(B_k) + 3 + 3\sum_{\ell \ge 1} 2q^\ell . $$
Here the terms $t = 1, 2, 3$ are at most $1$, and each $\ell \ge 1$ occurs for three values of $t$. The last term is $3\sum_{\ell \ge 1} 2q^\ell = 6q/(1 - q) \le 6/\varepsilon$, since $q/(1 - q)$ increases in $q$ and equals $1/\varepsilon$ at $q = 1/(1 + \varepsilon)$. With $\mathbb{P}(B_k) \le c_\varepsilon/r^2$ this gives part 3.

*Part 4.* A rehash at $x_k$ draws new functions and inserts $x_1, \dots, x_k$ again in order, and then the later keys follow. This is the same as a new build of the whole sequence with new functions. So the work is a sequence of independent builds, each stopped at its first rehash, until one build succeeds. Let $W_b$ be the number of placements of build $b$, and let $N$ be the number of builds. By parts 2 and 3, $\mathbb{E}W_b \le n(3 + 6/\varepsilon + Lc_\varepsilon/r^2)$, and each build succeeds with probability at least $1 - c_\varepsilon/n \ge \frac{1}{2}$. The event $N \ge b$ depends only on the builds before $b$, so it is independent of $W_b$. Hence
$$ \mathbb{E}\sum_{b=1}^{N} W_b = \sum_{b \ge 1} \mathbb{E}W_b\,\mathbb{P}(N \ge b) \le n\Bigl(3 + \frac{6}{\varepsilon} + \frac{Lc_\varepsilon}{r^2}\Bigr)\sum_{b \ge 1} 2^{-(b-1)} , $$
and the last sum is $2$.
:::

Since $L$ grows only like $\log r$, the term $Lc_\varepsilon/r^2$ tends to $0$, and part 4 gives the number $C(\varepsilon)$. The constants are crude: for $\varepsilon = 0.1$ we get $c_\varepsilon \approx 7.7 \cdot 10^6$. The test `TestCuckooRuns` inserts the keys $0, \dots, 9999$ with $r = 11\,000$ and $L = 591$, in $100$ runs drawn from the generator `rand.NewPCG(2026, 11000)`. No run needed a rehash, and a run made about $1.57$ placements per key.

The proof uses fully random functions in @lem:hash-cuckoo-paths, where all keys of a path are independent. Pagh and Rodler used instead a family of Siegel that, with probability $1 - O(1/n^2)$, acts like fully random functions on every set of $n^\delta$ keys, for a constant $\delta > 0$. Its functions take constant time, but the constant is not small [@paghrodler2004, Section 2.1 and Appendix A]. @sec:hash-known names a simpler family that is proved to work.

::: pitfall pit:hash-cuckoo-load (The load must stay below one half)
The condition $r \ge (1 + \varepsilon)n$ means that less than half of the $2r$ cells are used, so that the sums of @lem:hash-cuckoo-paths converge. This is not only a weakness of the proof. In the runs of @exr:hash-cuckoo-compute with $r = 0.9n$, almost no set of keys could be placed, although the tables had $1.8n$ cells.
:::

::: check chk:hash-cuckoo

1. In @ex:hash-cuckoo-insert, where do the five keys lie after the insertion of $E$?
2. Compute $L$ for $r = 11\,000$ and $\varepsilon = 0.1$.
3. Why does a rehash insert the old keys in their old order in the proof of part 4?
:::
