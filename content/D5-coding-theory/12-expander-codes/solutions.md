---
title: Solutions
---

## Check yourself

::: answer chk:expc-opening
1. The positions whose column has an odd number of ones: 1, 2, 4 and 7.
2. For the even weight code, five positions are joined to one check. For the repetition code, check $j$ is joined to the positions $j$ and $j + 1$, for $j = 1, \dots, 4$. This graph is a path.
3. It is 1, since the word with a single letter 1 at this position is a codeword.
:::

::: answer chk:expc-ldpc
1. $m = 4 \cdot 600/6 = 400$. Since $c$ is even, the dimension is at least $600 - 400 + 1 = 201$.
2. Each row is a nonzero word of the simplex code, so it has weight 4. The entries of one column of $H$ in all seven sums are the values of a nonzero linear form, so four of them are 1. The bound gives dimension at least $7 - 7 + 1 = 1$, but the dimension is 4.
3. It has 5000 ones among $500 \cdot 1000$ entries, so the density is $0.01$.
:::

::: answer chk:expc-expanders
1. The bound gives $|N(S)| \ge 33 - 3 = 30$, so there are at least $2 \cdot 30 - 33 = 27$ unique neighbours. The theorem with $\alpha = 3/4$ gives more than $16.5$.
2. The pair has 3 neighbours, so $3 > 6\alpha$, that is, $\alpha < 1/2$.
3. $1/c < 0.1$, so $c \ge 11$.
:::

::: answer chk:expc-distance
1. $\gamma n = 20$, so the distance is at least 21.
2. It needs $\alpha = 3/4 < 1 - 1/c$ in @thm:expc-random. For $c = 4$ this fails, so @thm:expc-random does not apply.
3. There are $\lceil 7/3 \rceil = 3$ new checks. If they are all satisfied, then their sum, the old check, is satisfied too.
:::

::: answer chk:expc-flipping
1. $\gamma n/2 = 10$ errors.
2. No. It has two unsatisfied and two satisfied checks, and the algorithm needs more unsatisfied ones.
3. There were more than $\gamma n/2$ errors at the start. By the proof, more than $\gamma n$ letters are wrong at the end.
:::

::: answer chk:expc-spectral
1. It says $|e(S, T) - 14| \le 4$. The true value is 16, since all pairs are joined.
2. The code of all words of even weight. Then $\delta_0 = 2/10 = 0.2$, which is less than $\lambda/d = 0.4$, so the bound is negative and says nothing.
3. Only that the rate is at least 0.
:::

::: answer chk:expc-limits
1. The encoder with a generator matrix. @prop:expc-spielman gives other codes with a linear encoder.
2. This does not follow. One pattern in a thousand can fail, and such patterns can exist at a much smaller number of errors, as in @pit:expc-single.
3. The probability that a received letter is wrong, and an erased letter.
:::

## Exercises

::: solution exr:expc-extended-tanner
The positions 1, 2 and 4 have degree 2, the positions 3, 5 and 6 have degree 3, position 7 has degree 4, and position 8 has degree 1. Three checks have degree 4 and one has degree 8. A $(2, 4)$-regular graph with 8 positions has 4 checks. Since $c = 2$ is even, its code has dimension at least $8 - 4 + 1 = 5$ by @prop:expc-ldpc-rate, and not 4.
:::

::: solution exr:expc-rate-36
$m = 3 \cdot 1200/6 = 600$, so the dimension is at least 600. For $(4, 8)$ again $m = 600$. Now $c$ is even, so the dimension is at least 601.
:::

::: solution exr:expc-no-unique
A single position has a unique neighbour. A pair $\{i, j\}$ without a unique neighbour would have equal columns, and the columns are different. So the size is at least 3. The set $\{1, 2, 3\}$ has no unique neighbour: check 1 reads 1 and 3, and check 2 reads 2 and 3. There are others, such as $\{3, 5, 6\}$.

The set $\{3, 5, 7\}$ has three edges to check 1, and two edges to each of the checks 2 and 3, so it has no unique neighbour. But 3 is odd, so the word is not a codeword. The proof uses only one direction: a codeword gives a set without unique neighbours.
:::

::: solution exr:expc-flip-seven
With an error at position 7 all three checks are unsatisfied, so all positions are ready. The queue flips position 1, then 2, then 4, and each flip satisfies one check. The algorithm ends at $1101001$, a codeword of weight 4, and not at 0. With an error at position 3 the checks 1 and 2 are unsatisfied. The algorithm flips 1 and 2 and ends at $1110000$. In the same way the errors at 5 and 6 go wrong. Only the errors at 1, 2 and 4 are corrected: then one check is unsatisfied, and among its positions only the wrong one has no satisfied check. The syndrome decoder corrects all seven.
:::

