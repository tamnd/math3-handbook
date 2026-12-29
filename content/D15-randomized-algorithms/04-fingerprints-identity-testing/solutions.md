---
title: Solutions
---

## Check yourself

::: answer chk:fing-opening

1. Both numbers are less than $2 \cdot 10^6 < 2^{21}$, so each takes $21$ bits, and Alice sends $42$ bits. Bob errs with probability less than $n/p < 1000/10^6 = 10^{-3}$.
2. No. Equal files give the same polynomial, so $A(r) \equiv B(r) \pmod p$ for every $r$.
3. With $r = 2$ fixed the protocol has no random choice, and some different files always pass. The value $A(2)$ is the number that the file writes in binary. So the file that writes the number $p$ and the file of zeros both give the remainder $0$.
:::

::: answer chk:fing-freivalds

1. For $r = 0$ we get $Br = 0$, $A(Br) = 0$ and $Cr = 0$, so the two sides agree for all $A$, $B$, $C$.
2. After $k$ runs the error is at most $2^{-k}$. Since $2^{19} = 524288 < 10^6 \le 2^{20}$, we need $k = 20$ runs.
3. Line 3 costs $3n^2 = 3 \cdot 10^6$ multiplications and $3n(n - 1) < 3 \cdot 10^6$ additions. This is about $333$ times fewer multiplications than $10^9$.
:::

::: answer chk:fing-fingerprints

1. Since $2^{19} < 1000003 < 2^{20}$, each number takes $20$ bits. The protocol sends $2 \cdot 20 + 1 = 41$ bits. It errs with probability at most $999/1000003 < 10^{-3}$.
2. The mixed pair $(x, x')$. It lies in the rectangle $S_\ell$, so its run ends at the leaf $\ell$ with the answer $1$, but $\mathrm{EQ}(x, x') = 0$.
3. Take $100$ and $010$. The value $A(1)$ is the number of ones in the string, which is $1$ for both strings, for every prime $p$.
:::

::: answer chk:fing-pit

1. The gates $x$, $y$, $x + y$ and then $10$ squarings give $(x + y)^{1024}$, so $s = 13$ gates. The degree is $2^{10}$, and the bound is $2^{s-1} = 2^{12}$.
2. Here $t = 2 \cdot 10 + 6 = 26$, $K = 2^{11} = 2048$, and line 2 makes at most $4t = 104$ tries.
3. No. The answer "not zero" means that $c \bmod q \ne 0$. Then $c = P(a_1, \dots, a_k) \ne 0$, so $P$ is not the zero polynomial.
:::

::: answer chk:fing-matching-test

1. The matrix is $\begin{pmatrix} x_{11} & x_{12} \\ x_{21} & x_{22} \end{pmatrix}$, and its determinant is $x_{11} x_{22} - x_{12} x_{21}$. It is $0$ exactly when $x_{11} x_{22} = x_{12} x_{21}$.
2. The test misses a perfect matching with probability at most $n/p = 100/1000003 < 10^{-4}$.
3. The step that says that no two terms cancel. If two permutations of opposite sign gave the same monomial, their terms could add up to $0$, and the polynomial could be zero although $G$ has a perfect matching.
:::

::: answer chk:fing-isolation

1. The threshold is $\alpha_x = \lambda_0 - \lambda_1$. The number $\lambda_0$ is the least weight of a set without $x$, and $\lambda_1$ is the least weight of $S \setminus \{x\}$ for a set $S$ with $x$. Both use only the weights of the elements other than $x$.
2. We need $1 - 50/N \ge 0.9$, that is, $N \ge 500$.
3. The weights of $123, 132, 213, 231, 312, 321$ become $18, 24, 18, 27, 21, 24$. So the matchings $123$ and $213$ tie with the minimum weight $18$. This is the threshold $\alpha = 11$ of the example: at this weight the edge $u_1 v_1$ is ambiguous.
:::

::: answer chk:fing-mvv

