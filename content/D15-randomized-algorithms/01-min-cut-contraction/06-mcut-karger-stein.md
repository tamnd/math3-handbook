---
title: The algorithm of Karger and Stein
---

Look again at @fig:mcut-survive. The first contractions are safe: from 10 vertices to 7 the minimum cut survives with probability at least $7 \cdot 6/(10 \cdot 9) = 7/15$, while the five factors after that give only $1/21$ together. Repeated runs of @alg:mcut-contract repeat the safe part as often as the risky part. Karger and Stein do the safe part once and repeat the risky part [@kargerstein1996]. They contract until about $n/\sqrt{2}$ vertices are left, where the cut still survives with probability about $1/2$. Then they branch into two independent copies of the rest, and they do the same in each copy.

## The algorithm

::: algorithm alg:mcut-karger-stein (The Karger-Stein algorithm)
1. given a connected multigraph $G$ with $n \ge 2$ vertices
2. if $n \le 6$, return the cut of one run of @alg:mcut-contract on $G$
3. let $t = \lceil 1 + n/\sqrt{2} \, \rceil$
4. do twice, with new random numbers:
5. | contract random edges as in @alg:mcut-contract until $t$ vertices are left, and call the result $H$
6. | apply this algorithm to $H$, and turn the cut of $H$ into the cut of $G$ between the same groups
7. return the smaller of the two cuts of $G$
:::

This is the **Karger-Stein algorithm**. Line 2 must include $n = 6$, since $\lceil 1 + 6/\sqrt{2} \, \rceil = \lceil 5.24 \rceil = 6$ and line 5 would do nothing. For $n \ge 7$ we have $n(1 - 1/\sqrt{2}) > 2$, so $1 + n/\sqrt{2} < n - 1$ and $t \le n - 1$. Also $t \ge \lceil 1 + 7/\sqrt{2} \, \rceil = 6$. The program computes $t$ with integers only: $t - 1$ is the least integer $u$ with $2u^2 \ge n^2$.

```go file=examples/D15/mincut/mincut.go region=karger-stein
func KargerStein(g Graph, rnd *rand.Rand) []bool {
    if g.N <= 6 || len(g.Edges) == 0 {
        return Run(g, rnd)
    }
    t := KSSize(g.N)
    var best []bool
    for try := 0; try < 2; try++ { // two independent branches
        h, group := Contract(g, t, rnd)
        s := KargerStein(h, rnd) // a cut of h, as a set of groups
        side := make([]bool, g.N)
        for v := range side {
            side[v] = s[group[v]]
        }
        if best == nil || CutSize(g, side) < CutSize(g, best) {
            best = side
        }
    }
    return best
}
```

All the calls at the same depth of the recursion work on the same number of vertices. Let $n_0 = n$, let $n_{d+1} = \lceil 1 + n_d/\sqrt{2} \, \rceil$ while $n_d \ge 7$, and let $D$ be the first index with $n_D \le 6$. The calls form a full binary tree of depth $D$, with $2^d$ calls on $n_d$ vertices at depth $d$. @fig:mcut-recursion draws the tree for $n = 16$.

::: figure fig:mcut-recursion {fig=d15-mcut-recursion width=0.95}
The calls of the Karger-Stein algorithm for $n = 16$. Each dot is a call. On the left is the number of vertices at each depth, from 16 through 13, 11, 9, 8 and 7 down to 6. On the right is the number of calls at that depth, from 1 to 64. Each of the 64 calls at the bottom contracts its multigraph to 2 vertices.
:::

## Time and success

For the time we need a contraction that costs $O(n^2)$ steps. Keep the multigraph as an $n \times n$ table $M$ of the numbers of parallel edges, with the degrees and the number $m$ of edges. Choose a vertex $u$ with probability $\deg(u)/2m$, and then a vertex $v$ with probability $M[u][v]/\deg(u)$. The pair $\{u, v\}$ comes out with probability $M[u][v]/2m + M[v][u]/2m = M[u][v]/m$, as line 3 of @alg:mcut-contract asks. Each choice reads one row, and a merge adds one row and one column to another, in $O(n)$ steps. So a contraction from $n$ to any $t$ vertices takes $O(n^2)$ steps; @exr:mcut-matrix gives the details.

::: theorem thm:mcut-karger-stein (Karger and Stein) {lean="none: planned for Math3/D15/Ch01MinCut.lean, which is not written yet"}
Let $G$ be a connected multigraph with $n \ge 2$ vertices.

1. @alg:mcut-karger-stein returns a minimum cut of $G$ with probability at least $1/(\log_2 n + 19)$.
2. If a call on $n_d$ vertices does at most $c \, n_d^2$ steps outside its two recursive calls, then the algorithm takes $O(n^2 \log n)$ steps.
3. $\lceil (\log_2 n + 19) \ln n \rceil$ independent runs, which keep the smallest cut, give a minimum cut with probability at least $1 - 1/n$, in $O(n^2 \log^3 n)$ steps.
:::

