---
title: Longest increasing subsequences
---

Let $\sigma$ be a uniform random permutation of $[n]$, and let $L_n$ be the length of a [[longest-increasing-subsequence|longest increasing subsequence]] of $\sigma(1), \dots, \sigma(n)$. This section shows that $L_n$ has the size $\sqrt{n}$ and that it lies, with high probability, in a window of the size $n^{1/4}$ around its median. @fig:expo-lis shows one sample.

::: figure fig:expo-lis {fig=d4-expo-lis width=1}
The 50 points $(i, \sigma(i))$ of a random permutation $\sigma$ of $[50]$ (seed 13). A rising path joins 12 of them, a longest increasing subsequence. For comparison, $2\sqrt{50} \approx 14.14$.
:::

## Patience sorting

D1 computes $L_n$ by patience sorting (@alg:patience-sorting, @prop:patience-sorting): the number of piles at the end is the length of a longest increasing subsequence. A binary search finds the pile for each value, so the run time is $O(n \log n)$.

::: algorithm alg:expo-patience (Patience sorting with binary search)
**Input:** a list $a_1, \dots, a_n$ of reals. **Output:** the length of a longest strictly increasing subsequence.

1. Start with an empty list $T$ of pile tops.
2. For $i = 1, \dots, n$, find by binary search the first position $j$ with $T_j \ge a_i$.
3. If there is no such $j$, append $a_i$ to $T$. Otherwise set $T_j = a_i$.
4. Return the length of $T$.
:::

```go file=examples/D4/lis/lis.go region=patience
// Length gives the length of a longest strictly increasing subsequence of a. It deals the values onto piles from
// left to right: a value goes onto the leftmost pile whose top is at least the value, or starts a new pile on the
// right. The tops increase from left to right, and the number of piles is the answer.
func Length(a []float64) int {
    var tops []float64
    for _, x := range a {
        i := sort.SearchFloat64s(tops, x) // the first pile whose top is >= x
        if i == len(tops) {
            tops = append(tops, x)
        } else {
            tops[i] = x
        }
    }
    return len(tops)
}
```

`TestKnown` checks the identity order, the reversed order, the empty list and a list with ties, and `TestAgainstQuadratic` compares `Length` with the quadratic dynamic program on 200 random lists (seed 1). `TestOneValue` checks in 100 random cases (seed 2) that a change of one of 500 values changes the length by at most 1.

## The size of the mean

Let $D_n$ be the length of a longest decreasing subsequence of $\sigma$. By the Erdős-Szekeres theorem (D1, @thm:erdos-szekeres), a sequence of $n$ distinct reals with $L_n \le r$ and $D_n \le s$ has $n \le rs$. With $r = L_n$ and $s = D_n$ this gives $L_n D_n \ge n$ for every permutation.

::: proposition prop:expo-lis-size (The size of $L_n$) {lean="none: random permutations and increasing subsequences; the proof is long"}
Let $n \ge 1$.

1. $\mathbb{E} L_n \ge \sqrt{n}$.
2. For each integer $k \ge 1$, $\mathbb{P}(L_n \ge k) \le n^k/(k!)^2 \le (e^2 n/k^2)^k$.
3. If $m_n$ is the least integer with $\mathbb{P}(L_n \le m_n) \ge 1/2$, then $m_n$ is a median of $L_n$, and $m_n \le 3\sqrt{n}$.
:::

