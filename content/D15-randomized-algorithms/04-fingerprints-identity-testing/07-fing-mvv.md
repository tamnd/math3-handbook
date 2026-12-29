---
title: Matching in parallel
---

Now we put the pieces together. The algorithm of Mulmuley, Vazirani and Vazirani [@mulmuley1987] finds a perfect matching in a bipartite graph $G$ with $n$ vertices on each side and $m$ edges. Its plan has four lines.

1. Give each edge a random weight from $\{1, \dots, 2m\}$. By @thm:fing-isolation, with probability at least $\frac{1}{2}$ one perfect matching $M$ is lighter than all others.
2. Put $2^{w(e)}$ in the Edmonds matrix in place of the variable of each edge $e$. In the determinant, the term of $M$ is then the smallest power of $2$.
3. Compute the determinant and all its minors at once, in parallel.
4. Let each edge decide by itself, from one minor, whether it lies in $M$.

## The theorem

Let $G$ have the left vertices $u_1, \dots, u_n$, the right vertices $v_1, \dots, v_n$, and a positive integer weight $w(ij)$ on each edge $u_i v_j$. The weight of a perfect matching $\sigma$ is $w(\sigma) = \sum_i w(i\sigma(i))$. Let $B$ be the $n \times n$ matrix with
$$ B_{ij} = 2^{w(ij)} \text{ if } u_i v_j \text{ is an edge}, \qquad
    B_{ij} = 0 \text{ otherwise} . $$
Let $B^{(ij)}$ be $B$ without row $i$ and column $j$, so that $\det B^{(ij)}$ is a [[minor|minor]] of $B$.

::: theorem thm:fing-mvv-matching (Mulmuley, Vazirani and Vazirani) {lean="none: planned for Math3/D15/Ch04Fingerprints.lean, which is not written yet"}
Suppose that $G$ has exactly one perfect matching $M$ of minimum weight, and let $W$ be its weight. Then:

1. $\det B \ne 0$, and $2^W$ is the largest power of $2$ that divides $\det B$;
2. an edge $u_i v_j$ lies in $M$ if and only if $\bigl|\det B^{(ij)}\bigr| \, 2^{w(ij)} / 2^W$ is an odd integer.
:::

::: proof
Part 1. By @eq:det-formula, $\det B = \sum_\sigma \operatorname{sgn}(\sigma) \prod_i B_{i\sigma(i)}$. As in the proof of @prop:fing-edmonds, the product for $\sigma$ is $0$ unless $\sigma$ is a perfect matching, and then it is $2^{w(\sigma)}$. The term of $M$ is $\pm 2^W$. Every other perfect matching has the weight $W + 1$ or more, since the weights are integers and $M$ is the only matching of weight $W$. So its term is a multiple of $2^{W+1}$. Hence $\det B = 2^W (\pm 1 + 2k)$ for an integer $k$. The number $\pm 1 + 2k$ is odd, so it is not $0$, and part 1 follows.

Part 2. Fix an edge $u_i v_j$. Let $B'$ be the matrix $B$ with row $i$ changed: keep the entry $B_{ij} = 2^{w(ij)}$, and put $0$ at every other place of row $i$. The cofactor expansion along row $i$ (@prop:cofactor-expansion) has only one nonzero term, so
$$ \det B' = (-1)^{i+j} \, 2^{w(ij)} \det B^{(ij)} . $$
By @eq:det-formula, a permutation $\sigma$ gives a nonzero term in $\det B'$ only if $\sigma(i) = j$ and $\sigma$ is a perfect matching. Its term is the same as in $\det B$. So
$$ \det B' = \sum_{\sigma \text{ perfect matching}, \ \sigma(i) = j}
    \operatorname{sgn}(\sigma) \, 2^{w(\sigma)} . $$
If $u_i v_j \in M$, this sum contains the term $\pm 2^W$ of $M$, and all its other terms are multiples of $2^{W+1}$. So $\det B' = 2^W \cdot (\text{odd})$. If $u_i v_j \notin M$, every term is a multiple of $2^{W+1}$, so $\det B' = 2^W \cdot (\text{even})$, where the even number can be $0$. Since $\bigl|\det B^{(ij)}\bigr| \, 2^{w(ij)} = |\det B'|$, part 2 follows.
:::

The numbers stay small enough. With weights at most $N$, each entry of $B$ has at most $N + 1$ bits. Each of the at most $n!$ terms of $\det B$ is at most $2^{nN}$, and $n! \le n^n$. So $|\det B| \le n^n 2^{nN}$, and $\det B$ has at most $nN + n \log_2 n + 1$ bits. The minors have fewer.

## The algorithm

