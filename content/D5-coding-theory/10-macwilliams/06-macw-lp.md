---
title: The linear programming bound
---

How large can a code of length $n$ with minimum distance $d$ be? The code need not be linear, so we count pairs of codewords.

::: definition def:macw-distance-distribution (Distance distribution)
Let $C$ be a nonempty set of words of length $n$ over an alphabet with $q \ge 2$ letters. Its distance distribution is $(A_0, \dots, A_n)$, where $A_i$ is $1/|C|$ times the number of pairs $(u, u') \in C \times C$ with $d(u, u') = i$.
:::

::: lean def:macw-distance-distribution
:::

Again $A_0 = 1$ and $\sum_i A_i = |C|$. The $A_i$ are averages, so they need not be integers. For a linear code $d(u, u') = \operatorname{wt}(u - u')$, and each codeword is a difference in $|C|$ ways. So the distance distribution is the weight distribution. A nonlinear code has no dual code, but the transform still makes sense.

::: proposition prop:macw-lp-nonnegative (The transform is nonnegative)
Let $(A_i)$ be the distance distribution of a nonempty code of length $n$ over $q$ letters. Then $\sum_{i=0}^{n} A_i K_k(i) \ge 0$ for $0 \le k \le n$.
:::

::: proof
Name the letters $0, 1, \dots, q - 1$, and compute with them modulo $q$. The distances do not change, and $q$ need not be a prime power. Let $\omega = e^{2\pi i/q}$. For $a \not\equiv 0$ the geometric sum $\sum_{b=0}^{q-1} \omega^{ab}$ is 0. The proof of @eq:macw-word-transform used nothing else, so $\sum_{\operatorname{wt}(v) = k} \omega^{u \cdot v} = K_k(\operatorname{wt}(u))$. So
$$ |C| \sum_{i} A_i K_k(i) = \sum_{u, u' \in C} \; \sum_{\operatorname{wt}(v) = k} \omega^{(u - u') \cdot v} = \sum_{\operatorname{wt}(v) = k} \Bigl| \sum_{u \in C} \omega^{u \cdot v} \Bigr|^2 \ge 0 . $$ {#eq:macw-square}
:::

::: lean prop:macw-lp-nonnegative
:::

So the unknown numbers $A_d, \dots, A_n$ satisfy linear inequalities. A linear program maximizes a linear function, here their sum, under linear inequalities.

::: theorem thm:macw-lp (Delsarte's linear programming bound) {lean="none: rests on prop:macw-orthogonality"}
Let $q \ge 2$ and $1 \le d \le n$.

1. $A_q(n, d)$ is at most the largest value of $1 + x_d + \dots + x_n$ over all real numbers $x_i \ge 0$ with
$$ K_k(0) + \sum_{i=d}^{n} x_i K_k(i) \ge 0 \qquad (1 \le k \le n) . $$ {#eq:macw-lp}
2. Let $\beta = 1 + \beta_1 K_1 + \dots + \beta_n K_n$ with all $\beta_k \ge 0$, and suppose that $\beta(i) \le 0$ for $i = d, \dots, n$. Then $A_q(n, d) \le \beta(0)$.
3. If $q = 2$ and $d$ is even, then in both parts the even $i$ are enough.

The number in part 1 is the **linear programming bound**.
:::

::: proof
1. Let $C$ be a code with $A_q(n, d)$ words and distances at least $d$. Its numbers $x_i = A_i$ satisfy the inequalities by @prop:macw-lp-nonnegative, and $1 + \sum x_i = |C|$. A largest value exists: by @eq:macw-generating at $z = 1$ the sum of all $K_k(i)$ over $k$ is 0 for $i \ge 1$ and $q^n$ for $i = 0$. So the inequalities add up to $q^n - (1 + \sum x_i) \ge 0$. The set of solutions is closed and bounded, and it contains $x = 0$.

2. For the same code,
$$ |C| = \sum_i A_i K_0(i) \le \sum_i A_i \beta(i) = \beta(0) + \sum_{i=d}^{n} A_i \beta(i) \le \beta(0) . $$ {#eq:macw-dual-certificate}

3. By @lem:cbd-change-length we have $A_2(n, d) = A_2(n - 1, d - 1)$. Add a parity bit to each word of a largest code of length $n - 1$. The new code has $A_2(n, d)$ words of even weight, so all its distances are even, and they are at least $d$. Use this code in both proofs.
:::

The polynomial $\beta$ is a certificate. A program may find it in any way, and a second program checks the signs.

::: example ex:macw-plotkin (The Plotkin bound)
Let $qd > (q - 1)n$, and take $\beta = 1 + K_1/(qd - (q - 1)n)$. Since $K_1(i) = (q - 1)n - qi$ decreases, $\beta(i) \le \beta(d) = 0$ for $i \ge d$. With $\theta = 1 - 1/q$ the bound is $\beta(0) = d/(d - \theta n)$. This is @thm:cbd-plotkin again.
:::

::: algorithm alg:macw-lp (The linear programming bound)
1. input: $n$, $q$ and the list of the allowed distances
2. write the inequalities @eq:macw-lp with one new variable for each $k$ that measures the difference of the two sides, and start at $x = 0$
3. while some variable that is 0 would increase the sum: take the first one, increase it until another variable becomes 0, and solve the equations for the new set of nonzero variables
4. output: the value, and the numbers $\beta_k$ from the last form of the sum
:::

This is the simplex method in exact fractions. To take the first variable, also when several become 0, is Bland's rule, which prevents an endless loop. The next listing checks the certificate, with `y[k]` for $\beta_k$ and `at(i)` for $\beta(i)$.

```go file=examples/D5/weights/weights.go region=certify
at := func(i int) *big.Rat {
    s := new(big.Rat)
    for k, c := range y {
        s.Add(s, new(big.Rat).Mul(c, new(big.Rat).SetInt(table[k][i])))
    }
    return s
}
ok = y[0].Cmp(big.NewRat(1, 1)) == 0
for _, c := range y {
    ok = ok && c.Sign() >= 0
}
for _, i := range dist {
    ok = ok && at(i).Sign() <= 0
}
```

The table shows some values for $q = 2$, with the best known upper bounds from the table of A. E. Brouwer [@brouwer2026].

| $(n, d)$ | $(8, 4)$ | $(9, 4)$ | $(13, 6)$ | $(17, 8)$ | $(20, 8)$ | $(24, 8)$ |
|:--|:--|:--|:--|:--|:--|:--|
| linear program | $16$ | $25.6$ | $40$ | $50.7$ | $290.6$ | $4096$ |
| best upper bound | $16$ | $20$ | $32$ | $36$ | $256$ | $4096$ |

For $(24, 8)$ the bound is the size of $\mathcal{G}_{24}$, so no code of length 24 with $d = 8$ is larger, linear or not. For $(9, 4)$ the program gives 25, and the proof of the value 20 in @fig:cbd-opening needs more [@best1978].

## Long codes

A choice of $\beta$ for every $n$ gives a curve. R. J. McEliece and his coauthors found two for $q = 2$. The first is @prop:cbd-mrrw, and the second is at least as good.

::: proposition prop:macw-mrrw (The second bound of McEliece, Rodemich, Rumsey and Welch, stated) {lean="none: the second linear programming bound of McEliece, Rodemich, Rumsey and Welch is not in Mathlib; the book gives no proof"}
Let $g(s) = h\bigl( \frac{1}{2} (1 - \sqrt{1 - s}) \bigr)$ for $0 \le s \le 1$, with the binary entropy function $h$. For $0 < \delta < 1/2$,
$$ \alpha_2(\delta) \le \min_{0 \le u \le 1 - 2\delta} \bigl( 1 + g(u^2) - g(u^2 + 2\delta u + 2\delta) \bigr) . $$ {#eq:macw-mrrw}
:::

At $u = 1 - 2\delta$ the bracket is the right side of @eq:cbd-mrrw, and at $u = 0$ it is the Elias-Bassalygo bound. So the new curve is below both. By our computation it differs from @eq:cbd-mrrw only for $\delta < 0.273$ (@fig:macw-lp). At $\delta = 0.1$ it gives $0.693$, where the Elias-Bassalygo bound is $0.702$. In August 2026 both bounds were improved by a small amount [@barg2026].

::: figure fig:macw-lp {fig=d5-macw-lp width=1}
Left: four bounds for long binary codes from Chapter 4, with the second bound of @prop:macw-mrrw. Right: the difference to the Elias-Bassalygo curve, where a negative value is a better bound.
:::

::: check chk:macw-lp
1. Compute the distance distribution of the code $\{000, 001, 011\}$.
2. Let $d$ be even, $q = 2$ and $n < 2d$. Which $\beta$ proves $A_2(n, d) \le 2d/(2d - n)$?
3. A program returns $\beta_1, \dots, \beta_n$ with one of them equal to $-10^{-12}$. What does this prove?
:::