::: proof
1. The reversed list $\sigma(n), \dots, \sigma(1)$ is also a uniform random permutation, and its longest increasing subsequences are the longest decreasing subsequences of $\sigma$. So $D_n$ has the same law as $L_n$. By the inequality of the arithmetic and geometric means, $\mathbb{E} L_n = \mathbb{E}[(L_n + D_n)/2] \ge \mathbb{E} \sqrt{L_n D_n} \ge \sqrt{n}$.
2. For a set $S \subseteq [n]$ of $k$ positions, the values of $\sigma$ on $S$ are in a uniform random order, so they increase with probability $1/k!$. There are $\binom{n}{k} \le n^k/k!$ such sets, and the union bound (P1, @thm:union-bound) gives the first inequality. The second follows from $k! \ge (k/e)^k$, which holds since $e^k \ge k^k/k!$ is one term of the series for $e^k$.
3. An integer valued variable has the integer median $m_n$, as in @sec:expo-talagrand. Let $k = \lfloor 3\sqrt{n} \rfloor + 1$, so that $k > 3\sqrt{n}$ and $k \ge 4$. By part 2, $\mathbb{P}(L_n \ge k) \le (e^2/9)^k \le (e^2/9)^4 \approx 0.4545 < 1/2$. So $\mathbb{P}(L_n \le k - 1) > 1/2$, and $m_n \le k - 1 \le 3\sqrt{n}$.
:::

Vershik and Kerov [@vershik1977] and Logan and Shepp [@logan1977] proved that $\mathbb{E} L_n/\sqrt{n} \to 2$. We do not prove this, and the results below use only @prop:expo-lis-size.

## A window of the size $n^{1/4}$

The bounded differences inequality applies to $L_n$. Let $U_1, \dots, U_n$ be independent and uniform on $[0, 1]$. Their values are distinct with probability 1, and their ranks form a uniform random permutation, so the length of a longest increasing subsequence of $U_1, \dots, U_n$ has the law of $L_n$. A change of one $U_i$ changes this length by at most 1. The space of the $U_i$ is not finite, but the general form [@mcdiarmid1989], or the discretization in the proof of @thm:expo-lis, gives $\mathbb{P}(|L_n - \mathbb{E} L_n| \ge u) \le 2 e^{-2u^2/n}$. This is small only for $u$ of the size $\sqrt{n}$, the size of $L_n$ itself. Talagrand's inequality does better, because $L_n$ is certifiable.

