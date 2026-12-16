---
title: Solutions
---

## Check yourself

::: answer chk:tfm-rational
1. $n^2 (-1)^n$ is a quasipolynomial of period 2, and $\lfloor n/3 \rfloor$ is one of period 3, equal to $(n - i)/3$ when $n \equiv i \pmod 3$. The sequence $2^n$ is not one, since it grows faster than each polynomial.
2. With $j$ coins of 5 for $j = 0, 1, 2$, the rest $12 - 5j$ is paid in $7$, $4$ and $2$ ways, so $c(12) = 13$, and $16^2/20 = 12.8$ is nearest to 13.
3. $p_3(9) = 12$, the integer nearest to $144/12$. The partitions are $9$, $8 + 1$, $7 + 2$, $6 + 3$, $5 + 4$, $7 + 1 + 1$, $6 + 2 + 1$, $5 + 3 + 1$, $5 + 2 + 2$, $4 + 4 + 1$, $4 + 3 + 2$ and $3 + 3 + 3$.
:::

::: answer chk:tfm-walks
1. $\det(I - xA) = (1 - 2x)^2 - x^2 = 1 - 4x + 3x^2$, so each entry of $A^n$ satisfies $a_n = 4a_{n-1} - 3a_{n-2}$.
2. By @prop:tfm-cramer-entries the series is $(1 - 2x)/(1 - 4x + 3x^2)$, with the coefficients $1, 2, 5, 14$.
3. $q_1 = -\operatorname{tr} A$ and $q_2 = -\frac12 \bigl( \operatorname{tr}(A^2) + q_1 \operatorname{tr} A \bigr) = \frac12 \bigl( (\operatorname{tr} A)^2 - \operatorname{tr}(A^2) \bigr)$, which is $\det A$.
:::

::: answer chk:tfm-method
1. The matrix is $J - I$ of size 3, with 0 on the diagonal and 1 elsewhere. There are $3 \cdot 2^3 = 24$ words of length 4.
2. By @eq:tfm-cycle-colourings, $3^6 + 3 = 732$.
3. The lists of run lengths are $1 + 3$, $3 + 1$ and $1 + 1 + 1 + 1$, each with two first letters: 0111, 1000, 0001, 1110, 0101 and 1010.
:::

::: answer chk:tfm-tilings
1. Three flat dominoes give the walk $0, 7, 0$. An upright domino in the rows 0 and 1 of each column with a flat one in row 2 gives $0, 4, 0$. A flat domino in row 0 with an upright one below it in each column gives $0, 1, 0$.
2. $t_8 = 4 \cdot 41 - 11 = 153$ and $t_{10} = 4 \cdot 153 - 41 = 571$.
3. The factors with $k = 2$ have $\cos(\pi/2) = 0$, so the product is $(1 + 2)(1 + 0) = 3 = F_4$.
:::

::: answer chk:tfm-automata
1. Only the shift by 3 works, so $c(x) = 1 + x^3$, and the generating function is $(1 + x^3)/(1 - 2x + x^3 - x^4)$, the same as for 0110.
2. For 111, $8 + 4 + 2 = 14$ flips. For 101, $c(x) = 1 + x^2$ and $8 + 2 = 10$ flips.
3. With $A = 000$ and $B = 100$: $AA = 7$, $AB = 0$, $BB = 4$ and $BA = 3$, so 100 comes first with the odds $7 : 1$.
:::

::: answer chk:tfm-growth
1. The matrix is $J - I$ of size 3, with the largest eigenvalue 2, and the count is $3 \cdot 2^{n-1}$.
2. No. Put the states $(0, \text{odd})$ and $(1, \text{even})$ on one side and the other two on the other side. Each edge goes from one side to the other, so each closed walk has even length, and the diagonal of $A^n$ is 0 for odd $n$.
3. The growth rate of 0101 is larger, so more words avoid it for large $n$. For $n = 20$ the counts are 374,140 for 0101 and 266,079 for 0011.
:::

## Exercises