1. Here $B = \begin{pmatrix} 2 & 4 \\ 4 & 2 \end{pmatrix}$, so $\det B = 4 - 16 = -12 = -2^2 \cdot 3$ and $W = 2$. The minors are $\det B^{(11)} = 2$, $\det B^{(12)} = 4$, $\det B^{(21)} = 4$ and $\det B^{(22)} = 2$. The four numbers are $2 \cdot 2/4 = 1$, $4 \cdot 4/4 = 4$, $4 \cdot 4/4 = 4$ and $2 \cdot 2/4 = 1$. The two odd numbers mark the matching $\{u_1 v_1, u_2 v_2\}$ of weight $2$.
2. Here $N = 2m = 10^4$, so $nN + n \log_2 n = 10^6 + 664.4$. So $\det B$ has at most $1000665$ bits.
3. For an edge outside $M$, every term of $\det B'$ has a weight of $W + 1$ or more. So the quotient is an even integer, possibly $0$. Only the edges of $M$ give an odd quotient. The test "integer" would accept the edges outside $M$ as well.
:::

::: answer chk:fing-known

1. The random weights of line 1. They build weights that isolate a perfect matching with almost no random bits.
2. Either NEXP has no Boolean circuits of polynomial size, or the permanent has no arithmetic circuits of polynomial size.
:::

## Exercises

::: solution exr:fing-freivalds-two
Here $AB = \begin{pmatrix} 2 & 3 \\ 4 & 7 \end{pmatrix}$, so $D = AB - C$ has the single nonzero entry $1$ at the place $(2, 2)$. The four vectors give:

1. $r = (0, 0)$: both sides are $(0, 0)$, accept.
2. $r = (1, 0)$: $Br = (0, 1)$, $A(Br) = (2, 4)$ and $Cr = (2, 4)$, accept.
3. $r = (0, 1)$: $Br = (1, 1)$, $A(Br) = (3, 7)$ and $Cr = (3, 6)$, reject.
4. $r = (1, 1)$: $Br = (1, 2)$, $A(Br) = (5, 11)$ and $Cr = (5, 10)$, reject.

The test rejects exactly for $r_2 = 1$, so half of the vectors reject. The theorem says that at most half of the vectors accept. Here exactly half accept, so the bound is reached.
:::

::: solution exr:fing-freivalds-sharp
Let $D = AB - C$ have the single nonzero entry $d$ at the place $(i, j)$. Then $Dr$ has the coordinate $d r_j$ at the place $i$ and $0$ at all other places. So $Dr = 0$ if $r_j = 0$. If $r_j = 1$, then $(Dr)_i = d \ne 0$. The test accepts exactly when $Dr = 0$, so it accepts exactly when $r_j = 0$, which has the probability $\frac{1}{2}$. The previous exercise is an example.
:::

::: solution exr:fing-ten-seven
Horner's rule reads the bits $1, 0, 1, 1, 0$ and gives the values $1$, $1 \cdot 3 + 0 = 3$, $3 \cdot 3 + 1 = 10 \equiv 3$, $3 \cdot 3 + 1 = 10 \equiv 3$ and $3 \cdot 3 + 0 = 9 \equiv 2$. So the fingerprint is $2$.

The powers $3^4, 3^3, 3^2, 3, 1$ are $4, 6, 2, 3, 1$ modulo $7$. The string $10110$ gives $4 + 2 + 3 = 9 \equiv 2$. The string $00100$ gives $2$ directly, and Horner's rule agrees: $0, 0, 1, 3, 9 \equiv 2$. So $00100$ has the same fingerprint. Here $A - B = z^4 + z$, and $3$ is a root modulo $7$, since $81 + 3 = 84 = 12 \cdot 7$.
:::

::: solution exr:fing-edmonds-c6
The Edmonds matrix and its determinant are
$$ E(G) = \begin{pmatrix} x_{11} & 0 & x_{13} \\ x_{21} & x_{22} & 0 \\
    0 & x_{32} & x_{33} \end{pmatrix} , \qquad
   \det E(G) = x_{11} x_{22} x_{33} + x_{13} x_{21} x_{32} . $$

The two terms come from the identity and from the permutation $\sigma = 312$, a cycle of length $3$, which is even. At all values $1$ the determinant is $2 \ne 0$. This does not contradict @pit:fing-all-ones. The pitfall says that the signs can cancel, not that they must. Here both perfect matchings have the sign $+1$.
:::

