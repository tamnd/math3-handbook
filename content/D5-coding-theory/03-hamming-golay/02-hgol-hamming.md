---
title: Hamming codes
---

The check matrix of the $[7, 4]$ code has all nonzero vectors of $\mathbb{F}_2^3$ as its columns. We extend this idea to any finite field. A code has $d \ge 3$ when no column is zero and no column is a multiple of another (@thm:lcod-columns). So we can take one vector from each set of multiples.

## One column from each line

Call two nonzero vectors of $\mathbb{F}_q^r$ proportional when one is a multiple of the other. This splits the $q^r - 1$ nonzero vectors into classes of $q - 1$ vectors each. A class is a line through 0 without the point 0. So there are $(q^r - 1)/(q - 1)$ classes.

::: definition def:hgol-hamming (Hamming code)
Let $r \ge 2$, and let $H$ be an $r \times n$ matrix whose columns are one vector from each class of proportional nonzero vectors of $\mathbb{F}_q^r$, with $n = (q^r - 1)/(q - 1)$. The code $\{ x \in \mathbb{F}_q^n : H x^{\mathsf T} = 0 \}$ is the **Hamming code** $\operatorname{Ham}(r, q)$ of redundancy $r$ over $\mathbb{F}_q$.
:::

::: lean def:hgol-hamming
:::

The definition leaves a choice: the order of the columns and the vector in each class. Another choice permutes the positions and multiplies them by nonzero scalars, so it gives an equivalent code (@def:lcod-equivalent). For $r = 1$ the matrix would be $[\, a \,]$ with $n = 1$, and the code would be $\{0\}$. We leave this case out.

::: theorem thm:hgol-hamming-perfect (Hamming codes are perfect) {lean="none: the dimension, the distance and the ball count of a check matrix with one column for each projective point; the proof is long"}
Let $r \ge 2$ and $n = (q^r - 1)/(q - 1)$. The code $\operatorname{Ham}(r, q)$ is an $[n, n - r, 3]_q$ code, and it is perfect with radius 1.
:::

::: proof
*Dimension.* The columns of $H$ contain a multiple of each unit vector of $\mathbb{F}_q^r$, so $H$ has rank $r$, and the code has dimension $n - r$. Here $n - r \ge 1$, because $n = 1 + q + \dots + q^{r-1} \ge r + 1$ for $r \ge 2$.

*Distance.* No column is zero and no column is a multiple of another, so $d \ge 3$ by @thm:lcod-columns. Take two columns $h_1$ and $h_2$. The vector $h_1 + h_2$ is not zero, and it is not a multiple of $h_1$ or of $h_2$, since $h_1$ and $h_2$ are independent. So it is a multiple $a h_j$ of a third column. The three columns $h_1$, $h_2$, $h_j$ are dependent, and $d = 3$.

*Perfect.* A ball of radius 1 has $1 + n(q - 1) = 1 + (q^r - 1) = q^r$ words. The code has $q^{n-r}$ words, and $q^{n-r} \cdot q^r = q^n$. This is @eq:hgol-perfect-count with $t = 1$.
:::

| $r$ | $q = 2$ | $q = 3$ | $q = 4$ | $q = 5$ |
| --- | --- | --- | --- | --- |
| 2 | $[3, 1]$ | $[4, 2]$ | $[5, 3]$ | $[6, 4]$ |
| 3 | $[7, 4]$ | $[13, 10]$ | $[21, 18]$ | $[31, 28]$ |
| 4 | $[15, 11]$ | $[40, 36]$ | $[85, 81]$ | $[156, 152]$ |

All these codes have $d = 3$. The rate $1 - r/n$ tends to 1 as $r$ grows, but the code corrects one error only. The code $\operatorname{Ham}(2, 2)$ is the repetition code of length 3, so it is also a trivial perfect code. The code $\operatorname{Ham}(2, 3)$ is the tetracode of @ex:lcod-first, by its check matrix @eq:lcod-tetracode-check.

## The words of weight 3

For $q = 2$ a word of weight 3 is a set of three columns with the sum 0. The sum of any two columns is a third column. So each pair of positions lies in exactly one word of weight 3. There are $n(n-1)/2$ pairs, and each word has 3 of them, so $\operatorname{Ham}(r, 2)$ has $n(n - 1)/6$ words of weight 3. For $n = 7$ this is 7 (@fig:hgol-lines).

::: figure fig:hgol-lines {fig=d5-hgol-lines width=0.62}
The seven nonzero vectors of $\mathbb{F}_2^3$ and the seven triples with the sum zero, drawn as six segments and a circle. Each triple gives the positions of the 1s in a word of weight 3 of the $[7, 4]$ code.
:::

## Decoding without a table

The table of coset leaders (@alg:lcod-syndrome-table) has $q^r$ entries. For a Hamming code we do not need to store it.