::: solution exr:expc-irregular
The number of edges is $\bar{c} n = \bar{d} m$. So $m/n = \bar{c}/\bar{d}$, and the rate is at least $1 - m/n$. In the example $\bar{c} = 5/2$ and $\bar{d} = 5$, so the bound is $1/2$.
:::

::: solution exr:expc-one-or-two
Let $b_1$ and $b_2$ be the numbers of checks with one and with two edges to $S$. The other checks of $N(S)$ have at least three. So
$$ c|S| \ge b_1 + 2b_2 + 3(|N(S)| - b_1 - b_2) , $$
that is, $2b_1 + b_2 \ge 3|N(S)| - c|S| > (3\alpha - 1)c|S|$. The left side is at most $2(b_1 + b_2)$. This says something for $\alpha \ge 1/3$, and @thm:expc-unique only for $\alpha \ge 1/2$.
:::

::: solution exr:expc-inner-checks
Let $S$ be the set of the nonzero letters of a nonzero word, and suppose that $|S| \le \gamma n$. At each check of $N(S)$ the letters form a nonzero word of the inner code, so at least $d_0$ edges go to $S$. Then $c|S| \ge d_0|N(S)| > d_0 \alpha c|S| \ge c|S|$, a contradiction. For $d_0 = 2$ take the inner code of all words of even weight. This is @thm:expc-distance for binary codes with checks of degree $d$.
:::

::: solution exr:expc-greedy
There can be up to $m$ flips, and each search takes up to $n$ steps. So the bound is $O(mn)$, which is $O(n^2)$ for fixed $c$.

For the second program keep $c + 1$ lists. List $b$ contains the positions with $b$ unsatisfied checks, and each position knows its place in its list. One flip changes at most $cd$ counts, and each change moves a position to another list in a fixed number of steps. To find a position with the largest count we look at the lists $c, c - 1, \dots$ in turn, which takes at most $c + 1$ steps. So one flip takes $O(cd)$ operations.
:::

::: solution exr:expc-lean
```lean
import Mathlib.Combinatorics.SimpleGraph.LapMatrix
import Mathlib.Basic.Real.Basic

example {V : Type*} [Fintype V] [DecidableEq V] [Nonempty V]
    (G : SimpleGraph V) [DecidableRel G.Adj] {d : ℕ}
    (h : G.IsRegularOfDegree d) :
    (d : ℝ) ∈ spectrum ℝ (G.adjMatrix ℝ) :=
  h.mem_spectrum_adjMatrix ℝ

example {V : Type*} [Fintype V] (G : SimpleGraph V)
    [DecidableRel G.Adj] {d : ℕ}
    (h : G.IsRegularOfDegree d) :
    (G.adjMatrix ℝ).mulVec (fun _ => 1) = fun _ => (d : ℝ) := by
  funext v
  simp [h v]
```
Row $v$ of the matrix has a 1 for each neighbour of $v$. So its product with the all-ones vector is the degree of $v$. A graph with no vertices has no eigenvector, so the first statement needs `Nonempty V`.
:::

::: solution exr:expc-compute
For $c = 5$ the curve is @fig:expc-success. The bound on the flips is a part of @prop:expc-linear-time, so a violation would be a fault of the program. The table shows how many of 1000 words were corrected, from one run for each entry:

| errors | $c = 3$ | $c = 4$ | $c = 5$ | $c = 6$ | $c = 7$ |
| --- | --- | --- | --- | --- | --- |
| 10 | 771 | 900 | 994 | 988 | 999 |
| 20 | 408 | 592 | 965 | 964 | 988 |
| 30 | 78 | 168 | 566 | 602 | 309 |
| 40 | 1 | 9 | 13 | 26 | 0 |

There is one graph for each $c$. The generator is PCG from the Go package `math/rand/v2`, and it starts with seed 1 for each $c$. The test `TestDegrees` in `examples/D5/expander` checks these numbers. For $c = 5$ the graph is $G_{1000}$, but the error patterns differ from those of @fig:expc-success. Another generator gives other numbers.
:::

::: solution exr:expc-cycles
1. The cycle has $s$ positions and $s$ checks. It uses $2s$ of the $cs$ edges at its positions, and they lead to $s$ checks. The other $(c - 2)s$ edges lead to at most $(c - 2)s$ more checks. The sum is $(c - 1)s$.
2. Let $r = \lfloor \log_b n \rfloor + 1$, and suppose that each cycle has more than $2r$ positions. Start at a position and walk $2r$ edges, never back along the last edge. There are $c(d - 1)b^{r-1} > b^r$ such walks, and each ends at a position. Two walks with the same end, or a walk that meets itself, would give a cycle with at most $4r$ edges, so with at most $2r$ positions. So all ends are different, and $n > b^r > n$. This is a contradiction.
3. For large $n$ the number in part 2 is at most $\gamma n$. The positions of the cycle form a set $S$ of size $s \le \gamma n$ with $|N(S)| \le (c - 1)s = (1 - 1/c)cs \le \alpha cs$.
:::