::: solution exr:fing-fooling-le
Take the $8$ pairs $(x, x)$ for $x \in \{0, \dots, 7\}$. Each has $\mathrm{LE}(x, x) = 1$. For $x < x'$ the mixed pair $(x', x)$ has $\mathrm{LE}(x', x) = 0$. Suppose that the runs on $(x, x)$ and $(x', x')$ end at the same leaf. By step 1 of the proof of @prop:fing-equality-lower, the run on $(x', x)$ ends there too, and outputs $1$, which is wrong. So the $8$ pairs end at $8$ different leaves with the answer $1$. The run on $(1, 0)$ ends at a leaf with the answer $0$. So the tree has at least $9$ leaves, and its depth $h$ satisfies $2^h \ge 9$, so $h \ge 4$.
:::

::: solution exr:fing-freivalds-k
Let $D = AB - C$, with an entry $d_{ij} \ne 0$. As in the proof of @thm:fing-freivalds, $(Dr)_i = d_{ij} r_j + c$, where $c$ depends only on the $r_k$ with $k \ne j$. Fix these coordinates. If two values $r_j \ne r_j'$ both gave $(Dr)_i = 0$, then $d_{ij}(r_j - r_j') = 0$. In the integers this forces $d_{ij} = 0$ or $r_j = r_j'$, and both are false. So at most one of the $k$ values of $r_j$ gives $(Dr)_i = 0$, and this has probability at most $\frac{1}{k}$ for every choice of the other coordinates. The test accepts only if $Dr = 0$, so it accepts with probability at most $\frac{1}{k}$.
:::

::: solution exr:fing-multisets
Let $P(z) = \prod_i (z - a_i)$ and $Q(z) = \prod_i (z - b_i)$ in $\mathbb{F}_p[z]$. If the lists agree up to order, then $P = Q$, so the values agree for every $r$, and the test never errs.

Now let the lists differ up to order. Since $1 \le a_i, b_i \le U < p$, different numbers of the lists stay different modulo $p$. The monic polynomial $P$ has the roots $a_i$, each with its multiplicity in the list, and the same holds for $Q$. By unique factorization in $\mathbb{F}_p[z]$, the factors $z - a$ of $P$ and $Q$ with their multiplicities differ, so $P \ne Q$. Both are monic of degree $n$, so $P - Q$ is a nonzero polynomial of degree at most $n - 1$. It has at most $n - 1$ roots in $\mathbb{F}_p$, so the test errs with probability at most $(n - 1)/p$.
:::

::: solution exr:fing-double-exponent

1. Let $g_1 = x$ and $g_i = g_{i-1} \cdot g_{i-1}$ for $2 \le i \le s$. Then $g_i = x^{2^{i-1}}$, so the circuit of size $s$ computes $x^{2^{s-1}}$, of degree exactly $2^{s-1}$.
2. Let $g_1 = 1$, $g_2 = g_1 + g_1 = 2$ and $g_i = g_{i-1} \cdot g_{i-1}$ for $3 \le i \le s$. By induction $g_i = 2^{2^{i-2}}$, since $g_2 = 2^{2^0}$ and squaring doubles the exponent. So $g_s = 2^{2^{s-2}}$, which has $2^{s-2} + 1$ bits.
3. For $s = 6$ the gates are $1, 2, 4, 16, 256, 65536$. Modulo $7$ we square the previous value at each step: $1$, $2$, $4$, $16 \equiv 2$, $2^2 = 4$, $4^2 = 16 \equiv 2$. So the value is $2^{16} \equiv 2 \pmod 7$. A test with $q = 7$ works with these small numbers, never with $65536$.
:::

::: solution exr:fing-singletons