::: solution exr:tfm-state-matrices
1. With the last letter as the state, after 0 only 1 may come, so $A$ has the rows $(0, 1)$ and $(1, 1)$. The words of length 3 are 010, 011, 101, 110 and 111, five in all.
2. The rows are $(1, 0, 1)$ for $a$ and $(1, 1, 1)$ for $b$ and $c$. Starting from the vector of ones, $A$ gives $(2, 3, 3)$ and then $(5, 8, 8)$, so 21 words. Of the 27 words, 3 have $ab$ at the start and 3 at the end, and none has both, so again $27 - 6 = 21$.
:::

::: solution exr:tfm-pay-twenty
1. With $j$ coins of 5 the rest $20 - 5j$ is paid with coins of 1 and 2 in $\lfloor (20 - 5j)/2 \rfloor + 1$ ways, which is $11, 8, 6, 3, 1$. The sum is 29.
2. $24^2/20 = 28.8$, and the nearest integer is 29.
:::

::: solution exr:tfm-domino-two-six
1. $F_7 = 13$ by @prop:tfm-domino-2n.
2. A tiling is a list of upright dominoes and pairs of flat ones, of widths 1 and 2 with the sum 6. With two of width 1 there are two of width 2, in $\binom{4}{2} = 6$ orders.
3. The walk is $0, 3, 0, 0, 0, 0, 0$.
:::

::: solution exr:tfm-no-three-ones
1. A 0 leads to the state 0, and a 1 leads from $j$ to $j + 1$ for $j < 2$. So $A$ has the rows $(1, 1, 0)$, $(1, 0, 1)$ and $(1, 0, 0)$.
2. Let $f_j$ count the words that may follow the state $j$. Then $f_2 = 1 + x f_0$ and $f_j = 1 + x f_0 + x f_{j+1}$ for $j < 2$. Substitute $f_2$ in $f_1$ and $f_1$ in $f_0$ to get $f_0 (1 - x - x^2 - x^3) = 1 + x + x^2$. The numbers are $1, 2, 4, 7, 13, 24, 44, 81$.
:::

::: solution exr:tfm-cyclic-words
1. A cyclic word is a closed walk $a_1, a_2, \dots, a_n, a_1$ of length $n$ in the graph of @fig:tfm-state-graph, with the marked start $a_1$, and its condition is that each of its $n$ steps is an edge.
2. Here $Q(x) = 1 - x - x^2$, and $-xQ'(x)/Q(x) = (x + 2x^2)/(1 - x - x^2)$. Its coefficients satisfy $L_n = L_{n-1} + L_{n-2}$ with $L_1 = 1$ and $L_2 = 3$. The eigenvalues of $A$ are $\varphi$ and $-1/\varphi$, so $\operatorname{tr}(A^n) = \varphi^n + (-1/\varphi)^n$.
:::

::: solution exr:tfm-multiples-of-three
1. A new digit $a$ turns the number $v$ into $2v + a$, so $\delta(r, a) = 2r + a \bmod 3$. The start state is 0, and 0 is the only accepting state.
2. The matrix has the rows $(1, 1, 0)$, $(1, 0, 1)$ and $(0, 1, 1)$. It is symmetric with row sums 2, its trace is 2 and its determinant is $-2$, so its eigenvalues are $2$, $1$ and $-1$. So $(A^n)_{00} = 2^n/3 + c + d(-1)^n$, and $n = 0, 1$ give $c = 1/2$ and $d = 1/6$. This is $(2^n + 2)/3$ for even $n$ and $(2^n + 1)/3$ for odd $n$.
:::

::: solution exr:tfm-short-patterns
1. $c_{010}(x) = 1 + x^2$ and $c_{011}(x) = 1$.
2. By @eq:tfm-pattern-avoid, $(1 + x^2)/(1 - 2x + x^2 - x^3)$ with the coefficients $1, 2, 4, 7, 12, 21, 37, 65$, and $1/(1 - 2x + x^3)$ with $1, 2, 4, 7, 12, 20, 33, 54$.
3. $1 - 2x + x^3 = (1 - x)(1 - x - x^2)$, so the coefficients are the sums $F_1 + F_2 + \dots + F_{n+1}$, which are $F_{n+3} - 1$.
:::

