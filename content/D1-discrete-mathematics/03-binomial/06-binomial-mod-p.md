---
title: Binomial coefficients modulo a prime
---

Colour the odd entries of Pascal's triangle dark and the even entries light. The result, @fig:sierpinski-pascal, is a pattern of triangles inside triangles. Rows 0 to 3 form a small triangle, rows 0 to 7 hold three copies of it around an empty middle, rows 0 to 15 hold three copies of that, and so on. This section explains the pattern, and states the rule of E. Lucas that gives each entry modulo any prime.

::: figure fig:sierpinski-pascal {fig=d1-sierpinski-pascal width=0.8}
Rows 0 to 63 of Pascal's triangle modulo 2. An odd entry is a dark cell and an even entry is left blank. Rows $2^j$ to $2^{j+1} - 1$ hold two copies of rows 0 to $2^j - 1$, one at each side, with even entries between them. Row 63 is all odd, and row 64 would be odd only at its two ends.
:::

## The row of a prime

We use congruences modulo a prime $p$ from F1 Chapter 9. Two polynomials with integer coefficients are congruent modulo $p$, written $f(x) \equiv g(x) \pmod{p}$, if their coefficients of $x^k$ are congruent modulo $p$ for each $k$. Sums and products keep this relation, since each coefficient of $f g$ is a sum of products of coefficients of $f$ and of $g$.

::: proposition prop:bin-prime-row (The row of a prime)
Let $p$ be a prime. Then $p$ divides $\binom{p}{k}$ for $0 < k < p$, and so
$$ (1 + x)^p \equiv 1 + x^p \pmod{p} . $$
More generally, $(1 + x)^{p^j} \equiv 1 + x^{p^j} \pmod{p}$ for each $j \ge 0$.
:::

::: proof
Let $0 < k < p$. By @eq:bin-factorial-formula, $\binom{p}{k}\,k!\,(p-k)! = p!$, and $p$ divides $p!$. All factors of $k!$ and of $(p-k)!$ are less than $p$, so by Euclid's lemma $p$ divides none of them, and so $p$ does not divide $k!\,(p-k)!$. By Euclid's lemma again, $p$ divides $\binom{p}{k}$. Now @prop:bin-expansion gives $(1 + x)^p \equiv 1 + x^p$, since all the middle coefficients are $0$ modulo $p$.

For the general case use induction on $j$; the case $j = 0$ is $1 + x \equiv 1 + x$. If $(1 + x)^{p^j} \equiv 1 + x^{p^j}$, then raising both sides to the power $p$ keeps the congruence, and the case $j = 1$ proved above, with $x^{p^j}$ in place of $x$, gives
$$ (1 + x)^{p^{j+1}} = \bigl((1 + x)^{p^j}\bigr)^p \equiv \bigl(1 + x^{p^j}\bigr)^p \equiv 1 + x^{p^{j+1}} \pmod{p} . $$
:::

::: lean prop:bin-prime-row
:::

Row 7 is $1, 7, 21, 35, 35, 21, 7, 1$, and all its inner entries are multiples of 7. A row $n$ that is not prime need not behave this way: row 4 has the entry 6, which 4 does not divide.

## The triangle modulo 2