::: solution exr:expc-larger-radius
Repeat the proof of @thm:expc-flipping. If $0 < v \le k$, then $u > (2\alpha - 1)cv \ge cv/2$, so some position is ready. At the start $1 \le v_0 \le (2\alpha - 1)k \le k$ and $u_0 \le cv_0 \le (2\alpha - 1)ck$. If $v > k$ at some time, then $v = k$ earlier, with $u > (2\alpha - 1)ck \ge u_0$. This is a contradiction.

For $\alpha$ near 1 the radius is near $\gamma n$, while half of the bound $\gamma n$ for the distance is $\gamma n/2$. So for such $\alpha$ the distance is in truth about $2\gamma n$ or more.
:::

::: solution exr:expc-independent
1. For an independent set $S \ne \varnothing$ we have $e(S, S) = 0$. So $d|S|^2/N \le \lambda|S|$, and $|S| \le \lambda N/d$.
2. With $a_1^2 = |S|^2/N$ we have $\sum_{k \ge 2} a_k^2 = |S| - |S|^2/N$. So $0 = e(S, S) \ge d|S|^2/N - \lambda(|S| - |S|^2/N)$. Divide by $|S|$: $(d + \lambda)|S|/N \le \lambda$.
3. For $K_N$ we have $d = N - 1$ and $\lambda = 1$, so the bound is 1. For $C_4$ the eigenvalues are $2, 0, 0, -2$. So $\lambda = 2$, and the bound is $4 \cdot 2/4 = 2$, the size of one side.
:::

::: solution exr:expc-bipartite-edges
1. If $(x, y)$ is an eigenvector for $\mu$, with $x$ on the left and $y$ on the right, then $(x, -y)$ is one for $-\mu$. So the eigenvalues come in pairs. Take $\mathbf{q}_1 = (\mathbf{1}, \mathbf{1})/\sqrt{2N}$ for $d$ and $\mathbf{q}_{2N} = (\mathbf{1}, -\mathbf{1})/\sqrt{2N}$ for $-d$. All other eigenvalues have size at most $\lambda$. In the sum of @lem:expc-mixing the two terms are $\frac{d|S||T|}{2N}$ each, and their sum is $d|S||T|/N$. The other terms are at most $\lambda\sqrt{|S||T|}$ by the Cauchy-Schwarz inequality.
2. Let $F$ be the set of the edges with nonzero letters, and let $S$ and $T$ be their left and right ends. Then $|F| \ge \delta_0 d|S|$ and $|F| \ge \delta_0 d|T|$, so $|F| \ge \delta_0 d\sqrt{|S||T|}$. Also $|F| \le e(S, T)$. With $z = \sqrt{|S||T|}$ part 1 gives $\delta_0 dz \le dz^2/N + \lambda z$. So $z \ge N(\delta_0 - \lambda/d)$, and $|F| \ge \delta_0 dz \ge n\delta_0(\delta_0 - \lambda/d)$.
:::

::: solution exr:expc-peel
1. Let $t_j$ be the number of edges from check $j$ to $S$. Then $\ell = \sum_{j \in N(S)} (t_j - 1)$. If we remove $i$, the loss falls by the number $f_i$ of checks of $i$ with $t_j \ge 2$. The sum of all $f_i$ is the sum of $t_j$ over the checks with $t_j \ge 2$. Since $t_j \le 2(t_j - 1)$ there, it is at most $2\ell$. So some $f_i \le 2\ell/r$, and $f_i$ is an integer.
2. The number $\ell - \lfloor 2\ell/r \rfloor$ does not fall when $\ell$ grows by 1, since $2/r \le 1$. So a set of size $r$ with loss at least $\ell_r$ contains a set of size $r - 1$ with loss at least $\ell_{r-1}$. Go down to one position, which has loss 0. The algorithm builds the same chain upwards.
3. The loss is at least $\ell_4 = 20 - 13 = 7$. Then $\ell_3 = 7 - 3 = 4$, $\ell_2 = 4 - 2 = 2$ and $\ell_1 = 2 - 2 = 0$.
:::

::: hint exr:expc-paper
1. A position of $A$ has at least $c/2$ satisfied checks, and a satisfied check in $N(V)$ has at least two edges to $V$.
2. A position of $B$ has more than $c/2$ unsatisfied checks, and they all lie in $N(V)$.
3. If $v + b > k$, take a part $B'$ of $B$ with $v + |B'| = k$, and use the expansion of $V \cup B'$. This gives $v > (1/2 + 2\varepsilon)k$. Then use the expansion of $V \cup B$. The wrong positions after the round are $A \cup B$.
4. After $t$ rounds fewer than $(1 - 4\varepsilon)^t k$ positions are wrong, or none. So $O(\log n)$ rounds are enough.
:::