1. The least weight is taken by one element only if one element $i$ has some weight $k$ and the other $m - 1$ elements have weights larger than $k$. For fixed $i$ and $k$ this has probability $\frac{1}{N} \bigl(\frac{N - k}{N}\bigr)^{m-1}$. The $m$ choices of $i$ and the values of $k$ give disjoint events, so the probability is $\frac{m}{N^m} \sum_{k=1}^{N} (N - k)^{m-1} = \frac{m}{N^m} \sum_{k=1}^{N-1} k^{m-1}$.
2. Let $f(x) = x^{m-1}$, which is convex on $[0, \infty)$ for $m \ge 2$. A convex function lies below each chord, so $\int_{k}^{k+1} f \le \frac{1}{2}(f(k) + f(k + 1))$. Adding this for $k = 0, \dots, N - 1$, with $f(0) = 0$, gives $\frac{N^m}{m} \le \sum_{k=1}^{N-1} k^{m-1} + \frac{1}{2} N^{m-1}$. Multiply by $m/N^m$: the probability is at least $1 - \frac{m}{2N}$. A convex function also lies above each tangent, so the value at the midpoint is at most the mean: $f(k) \le \int_{k - 1/2}^{k + 1/2} f$. Adding this for $k = 1, \dots, N - 1$ gives $\sum_{k=1}^{N-1} k^{m-1} \le \int_{1/2}^{N - 1/2} f \le \frac{1}{m}(N - \frac{1}{2})^m$. So the probability is at most $\bigl(1 - \frac{1}{2N}\bigr)^m$.
3. By part 2 the probability of a tie is at most $\frac{m}{2N}$, and at least $1 - (1 - y)^m$ with $y = \frac{1}{2N}$. Let $g(y) = (1 - y)^m$. Its third derivative is $-m(m - 1)(m - 2)(1 - y)^{m-3} \le 0$ on $[0, 1]$, so Taylor's formula gives $g(y) \le 1 - my + \frac{m(m - 1)}{2} y^2$. So the tie has probability at least
$$ \frac{m}{2N} - \frac{m(m - 1)}{8N^2}
    = \frac{m}{2N} \Bigl(1 - \frac{m - 1}{4N}\Bigr)
    \ge \frac{m}{2N} \cdot \frac{3}{4} = \frac{3m}{8N} , $$
since $N \ge m - 1$. The isolation lemma gives the upper bound $\frac{m}{N}$ for a tie, which is twice the true upper bound $\frac{m}{2N}$. For $m = 10$ the exact values are $0.425695$ for $N = 10$, $0.231294$ for $N = 20$ and $0.004993$ for $N = 1000$, inside the bounds $[0.375, 0.5]$, $[0.1875, 0.25]$ and $[0.00375, 0.005]$. The test `TestSingletonTie` of the Go package checks them, and checks both bounds for all $2 \le m < 16$ and $m \le N < 120$.
:::

::: solution exr:fing-mvv-exercise
The matchings $123, 132, 213, 231, 312, 321$ have the weights $3, 6, 6, 6, 9, 6$. So $M = \{u_1 v_1, u_2 v_2, u_3 v_3\}$ is the unique matching of minimum weight, with $W = 3$. The matrix is $B = \begin{pmatrix} 2 & 4 & 8 \\ 8 & 2 & 4 \\ 4 & 8 & 2 \end{pmatrix}$, and
$$ \det B = 2^3 - 2^6 - 2^6 + 2^6 + 2^9 - 2^6 = 392 = 2^3 \cdot 49 . $$
The minors $\det B^{(ij)}$, row by row, are
$$ \begin{matrix} -28 & 0 & 56 \\ -56 & -28 & 0 \\
    0 & -56 & -28 \end{matrix} $$
For example $\det B^{(11)} = 2 \cdot 2 - 4 \cdot 8 = -28$. On the diagonal, $28 \cdot 2^1 / 2^3 = 7$ is odd. The cells $(1, 3)$, $(2, 1)$ and $(3, 2)$ give $56 \cdot 2^3 / 2^3 = 56$, which is even. The other three cells give $0$. So line 5 returns $M' = M$, the matching of minimum weight.
:::

::: solution exr:fing-compute
The function `UniqueMinK33Brute` of the Go package in examples/D15/fingerprint looks at all $N^9$ vectors. The function `UniqueMinK33` takes the shortcut. It runs over the $N^6$ weights of the rows $u_1$ and $u_2$. If $u_3$ takes $v_j$, the two matchings have the weights $P_j + c_j$ and $Q_j + c_j$, where $c_j$ is the weight of $u_3 v_j$ and $P_j$, $Q_j$ come from the first two rows. The least matching is unique exactly when $\min(P_j, Q_j) + c_j$ is least for one $j$ only, and $P_j \ne Q_j$ for this $j$. The number of good triples $(c_1, c_2, c_3)$ depends only on the differences of the three minima and on the three tests $P_j \ne Q_j$, so a table stores it. The test `TestComputeExercise` checks both functions against each other for $N = 2, 3, 4$, and the brute force for $N = 9$.

