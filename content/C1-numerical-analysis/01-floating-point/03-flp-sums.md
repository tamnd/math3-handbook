---
title: Sums and products
---

Add $1$ and then a thousand copies of $u = 2^{-53}$ in double precision, from left to right. Each partial sum $1 + u$ is a tie, and it goes to $1$, so every term is lost and the computed sum is $1$. In the other order the sum $1000u$ of the small terms is exact, and the last addition gives $1.000000000000111$, the double nearest to $1 + 1000u$. The order matters, and this section finds out how much.

## Recursive summation

The plain loop adds the terms one at a time to a running sum. This is recursive summation.

```go file=examples/C1/floating/floating.go region=sum-recursive
s := 0.0
for _, xi := range x {
    s += xi // one rounding error at each step
}
return s
```

Let $s_k = x_1 + \dots + x_k$ be the exact partial sums and $\hat{s}_k$ the computed ones, with $\hat{s}_1 = x_1$. By @eq:flp-model each step is
$$ \hat{s}_k = (\hat{s}_{k - 1} + x_k)(1 + \delta_k) , \qquad \lvert \delta_k \rvert \le u , \quad k = 2, \dots, n . $$ {#eq:flp-sum-step}

::: theorem thm:flp-recursive-sum (Error of recursive summation)
Let $x_1, \dots, x_n$ be numbers of $F$ with $nu < 1$, and let $\hat{s}$ be their sum computed from left to right under the standard model. Then
$$ \hat{s} = \sum_{i = 1}^{n} x_i (1 + \theta_i) , \qquad \lvert \theta_1 \rvert \le \gamma_{n - 1} , \quad \lvert \theta_i \rvert \le \gamma_{n - i + 1} \ (i \ge 2) , $$ {#eq:flp-sum-backward}
and so
$$ \lvert \hat{s} - s \rvert \le \gamma_{n - 1} \sum_{i = 1}^{n} \lvert x_i \rvert . $$ {#eq:flp-sum-forward}
:::

::: proof
Unroll @eq:flp-sum-step. The term $x_1$ enters at $\hat{s}_1$ and is multiplied by $1 + \delta_k$ at each of the steps $k = 2, \dots, n$, so by $n - 1$ factors. The term $x_i$ with $i \ge 2$ enters at step $i$ and is multiplied by $1 + \delta_k$ for $k = i, \dots, n$, so by $n - i + 1$ factors. So
$$ \hat{s} = x_1 \prod_{k = 2}^{n} (1 + \delta_k) + \sum_{i = 2}^{n} x_i \prod_{k = i}^{n} (1 + \delta_k) . $$
By @lem:nla-gamma a product of $m$ such factors is $1 + \theta$ with $\lvert \theta \rvert \le \gamma_m$, which gives @eq:flp-sum-backward. Then $\hat{s} - s = \sum_i x_i \theta_i$, and each $\lvert \theta_i \rvert \le \gamma_{n - 1}$ because $\gamma_m$ grows with $m$. The triangle inequality gives @eq:flp-sum-forward.
:::

::: lean thm:flp-recursive-sum
:::

So the computed sum is the exact sum of terms changed by relative amounts of at most $\gamma_{n - 1} \approx (n - 1) u$, a small backward error in the words of @sec:flp-stability. The bound @eq:flp-sum-forward is relative to $\sum \lvert x_i \rvert$, not to $\lvert s \rvert$. For terms of one sign the two are equal; if the terms cancel, the relative error can be large.

The second form of the model, $\hat{s}_k (1 + \eta_k) = \hat{s}_{k - 1} + x_k$, shows the effect of the order. Sum $\hat{s}_k = \hat{s}_{k - 1} + x_k - \eta_k \hat{s}_k$ over $k = 2, \dots, n$:
$$ \lvert \hat{s} - s \rvert = \Bigl\lvert \sum_{k = 2}^{n} \eta_k \hat{s}_k \Bigr\rvert \le u \sum_{k = 2}^{n} \lvert \hat{s}_k \rvert . $$ {#eq:flp-sum-partial}
Small partial sums give a small error, so terms of one sign are best added in increasing order of size.

## Pairwise summation

In recursive summation the first terms pass through almost $n$ roundings. Pairwise summation adds the terms in pairs, then the sums of the pairs in pairs, like the rounds of a tournament.

::: proposition prop:flp-pairwise (Error of pairwise summation) {lean="none: the proof is long: an induction on the two halves of the sum in the standard model of this library"}
Let $n \le 2^{r}$, and let $\hat{s}$ be the sum of $x_1, \dots, x_n$ computed by splitting the terms into two halves, summing each half in the same way, and adding the two results. If $ru < 1$, then
$$ \hat{s} = \sum_{i = 1}^{n} x_i (1 + \theta_i) , \quad \lvert \theta_i \rvert \le \gamma_r , \qquad \lvert \hat{s} - s \rvert \le \gamma_{r} \sum_{i = 1}^{n} \lvert x_i \rvert . $$ {#eq:flp-pairwise}
:::

::: proof
By induction on $r$, each $x_i$ reaches $\hat{s}$ multiplied by at most $r$ factors $1 + \delta$. For $r = 0$ there is no rounding. For $r \ge 1$ each half has at most $2^{r - 1}$ terms, so its terms carry at most $r - 1$ factors, and the final addition adds one. Then @lem:nla-gamma and the triangle inequality give @eq:flp-pairwise.
:::

So pairwise summation replaces $\gamma_{n - 1}$ by $\gamma_{\lceil \log_2 n \rceil}$, for the same $n - 1$ additions. The Go function adds blocks of at most 8 terms from left to right, to save calls. Each term then passes through at most 7 roundings in its block and $\lceil \log_2 n \rceil - 3$ above it, so the bound is $\gamma_{\lceil \log_2 n \rceil + 4}$.

```go file=examples/C1/floating/floating.go region=sum-pairwise
if len(x) <= 8 { // a short block: add from left to right
    s := 0.0
    for _, xi := range x {
        s += xi
    }
    return s
}
m := len(x) / 2
return SumPairwise(x[:m]) + SumPairwise(x[m:])
```

## Compensated summation

The rounding error of one addition can be computed exactly. An algorithm of W. Kahan uses this [@kahan1965].

::: lemma lem:flp-two-sum (The error of a sum is in the system) {lean="none: this library has no rounding to nearest in a binary system yet, and the standard model alone does not give the statement"}
Let $a$ and $b$ be numbers of a system $F$ with $\beta = 2$, and let $\operatorname{fl}(a + b)$ not overflow. Then the error $e = a + b - \operatorname{fl}(a + b)$ is in $F$, and $\lvert e \rvert \le \min(\lvert a \rvert, \lvert b \rvert)$.
:::

::: proof
Let $s = \operatorname{fl}(a + b)$. Since $a$ is in $F$, $\lvert e \rvert \le \lvert a + b - a \rvert = \lvert b \rvert$, and likewise $\lvert e \rvert \le \lvert a \rvert$. Let $0 < \lvert b \rvert \le \lvert a \rvert$ and let $k$ be the exponent of $b$. Then $a$, $b$ and $s$ are integer multiples of $2^{k - p + 1}$, since the gap only grows with the exponent, and so is $e$. With $\lvert e \rvert \le \lvert b \rvert < 2^{k + 1}$ this gives $e = m 2^{k - p + 1}$ with $\lvert m \rvert < 2^{p}$, so $e$ is in $F$.
:::

Kahan's method keeps a correction $c$, the part of the sum that the last rounding lost, and subtracts it from the next term. This is **compensated summation**, also called Kahan summation.

::: algorithm alg:flp-kahan (Compensated summation)
1. $s \leftarrow 0$, $c \leftarrow 0$
2. for $i = 1, \dots, n$
3. | $y \leftarrow x_i - c$
4. | $t \leftarrow s + y$
5. | $c \leftarrow (t - s) - y$
6. | $s \leftarrow t$
7. return $s$
:::

In exact arithmetic $c = 0$. In floating point, $t - s$ is the part of $y$ that went into the sum, and $(t - s) - y$ is minus the part that was lost.

```go file=examples/C1/floating/floating.go region=sum-kahan
s, c := 0.0, 0.0 // the sum and the correction
for _, xi := range x {
    y := xi - c     // the term with the lost part of the last step
    t := s + y      // the new sum, rounded
    c = (t - s) - y // what the rounding added; minus the lost part
    s = t
}
return s
```

By a result of T. Dekker [@knuth1997, Section 4.2.2; @muller2018, Chapter 4], if $\lvert s \rvert \ge \lvert y \rvert$ then lines 4 and 5 give $c = t - (s + y)$ exactly: the error of line 4, which is in $F$ by @lem:flp-two-sum.

::: theorem thm:flp-kahan (Error of compensated summation) {lean="none: this library has no rounding to nearest in a binary system yet, and the proof of the bound is long"}
Let $\hat{s}$ be the sum of $x_1, \dots, x_n$ computed by @alg:flp-kahan in binary arithmetic with rounding to nearest. Then
$$ \lvert \hat{s} - s \rvert \le \bigl( 2u + O(nu^2) \bigr) \sum_{i = 1}^{n} \lvert x_i \rvert . $$ {#eq:flp-kahan}
:::

The full proof is a long case analysis [@goldberg1991, Theorem 8; @higham2002, Section 4.3]. We prove the first order term in the main case, where line 5 is exact.

::: proof
Let $s_i$, $c_i$, $y_i$ and $t_i = s_i$ be the values after step $i$, with $s_0 = c_0 = 0$, and suppose that line 5 is exact, so $c_i = t_i - s_{i - 1} - y_i$. Line 3 gives $y_i = (x_i - c_{i - 1})(1 + \eta_i)$ with $\lvert \eta_i \rvert \le u$. Put $S_i = s_i - c_i$. Then
$$ S_i = s_{i - 1} + y_i = S_{i - 1} + c_{i - 1} + (x_i - c_{i - 1})(1 + \eta_i) = S_{i - 1} + x_i + \eta_i (x_i - c_{i - 1}) . $$
Sum over $i$ with $S_0 = 0$: $S_n = s + \sum_i \eta_i (x_i - c_{i - 1})$. The answer is $\hat{s} = s_n = S_n + c_n$, so
$$ \lvert \hat{s} - s \rvert \le \lvert c_n \rvert + u \sum_{i = 1}^{n} \lvert x_i \rvert + u \sum_{i = 1}^{n} \lvert c_{i - 1} \rvert . $$
Each $c_i$ is a rounding error of line 4, so $\lvert c_i \rvert \le u \lvert s_i \rvert \le u (1 + O(nu)) \sum_k \lvert x_k \rvert$. This gives @eq:flp-kahan.
:::

The constant $2u$ does not depend on $n$ while $nu$ is small, at the cost of four operations per term in place of one. On the terms of the opening the Go example prints the recursive, pairwise and compensated sums:

```text
1 1.0000000000001106 1.000000000000111
```

@fig:flp-summation compares the three methods on random terms in single precision.

::: figure fig:flp-summation {fig=c1-flp-summation width=0.9}
The relative error of the sum of $n$ random terms from $[0, 1]$ in single precision, $u = 2^{-24}$, on scales of powers of ten. Recursive summation (dots) grows roughly like $\sqrt{n} \, u$, far below its bound $(n - 1) u$ (upper dashed line). Pairwise summation stays near $u$. Compensated summation is at or below $u$ (lower dashed line) for every $n$.
:::

The bound assumes that every rounding error has the largest size and the same sign. Random errors partly cancel, so their sum grows like $\sqrt{n} \, u$ [@higham2002, Section 2.8]. This is a rule of thumb, not a theorem.

## Products and quotients

A product of $n$ numbers, in any order, is $x_1 \cdots x_n (1 + \theta)$ with $\lvert \theta \rvert \le \gamma_{n - 1}$, since each multiplication or division adds one factor $1 + \delta$ (@exr:flp-product). So chains of products and quotients keep a small relative error. Only sums of numbers with different signs can lose it, the subject of the next section.

::: pitfall pit:flp-reassociate
Do not let a compiler reorder a floating point sum. In exact arithmetic $(t - s) - y = 0$ in @alg:flp-kahan, and a compiler that uses this removes the correction. Go never reorders additions, but some C compilers do with options for fast arithmetic.
:::

::: check chk:flp-sums
1. Find the bound @eq:flp-sum-forward for $n = 10^{6}$ in double precision.
2. In which order should the terms $1, 2^{-60}, 2^{-60}, \ldots$ be added, and why?
3. Run @alg:flp-kahan by hand on $1, u, u$ in double precision. What are $c$ and $s$ after each step?
:::