::: algorithm alg:fing-mvv (Parallel perfect matching)
1. for each edge $e$, in parallel: choose $w(e)$ uniformly from $\{1, \dots, N\}$, with $N = 2m$
2. form $B$ with $B_{ij} = 2^{w(ij)}$ for each edge $u_i v_j$, and $B_{ij} = 0$ otherwise
3. compute $\det B$ and all the minors $\det B^{(ij)}$, in parallel
4. if $\det B = 0$, output "failure" and stop; otherwise let $2^W$ be the largest power of $2$ that divides $\det B$
5. for each edge $u_i v_j$, in parallel: put it in $M'$ if $\bigl|\det B^{(ij)}\bigr| 2^{w(ij)} / 2^W$ is an odd integer
6. if $M'$ is a perfect matching, output $M'$; otherwise output "failure"
:::

::: proposition prop:fing-mvv-success (Success of the parallel algorithm) {lean="none: planned for Math3/D15/Ch04Fingerprints.lean, which is not written yet"}
Let $G$ be a bipartite graph with $n$ vertices on each side, $m$ edges and a perfect matching. Then @alg:fing-mvv outputs either "failure" or a perfect matching of $G$, and it outputs a perfect matching with probability at least $\frac{1}{2}$.
:::

::: proof
Line 6 outputs $M'$ only if it is a perfect matching. Let $\mathcal{F}$ be the family of the perfect matchings of $G$, as sets of edges. It is a nonempty family of subsets of the $m$ edges. By @thm:fing-isolation with $N = 2m$, the matching of minimum weight is unique with probability at least $1 - \frac{m}{2m} = \frac{1}{2}$. In this case, @thm:fing-mvv-matching shows that line 4 finds the right $W$ and that line 5 gives $M' = M$. So line 6 outputs $M$.
:::

Each line is a parallel step. Lines 1, 2, 5 and 6 work on each entry or edge separately, and with polynomially many processors each takes time $O(\log n)$. Line 3 uses the algorithm of Pan from @sec:fing-isolation, with entries of $\ell = 2m + 1$ bits: time $O(\log^2 n)$ on $O(n^{3.5} m)$ processors. So a perfect matching can be found in RNC. This is the **RNC matching algorithm**. Its answer, when it gives one, is always right, and $j$ independent runs all fail with probability at most $2^{-j}$.

For general graphs, Mulmuley, Vazirani and Vazirani use the Tutte matrix with the entries $\pm 2^{w(ij)}$ in the same way. Then $2^{2W}$ is the largest power of $2$ that divides the determinant [@mulmuley1987]. Here we prove only the bipartite case. We checked the general statement on $2000$ random graphs with $4$ or $6$ vertices, each pair joined with probability $0.6$ and weights from $\{1, \dots, 2m\}$, seed PCG $(2026, 6)$. In all $1577$ graphs with a unique perfect matching of minimum weight, $2^{2W}$ was the largest power of $2$ that divides the determinant.

We also ran the steps of @alg:fing-mvv on $1000$ random bipartite graphs. Each graph had $n$ vertices on each side, with $n$ uniform from $\{3, 4, 5, 6\}$, and each of the $n^2$ edges with probability $0.6$. The weights came from $\{1, \dots, 2m\}$, and the seed was PCG $(2026, 1000)$. Of the $1000$ graphs, $830$ had a perfect matching. In $798$ of them the matching of minimum weight was unique, and the algorithm returned it every time. This is $96\%$, far above the bound $\frac{1}{2}$. In the other $32$ graphs, $\det B$ was $0$ in $6$ cases, and in none of these $32$ graphs did the algorithm return a matching of minimum weight. The Go code below runs lines 2 to 5.