| $N$ | vectors with a unique minimum | share | bound $1 - 9/N$ |
| --- | --- | --- | --- |
| $9$ | $327958452$ of $9^9 = 387420489$ | $0.846518$ | $0$ |
| $18$ | $182708082828$ of $18^9 = 198359290368$ | $0.921097$ | $\frac{1}{2}$ |
| $36$ | $97493075131752$ of $36^9 = 101559956668416$ | $0.959956$ | $\frac{3}{4}$ |

The failure probability is about $0.15$, $0.079$ and $0.040$. It halves when $N$ doubles, as the bound $m/N$ does, but it is about six times smaller. For $K_{3,3}$ only $6$ of the $2^9$ subsets of edges are in the family, and two matchings tie only on special weights.
:::

::: solution exr:fing-three-matrices
Choose $r$ uniform in $\{0, 1\}^n$. Compute $u = Cr$, $v = Bu$, $x = Av$ and $y = Dr$, and accept if $x = y$. These are $4$ products of a matrix and a vector, so the test takes $O(n^2)$ steps. Since $A(B(Cr)) = (ABC)r$, the test always accepts if $ABC = D$. Let $ABC \ne D$. The event $A(B(Cr)) = Dr$ is the event $(AB)(Cr) = Dr$. Apply @thm:fing-freivalds to the matrices $AB$, $C$ and $D$: since $(AB)C \ne D$, this event has probability at most $\frac{1}{2}$. The theorem bounds a probability, so it does not matter that the test never forms the matrix $AB$.
:::

::: solution exr:fing-tutte-mvv
Write $B_{ij} = 2^{w(ij)}$ and $B_{ji} = -2^{w(ij)}$ for an edge $ij$ with $i < j$, and $B_{ij} = 0$ for the other places. So $B$ is skew-symmetric, $B_{ji} = -B_{ij}$.

1. The term of $\sigma$ in @eq:det-formula is $\operatorname{sgn}(\sigma) \prod_i B_{i\sigma(i)}$. It is nonzero only if $i \sigma(i)$ is an edge for every $i$. So $\sigma$ has no fixed point, and each cycle $(c_1 \, c_2 \, \cdots \, c_\ell)$ follows the edges $c_1 c_2, \dots, c_\ell c_1$. A cycle $(i \, j)$ of length $2$ gives the factor $B_{ij} B_{ji} = -2^{2w(ij)}$.
2. Let $\sigma$ give a nonzero term and have a cycle of odd length. Let $v$ be the least vertex that lies on an odd cycle, let $C$ be its cycle, of length $\ell \ge 3$, and let $\sigma'$ be $\sigma$ with $C$ reversed. Then $\sigma' \ne \sigma$, and $\sigma'$ has the same lengths of cycles, so the same sign. Its odd cycles cover the same vertices, so the same $v$ and the reversed cycle are chosen for $\sigma'$, and reversing again gives $\sigma$. So the map is an involution without fixed points. The factors of $C$ in $\sigma'$ are $B_{\sigma(i) i} = -B_{i \sigma(i)}$ for $i \in C$, so the product changes by $(-1)^\ell = -1$. Hence the terms of $\sigma$ and $\sigma'$ cancel, and all terms with an odd cycle add up to $0$.
3. Let all cycles of $\sigma$ have even length. Split each cycle $(c_1 \, c_2 \, \cdots \, c_{2k})$ into the edges $c_1 c_2, c_3 c_4, \dots$ and the edges $c_2 c_3, \dots, c_{2k} c_1$. For $k = 1$ both parts are the edge $c_1 c_2$. The first parts of all cycles form a perfect matching $M_1$, and the second parts form a perfect matching $M_2$. Each edge of $M_1$ and of $M_2$ gives one factor $\pm 2^{w(e)}$, so the term is $\pm 2^{w(M_1) + w(M_2)}$.
4. Always $w(M_1) + w(M_2) \ge 2W$. Equality holds only if $w(M_1) = w(M_2) = W$, that is, $M_1 = M_2 = M$. A cycle of length $4$ or more puts different edges $c_1 c_2$ and $c_2 c_3$ into $M_1$ and $M_2$. So $M_1 = M_2 = M$ means that $\sigma$ is the product $\sigma_M$ of the $n/2$ transpositions of the edges of $M$. Its term is $(-1)^{n/2} \prod_{ij \in M} \bigl(-2^{2w(ij)}\bigr) = 2^{2W}$. Every other remaining term is $\pm 2^e$ with $e \ge 2W + 1$.

