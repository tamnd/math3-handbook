---
title: "What came after, and computing"
---

By @cor:fmr-finite the numbers $r_3(N)/N$ tend to $0$. In this section we look at the speed. First we build large sets without a progression of three terms.

::: example ex:fmr-base-three (Two digits in base 3)
Let $S$ be the set of the integers $x \ge 0$ that have only the digits $0$ and $1$ in base $3$. There are $2^n$ of them below $3^n$. No three of them form a progression (@exr:fmr-base-three). With $1 + S$ this gives $r_3(3^n) \ge 2^n$, that is, $r_3(N) \ge N^{\log 2 / \log 3} = N^{0.6309\ldots}$ for $N = 3^n$.

The set $S$ is also what we get if we go through $0, 1, 2, \dots$ and take each number that completes no progression with the numbers taken before. For let $x$ have a digit $2$. Put $0$ in place of each digit $2$ of $x$ to get $a$, and put $1$ in its place to get $b$. Then $a, b \in S$, $a < b < x$ and $a + x = 2b$.
:::

## Behrend's sets

The exponent $0.63$ is far from the best. A sphere contains no three different points on one line. Behrend used this in 1946 to find much larger sets [@behrend1946]. We write $\log$ for the natural logarithm.

::: proposition prop:fmr-behrend (Behrend)
For all $N \ge 1$
$$ r_3(N) \ge N e^{-4 \sqrt{\log N}} . $$ {#eq:fmr-behrend}
:::

::: proof
*A set from a sphere.* Let $d, n \ge 1$ and $b = 2d - 1$. For $v \in \{0, \dots, d-1\}^n$ let $\varphi(v) = v_1 + v_2 b + \dots + v_n b^{n-1}$. The $v_i$ are the digits of $\varphi(v)$ in base $b$ (for $d = 1$ there is only $v = 0$). So $\varphi$ is one-to-one with values in $[0, b^n)$. Suppose that $\varphi(u) + \varphi(w) = 2\varphi(v)$. The sums $u_i + w_i$ and $2v_i$ are at most $2d - 2 < b$, so there is no carry, and $u + w = 2v$.

Let $u$, $v$ and $w$ also be on one sphere around $0$, with the square $R$ of the radius. Then
$$ \lvert u - w \rvert^2 = 2\lvert u \rvert^2 + 2\lvert w \rvert^2 - \lvert u + w \rvert^2 = 4R - 4R = 0 , $$ {#eq:fmr-parallelogram}
so $u = w = v$. Hence the integers $\varphi(v)$ for the points $v$ of one sphere contain no progression of three terms.

*The best sphere.* The number $\lvert v \rvert^2$ is an integer from $0$ to $n(d-1)^2$. These are at most $n d^2$ values, and there are $d^n$ points $v$. So some sphere has at least $\frac{d^{n-2}}{n}$ points. We add $1$ to the integers $\varphi(v)$ and get
$$ r_3(N) \ge \frac{d^{n-2}}{n} \qquad \text{if } (2d-1)^n \le N . $$ {#eq:fmr-sphere-bound}

*The choice.* For $N \le 2$ we have $r_3(N) = N$. Let $N \ge 3$ and $s = \sqrt{\log N}$, so $s > 1$. Let $n = \lceil s \rceil \ge 2$, $x = N^{1/n}$ and $d = \lfloor \frac{x+1}{2} \rfloor$. Then $2d - 1 \le x$, so $(2d-1)^n \le N$. We have $d \ge \frac x3$: for $x < 3$ this holds since $d \ge 1$, and for $x \ge 3$ since $d > \frac{x-1}{2} \ge \frac x3$. So
$$ \frac{d^{n-2}}{n} \ge \frac{x^{n-2}}{3^{n-2} \, n} = \frac{N \cdot N^{-2/n}}{3^{n-2} \, n} . $$
Here $N^{2/n} = e^{2s^2/n} \le e^{2s}$, since $n \ge s$. Since $n < s + 1$ and $3 < e^{1.1}$, we have $3^{n-2} \le 3^{s-1} \le \frac13 e^{1.1 s}$. Also $n \le s + 1 \le 3(1 + 0.9s) \le 3 e^{0.9s}$. So $3^{n-2} \, n \le e^{2s}$. Together this gives $r_3(N) \ge N e^{-4s}$.
:::

For each $\varepsilon > 0$ the right side of @eq:fmr-behrend is larger than $N^{1-\varepsilon}$ for all large $N$. So no bound of the form $r_3(N) \le N^{1 - \varepsilon}$ can hold. @fig:fmr-behrend shows a small case.

::: figure fig:fmr-behrend {fig=n16-fmr-behrend width=0.95 panels=2}
Behrend's set for $d = 6$ and $n = 2$, in base $11$. Left: the digit pairs with the best circle, $\lvert v \rvert^2 = 25$. Right: the four integers $1 + v_1 + 11 v_2$, in rows of eleven numbers from $1$ to $121$. They are $6$, $38$, $48$ and $56$.
:::

::: algorithm alg:fmr-behrend (Behrend's set)
*Input:* $d, n \ge 1$. *Output:* a set in $\{1, \dots, (2d-1)^n\}$ with no progression of three terms.

1. For $j = 1, \dots, n$ count the points of $\{0, \dots, d-1\}^j$ for each value of $\lvert v \rvert^2$, from the counts for $j - 1$.
2. Choose the value $R$ with the largest count for $j = n$.
3. List all $v$ with $\lvert v \rvert^2 = R$ digit by digit. Give up a start as soon as the sum of its squares is larger than $R$. Return the numbers $1 + v_1 + v_2(2d-1) + \dots + v_n(2d-1)^{n-1}$.
:::

A program for this is in the folder `examples/N16/progressions`.

Let us take the best sphere over all $d \ge 2$ and $n$ with $(2d-1)^n \le N$, and compare it with the set $1 + S$ of @ex:fmr-base-three.

| $N$ | $10^2$ | $10^3$ | $10^4$ | $10^5$ | $10^6$ |
| --- | --- | --- | --- | --- | --- |
| Best sphere | $6$ | $20$ | $70$ | $252$ | $924$ |
| Two digits in base 3 | $24$ | $105$ | $512$ | $2048$ | $8192$ |

In all five cases the best sphere has $d = 2$. With $2n$ digits the count is $\binom{2n}{n}$. So the spheres lose here. The proposition is about large $N$. For $N = 10^{17}$ the best sphere with $d = 18$ and $n = 11$ has $86\,795\,786\,209$ points, and $1 + S$ has only $2^{36} = 68\,719\,476\,736$ elements up to $N$.

## The exact values

For small $N$ we find $r_3(N)$ by a search. If we take away $N$ from a set in $\{1, \dots, N\}$, we get a set in $\{1, \dots, N-1\}$. So $r_3(N)$ is $r_3(N-1)$ or $r_3(N-1) + 1$, and in the second case each largest set contains $N$.

::: algorithm alg:fmr-r3 (Largest sets with no progression)
*Input:* $M$. *Output:* $r_3(N)$ and one largest set for each $N \le M$.

1. Put $r_3(0) = 0$. Do Step 2 for $N = 1, \dots, M$.
2. Look for a set in $\{1, \dots, N\}$ with $r_3(N-1) + 1$ elements that contains $N$, by Step 3. If there is one, then $r_3(N) = r_3(N-1) + 1$. If not, then $r_3(N) = r_3(N-1)$, and the set for $N - 1$ is a largest one.
3. Add elements from high to low. When $x$ is added, forbid $2x - y$ for each element $y > x$. If $q$ elements are missing and only numbers up to $m$ are left, then stop this branch if $r_3(m) < q$.
:::

```go file=examples/N16/progressions/progressions.go region=r3
// R3 returns, for each N from 0 to max, the largest size r[N] of a subset
// of {1, ..., N} with no progression of three terms, and one such set as a
// mask with the bit x for the number x. It needs max <= 62.
func R3(max int) (r []int, set []uint64) {
    r, set = make([]int, max+1), make([]uint64, max+1)
    for n := 1; n <= max; n++ {
        r[n], set[n] = r[n-1], set[n-1]
        if s, ok := extend(r, 1<<n, 0, n, n-1, r[n-1]); ok {
            r[n], set[n] = r[n-1]+1, s
        }
    }
    return r, set
}

// extend looks for need more numbers from {1, ..., m} for the set s. The
// numbers of the mask bad would complete a progression, and low is the
// least number of s, for which bad is not yet updated.
func extend(r []int, s, bad uint64, low, m, need int) (uint64, bool) {
    for t := s; t != 0; t &= t - 1 {
        if x := 2*low - bits.TrailingZeros64(t); x > 0 {
            bad |= 1 << x
        }
    }
    if need == 0 {
        return s, true
    }
    for ; m > 0 && r[m] >= need; m-- {
        if bad>>m&1 == 1 {
            continue
        }
        if t, ok := extend(r, s|1<<m, bad, m, m-1, need-1); ok {
            return t, true
        }
    }
    return 0, false
}
```

The bound in Step 3 is correct, since the missing elements form a set in $\{1, \dots, m\}$ without a progression. So the search proves that the value is the maximum. It gives the values of @fig:fmr-opening. For example $r_3(9) = 5$, $r_3(14) = 8$, $r_3(20) = 9$ and $r_3(27) = 11$.

## Four later theorems

We state these theorems without proof. No proof in this volume uses them.

Szemerédi's own proof uses combinatorics. Gowers found a proof by Fourier analysis, with an explicit bound.

::: theorem thm:fmr-gowers (Gowers, stated)
Let $0 < \delta \le \frac12$ and $k \ge 1$, let $c = 2^{2^{k+9}}$, and let $\log_2 \log_2 N \ge \delta^{-c}$. Then each subset of $\{1, \dots, N\}$ with at least $\delta N$ elements contains a progression of $k$ terms [@gowers2001, Theorem 18.2].
:::

For three terms the bound of Kelley and Meka has the same form as the one of Behrend.

::: theorem thm:fmr-kelley-meka (Kelley and Meka, stated)
There are numbers $\beta > 0$ and $c > 0$ with $r_3(N) \le N \cdot 2^{-c (\log N)^{\beta}}$ for all large $N$ [@kelleymeka2023, Theorem 1.1].
:::

By @prop:fmr-behrend no $\beta > \frac12$ is possible. Host and Kra found the right factor in place of the Kronecker factor for each length. It is built from rotations on spaces $G/\Gamma$ with a nilpotent group $G$. They proved that the averages have a limit, where Furstenberg's theorem speaks only of a lower limit.

::: theorem thm:fmr-host-kra (Host and Kra, stated)
Let $T$ be an invertible map that keeps the probability measure $\mu$, and let $f_1, \dots, f_k$ be bounded measurable functions. Then the averages $\frac1N \sum_{n<N} \prod_{j \le k} f_j \circ T^{jn}$ converge in $L^2(\mu)$ [@hostkra2005].
:::

The primes have density $0$, so @thm:fmr-szemeredi says nothing about them. Green and Tao showed that for some sparse sets a positive relative density is enough. Then they found such a set that contains the primes with a positive relative density.

::: theorem thm:fmr-green-tao (Green and Tao, stated)
The set of the primes contains progressions of each length [@greentao2008].
:::

::: check chk:fmr-after
1. List the elements of $1 + S$ up to $30$. Compare the number of those up to $27$ with $r_3(27) = 11$.
2. Find Behrend's set for $d = 3$ and $n = 2$ by hand. Which spheres are the best?
3. Suppose that $r_3(N) \le N (\log N)^{-c}$ for some $c > 1$ and all large $N$. For large $N$ there are at least $\frac{N}{2 \log N}$ primes up to $N$. Find a progression of three primes.
:::