```go file=examples/D15/fingerprint/fingerprint.go region=mvv
// MVVMatrix returns the matrix B with B_ij = 2^w(ij) on the edges and 0 elsewhere.
func MVVMatrix(adj [][]bool, w [][]int) [][]*big.Int {
    n := len(adj)
    b := make([][]*big.Int, n)
    for i := range b {
        b[i] = make([]*big.Int, n)
        for j := range b[i] {
            b[i][j] = new(big.Int)
            if adj[i][j] {
                b[i][j].Lsh(big.NewInt(1), uint(w[i][j]))
            }
        }
    }
    return b
}

// Minor returns the determinant of B without row i and column j.
func Minor(b [][]*big.Int, i, j int) *big.Int {
    var sub [][]*big.Int
    for r := range b {
        if r == i {
            continue
        }
        var row []*big.Int
        for c := range b[r] {
            if c != j {
                row = append(row, b[r][c])
            }
        }
        sub = append(sub, row)
    }
    return DetBig(sub)
}

// MVV runs the steps of the algorithm of Mulmuley, Vazirani and Vazirani on a bipartite graph with weights. It
// returns W, the exponent of the largest power of 2 that divides det B, and sigma. For each row i, sigma[i] is the
// last j for which |minor_ij| 2^w(ij) / 2^W is an odd integer, or -1 if there is no such j. If the matching of
// minimum weight is unique, the edges i sigma[i] form it. If det B = 0 it returns ok = false. Each edge is tested
// on its own, so on a parallel machine all the tests run at once.
func MVV(adj [][]bool, w [][]int) (W int, sigma []int, ok bool) {
    b := MVVMatrix(adj, w)
    d := DetBig(b)
    if d.Sign() == 0 {
        return 0, nil, false
    }
    W = int(new(big.Int).Abs(d).TrailingZeroBits())
    n := len(adj)
    sigma = make([]int, n)
    for i := range sigma {
        sigma[i] = -1
    }
    for i := 0; i < n; i++ {
        for j := 0; j < n; j++ {
            if !adj[i][j] {
                continue
            }
            t := new(big.Int).Abs(Minor(b, i, j))
            t.Lsh(t, uint(w[i][j]))
            if t.Sign() != 0 && t.TrailingZeroBits() == uint(W) {
                sigma[i] = j // the edge ij passes the test
            }
        }
    }
    return W, sigma, true
}
```

::: example ex:fing-mvv-k33 (The minors for the three by three graph)
Take $K_{3,3}$ with the weights of @ex:fing-isolation-k33. The matching $123$ of weight $W = 10$ is the unique one of minimum weight. The other matchings have the weights $16, 18, 27, 21, 24$. So
$$ \det B = 2^{10} - 2^{16} - 2^{18} + 2^{27} + 2^{21} - 2^{24}
    = 119211008 = 2^{10} \cdot 116417 , $$
with the sign $+1$ for $123$, $231$, $312$ and $-1$ for $132$, $213$, $321$. The number $116417$ is odd, as part 1 of @thm:fing-mvv-matching says. The nine minors $\det B^{(ij)}$, row by row, are
$$ \begin{matrix} -8064 & -1046528 & -3584 \\
    -57344 & -8388096 & -262016 \\
    57344 & -126976 & -4080 \end{matrix} $$
For example $\det B^{(11)} = 2^1 \cdot 2^6 - 2^9 \cdot 2^4 = -8064 = -2^7 \cdot 63$. So $\bigl|\det B^{(11)}\bigr| \, 2^3 = 2^{10} \cdot 63$, and the quotient by $2^{10}$ is the odd number $63$: the edge $u_1 v_1$ passes the test. The exponents of $2$ in $\bigl|\det B^{(ij)}\bigr| \, 2^{w(ij)}$ are
$$ \begin{matrix} 10 & 18 & 21 \\ 18 & 10 & 16 \\
    24 & 16 & 10 \end{matrix} $$
Exactly the three cells of the diagonal have the exponent $W = 10$. So the algorithm returns $M' = \{u_1 v_1, u_2 v_2, u_3 v_3\}$. @fig:fing-mvv shows the weights and the exponents.
:::

::: figure fig:fing-mvv {fig=d15-fing-mvv width=0.85}
Left: $K_{3,3}$ with the weights of @ex:fing-mvv-k33 on its edges; the three edges of the matching of minimum weight $10$ are drawn thick. Right: for each cell $(i, j)$, the exponent of $2$ in $\left|\det B^{(ij)}\right| 2^{w(ij)}$. The three cells with the exponent $W = 10$ are shaded, and they are the three thick edges.
:::

::: pitfall pit:fing-equal-weights (Equal weights)
Without random weights the plan fails. For $K_{2,2}$ with all weights $1$, both perfect matchings have the weight $2$, and $B = \begin{pmatrix} 2 & 2 \\ 2 & 2 \end{pmatrix}$ has $\det B = 0$. The two terms cancel, and line 4 outputs "failure". Ties do not always give $\det B = 0$. Then the set of line 5 need not be a perfect matching, so line 6 checks it.
:::

::: check chk:fing-mvv

1. For $K_{2,2}$ with $w(11) = 1$, $w(12) = 2$, $w(21) = 2$ and $w(22) = 1$, compute $\det B$, $W$ and the four numbers $\bigl|\det B^{(ij)}\bigr| 2^{w(ij)}/2^W$.
2. How many bits can $\det B$ have for $n = 100$ and $m = 5000$?
3. Why does part 2 of @thm:fing-mvv-matching ask for an odd integer, and not only for an integer?
:::