::: proposition prop:pascal-mod-2 (Pascal's triangle modulo 2)
Let $j \ge 0$.

1. The entries $\binom{2^j}{k}$ with $0 < k < 2^j$ are even.
2. All entries $\binom{2^j - 1}{k}$ with $0 \le k \le 2^j - 1$ are odd.
3. For $0 \le r < 2^j$ and all $k$, $\binom{2^j + r}{k} \equiv \binom{r}{k} + \binom{r}{k - 2^j} \pmod{2}$.
:::

::: proof
Part 1 is @prop:bin-prime-row with $p = 2$: the polynomial $(1 + x)^{2^j}$ is congruent to $1 + x^{2^j}$, so its middle coefficients are even.

For part 2, Pascal's rule gives $\binom{2^j}{k} = \binom{2^j - 1}{k - 1} + \binom{2^j - 1}{k}$. For $0 < k < 2^j$ the left side is even by part 1, so the two entries $\binom{2^j - 1}{k-1}$ and $\binom{2^j - 1}{k}$ are both odd or both even. So all entries of row $2^j - 1$ have the same parity as the first one, which is 1.

For part 3, write $(1 + x)^{2^j + r} = (1 + x)^{2^j}(1 + x)^r$. By part 1 this is congruent modulo 2 to
$$ (1 + x^{2^j})(1 + x)^r = \sum_k \binom{r}{k} x^k + \sum_k \binom{r}{k} x^{k + 2^j} . $$
The coefficient of $x^k$ on the right is $\binom{r}{k} + \binom{r}{k - 2^j}$, and on the left it is $\binom{2^j + r}{k}$.
:::

::: lean prop:pascal-mod-2
:::

Part 3 is the pattern of @fig:sierpinski-pascal. Since $r < 2^j$, the term $\binom{r}{k}$ is 0 for $k > r$, and the term $\binom{r}{k - 2^j}$ is 0 for $k < 2^j$. So row $2^j + r$ is row $r$ at its left end, a copy of row $r$ at its right end, and even entries between. Rows $2^j$ to $2^{j+1} - 1$ thus repeat the top $2^j$ rows twice, side by side, around a triangle of even entries.

::: corollary cor:bin-odd-entries (Odd entries of a row)
Let $s(n)$ be the number of digits 1 in the binary form of $n$. Row $n$ of Pascal's triangle has exactly $2^{s(n)}$ odd entries.
:::

::: proof
By strong induction on $n$. Row 0 has one entry, 1, and $s(0) = 0$. For $n \ge 1$, let $2^j$ be the largest power of 2 with $2^j \le n$, and write $n = 2^j + r$ with $0 \le r < 2^j$. The binary form of $n$ is a digit 1 followed by the binary form of $r$, so $s(n) = s(r) + 1$. By part 3 of @prop:pascal-mod-2 and the remark after it, the odd entries of row $n$ are those of row $r$ and their copies, shifted by $2^j$, and the two sets do not overlap. So row $n$ has twice as many odd entries as row $r$, that is, $2 \cdot 2^{s(r)} = 2^{s(n)}$.
:::

::: lean cor:bin-odd-entries
:::

For example, $10 = 1010$ in binary, so row 10 has $2^2 = 4$ odd entries: $\binom{10}{0} = 1$, $\binom{10}{2} = 45$, $\binom{10}{8} = 45$ and $\binom{10}{10} = 1$.

## Lucas's theorem

The same idea works for every prime, and it gives each entry modulo $p$ from the digits of $n$ and $k$ in base $p$.

::: theorem thm:lucas (Lucas's theorem)
Let $p$ be a prime, and write $n$ and $k$ in base $p$:
$$ n = n_0 + n_1 p + \dots + n_r p^r , \qquad k = k_0 + k_1 p + \dots + k_r p^r , $$
with all digits $n_i, k_i$ in $\{0, 1, \dots, p - 1\}$. Then
$$ \binom{n}{k} \equiv \binom{n_0}{k_0} \binom{n_1}{k_1} \cdots \binom{n_r}{k_r} \pmod{p} . $$
:::

::: lean thm:lucas
:::

We prove the theorem in @exr:bin-lucas, from @prop:bin-prime-row, as we proved part 3 of @prop:pascal-mod-2. A factor $\binom{n_i}{k_i}$ is 0 when $k_i > n_i$. So $p$ divides $\binom{n}{k}$ exactly when some digit of $k$ is larger than the digit of $n$ at the same place. For $p = 2$ the digits are 0 and 1, and each factor is 1 unless $k_i = 1$ and $n_i = 0$. So $\binom{n}{k}$ is odd exactly when the digits 1 of $k$ sit at places where $n$ has a digit 1, and there are $2^{s(n)}$ such $k$; this is @cor:bin-odd-entries again.

::: example ex:bin-lucas (Two entries modulo 3 and 5)
In base 3, $10 = 101_3$ and $4 = 011_3$. The middle digit of 4 is 1 and that of 10 is 0, so 3 divides $\binom{10}{4}$; indeed $\binom{10}{4} = 210 = 3 \cdot 70$. In base 5, $47 = 142_5$ and $12 = 022_5$, so
$$ \binom{47}{12} \equiv \binom{1}{0}\binom{4}{2}\binom{2}{2} = 6 \equiv 1 \pmod{5} , $$
with no need to compute $\binom{47}{12} = 52\,251\,400\,851$.
:::

A program applies the theorem digit by digit. It needs the small coefficients $\binom{a}{b}$ modulo $p$ for $a, b < p$, which it takes from the first $p$ rows of the triangle modulo $p$:

```go file=examples/D1/binomial/binomial.go region=lucas
small := PascalMod(p-1, p) // C(a, b) mod p for digits a, b < p
r := 1
for n > 0 || k > 0 {
    a, b := n%p, k%p
    if b > a {
        return 0 // a digit of k exceeds the digit of n
    }
    r = r * small[a][b] % p
    n, k = n/p, k/p
}
return r
```

The loop runs once for each digit of $n$ in base $p$, so it takes about $\log_p n$ steps, while the triangle needs about $n^2/2$ additions to reach row $n$. The tests compare the two for $p = 2, 3, 5, 7$ and all rows up to 80, and check @cor:bin-odd-entries for all rows up to 255. The package also draws the triangle modulo $p$ as text, the program of @exr:bin-pascal-image.

::: check chk:bin-mod-p
1. Is $\binom{100}{37}$ odd or even? ($100 = 1100100$ and $37 = 100101$ in binary.)
2. How many odd entries has row 31? Row 32?
3. Use Lucas's theorem to find $\binom{14}{5}$ modulo 3.
:::