::: proposition prop:hgol-hamming-decode (Decoding a Hamming code)
Let $H$ be the check matrix of $\operatorname{Ham}(r, q)$ with the columns $h_1, \dots, h_n$. Let $y \in \mathbb{F}_q^n$ have the syndrome $s = H y^{\mathsf T}$.

1. If $s = 0$, then $y$ is a codeword.
2. If $s \ne 0$, then there is exactly one position $j$ and one $a \in \mathbb{F}_q$ with $a \ne 0$ and $s = a h_j$. The word $y - a e_j$ is the only codeword at distance at most 1 from $y$.
:::

::: proof
Part 1 is the definition of the code. Let $s \ne 0$. The vector $s$ lies in exactly one class, and the class has exactly one column $h_j$. So $s = a h_j$ with $a \ne 0$, and $a$ is unique since $h_j \ne 0$. The word $y - a e_j$ has the syndrome $s - a h_j = 0$, so it is a codeword at distance 1. Two codewords at distance at most 1 from $y$ would have distance at most 2 from each other, and $d = 3$.
:::

::: lean prop:hgol-hamming-decode
:::

It remains to find $j$ from $s$ without a search. We choose the columns whose last nonzero entry is 1, and we order them by the number that they are in base $q$, with the lowest digit on top. For $q = 2$ this is the matrix of A1. For $q = 3$ and $r = 2$ the columns are $10$, $01$, $11$ and $21$. The algorithm is for a prime $q$, where the letters $0, \dots, q - 1$ are digits. For other fields, number the elements first.

::: algorithm alg:hgol-hamming (Decoder of the Hamming code)
Input: a word $y \in \mathbb{F}_q^n$, $q$ prime, with the columns of $H$ ordered as above. Output: the codeword $c$ with $d(y, c) \le 1$.

1. compute $s = H y^{\mathsf T}$, with the entries $s_0, \dots, s_{r-1}$ from the top down
2. if $s = 0$, return $y$
3. let $m$ be the largest index with $s_m \ne 0$, and let $a = s_m$
4. let $v = \sum_{i < m} (a^{-1} s_i) \, q^i$, with $a^{-1} s_i$ taken in $\{0, \dots, q - 1\}$
5. let $j = (q^m - 1)/(q - 1) + v + 1$
6. subtract $a$ from $y_j$ and return the result
:::

The column $h_j = a^{-1} s$ has its last nonzero entry at index $m$. The columns with the last nonzero entry at a smaller index $i$ come first, and there are $q^i$ of them for each $i$. Together these are $1 + q + \dots + q^{m-1} = (q^m - 1)/(q - 1)$ columns. The entries above index $m$ are the digits of $v$, so $v$ columns with the same $m$ come before $h_j$. This proves step 5. For $q = 2$ it gives $j = 2^m + v$, the number that $s$ is in base two.

```go file=examples/D5/golay/golay.go region=hamming
m := len(s) - 1
for m >= 0 && s[m] == 0 {
    m--
}
if m < 0 {
    return 0, 0 // the syndrome is zero
}
a = s[m] // the column has a 1 here
b := Inverse(a, p)
j = 1
for i, power := 0, 1; i < m; i, power = i+1, power*p {
    j += power + s[i]*b%p*power
}
return j, a
```

The syndrome takes at most $rn$ multiplications. After it is known, the listing finds the error in about $r$ steps, and no table is stored.

::: example ex:hgol-ternary-decode (One error in a ternary word)
Take $\operatorname{Ham}(2, 3)$ with the columns $10$, $01$, $11$, $21$ and the word $y = 1111$. The syndrome is $(1 + 0 + 1 + 2, \ 0 + 1 + 1 + 1) = (1, 0)$. So $m = 0$, $a = 1$, $v = 0$ and $j = 1$. The result is $0111$. For $r = 3$ and the syndrome $s = 202$ we get $m = 2$ and $a = 2$, so $a^{-1} s = 101$ and $v = 1$. The position is $j = 4 + 1 + 1 = 6$, and the letter there is 2 too large.
:::

::: pitfall pit:hgol-two-errors (Two errors become three)
Let two letters of a codeword $c$ change. The decoder returns a codeword $c'$ at distance at most 1 from $y$, and $y$ has distance 2 from $c$. So $c' \ne c$ and $d(c, c') = 3$. The decoder has not removed an error. It has added one.
:::

::: check chk:hgol-hamming
1. Find the parameters of $\operatorname{Ham}(2, 7)$ and of $\operatorname{Ham}(5, 2)$, and the number of words in a ball of radius 1 for each.
2. How many words of weight 3 does the binary code of length 15 have?
3. Decode $2010$ with $\operatorname{Ham}(2, 3)$ and the columns $10$, $01$, $11$, $21$.
:::