So $\det B = 2^{2W}(1 + 2k)$ for an integer $k$, and $2^{2W}$ is the largest power of $2$ that divides $\det B$.
:::

::: solution exr:fing-less-equal
Write $x = x_1 \cdots x_n$ and $y = y_1 \cdots y_n$ with the highest bit first. Let $\ell$ be the length of the longest common prefix. If $\ell = n$, then $x = y$. Otherwise $x_{\ell+1} \ne y_{\ell+1}$, and $x \le y$ exactly when $x_{\ell+1} = 0$.

Both players know a prime $p$ with $n^3 < p \le 2n^3$. It exists by Bertrand's postulate, which we use without proof (it is proved in T1 Chapter 10). They keep numbers $lo \le \ell \le hi$, starting with $lo = 0$ and $hi = n$. In each round let $k = \lceil (lo + hi)/2 \rceil$. Alice chooses a new $r$ in $\mathbb{F}_p$, and sends $r$ and the fingerprint of $x_1 \cdots x_k$ at $r$. Bob answers $1$ if his prefix $y_1 \cdots y_k$ has the same fingerprint. On $1$ they put $lo = k$, on $0$ they put $hi = k - 1$. When $lo = hi$, they know $\ell$. If $\ell < n$, Alice sends $x_{\ell+1}$, and both know the answer.

There are $n + 1$ possible values of $\ell$, and each round halves the interval, so there are $R = \lceil \log_2(n + 1) \rceil$ rounds. An answer $0$ is always right. An answer $1$ for different prefixes has probability at most $(k - 1)/p < (n - 1)/n^3$ by @prop:fing-poly-fingerprint, given the earlier rounds. By the union bound the protocol errs with probability at most $R(n - 1)/n^3$. For $n = 2$ this is $2/8 = \frac{1}{4}$. For $n \ge 3$ we have $R \le n$, so it is at most $1/n \le \frac{1}{3}$. Each round sends $2\lceil \log_2 p \rceil + 1 = O(\log n)$ bits, so the cost is $O(\log^2 n)$.

For $n = 10^6$ we get $R = 20$, since $2^{19} < 10^6 + 1 \le 2^{20}$. A number below $p \le 2 \cdot 10^{18} < 2^{61}$ takes at most $61$ bits. So each round sends at most $123$ bits, and the protocol sends at most $20 \cdot 123 + 1 = 2461$ bits. Its error is at most $20 \cdot 10^6/10^{18} = 2 \cdot 10^{-11}$.
:::

::: solution exr:fing-private-coins