::: theorem thm:expo-lis (Concentration of the longest increasing subsequence) {lean="none: rests on thm:expo-certifiable"}
Let $n \ge 1$, let $m_n$ be the median of @prop:expo-lis-size, and let $0 < s \le n^{1/4}$. Then
$$ \mathbb{P}\big( |L_n - m_n| \ge s n^{1/4} \big) \le 4 e^{-s^2/16} . $$ {#eq:expo-lis}
:::

::: proof
First we prove that for each integer $b \ge 1$ and each $t > 0$,
$$ \mathbb{P}\big( L_n \le b - t\sqrt{b} \big) \, \mathbb{P}(L_n \ge b) \le e^{-t^2/4} . $$ {#eq:expo-lis-product}
The space of the $U_i$ is not finite, so we use a finite one. Let $K \ge 2$, let $\xi_i = \lceil K U_i \rceil$, and let $f_K(\xi)$ be the length of a longest strictly increasing subsequence of $\xi_1, \dots, \xi_n$. The $\xi_i$ are independent and uniform on $[K]$. The function $f_K$ is certifiable: if $f_K(y) \ge s$, the $s$ positions of a strictly increasing subsequence of length $s$ certify it. A change of one coordinate changes $f_K$ by at most 1. So @thm:expo-certifiable gives @eq:expo-lis-product for $f_K(\xi)$ in place of $L_n$. If the $\xi_i$ are distinct, they are in the same order as the $U_i$, and $f_K(\xi)$ equals the length for the $U_i$. Two given $\xi_i$ are equal with probability $1/K$, so the union bound shows that the two lengths differ with probability at most $\binom{n}{2}/K$. Each probability in @eq:expo-lis-product for $f_K(\xi)$ thus differs from the one for $L_n$ by at most $\binom{n}{2}/K$. Let $K \to \infty$.

Let $u = s n^{1/4}$ and $m = m_n$, and note that $m \ge 1$ since $L_n \ge 1$. For the lower tail, take $b = m$ and $t = u/\sqrt{m}$ in @eq:expo-lis-product, and divide by $\mathbb{P}(L_n \ge m) \ge 1/2$. Since $m \le 3\sqrt{n}$,
$$ \mathbb{P}(L_n \le m - u) \le 2 e^{-u^2/(4m)} \le 2 e^{-u^2/(12\sqrt{n})} = 2 e^{-s^2/12} . $$
For the upper tail, let $b = \lceil m + u \rceil$ and $t = (b - m)/\sqrt{b}$, so that $b - t\sqrt{b} = m$. Then $\mathbb{P}(L_n \le b - t\sqrt{b}) = \mathbb{P}(L_n \le m) \ge 1/2$, and @eq:expo-lis-product gives $\mathbb{P}(L_n \ge b) \le 2 e^{-(b - m)^2/(4b)}$. The map $y \mapsto (y - m)^2/y$ increases for $y \ge m$, and $b \ge m + u$, so $(b - m)^2/b \ge u^2/(m + u)$. Since $s \le n^{1/4}$, we have $u \le \sqrt{n}$ and $m + u \le 4\sqrt{n}$. As $L_n$ is an integer, $\mathbb{P}(L_n \ge m + u) = \mathbb{P}(L_n \ge b)$, so
$$ \mathbb{P}(L_n \ge m + u) \le 2 e^{-u^2/(16\sqrt{n})} = 2 e^{-s^2/16} . $$
The sum of the two tails is at most $4 e^{-s^2/16}$.
:::

For $n = 10^4$ we have $n^{1/4} = 10$. The choice $s = 4\sqrt{\ln 40} \approx 7.683$ makes the bound of @eq:expo-lis equal to $4/40 = 0.1$, so $L_n$ lies within $76.83$ of its median with probability at least $0.9$. @fig:expo-lis-law shows this window around the sample median of 500 samples, and @fig:expo-tails compares the two tail bounds with the samples.

::: figure fig:expo-lis-law {fig=d4-expo-lis-law width=1}
The length of a longest increasing subsequence of 500 random lists of $10^4$ values (seed 12). The lengths run from 181 to 205, with sample median 192, sample mean 192.316 and sample standard deviation 4.37. A dashed line marks $2\sqrt{n} = 200$. The bracket is the window from 115.17 to 268.83 around the sample median, outside which @thm:expo-lis allows probability at most 0.1.
:::

::: figure fig:expo-tails {fig=d4-expo-tails width=1}
Tail bounds for $L_n$ with $n = 10^4$. The bounded differences bound $2\exp(-2u^2/10^4)$ is $0.2707$ at $u = 100$ and is below 1 only from $u = 58.9$. The bound $4\exp(-u^2/1600)$ of @thm:expo-lis is below 1 from $u = 47.1$ and is $0.0077$ at $u = 100$. The observed fraction of the 500 samples of @fig:expo-lis-law with $|L_n - 192| \ge u$ is $0.31$ at $u = 5$, $0.03$ at $u = 10$ and 0 from $u = 14$ (seed 12).
:::

The two bounds have different centers, the mean and the median, but both lie within a few units of 192 here. The samples show that the window $n^{1/4}$ is still too large: the sample standard deviation is $4.37$, close to $n^{1/6} \approx 4.64$. Baik, Deift and Johansson [@baikdeiftjohansson1999] proved that $(L_n - 2\sqrt{n})/n^{1/6}$ converges in law to the Tracy-Widom distribution of random matrix theory. Talagrand's inequality does not reach the exponent $1/6$.

::: check chk:expo-lis
1. Use part 2 of @prop:expo-lis-size to bound $\mathbb{P}(L_{100} \ge 40)$.
2. Why does the proof of @thm:expo-lis need the bound $m_n \le 3\sqrt{n}$?
3. For $n = 10^4$, which $s$ makes the bound of @eq:expo-lis equal to $0.01$, and what is the half width of the window?
:::
