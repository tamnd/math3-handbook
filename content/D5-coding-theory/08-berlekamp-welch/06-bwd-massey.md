---
title: The Berlekamp-Massey algorithm
---

The equations @eq:bwd-recurrence describe a [[linear-feedback-shift-register|shift register]] that produces the syndromes. This section finds a shortest register for any finite sequence.

## Linear complexity

Let $F$ be a field and $s_0, \dots, s_{M-1} \in F$. Let $L \ge 0$ and let $C(x) = 1 + c_1 x + \dots + c_L x^L$ be a polynomial over $F$. We say that the register of length $L$ with the connection polynomial $C$ generates the sequence if
$$ s_j + c_1 s_{j-1} + \dots + c_L s_{j-L} = 0 \qquad (L \le j < M) . $$ {#eq:bwd-register}
The first $L$ terms are the initial state, and they are free. The number $c_L$ may be 0, so the degree of $C$ can be less than $L$.

::: definition def:bwd-linear-complexity (Linear complexity)
The **linear complexity** of a finite sequence $s_0, \dots, s_{M-1}$ is the least $L \ge 0$ such that a register of length $L$ generates it.
:::

::: lean def:bwd-linear-complexity
:::

So $0 \le L \le M$. Only a sequence of zeros has $L = 0$. The sequence $0, 0, 0, 1$ has $L = 4$: for $L \le 3$ the equation for $j = 3$ would say $1 = 0$.

The recurrence @eq:ffc-recurrence of a register with the feedback polynomial $f$ of degree $m$ has this form with $c_l = f_{m-l}$. So $C(x) = x^m f(1/x)$ is the reversed polynomial. For $f = x^4 + x + 1$ this is $C = 1 + x^3 + x^4$ (@fig:bwd-lfsr).

::: figure fig:bwd-lfsr {fig=d5-bwd-lfsr width=0.9}
The shortest register for the sequence $100010011010111 \dots$ of $x^4 + x + 1$. Here $L = 4$ and $C = 1 + x^3 + x^4$: each term is the sum of the terms 3 and 4 places before it.
:::

For a periodic sequence Section 5.5 asks for the recurrence at all integers $j$. The next proof connects the two notions.

::: proof
(Blahut's theorem, @prop:ffc-blahut.) Let $v \in F^n$ have the nonzero letters $v_{i_1}, \dots, v_{i_w}$, and let $X_l = \alpha^{i_l}$. The transform is $V_j = \sum_l v_{i_l} X_l^j$ for all integers $j$. For any $C(x) = 1 + c_1 x + \dots + c_L x^L$ we have
$$ V_j + c_1 V_{j-1} + \dots + c_L V_{j-L} = \sum_{l=1}^{w} v_{i_l} \, C(X_l^{-1}) \, X_l^j . $$ {#eq:bwd-blahut}
For $C = \prod_l (1 - X_l x)$ the right side is 0 for all $j$, so the complexity is at most $w$. Conversely, let the left side be 0 for $w$ consecutive values of $j$. The matrix of the $X_l^j$ for these $j$ is a Vandermonde matrix times an invertible diagonal matrix. So $v_{i_l} C(X_l^{-1}) = 0$ for all $l$, and $C$ has the $w$ distinct zeros $X_l^{-1}$. Since $C \ne 0$, we get $L \ge w$.
:::

The second half needs only $w$ consecutive equations. So $M \ge 2w$ consecutive terms of $V$ have the linear complexity $w$ too: for $L < w$ @eq:bwd-register gives $M - L > w$ consecutive equations.

## How the complexity grows

::: proposition prop:bwd-massey-length (A register that fails) {lean="none: the module has no theory of the linear complexity of a finite sequence; the proof with two registers is long"}
Suppose that a register of length $L$ generates $s_0, \dots, s_{M-1}$ but not $s_0, \dots, s_M$. Then every register that generates $s_0, \dots, s_M$ has length at least $M + 1 - L$.
:::

::: proof
The first register fails at $j = M$, so $L \le M$. Let $C$ be its polynomial. Suppose that a register of length $L' \le M - L$ with the coefficients $c'_l$ generates $s_0, \dots, s_M$. We use the second register at $j = M$, the first at $j = M - l \ge L$, and the second again at $j = M - m \ge L'$:
$$ s_M = -\sum_{l=1}^{L'} c'_l s_{M-l} = \sum_{l=1}^{L'} \sum_{m=1}^{L} c'_l c_m s_{M-l-m} = -\sum_{m=1}^{L} c_m s_{M-m} . $$
So the first register does not fail at $M$, a contradiction.
:::

::: proposition prop:bwd-lc-determined (Uniqueness) {lean="none: rests on prop:bwd-massey-length"}
1. Let $s_0, \dots, s_{M-1}$ have linear complexity $L$ with $2L \le M$. Then only one register of length $L$ generates it.
2. If two sequences of the same length have linear complexity at most $L$ and agree in the first $2L$ terms, they are equal.
:::

::: proof
For part 1 suppose that $C \ne C'$ both belong to registers of length $L$. Subtract their equations. If $l$ is the least index with $c_l \ne c'_l$, we can divide by $c_l - c'_l$. This gives a register of length $L - l < L$ that generates $s_0, \dots, s_{M-1-l}$. It does not generate the whole sequence, so it fails first at some index $M' \ge M - l$. By @prop:bwd-massey-length, $L \ge M' + 1 - (L - l) \ge M + 1 - L$. So $2L > M$, a contradiction.

For part 2 suppose that the sequences $u$ and $v$ differ first at the index $M \ge 2L$. A register of length $L$ generates $u$. It generates $v_0, \dots, v_{M-1}$ but fails at $v_M$. So $v$ has complexity at least $M + 1 - L > L$, a contradiction.
:::

For $2L > M$ the register is not unique. The sequence $1, 1, 0$ over $\mathbb{F}_2$ has $L = 2$. Both $C = 1$ and $C = 1 + x + x^2$ work.

## The algorithm

The **Berlekamp-Massey algorithm** reads the terms one by one and repairs the register when it fails. The number $d$ in line 4 measures the failure, and we call it the discrepancy.

::: algorithm alg:bwd-massey (Berlekamp and Massey)
1. input: $s_0, \dots, s_{M-1}$
2. $C \leftarrow 1$, $L \leftarrow 0$, $B \leftarrow 1$, $b \leftarrow 1$, $m \leftarrow 1$
3. for $j = 0, \dots, M - 1$:
4. | $d \leftarrow s_j + c_1 s_{j-1} + \dots + c_L s_{j-L}$
5. | if $d = 0$: $m \leftarrow m + 1$
6. | else if $2L > j$: $C \leftarrow C - (d/b) x^m B$ and $m \leftarrow m + 1$
7. | else: $(C, B) \leftarrow (C - (d/b) x^m B, \, C)$, $L \leftarrow j + 1 - L$, $b \leftarrow d$, $m \leftarrow 1$
8. output $L$ and $C$
:::

::: theorem thm:bwd-massey (Berlekamp and Massey) {lean="none: rests on prop:bwd-massey-length"}
1. After each step $j$ of @alg:bwd-massey, the register of length $L$ with the polynomial $C$ is a shortest register for $s_0, \dots, s_j$.
2. If $s$ is the sequence of the syndromes $S_1, \dots, S_{2t}$ of a word with $w \le t$ errors, the output is $L = w$ and $C = \Lambda$.
:::

::: proof
As long as all terms are 0, $C = 1$ and $L = 0$ are right. Let $s_j$ be the first nonzero term. Then $d = s_j$, $m = j + 1$, and line 7 gives $L = j + 1$ and $C = 1 - s_j x^{j+1}$. This register has no equation to satisfy. It is shortest by @prop:bwd-massey-length, since the register of length 0 fails at $j$.

Now consider a later step $j$, and let $C$, $L$ be right before it. Let $j' < j$ be the step of the last change of $L$. Then $B$ is the polynomial before that step. It belongs to a register of some length $L_B$ that generates $s_0, \dots, s_{j'-1}$ and fails at $j'$ with the discrepancy $b$. Moreover $L = j' + 1 - L_B$ and $m = j - j'$. If $d = 0$, the register generates $s_j$ too, and it stays shortest. Let $d \ne 0$. The new polynomial is $C - (d/b) x^{j-j'} B$. We use it with the length $\max(L, \, j - j' + L_B) = \max(L, \, j + 1 - L)$. Its sum @eq:bwd-register at an index $i$ is the sum of $C$ at $i$ minus $d/b$ times the sum of $B$ at $i - (j - j')$. For $i < j$ both are 0. For $i = j$ they are $d$ and $(d/b) \cdot b$, and their difference is 0. So the new register generates $s_0, \dots, s_j$. No shorter one does, by @prop:bwd-massey-length and since $L$ was the complexity before. For $2L > j$ the maximum is $L$, and line 6 is right. For $2L \le j$ it is $j + 1 - L > L$. Then line 7 stores the old $C$, $L$, $d$ and $j$ as the new $B$, $L_B$, $b$ and $j'$.

For part 2, the syndromes are the values $V_1, \dots, V_{2t}$ of the transform of $e$, and $2t \ge 2w$. By the remark after @eq:bwd-blahut their linear complexity is $w$. The register of length $w$ with the polynomial $\Lambda$ generates them by @eq:bwd-recurrence. By @prop:bwd-lc-determined it is the only one.
:::

The step $j$ takes at most $2L + 2 \le 2j + 2$ products and one inversion. So the algorithm takes $O(M^2)$ operations, and $O(t^2)$ for the syndromes.

::: example ex:bwd-massey (The running example)
For $1, 1, 2, 2$ over $\mathbb{F}_7$ the steps are

| $j$ | $s_j$ | $d$ | $L$ | $C$ |
| --- | --- | --- | --- | --- |
| 0 | 1 | 1 | 1 | $1 + 6x$ |
| 1 | 1 | 0 | 1 | $1 + 6x$ |
| 2 | 2 | 1 | 2 | $1 + 6x + 6x^2$ |
| 3 | 2 | 6 | 2 | $1 + 5x^2$ |

The last line is $L = 2$ and $C = \Lambda$.
:::

When the complexity changes at the step $j$, the new value is $j + 1 - L$. So the old and the new value have the mean $(j + 1)/2$, and the graph of $L$ is a staircase around the line $M/2$ (@fig:bwd-massey). In @exr:bwd-count you count the sequences with a given $L$.

::: figure fig:bwd-massey {fig=d5-bwd-massey width=0.95}
The linear complexity $L$ of the first $M$ binary digits of $\pi - 3$, for $M = 1, \dots, 30$. The dashed line is $M/2$.
:::

The decoder can also end without a search for zeros and without Forney's formula. The recurrence with the polynomial $\Lambda$ continues $S_1, \dots, S_{2t}$ to all values $e(\alpha^j)$. The inverse transform (@thm:ffc-fourier-inverse) then gives $e$ (@exr:bwd-transform).

## Four decoders compared

`TestDecoders` sends 1000 random codewords of $\operatorname{RS}_{256}[255, 223]$ with 16 random errors each. All four decoders return the sent word every time. @fig:bwd-counts counts the work.

::: figure fig:bwd-counts {fig=d5-bwd-counts width=0.9}
Multiplications and inversions in $\mathbb{F}_q$ for one word of $\operatorname{RS}_q[n, n - 2t]$ with $t = q/16$ errors, for $q = 16, 32, \dots, 256$ and $n = q - 1$. The upper line is the Berlekamp-Welch decoder. The middle line is the whole decoder with syndromes; its three versions differ by less than 6 percent. The lower lines count only the search for the locator.
:::

For $n = 255$ the Berlekamp-Welch decoder takes about $5.75$ million operations. A decoder with syndromes takes about $23\,000$, most of them for the syndromes. The locator costs 1768 operations by the matrix, 1104 by Euclid's algorithm and 577 by the shift register. With 16 errors the first matrix is already invertible, the best case for @alg:bwd-pgz. These are counts of one program for one word at each length.

::: check chk:bwd-massey
1. Find the linear complexity of $1, 1, 1, 1$ and of $1, 0, 0, 0$ over $\mathbb{F}_2$, with a shortest register.
2. A sequence of 20 terms has $L = 7$, and the next term makes the register fail. What is the new complexity?
3. Let $w \le t$. How many syndromes does the algorithm need until $C = \Lambda$ is certain?
:::
