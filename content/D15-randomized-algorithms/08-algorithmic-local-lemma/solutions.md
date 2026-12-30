---
title: Solutions
---

## Check yourself

::: answer chk:alll-opening

1. Yes. They share no variable, and $x_1 = 1$, $x_2 = x_3 = 0$, $x_5 = 1$, $x_6 = x_7 = 0$ makes both false. The clause $C_1$ needs $x_3 = 0$ to be false, and $C_2$ needs $x_3 = 1$.
:::

::: answer chk:alll-resampling

1. The record is $C_1, C_2, C_5, C_5, C_4$. The root is $C_4$. Step $4$ resampled $C_5$, a neighbour of $C_4$, so it is a child of the root. Step $3$ resampled $C_5$, which is near both vertices, so it goes below the deeper one. Steps $2$ and $1$ are not near $C_4$ or $C_5$. So $\tau(5)$ is the path $C_4, C_5, C_5$, with the bound $8^{-3} = 1/512$.
:::

::: answer chk:alll-incompressible

1. There are $2^0 + 2^1 + \dots + 2^6 = 127$ strings of at most $6$ bits. Since $E$ is injective, at most $127$ of the $1024$ inputs have such codes, and $127/1024 < 128/1024 = 1/8$.
:::

::: answer chk:alll-entropy

1. With $110$, the clause $C_5$ is true. The clauses $C_4$ and $C_6$ stay true, since $x_7 = 0$ and $x_{11} = 0$. So call 3 writes $0$ at once, and there is no call 4. The record is $1\,101\,0\,0\,000\,1\,0\,000$, of $14$ bits.
:::

::: answer chk:alll-beyond

1. With one edge the independent sets are $\emptyset$, $\{1\}$ and $\{2\}$, so $q_\emptyset = 1 - p_1 - p_2$. With no edge, $\{1, 2\}$ is also independent, and $q_\emptyset = 1 - p_1 - p_2 + p_1 p_2 = (1 - p_1)(1 - p_2)$.
:::

::: answer chk:alll-prs

1. The first formula is extremal: the first clause is false only with $x_2 = 0$, and the second only with $x_2 = 1$. The second formula is not: $x_1 = x_2 = x_3 = 0$ makes both clauses false.
:::

::: answer chk:alll-sink-free

1. It never stops. The path has $3$ vertices and $2$ edges. A vertex that is not a sink needs an edge out, and each edge is out of one vertex, so every orientation has a sink.
:::

::: answer chk:alll-known

1. With $p = 2^{-k}$, @eq:lll-symmetric asks $k \ge \log_2(D + 1) + \log_2 e$, and the new condition asks $k \ge 2\log_2(D + 1) + 2 + \log_2 e$. That is $\log_2(D + 1) + 2$ more variables, about twice as many for large $D$.
:::

## Exercises

::: solution exr:alll-one-neighbour
@thm:lll-ksat with $d = 1$ asks $e(1 + 1) \le 2^3$, and $2e \approx 5.44$. Directly: a clause that meets no other clause can be made true on its own variables. Two clauses that meet use $v \ge 3$ variables. Each is false for $2^{v-3}$ of the $2^v$ assignments of these variables, so at most $2 \cdot 2^{v-3} < 2^v$ assignments are bad. Choose a good one for each pair; the pairs share no variable.
:::

::: solution exr:alll-dependency
The edges are $C_1C_2$ ($x_3$), $C_1C_4$ ($x_1$), $C_1C_5$ ($x_2$), $C_2C_3$ ($x_5$), $C_3C_4$ ($x_7$) and $C_3C_5$ ($x_6$). The largest degree is $d = 3$, and $e(d + 1) \approx 10.87 > 8$, so @thm:lll-ksat does not apply. A pair can be false together when its shared variable has the same sign in both: $C_1C_4$ with $x_1 = 0$, and $C_2C_3$ with $x_5 = 0$. The other four pairs have opposite signs. So the instance is not extremal.
:::

::: solution exr:alll-mean-length
There are $2^j$ strings of length $j$. If a code word is longer than some string that is not a code word, putting that string in its place keeps $E$ injective and lowers the sum. So the sum is least when $E$ uses all strings of length $0$ to $N - 1$, which are $2^N - 1$, and one of length $N$. Hence the sum of the lengths is at least $\sum_{j=0}^{N-1} j\,2^j + N = (N - 2)2^N + 2 + N$. Divide by $2^N$.
:::

::: solution exr:alll-sink-independent
The events depend on the edges at $u$ and at $v$. These sets are disjoint, since $uv$ is not an edge. Disjoint sets of independent coins give independent events, and the probability is $2^{-d(u) - d(v)}$.
:::

::: solution exr:alll-cycle-orientations
In $C_n$ each vertex needs one of its two edges out. There are $n$ edges and $n$ vertices, so each vertex has exactly one edge out, and the edges all go around in one direction. There are $2$ directions. In $K_{1,3}$ the three leaves need their only edges out, so the centre is a sink.
:::

