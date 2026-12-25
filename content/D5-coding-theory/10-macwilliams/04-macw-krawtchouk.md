---
title: Krawtchouk polynomials
---

The coefficients of the MacWilliams identity give one linear equation for each weight, with a fixed table of integers.

::: definition def:macw-krawtchouk (Krawtchouk polynomials)
Let $n \ge 1$, $q \ge 2$ and $0 \le k \le n$ be integers. The **Krawtchouk polynomial** of degree $k$ is
$$ K_k(X) = \sum_{j=0}^{k} (-1)^j (q - 1)^{k-j} \binom{X}{j} \binom{n - X}{k - j} , $$ {#eq:macw-krawtchouk}
where $\binom{X}{j} = X(X - 1) \cdots (X - j + 1)/j!$.
:::

::: lean def:macw-krawtchouk
:::

The symbol does not show $n$ and $q$. The leading coefficient of $K_k$ is $(-q)^k/k!$. For an integer $i$ with $0 \le i \le n$ the binomial theorem gives
$$ \sum_{k=0}^{n} K_k(i) \, z^k = \bigl( 1 + (q - 1)z \bigr)^{n-i} (1 - z)^i . $$ {#eq:macw-generating}

::: theorem thm:macw-krawtchouk (The dual weight distribution)
Let $C$ be a linear code of length $n$ over $\mathbb{F}_q$ with weight distribution $(A_i)$, and let $(A'_k)$ be the weight distribution of $C^{\perp}$. Then
$$ A'_k = \frac{1}{|C|} \sum_{i=0}^{n} A_i K_k(i) \qquad (0 \le k \le n) . $$ {#eq:macw-transform}
:::

::: proof
Put $x = 1$ and $y = z$ in @eq:macw-identity. The right side is $|C|^{-1} \sum_i A_i (1 + (q - 1)z)^{n-i} (1 - z)^i$. Compare the coefficients of $z^k$ and use @eq:macw-generating.
:::

::: lean thm:macw-krawtchouk
:::

The same comparison in @eq:macw-word-transform, for one word $u$ of weight $i$, gives
$$ \sum_{\operatorname{wt}(v) = k} \chi(u \cdot v) = K_k(i) $$ {#eq:macw-sphere-sum}
for each nontrivial additive character $\chi$ of $\mathbb{F}_q$. So $K_k(i)$ is a sum of roots of unity over all words of weight $k$ (@fig:macw-krawtchouk).

::: figure fig:macw-krawtchouk {fig=d5-macw-krawtchouk width=1}
The values $K_k(i)$ for $n = 12$, $q = 2$ and $k = 1, 2, 3, 4$ at the integers $i = 0, \dots, 12$, divided by $K_k(0) = \binom{12}{k}$. The thin curves show the polynomials between the integers.
:::

::: proposition prop:macw-k1 (The first values)
We have $K_0 = 1$, $K_1(X) = (q - 1)n - qX$ and $K_k(0) = \binom{n}{k} (q - 1)^k$.
:::

::: proof
For $k = 1$ the definition gives $(q - 1)(n - X) - X$. For $X = 0$ only the term $j = 0$ is not 0.
:::

::: lean prop:macw-k1
:::

::: proposition prop:macw-orthogonality (Orthogonality and recurrence) {lean="none: needs the generating function of the Krawtchouk polynomials in two variables; the proof is long"}
1. For $0 \le k, l \le n$,
$$ \sum_{i=0}^{n} \binom{n}{i} (q - 1)^i K_k(i) K_l(i) = \begin{cases} q^n \binom{n}{k} (q - 1)^k & \text{if } k = l , \\ 0 & \text{if } k \ne l . \end{cases} $$ {#eq:macw-orthogonality}
2. For $1 \le k \le n - 1$ and $0 \le i \le n$,
$$ (k + 1) K_{k+1}(i) = \bigl( k + (q - 1)(n - k) - qi \bigr) K_k(i) - (q - 1)(n - k + 1) K_{k-1}(i) . $$ {#eq:macw-recurrence}
:::

::: proof
1. Multiply the left side by $z^k w^l$ and sum over $k$ and $l$. By @eq:macw-generating and the binomial theorem the result is
$$ \bigl[ (1 + (q - 1)z)(1 + (q - 1)w) + (q - 1)(1 - z)(1 - w) \bigr]^n = \bigl[ q + q(q - 1)zw \bigr]^n . $$
Only products $z^k w^k$ occur, with the coefficient $q^n \binom{n}{k} (q - 1)^k$.

2. Let $G$ be the right side of @eq:macw-generating. Its derivative satisfies $(1 + (q - 1)z)(1 - z) \, G' = \bigl( (q - 1)n - qi - (q - 1)nz \bigr) G$. The coefficient of $z^k$ on the left is $(k + 1)K_{k+1} + (q - 2)kK_k - (q - 1)(k - 1)K_{k-1}$, all at $i$. On the right it is $((q - 1)n - qi)K_k - (q - 1)nK_{k-1}$. Solve for $(k + 1)K_{k+1}$.
:::

All numbers in the recurrence are integers, and each division by $k + 1$ is exact.

::: algorithm alg:macw-krawtchouk (The table of Krawtchouk values)
1. input: $n \ge 1$ and $q \ge 2$
2. for $i = 0, \dots, n$: set $K_0(i) = 1$ and $K_1(i) = (q - 1)n - qi$
3. for $k = 1, \dots, n - 1$: compute $K_{k+1}(i)$ from @eq:macw-recurrence
:::

::: algorithm alg:macw-transform (The MacWilliams transform)
1. input: a list $(A_0, \dots, A_n)$ of integers with $A_0 = 1$ and $A_i \ge 0$, and $q$
2. compute the table $K_k(i)$ and $b_k = \sum_i A_i K_k(i)$ for $0 \le k \le n$
3. divide each $b_k$ by $M = \sum_i A_i$; if a quotient is negative or not an integer, report that no linear code over $\mathbb{F}_q$ has these weights
4. output: the quotients $A'_k = b_k / M$
:::

```go file=examples/D5/weights/weights.go region=transform
t := Krawtchouk(n, q)
b := make([]*big.Int, n+1)
for k := range b {
    b[k] = new(big.Int)
    for i := range a {
        b[k].Add(b[k], new(big.Int).Mul(a[i], t[k][i]))
    }
}
```

A list that passes the test need not belong to a code. For codes of Chapters 3, 6 and 7 the results agree with an enumeration of the dual codes.

## The polynomials of Lloyd

Section 3.7 used a polynomial of S. P. Lloyd to exclude perfect codes. It is $L_t = K_0 + K_1 + \dots + K_t$. Divide @eq:macw-generating by $1 - z$. For $1 \le i \le n$ we see that $L_t(i)$ is the coefficient of $z^t$ in $(1 + (q - 1)z)^{n-i} (1 - z)^{i-1}$. This is the value at $i - 1$ of the Krawtchouk polynomial of degree $t$ for the length $n - 1$. For $n = 23$, $t = 3$ and $q = 2$ the zeros are 8, 12 and 16, as Section 3.7 says. @exr:macw-lloyd proves Lloyd's condition for linear codes.

## MDS codes

The parameters $n$, $k$ and $q$ determine all weights of an MDS code.

::: theorem thm:macw-mds-weights (The weights of an MDS code) {lean="none: needs the number of codewords that vanish on each set of positions and an inversion of the binomial sums; the proof is long"}
Let $C$ be a linear MDS code of length $n$ and dimension $k \ge 1$ over $\mathbb{F}_q$, and let $d = n - k + 1$. For $d \le w \le n$,
$$ A_w = \binom{n}{w} \sum_{j=0}^{w-d} (-1)^j \binom{w}{j} \bigl( q^{w-d+1-j} - 1 \bigr) . $$ {#eq:macw-mds}
:::

::: proof
For a set $S$ of $s$ positions let $N(S)$ be the number of codewords that are 0 outside $S$. If $s < d$, then $N(S) = 1$. If $s \ge d$, there are $n - s \le k - 1$ positions outside $S$. They lie in an information set of $C$ (@prop:cbd-mds-columns), where a codeword can have any $k$ letters and is determined by them. So $N(S) = q^{k-(n-s)} = q^{s-d+1}$.

Let $|S| = w \ge d$. By inclusion and exclusion (@thm:inclusion-exclusion) over the positions of $S$ with the letter 0, the number of codewords that are nonzero exactly on $S$ is
$$ \sum_{T \subseteq S} (-1)^{w - |T|} N(T) = \sum_{T \subseteq S} (-1)^{w - |T|} \bigl( N(T) - 1 \bigr) . $$
The second form holds because $\sum_T (-1)^{w - |T|} = 0$ for $w \ge 1$. Now only the sets with $|T| = w - j \ge d$ count. There are $\binom{w}{j}$ of them for each $j$, with $N(T) - 1 = q^{w-j-d+1} - 1$. Finally there are $\binom{n}{w}$ sets $S$.
:::

For $k = n$ the formula gives $\binom{n}{w} (q - 1)^w$, the weights of the whole space. For $k = 1$ it gives $A_n = q - 1$.

::: example ex:macw-rs (A Reed-Solomon code)
For $\operatorname{RS}_{16}[15, 5]$ we have $d = 11$ and $A_{11} = 15 \binom{15}{11} = 20475$. The other numbers are $A_{12} = 34125$, $A_{13} = 204750$, $A_{14} = 389250$ and $A_{15} = 399975$ (@fig:macw-mds). With $A_0 = 1$ their sum is $16^5 = 1048576$.
:::

::: figure fig:macw-mds {fig=d5-macw-mds width=0.9}
The weight distribution of $\operatorname{RS}_{16}[15, 5]$. The points show the mean numbers for $16^5$ random words of length 15.
:::

## Power moments

For small $r$ the sum $\sum_i i^r A_i$ depends on only a few words of the dual code.

::: proposition prop:macw-pless (Power moments) {lean="none: needs an exchange of binomial sums of both weight distributions; the proof is long"}
With $C$, $(A_i)$ and $(A'_j)$ as in @thm:macw-krawtchouk, for $0 \le r \le n$,
$$ \sum_{i=0}^{n} \binom{i}{r} A_i = \frac{|C|}{q^r} \sum_{j=0}^{r} (-1)^j \binom{n - j}{r - j} (q - 1)^{r-j} A'_j . $$ {#eq:macw-binomial-moments}
In particular, for $n \ge 2$,
$$ \begin{aligned} \sum_i A_i &= |C| , \qquad \sum_i i A_i = \frac{|C|}{q} \bigl( (q - 1)n - A'_1 \bigr) , \\ \sum_i i^2 A_i &= \frac{|C|}{q^2} \bigl( (q - 1)n((q - 1)n + 1) - (2(q - 1)n - q + 2) A'_1 + 2A'_2 \bigr) . \end{aligned} $$ {#eq:macw-power-moments}
:::

::: proof
Apply the identity to $C^{\perp}$, with $|C^{\perp}| = q^n/|C|$, and put $x = 1$ and $y = 1 + t$. Then $x + (q - 1)y = q + (q - 1)t$ and $x - y = -t$, so
$$ \sum_i A_i (1 + t)^i = \frac{|C|}{q^n} \sum_j A'_j \bigl( q + (q - 1)t \bigr)^{n-j} (-t)^j . $$
The coefficient of $t^r$ gives @eq:macw-binomial-moments. The special cases follow with $i^2 = 2\binom{i}{2} + i$.
:::

Every power $i^r$ is a combination of $\binom{i}{0}, \dots, \binom{i}{r}$, with the coefficients $v! \, S(r, v)$, where $S(r, v)$ is a [[stirling-second-kind]]. So $\sum_i i^r A_i$ is a combination of $A'_0, \dots, A'_r$ for every $r \le n$. These formulas are the **Pless power moments**.

If no position is 0 in all codewords, then $A'_1 = 0$, and the mean weight of a codeword is $(1 - 1/q)n$. If $C^{\perp}$ has minimum distance at least 3, the variance of the weight is $(q - 1)n/q^2$. Both are the values for a uniformly random word of $\mathbb{F}_q^n$.

::: check chk:macw-krawtchouk
1. Is there a binary linear code of length 4 with four words and the weights $0, 3, 3, 3$? Use $k = 1$ in @eq:macw-transform.
2. For which $i$ is $K_1(i) = 0$ if $q = 2$? What does this say about the weights of the code $\{0, u\}$ with $\operatorname{wt}(u) = n/2$ and its dual?
3. Let $C$ be a linear MDS code over $\mathbb{F}_q$ with $n = 4$ and $k = 2$. Compute $A_3$ and $A_4$.
:::