1. Let $\alpha$ be Alice's coins and $\beta$ Bob's coins. Fix a leaf $\ell$. The run ends at $\ell$ exactly when, at each node of the path from the root to $\ell$, the bit sent leads to the next node of the path. At a node of Alice this is a condition on $(x, \alpha)$, and at a node of Bob a condition on $(y, \beta)$. So the event is $\{\alpha \in A_\ell(x)\} \cap \{\beta \in B_\ell(y)\}$ for some sets $A_\ell(x)$ and $B_\ell(y)$. The coins of the two players are independent, so its probability is $a_\ell(x) \, b_\ell(y)$ with $a_\ell(x) = \mathbb{P}(\alpha \in A_\ell(x))$ and $b_\ell(y) = \mathbb{P}(\beta \in B_\ell(y))$.
2. A binary tree of depth $c$ has $L \le 2^c$ leaves. Let $x \ne x'$ give the same rounded vector. Then $|a_\ell(x) - a_\ell(x')| \le \frac{1}{6L}$ for every leaf, since both numbers lie within $\frac{1}{12L}$ of the same point of the grid. Sum over the leaves $\ell$ with the answer $1$. On $(x', x')$ the output is $1$ with probability at least $\frac{2}{3}$, so
$$ \sum_\ell a_\ell(x) b_\ell(x')
    \ge \sum_\ell a_\ell(x') b_\ell(x') - \sum_\ell \frac{b_\ell(x')}{6L}
   \ge \frac{2}{3} - L \cdot \frac{1}{6L} = \frac{1}{2} . $$
3. The left side of this display is the probability that the run on $(x, x')$ outputs $1$. But $\mathrm{EQ}(x, x') = 0$, so this probability is at most $\frac{1}{3}$. This is a contradiction. So different inputs $x$ give different rounded vectors. Each coordinate takes one of the $6L + 1$ values $0, \frac{1}{6L}, \dots, 1$, so $2^n \le (6L + 1)^L$. With $L \le 2^c$ we get $6L + 1 \le 7 \cdot 2^c \le 2^{c+3}$, so $2^n \le 2^{(c+3) 2^c}$ and $n \le 2^c (c + 3)$. Now suppose that $c < \frac{1}{2} \log_2 n$. Then $n \le 2^c(c + 3) < \sqrt{n} \bigl(\frac{1}{2} \log_2 n + 3\bigr)$. The function $\sqrt{n} - \frac{1}{2} \log_2 n - 3$ is $16 - 4 - 3 = 9$ at $n = 256$, and it grows for $n \ge 256$. So $\frac{1}{2} \log_2 n + 3 \le \sqrt{n}$, and the right side is at most $n$. This is a contradiction, so $c \ge \frac{1}{2} \log_2 n$.

The protocol of @sec:fing-fingerprints uses only the coins of Alice, and she sends her point $r$. It costs $2\lceil \log_2 p \rceil + 1 \le 4 \log_2 n + 5$ bits. So for private coins the order $\log n$ is right.
:::

::: solution exr:fing-lovasz-rank

1. Let the minor have the rows $I$ and the columns $J$, with $|I| = |J| = k$. By @eq:det-formula, it is a sum of signed products $\prod_{i \in I} x_{i \tau(i)}$ over the bijections $\tau : I \to J$, where $x_{ij} = 0$ for a non-edge. If the minor is not the zero polynomial, then some product is nonzero, and its edges $u_i v_{\tau(i)}$ form a matching of size $k$.
2. Let $M$ be a matching of size $\nu = \nu(G)$, with the vertices $I$ on the left and $J$ on the right. The submatrix with the rows $I$ and the columns $J$ is the Edmonds matrix of the bipartite graph $G'$ that $G$ induces on $I \cup J$. The graph $G'$ has the perfect matching $M$, so by @prop:fing-edmonds this minor is not the zero polynomial. The rank of a matrix over a field is the largest $k$ such that some $k \times k$ minor is not zero. This follows from @thm:row-rank-column-rank and @thm:det-invertible. If the rank is $k$, take $k$ independent rows. They form a matrix of rank $k$, which has $k$ independent columns, and these give a nonsingular $k \times k$ submatrix. Conversely, the rows of a nonzero $k \times k$ minor are independent. By parts 1 and 2 the rank of $E(G)$ is $\nu$.
3. Every minor of size larger than $\nu$ is the zero polynomial by part 1, so it is $0$ at all values, and the rank of the matrix of values is at most $\nu$. The minor of part 2 has degree $\nu$, and its coefficients are $\pm 1$, so it is not zero over $\mathbb{F}_p$. By @thm:gmx-schwartz-zippel it is $0$ at random values with probability at most $\nu/p$. Otherwise the rank is $\nu$.
4. Compute the rank of the matrix of values by Gaussian elimination modulo $p$. The pivots give the rows $I$ and the columns $J$ of a nonsingular $\nu \times \nu$ submatrix. Its minor is nonzero at these values, so it is not the zero polynomial, and by part 1 the graph that $G$ induces on $I \cup J$ has a perfect matching. Find it with the search of @sec:fing-matching-test: delete the edges one at a time, and keep a deletion if the random test still finds a nonzero determinant. A nonzero value is always right, so the graph keeps a perfect matching. If the remaining graph has more than $\nu$ edges, a test erred, and we start again. Each run uses at most $\nu^2 + 1$ determinants. By part 3 the rank is right with probability at least $1 - \nu/p$, and then the result is a matching of size $\nu(G)$, a largest matching.

The test `TestRankIsMatchingNumber` of the Go package compares the rank modulo $p = 1000003$ with the matching number on $1000$ random bipartite graphs. Each graph has $2$ to $7$ vertices on each side and each edge with probability $0.3$, and the seed is PCG $(2026, 7)$. They agree on all $1000$ graphs.
:::

::: solution exr:fing-lean
Pick a place $i$ with $d_i \ne 0$. In `ZMod 2` this means $d_i = 1$. Let $e$ be the vector with $1$ at the place $i$ and $0$ elsewhere. Then $d \cdot (r + e) = d \cdot r + 1$, so the map $r \mapsto r + e$ sends the vectors with $d \cdot r = 0$ to those with $d \cdot r \ne 0$ and back. It is its own inverse, since $e + e = 0$. So the two sets have the same size, and together they hold all $2^n$ vectors. Hence each has $2^{n-1}$ vectors. The proof below follows these steps.

```lean
import Mathlib

open Finset

theorem card_dot_zero (n : ℕ) (d : Fin n → ZMod 2) (hd : d ≠ 0) :
    (univ.filter (fun r : Fin n → ZMod 2 => d ⬝ᵥ r = 0)).card = 2 ^ (n - 1) := by
  obtain ⟨i, hi⟩ : ∃ i, d i ≠ 0 := Function.ne_iff.mp hd
  have hdi : d i = 1 := by
    have h2 : ∀ a : ZMod 2, a ≠ 0 → a = 1 := by decide
    exact h2 _ hi
  set e : Fin n → ZMod 2 := Pi.single i 1 with he
  have hde : d ⬝ᵥ e = 1 := by
    rw [he, dotProduct_single, hdi, mul_one]
  have key : ∀ r, d ⬝ᵥ (r + e) = d ⬝ᵥ r + 1 := by
    intro r
    rw [dotProduct_add, hde]
  have h01 : ∀ a : ZMod 2, a ≠ 0 → a + 1 = 0 := by decide
  have h10 : ∀ a : ZMod 2, a = 0 → a + 1 ≠ 0 := by decide
  have hee : ∀ r : Fin n → ZMod 2, r + e + e = r := by
    intro r
    ext j
    simp only [Pi.add_apply]
    generalize e j = a
    generalize r j = b
    revert a b
    decide
  have hcard : (univ.filter (fun r : Fin n → ZMod 2 => d ⬝ᵥ r = 0)).card
      = (univ.filter (fun r : Fin n → ZMod 2 => ¬ d ⬝ᵥ r = 0)).card := by
    apply Finset.card_nbij' (fun r => r + e) (fun r => r + e)
    · intro r hr
      simp only [coe_filter, mem_univ, true_and, Set.mem_ofPred_eq] at hr ⊢
      rw [key]
      exact h10 _ hr
    · intro r hr
      simp only [coe_filter, mem_univ, true_and, Set.mem_ofPred_eq] at hr ⊢
      rw [key]
      exact h01 _ hr
    · intro r _
      exact hee r
    · intro r _
      exact hee r
  have htot := Finset.card_filter_add_card_filter_not
    (s := (univ : Finset (Fin n → ZMod 2))) (fun r => d ⬝ᵥ r = 0)
  rw [card_univ, Fintype.card_fun, ZMod.card, Fintype.card_fin] at htot
  have hn : n ≠ 0 := by
    rintro rfl
    exact hd (Subsingleton.elim _ _)
  obtain ⟨k, rfl⟩ : ∃ k, n = k + 1 := Nat.exists_eq_succ_of_ne_zero hn
  rw [Nat.add_sub_cancel]
  rw [pow_succ] at htot
  omega
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