::: solution exr:alll-lean
The lemma `Fintype.card_fun` turns the left side into $|\mathrm{Bool}|^{|\mathrm{Fin}\,n|}$, and `Fintype.card_bool` and `Fintype.card_fin` give $2$ and $n$. A plain `simp` also proves it. We checked this proof with Mathlib at the commit of [@mathlib2026].

```lean
import Mathlib

theorem card_bit_strings (n : ℕ) : Fintype.card (Fin n → Bool) = 2 ^ n := by
  rw [Fintype.card_fun, Fintype.card_bool, Fintype.card_fin]
```
:::

::: solution exr:alll-own-list
Now $\Gamma[C_5] = (C_4, C_6)$. Call 3 draws $100$, so $C_5$ stays false, but $C_4$ and $C_6$ are true. So call 3 writes $0$ and returns, and Solve goes on to $C_6$, $C_7$ and $C_8$, which are true. It returns `1111000110000100`, at which $C_5$ is false. The proof breaks at "since $C$ is in $\Gamma[C]$, the clause $C$ is true at the return".
:::

::: solution exr:alll-general-c
A call inside a call writes $1 + b = k - c + 1$ bits, and a return writes $1$. Step 3 becomes $|\operatorname{code}(r)| \le n + m + (t - 1)(k - c + 2)$. With $N = n + tk$ this is $N - (c - 2)t + m - (k - c + 2) < N - ((c - 2)t - m)$. @lem:alll-incompressible gives the bound. Let $t_0 = \lceil m/(c - 2) \rceil$. Then $\mathbb{E}\,T \le (t_0 - 1) + \sum_{t \ge t_0} 2^{m - (c-2)t}$. The first term is less than $m/(c - 2)$. The sum starts with a term at most $1$ and has the ratio $2^{-(c-2)} \le \frac{1}{2}$, so it is at most $2$.
:::

::: solution exr:alll-hypergraph
Let $\Gamma[e]$ be the list of the edges that meet $e$, with $e$ itself, so $|\Gamma[e]| \le 2^{k-4}$ and $b = k - 4$. An edge with one colour has $2$ colourings, not $1$. So the rebuild of step 2 needs one more bit per call: the colour of the edge before the draw. Add it to the record when the call starts. A call inside a call then writes $1 + b + 1 = k - 2$ bits, and its return writes $1$, so it costs $k - 1$ bits for $k$ random bits. Step 3 becomes
$$
\begin{aligned} |\operatorname{code}(r)| &\le n + m + (t - 1)(k - 3) + t + (t - 1) \\ &= N - (t - m) - (k - 2) < N - (t - m), \end{aligned}
$$
with $N = n + tk$. Step 4 then gives $\mathbb{P}(T \ge t) < 2^{m - t}$ and $\mathbb{E}\,T < m + 1$. So $T$ is finite with probability $1$, and the final colouring has no edge with one colour.
:::

::: solution exr:alll-shearer-c4
The independent sets are $\emptyset$, the four vertices, $\{1, 3\}$ and $\{2, 4\}$. So $q_\emptyset = 1 - 4p + 2p^2$, $q_i = p - p^2 = p(1 - p)$ and $q_{13} = q_{24} = p^2$. The last two are at least $0$ for $p \le 1$. The roots of $2p^2 - 4p + 1$ are $1 \pm 1/\sqrt{2}$, so $q_\emptyset \ge 0$ on $[0, 1]$ exactly when $p \le 1 - 1/\sqrt{2}$. At $p = 1/10$, part 1 gives $4 \cdot \frac{9}{100}/\frac{62}{100} = \frac{18}{31}$. Part 2, with $d = 2$ and $p_c = \frac{1}{4}$, gives $4 \cdot \frac{1}{10}/\frac{3}{20} = \frac{8}{3}$.
:::

::: solution exr:alll-not-extremal
Write the state as $X_1X_2$. From $00$ and $01$ the algorithm stops. From $10$ only $A_1$ occurs, it redraws $X_1$, and it stops at $00$ with probability $1$. From $11$ both occur, and it starts again. So $P = \mathbb{P}(\text{output } 00)$ solves $P = \frac{1}{4} + \frac{1}{4} + \frac{1}{4}P$, and $P = \frac{2}{3}$. The program `TestPRSLaw` gets the same law. The events $A_1$ and $A_2$ share $X_1$ and occur together at $11$.
:::

::: solution exr:alll-sink-compute
The programs `TestSinkFreeCounts` and `TestNumbersSinkSim` in `examples/D15/lll` do this, with the numbers of @ex:alll-k4 and @ex:alll-cube. With your own seed, your counts differ, but the $95\%$ intervals for the mean of resampled sinks should contain $1$ and $1116/481$ in most runs.
:::

