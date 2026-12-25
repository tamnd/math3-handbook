---
title: The binary Golay code
---

For $t = 3$ and $n = 23$ the ball has this size:
$$ V_2(23, 3) = 1 + 23 + 253 + 1771 = 2048 = 2^{11} . $$ {#eq:hgol-ball-23}
So $2^{12}$ codewords with $d = 7$ would fill $\mathbb{F}_2^{23}$. The count does not say that such a code exists. We build one. The work happens in length 24, where the code is self-dual.

## A matrix from the squares modulo 11

The squares of $1, \dots, 10$ modulo 11 are $1, 4, 9, 5, 3, 3, 5, 9, 4, 1$. Let $Q = \{1, 3, 4, 5, 9\}$ be the set of these squares and let $D = \{0\} \cup Q$, a set with six elements.

::: definition def:hgol-golay (Binary Golay codes)
Let $B$ be the $12 \times 12$ matrix over $\mathbb{F}_2$ with rows and columns numbered $0, \dots, 11$ and the entries

- $b_{00} = 0$, and $b_{0j} = b_{i0} = 1$ for $i, j \ge 1$;
- $b_{ij} = 1$ for $i, j \ge 1$ exactly when $j - i$ modulo 11 lies in $D$.

The **extended Golay code** $\mathcal{G}_{24}$ is the binary code with the generator matrix $[\, I_{12} \mid B \,]$. The **binary Golay code** $\mathcal{G}_{23}$ is $\mathcal{G}_{24}$ punctured at position 24.
:::

::: lean def:hgol-golay
:::

The rows $1, \dots, 11$ of $B$ without the first column are the shifts of one row, so this part of $B$ is a circulant (@fig:hgol-golay-matrix).

::: figure fig:hgol-golay-matrix {fig=d5-hgol-golay-matrix width=1}
The generator matrix $[\, I_{12} \mid B \,]$ of $\mathcal{G}_{24}$. A dark cell is a 1. The first row and the first column of $B$ form the border. In the rest, each row is the row above shifted by one step, and the first of them has its 1s at $D = \{0, 1, 3, 4, 5, 9\}$.
:::

::: algorithm alg:hgol-golay (Generator matrix of the extended Golay code)
Output: the rows $g_0, \dots, g_{11}$ of $[\, I_{12} \mid B \,]$.

1. mark the residues $x^2$ modulo 11 for $x = 0, \dots, 10$
2. for $i = 0, \dots, 11$
3. | let $g_i$ be the unit word with a 1 at position $i + 1$
4. | for $j = 0, \dots, 11$
5. | | if exactly one of $i$, $j$ is 0, put a 1 at position $13 + j$ of $g_i$
6. | | if $i, j \ge 1$ and $j - i$ modulo 11 is marked, put a 1 at position $13 + j$ of $g_i$
:::

::: lean alg:hgol-golay
:::

```go file=examples/D5/golay/golay.go region=golay
var square [11]bool // 0 and the squares 1, 3, 4, 5, 9 modulo 11
for x := range 11 {
    square[x*x%11] = true
}
for i := range 12 {
    g[i] = 1 << i // the identity matrix
    for j := range 12 {
        border := (i == 0) != (j == 0)
        circulant := i > 0 && j > 0 && square[(j-i+11)%11]
        if border || circulant {
            g[i] |= 1 << (12 + j)
        }
    }
}
```

## The code is self-dual

The number of 1s that two rows of the circulant share depends on the differences in $D$.

::: proposition prop:hgol-golay-self-dual (The extended Golay code is self-dual)
1. For each $a \not\equiv 0$ modulo 11 there are exactly 3 pairs $(x, y) \in D \times D$ with $x - y \equiv a$.
2. $B B^{\mathsf T} = I_{12}$ over $\mathbb{F}_2$.
3. $\mathcal{G}_{24}$ is a self-dual $[24, 12]$ code, and all its weights are divisible by 4.
:::

::: proof
*Part 1.* Let $N(a)$ be the number of pairs. The exchange of $x$ and $y$ gives $N(-a) = N(a)$. Let $s \in Q$. The product of two nonzero squares is a nonzero square, so the multiplication by $s$ maps $Q$ onto $Q$ and $D$ onto $D$. It maps the pairs with the difference $a$ onto the pairs with the difference $sa$. So $N(sa) = N(a)$, and with $a = 1$ we get $N(s) = N(1)$ for all $s \in Q$. Now $-1 \equiv 10$ is not in $Q$, and the negatives of $1, 3, 4, 5, 9$ are $10, 8, 7, 6, 2$. So every $a \not\equiv 0$ lies in $Q$ or in $-Q$, and all ten numbers $N(a)$ are equal. There are $6 \cdot 5 = 30$ pairs with $x \ne y$. So $N(a) = 3$.

*Part 2.* The entry of $B B^{\mathsf T}$ for the rows $i$ and $i'$ is the number of common 1s modulo 2.

- Row 0 has eleven 1s, and row $i \ge 1$ has $1 + 6 = 7$. Both are odd, so the diagonal entries are 1.
- Row 0 and row $i \ge 1$ share the six 1s of the circulant part, since $b_{00} = 0$. This is even, so the entry is 0.
- Let $i \ne i'$ with $i, i' \ge 1$. The rows share the 1 in column 0. A column $j \ge 1$ has a 1 in both rows when $x = j - i$ and $y = j - i'$ both lie in $D$, and then $x - y \equiv i' - i$. By part 1 there are 3 such columns. So the rows share $1 + 3 = 4$ positions, and the entry is 0.

*Part 3.* The matrix $G = [\, I \mid B \,]$ has rank 12 and $G G^{\mathsf T} = I + B B^{\mathsf T} = I + I = 0$. So the code is self-orthogonal with $k = 12 = 24/2$, and it is self-dual. Row 0 of $G$ has weight $1 + 11 = 12$, and the other rows have weight $1 + 7 = 8$. These are divisible by 4, so all weights are, by @prop:lcod-even-weights.
:::

::: lean prop:hgol-golay-self-dual
:::

## No word of weight 4

It remains to exclude the weight 4. Write a word of length 24 as $(u, v)$ with two halves $u, v \in \mathbb{F}_2^{12}$. The codewords are the words $(u, uB)$. There is a second description, with the roles of the halves exchanged. The matrix $B$ is square and $B B^{\mathsf T} = I$, so also $B^{\mathsf T} B = I$. So $B^{\mathsf T} \, [\, I \mid B \,] = [\, B^{\mathsf T} \mid I \,]$. Since $B^{\mathsf T}$ is invertible, $[\, B^{\mathsf T} \mid I \,]$ is a generator matrix of the same code. The codewords are also the words $(v B^{\mathsf T}, v)$. The rows of $B^{\mathsf T}$ are the columns of $B$. Column 0 has weight 11, and the others have weight 7. So the rows of the second matrix have the weights 12 and 8 too.

::: proposition prop:hgol-no-weight-4 (No word of weight 4)
The code $\mathcal{G}_{24}$ has no codeword of weight 4.
:::

::: proof
Let $c = (u, v)$ be a codeword of weight 4, so $\operatorname{wt}(u) + \operatorname{wt}(v) = 4$. We go through all values of $\operatorname{wt}(u)$.

- $\operatorname{wt}(u) = 0$. Then $v = uB = 0$, so $c = 0$.
- $\operatorname{wt}(u) = 1$. Then $c$ is a row of $[\, I \mid B \,]$ and has weight 8 or 12.
- $\operatorname{wt}(u) = 2$. Then $v$ is the sum of two rows of $B$. By @eq:lcod-weight-sum and the counts above, two rows $i, i' \ge 1$ give $\operatorname{wt}(v) = 7 + 7 - 2 \cdot 4 = 6$. Row 0 and a row $i \ge 1$ give $\operatorname{wt}(v) = 11 + 7 - 2 \cdot 6 = 6$. So $\operatorname{wt}(c) = 8$.
- $\operatorname{wt}(u) = 3$. Then $\operatorname{wt}(v) = 1$, so $c = (v B^{\mathsf T}, v)$ is a row of $[\, B^{\mathsf T} \mid I \,]$ and has weight 8 or 12.
- $\operatorname{wt}(u) = 4$. Then $v = 0$, so $u = v B^{\mathsf T} = 0$ and $c = 0$.

Each case contradicts $\operatorname{wt}(c) = 4$.
:::

::: lean prop:hgol-no-weight-4
:::

::: theorem thm:hgol-golay24 (The extended Golay code)
$\mathcal{G}_{24}$ is a self-dual $[24, 12, 8]$ code, and its weights are among $0, 8, 12, 16, 24$.
:::

::: proof
All weights are divisible by 4, and 4 does not occur. So $d \ge 8$, and row 1 of the generator matrix has weight 8. The code contains the word $11 \dots 1$ (@exr:lcod-self-dual-ones). If $c$ had weight 20, then $c + 11 \dots 1$ would be a codeword of weight 4. So 20 does not occur.
:::

::: lean thm:hgol-golay24
:::

## The perfect code of length 23

::: theorem thm:hgol-golay23-perfect (The binary Golay code is perfect)
$\mathcal{G}_{23}$ is a $[23, 12, 7]$ code, and it is perfect with radius 3.
:::

::: proof
Row $i = 11$ of the generator matrix has weight 8, and its last entry is $b_{11, 11} = 1$, since $0 \in D$. So @prop:hgol-modify gives a $[23, 12, 7]$ code. By @eq:hgol-ball-23, $2^{12} \cdot V_2(23, 3) = 2^{12} \cdot 2^{11} = 2^{23}$, which is @eq:hgol-perfect-count with $t = 3$.
:::

::: lean thm:hgol-golay23-perfect
:::

The last position is not special. For each position there is a row of weight 8 in one of the two generator matrices with a 1 there. So puncturing $\mathcal{G}_{24}$ at any position gives a perfect $[23, 12, 7]$ code. In the other direction, all words of $\mathcal{G}_{24}$ have even weight, so its last letter is the parity bit of the others. So $\mathcal{G}_{24}$ is the extended code of $\mathcal{G}_{23}$.

Since $\mathcal{G}_{23}$ is perfect, each of its $2^{11}$ syndromes belongs to exactly one error of weight at most 3. A table of 2048 leaders is a complete decoder. At $p = 0.01$ the binary symmetric channel makes more than 3 errors in 23 bits with probability $7.6 \cdot 10^{-5}$, by @eq:hgol-fail. Twelve bits sent without a code have an error with probability $0.11$.

## Counting the weights

A program can look at all 4096 words. The next algorithm adds one row for each new word, in place of up to $k$ rows.

::: algorithm alg:hgol-weights (Weight distribution by a Gray code)
Input: a generator matrix with the rows $g_0, \dots, g_{k-1}$ over $\mathbb{F}_p$, $p$ prime. Output: the numbers $A_w$ of codewords of weight $w$.

1. let $x = 0$, $A_0 = 1$, and $A_w = 0$ for $w \ge 1$
2. for $i = 1, 2, \dots, p^k - 1$
3. | let $p^m$ be the largest power of $p$ that divides $i$
4. | let $x \leftarrow x + g_m$
5. | let $w = \operatorname{wt}(x)$ and $A_w \leftarrow A_w + 1$
6. return $A$
:::

To see that every codeword appears once, write $i$ in base $p$ with the digits $i_0, i_1, \dots$. We claim that after step $i$ the coefficient of $g_m$ in $x$ is $i_m - i_{m+1}$ modulo $p$. Let $p^m$ be the largest power of $p$ that divides $i$. The step from $i - 1$ to $i$ changes the digits $0, \dots, m - 1$ from $p - 1$ to 0 and raises the digit $m$ by 1. Modulo $p$ these $m + 1$ digits all rise by 1. So the differences below $m$ stay the same, and the difference at $m$ rises by 1. This is step 4. The differences determine the digits, from the last digit down. So different $i$ give different coefficients.

```go file=examples/D5/golay/golay.go region=gray
word := uint64(0)
count[0] = 1
for i := uint64(1); i < 1<<len(g); i++ {
    word ^= g[bits.TrailingZeros64(i)]
    count[bits.OnesCount64(word)]++
}
```

The program gives this table (@fig:hgol-golay-weights). It is a result of a computation here, and Chapter 10 proves it.

| weight | 0 | 7 | 8 | 11 | 12 | 15 | 16 | 23 | 24 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\mathcal{G}_{24}$ | 1 | | 759 | | 2576 | | 759 | | 1 |
| $\mathcal{G}_{23}$ | 1 | 253 | 506 | 1288 | 1288 | 506 | 253 | 1 | |

::: figure fig:hgol-golay-weights {fig=d5-hgol-golay-weights width=1}
The weight distributions of $\mathcal{G}_{23}$ and $\mathcal{G}_{24}$. Puncturing splits the bar at 8 into the bars at 7 and 8, the bar at 12 into 11 and 12, and the bar at 16 into 15 and 16.
:::

The method needs $p^k - 1$ steps. For a binary code with $k = 40$ that is about $1.1 \cdot 10^{12}$ steps.

::: check chk:hgol-golay
1. Write down the six positions of the 1s in the circulant part of row 2 of $B$.
2. The sum of the numbers $A_w$ of $\mathcal{G}_{24}$ is a power of 2. Which one, and why?
3. In the proof of @prop:hgol-no-weight-4, why is the second generator matrix needed?
:::