The proof has four steps.

1. One branch keeps a fixed minimum cut through line 5 with probability above $1/2$.
2. Induction on the height $h$ shows that a call at height $h$ succeeds with probability at least $q_h$, where $q_0 = 1/15$ and $q_{h+1} = q_h - q_h^2/4$.
3. With $y_h = 4/q_h$, each step adds $1 + 1/(y_h - 1) \le 2$ to $y_h$, so $q_h \ge 2/(30 + h)$.
4. The depth is $D < 2\log_2 n + 6.09$, and the sizes $n_d$ give the time.

::: proof
One branch first. Let $n \ge 7$ and let $C$ be a minimum cut of $G$, with $k = |C|$. The proof of @thm:mcut-karger, stopped when $t$ vertices are left, shows that $C$ survives line 5 with probability at least
$$ \prod_{i=t+1}^{n} \Bigl(1 - \frac{2}{i}\Bigr) = \prod_{i=t+1}^{n} \frac{i - 2}{i} = \frac{t(t - 1)}{n(n - 1)} , $$
since all the factors from $t + 1$ to $n - 2$ cancel. Here $t - 1 \ge n/\sqrt{2}$, so $t(t-1) > (t - 1)^2 \ge n^2/2 > n(n-1)/2$, and the product is larger than $1/2$. If $C$ survives, then $C$ is a cut of $H$ with $k$ edges. Each cut of $H$ is a cut of $G$ with the same edges, so $\lambda(H) = k$, and each minimum cut of $H$ is a minimum cut of $G$.

Success. Let $q_0 = 1/15$ and $q_{h+1} = 1 - (1 - q_h/2)^2 = q_h - q_h^2/4$. We show by induction on $h$ that a call at height $h = D - d$ in the tree returns a minimum cut with probability at least $q_h$, for each connected multigraph with $n_d$ vertices. For $h = 0$ we have $2 \le n_D \le 6$, and by @thm:mcut-karger line 2 succeeds with probability at least $2/(6 \cdot 5) = 1/15$. For $h \ge 1$, consider one branch. Its line 5 keeps a fixed minimum cut with probability at least $1/2$. Given $H$, the call of line 6 uses new random numbers, and it returns a minimum cut of $H$ with probability at least $q_{h-1}$, by induction. So the branch returns a minimum cut of $G$ with probability at least $q_{h-1}/2$. The two branches are independent, and line 7 keeps a minimum cut if one branch finds one. So the call fails with probability at most $(1 - q_{h-1}/2)^2$, and it succeeds with probability at least $q_h$.

Next we bound $q_h$ from below. Let $y_h = 4/q_h$, so $y_0 = 60$. From $q_{h+1} = q_h(1 - q_h/4) = q_h (1 - 1/y_h)$ we get
$$ y_{h+1} = \frac{y_h}{1 - 1/y_h} = \frac{y_h^2}{y_h - 1} = y_h + 1 + \frac{1}{y_h - 1} . $$
So the $y_h$ grow, $y_h - 1 \ge 59$, and $y_{h+1} \le y_h + 2$. Hence $y_h \le 60 + 2h$ and $q_h \ge 4/(60 + 2h) = 2/(30 + h)$.

Depth. Let $c_0 = 4 + 2\sqrt{2}$, so that $c_0 (1 - 1/\sqrt{2}) = 2$. From $n_{d+1} \le 2 + n_d/\sqrt{2}$ we get $n_{d+1} - c_0 \le (n_d - c_0)/\sqrt{2}$, and so $n_d - c_0 \le (n - c_0)/2^{d/2}$. If $D \ge 1$, then $n_{D-1} \ge 7$, and
$$ 3 - 2\sqrt{2} = 7 - c_0 \le n_{D-1} - c_0 < \frac{n}{2^{(D-1)/2}} . $$
So $2^{(D-1)/2} < n/(3 - 2\sqrt{2}) = (1 + \sqrt{2})^2 n$, and
$$ D < 1 + 2\log_2 n + 4 \log_2 (1 + \sqrt{2}) < 2 \log_2 n + 6.09 , $$
since $4\log_2(1 + \sqrt{2}) \approx 5.086$. This holds for $D = 0$ too. The root has height $D$, so it succeeds with probability at least
$$ q_D \ge \frac{2}{30 + D} > \frac{2}{36.09 + 2\log_2 n} > \frac{1}{\log_2 n + 19} . $$
This proves part 1.

Time. By $(a + b)^2 \le 2a^2 + 2b^2$ and $n_d \le c_0 + n/2^{d/2}$, we have $n_d^2 \le 2c_0^2 + 2n^2/2^d$. The $2^d$ calls at depth $d$ do at most $c \, 2^d n_d^2$ steps outside their recursive calls, so all calls together do at most
$$
\begin{aligned} \sum_{d=0}^{D} c \, 2^d \Bigl(2c_0^2 + \frac{2n^2}{2^d}\Bigr) &= 2c \, c_0^2 \, (2^{D+1} - 1) + 2c \, n^2 (D + 1) \\ &< 4c \, c_0^2 \, 2^{6.09} n^2 + 2c \, n^2 (2\log_2 n + 7.09) , \end{aligned}
$$
by the bound on $D$. This is $O(n^2 \log n)$, which is part 2.