::: solution exr:alll-cube-exact
By inclusion and exclusion, $Z_0 = \sum_I (-1)^{|I|} N_I$, where $N_I$ is the number of orientations in which all vertices of $I$ are sinks. If two vertices of $I$ are neighbours, $N_I = 0$. If $I$ is independent, the edges at $I$ are distinct and fixed, so $N_I = 2^{m - \sum_{v \in I} d(v)}$. The cube has $1$, $8$, $16$, $8$ and $2$ independent sets of sizes $0$ to $4$. So
$$
Z_0 = 4096 - 8 \cdot 512 + 16 \cdot 64 - 8 \cdot 8 + 2 = 962.
$$
For one sink at $v$, take the sets that contain $v$: $1$, $4$, $3$ and $1$ of sizes $1$ to $4$. This gives $512 - 4 \cdot 64 + 3 \cdot 8 - 1 = 279$, and $Z_1 = 8 \cdot 279 = 2232$.
:::

::: solution exr:alll-tree-free
A component is oriented on its own. A tree with $n$ vertices has $n - 1$ edges, and $n$ vertices without sinks need $n$ edges out, so a tree has no sink-free orientation. Now let a component be connected and not a tree. It has a cycle; orient the cycle around. Each vertex $w$ off the cycle has a neighbour $p(w)$ that is closer to the cycle; orient the edge from $w$ to $p(w)$. Two vertices never choose the same edge, since $p(w)$ is closer than $w$. Orient the remaining edges in any way. Then every vertex has an edge out. The program `TestNumbersSinkFreeExists` checks the statement on all graphs with at most $6$ vertices.
:::

::: solution exr:alll-hard-core

1. The edges $12$ and $23$ share the vertex $2$, and both are bad when all vertices are occupied.
2. A bad edge contains $2$, so the occupied component contains $2$, and its neighbours are $1$ and $3$. So each round redraws all three vertices, which is plain rejection sampling. The output is uniform on the $5$ good states. A round is needed with probability $\frac{3}{8}$, so the mean number of rounds is $\frac{3/8}{5/8} = \frac{3}{5}$.
3. From $110$ the round redraws $1$ and $2$ with $3$ empty, and it ends at $000$, $100$ or $010$, each with probability $\frac{1}{3}$. From $011$ it ends at $000$, $001$ or $010$ in the same way. From $111$ it starts again. So $P(\emptyset) = \frac{1}{8} + \frac{1}{24} + \frac{1}{24} + \frac{1}{8}P(\emptyset)$, and $P(\emptyset) = \frac{5}{21}$. The program `TestNumbersHardCore` computes both laws.
:::

::: solution exr:alll-acyclic

1. The edges at $e$ use at most $2(\Delta - 1)$ colours, and $K - 2(\Delta - 1) = 4\Delta - 3$.
2. Uncolouring keeps a colouring proper and acyclic. A cycle with two colours after the step contains $e$, since the colouring before was acyclic. After the uncolouring $e$ has no colour.
3. The word, read from the start, gives the uncoloured set and the edge of each step. The walks give the uncoloured edges. Go back from the end. At a step without a cycle, the colour of $e$ is in the colouring. At a step with a cycle of length $2\ell$, the two kept edges have the two colours, and the cycle alternates them, so its colours come back. In both cases the colours at $e$ give $s$.
4. A walk for a cycle of length $2\ell$ has at most $(\Delta - 1)^{2\ell - 2}$ choices, one factor $\Delta - 1$ for each of its $2\ell - 2$ uncoloured edges. So the walks have at most $(\Delta - 1)^t$ choices. The words number $\sum_{j \le t}\binom{t + j}{j} = \binom{2t+1}{t}$. The colouring has at most $(K + 1)^m$ values. Divide by the $(4\Delta - 3)^t$ choices of $s$. The bound tends to $0$, so the algorithm stops, and an acyclic colouring with $K$ colours exists.
:::

::: solution exr:alll-squares

1. The word before the step has no square, so a new square ends at the new symbol. Erasing the second half $x$ leaves a prefix of the old word, which has no square.
2. Go back from the end. If step $s$ erased $h$ symbols, the word after it ends with $x$, and the erased symbols are the last $h$ symbols of that word. The drawn symbol is the last symbol before the erasure.
3. The record has $M$ letters $\mathsf{U}$ and $M - \ell$ letters $\mathsf{D}$, so there are at most $\binom{2M-\ell}{M}$ records. Each step up in $\ell$, from $\ell - 1$ to $\ell$, divides the bound by $\frac{2M - \ell + 1}{M - \ell + 1} \ge 2$, so $\binom{2M-\ell}{M} \le \binom{2M}{M}2^{-\ell}$.
4. The final words of length $\ell$ number at most $4^\ell$. The codes number at most $\sum_{\ell < n}\binom{2M}{M}2^{-\ell}4^\ell < \binom{2M}{M}2^n$, among $4^M$ equally likely draws. So the probability is less than $2^n/\sqrt{3M + 1}$, which tends to $0$. So some run reaches length $n$.
:::