::: solution exr:tfm-path-walks
1. $\det(I - xA) = 1 - 2x^2$. The entry $(1, 3)$ is $(-1)^{4}$ times the determinant of $I - xA$ without row 3 and column 1, which is $x^2$. So the series is $x^2/(1 - 2x^2)$.
2. There are $2^{n/2 - 1}$ walks for even $n \ge 2$ and none otherwise.
:::

::: solution exr:tfm-kasteleyn-small
1. For $3 \times 4$ the product is 11, and for $4 \times 4$ it is 36.
2. `Domino` gives 11, 36 and 6728 for the $6 \times 6$ board, the same as @eq:tfm-kasteleyn.
:::

::: hint exr:tfm-converse
Apply $y \, d/dy$ to $1/(1 - y)$ $j$ times. For the residue $i$, the values $f(Nm + i)$ are a polynomial in $m$ of degree at most $d$, so $\sum_m f(Nm + i) x^{Nm + i} = x^i R_i(x^N)/(1 - x^N)^{d+1}$ with $\deg R_i \le d$. Add over $i < N$.
:::

::: hint exr:tfm-domino-three-formula
Put $y = x^2$ and split $(1 - y)/\bigl( (1 - \alpha y)(1 - \beta y) \bigr)$ with $\alpha = 2 + \sqrt 3$ and $\beta = 2 - \sqrt 3$ into partial fractions. The coefficient of $1/(1 - \alpha y)$ is $(\alpha - 1)/(\alpha - \beta) = (3 + \sqrt 3)/6$. The second term is less than $1/2$ for all $k$.
:::

::: hint exr:tfm-waiting-bounds
The waiting time is $\sum_{c_i = 1} 2^{k - i}$ with $c_0 = 1$. The lower bound needs a pattern with no overlap, such as $0 \cdots 01$, and the upper bound needs $c_1 = 1$, so that the pattern has period 1. For length 3 the times are 8, 10 and 14, and 12 would need $c(x) = 1 + x$.
:::

::: hint exr:tfm-frobenius
Take $i \equiv n b^{-1}$ modulo $b$ for part 1. For part 3, $ab - a - b = (b - 1)a - b$ has $j = -1$. For $n > ab - a - b$, the value $n - ia$ with $i \le b - 1$ is greater than $-b$ and is a multiple of $b$.
:::

::: hint exr:tfm-penney-replies
The odds are $7 : 1$ against 000 and 111, $3 : 1$ against 001 and 110, and $2 : 1$ against the other four. Each pattern is beaten by its reply, so no pattern beats all the others.
:::

::: hint exr:tfm-overlaps
Part 1 holds since @eq:tfm-pattern-avoid depends only on $c_w$. For part 2, the denominator $Q(x)$ has $Q(1/2) = 2^{-k}$ and $Q'(1/2) \approx -2c_w(1/2)$, so its root near $1/2$ moves closer to $1/2$ as $c_w(1/2)$ grows. Guibas and Odlyzko show that this root is the smallest one and control the error.
:::

::: hint exr:tfm-kasteleyn-entropy
The sum has $n^2$ terms at the points $(j\pi/(2n + 1), k\pi/(2n + 1))$, a grid of step about $\pi/(2n)$ in the square $[0, \pi/2]^2$. For part 2, $T_4 = 12\,988\,816$ gives $T_4^{1/64} \approx 1.292$, below $e^{G/\pi} \approx 1.3385$, since the squares near the edge have fewer choices.
:::

::: hint exr:tfm-cospectral
Use $\operatorname{tr}(A^n) = \sum \lambda^n$ over the eigenvalues. Both characteristic polynomials are $\lambda^3 (\lambda^2 - 4)$. The walks of length 2 are $\sum_v \deg(v)^2$ in number, 20 for the star and 16 for the other graph.
:::