Part 3. One run succeeds with probability $q \ge 1/(\log_2 n + 19)$, and its error is one-sided. By @prop:mcut-amplify, $k = \lceil (\log_2 n + 19) \ln n \rceil$ runs fail with probability at most $e^{-qk} \le e^{-\ln n} = 1/n$. Here $k = O(\log^2 n)$, and each run takes $O(n^2 \log n)$ steps.
:::

::: example ex:mcut-ks7 (Seven vertices)
For $n = 7$ the algorithm contracts twice and independently to $\lceil 1 + 7/\sqrt{2} \, \rceil = 6$ vertices, and each copy then makes one run of @alg:mcut-contract by line 2. A fixed minimum cut survives the contraction to 6 vertices with probability at least $\frac{6 \cdot 5}{7 \cdot 6} = \frac57$. The run on 6 vertices then returns it with probability at least $\frac{1}{15}$. So each branch returns it with probability at least $\frac57 \cdot \frac{1}{15} = \frac{1}{21}$. The two independent branches give at least $1 - (20/21)^2 = 41/441 \approx 0.093$. One run of @alg:mcut-contract on 7 vertices has the bound $1/21 \approx 0.048$, and the two branches nearly double it, for about twice the work.
:::

::: example ex:mcut-ks16 (The recursion for 16 vertices)
For $n = 16$ the sizes are $16, 13, 11, 9, 8, 7, 6$, so $D = 6$, as in @fig:mcut-recursion. The six contractions keep a fixed minimum cut with the probabilities $\frac{13 \cdot 12}{16 \cdot 15} = \frac{13}{20}$, then $\frac{55}{78}$, $\frac{36}{55}$, $\frac79$, $\frac34$ and $\frac57$, each above $1/2$. Our program applies the recurrence with these exact factors and with $2/(6 \cdot 5) = 1/15$ at the bottom, and gets a success probability of at least $0.3657$. One run of @alg:mcut-contract has the bound $1/120$, and 55 runs are needed to reach $0.3657$ with it. Count one step for each entry of a table, and let one contraction of $n_d$ vertices cost $n_d^2$ steps. Each call above the bottom makes two contractions, and each of the 64 calls at the bottom makes one run on 6 vertices. So the tree costs $\sum_{d=0}^{5} 2^{d+1} n_d^2 + 2^6 \cdot 6^2 = 10940$ steps, against $55 \cdot 16^2 = 14080$ for the 55 runs.
:::

The gain grows with $n$. For $n = 100$ the tree has depth 12, and the same computation gives a success probability of at least $0.3088$. With the exact form $(1 - 0.3088)^k \le 1/100$, thirteen runs reach an error of at most $1/100$, against 22794 runs of @alg:mcut-contract in @ex:mcut-hundred. For $n = 10^6$ the depth is 39 and the bound is $0.1035$, while $1/(\log_2 n + 19)$ is only $0.0257$. @exr:mcut-ks-recurrence shows that the recurrence of the proof gives about $2/\log_2 n$ for large $n$, so part 1 is weaker than the recurrence by a factor of about 2.

The recursion also needs little memory. Run the two copies one after the other, and keep only the tables on the path from the root to the current call. As in the proof, the table at depth $d$ has $n_d^2 \le 2c_0^2 + 2n^2/2^d$ entries. So the path holds at most $2c_0^2 (D + 1) + 4n^2 = O(n^2)$ entries, the size of the table of $G$ up to a constant factor.

The factor $1/\sqrt{2}$ balances the two copies against the risk of each contraction. Suppose that each call contracted to about $n/2$ vertices instead. A fixed minimum cut would then survive each contraction with probability about $1/4$, and the recurrence of the proof would become
$$ p(n) \ge 1 - \Bigl(1 - \frac{p(n/2)}{4}\Bigr)^2 = \frac{p(n/2)}{2} - \frac{p(n/2)^2}{16} . $$
The bound would halve at each of the about $\log_2 n$ levels and end of order $1/n$. One run would take $O(n^2)$ steps, but an error of $1/n$ would need of order $n \ln n$ runs. With $1/\sqrt{2}$, each of the two copies keeps the cut with probability about $1/2$, and $2 \cdot \frac12 = 1$. The proof shows that the bound then falls only to order $1/\log_2 n$.

::: check chk:mcut-karger-stein

1. Compute the sizes $n_d$ and the depth $D$ for $n = 30$.
2. Compute $q_1$ from $q_0 = 1/15$, as a fraction.
3. Why does a minimum cut of $H$ give a minimum cut of $G$ only when a minimum cut of $G$ has survived?
:::
