---
title: The model of arithmetic
---

All the error bounds of this volume rest on one assumption about the hardware. It is the standard model of C1 (@def:flp-standard-model): for numbers $x$ and $y$ of a floating point system $F$ and an operation $\operatorname{op}$ among $+$, $-$, $\times$ and $/$,
$$ \operatorname{fl}(x \operatorname{op} y) = (x \operatorname{op} y)(1 + \delta) = \frac{x \operatorname{op} y}{1 + \eta} , \qquad \lvert \delta \rvert , \lvert \eta \rvert \le u , $$ {#eq:bks-model}
as long as the result neither overflows nor falls below the normal range. The [[unit-roundoff|unit roundoff]] $u$ is half the [[machine-epsilon|machine epsilon]] of A2 (@def:nla-machine-epsilon, @def:flp-unit-roundoff). The second form is often more convenient, as @sec:bks-precision shows.

## Four formats

A binary format with a significand of $p$ bits and the exponents $e_{\min}, \dots, e_{\max}$ of normal numbers has $u = 2^{-p}$. Its largest number is $(2 - 2^{1 - p}) 2^{e_{\max}}$ and its smallest positive normal number is $2^{e_{\min}}$. Below that lie the subnormal numbers, with the fixed gap $2^{e_{\min} - p + 1}$. @fig:bks-floats draws all the numbers of a toy format with $p = 3$.

::: figure fig:bks-floats {fig=c3-bks-floats width=0.95}
The nonnegative numbers of the binary format with $p = 3$, $e_{\min} = -1$ and $e_{\max} = 2$. There are four numbers from each power of 2 to the next, so the gap doubles at each power of 2, while the relative gap stays between $2^{-3}$ and $2^{-2}$. The largest number is 7, the smallest normal number is $0.5$, and the subnormal numbers $0.125$, $0.25$ and $0.375$ fill the gap down to 0.
:::

The IEEE standard [@ieee2019] defines the formats binary64, binary32 and binary16, called double, single and **half precision**. The format bfloat16 comes from machine learning. It keeps the 8 exponent bits of single precision and only 8 bits of significand. The table below lists the four formats, and @fig:bks-formats compares their ranges. The test `TestFormats` of the package `fpa` computes every number of the table from $p$, $e_{\min}$ and $e_{\max}$.

| format | $p$ | $e_{\min}$ | $e_{\max}$ | $u$ | largest number | smallest normal number |
| --- | --- | --- | --- | --- | --- | --- |
| double | 53 | $-1022$ | 1023 | $2^{-53} \approx 1.11 \cdot 10^{-16}$ | $1.80 \cdot 10^{308}$ | $2.23 \cdot 10^{-308}$ |
| single | 24 | $-126$ | 127 | $2^{-24} \approx 5.96 \cdot 10^{-8}$ | $3.40 \cdot 10^{38}$ | $1.18 \cdot 10^{-38}$ |
| half | 11 | $-14$ | 15 | $2^{-11} \approx 4.88 \cdot 10^{-4}$ | $65504$ | $6.10 \cdot 10^{-5}$ |
| bfloat16 | 8 | $-126$ | 127 | $2^{-8} \approx 3.91 \cdot 10^{-3}$ | $3.39 \cdot 10^{38}$ | $1.18 \cdot 10^{-38}$ |

::: figure fig:bks-formats {fig=c3-bks-formats width=0.95}
The range of the normal numbers of four formats on a scale of powers of ten, with the unit roundoff of each. Double precision runs from $10^{-308}$ to $10^{308}$, far beyond the picture. Single precision and bfloat16 have the same range, but their values of $u$ differ by the factor $2^{16}$. Half precision has a range of less than ten powers of ten.
:::

Half precision keeps about 3 decimal digits, and bfloat16 about 2. The number $0.1$ is stored as $0.0999755859375$ in half precision and as $0.10009765625$ in bfloat16, against $0.100000001490116$ in single and $0.1000000000000000055511$ in double precision. These [[half-precision|half precision]] formats cost half the memory of single precision, and much hardware for machine learning multiplies them many times faster. @sec:bks-precision returns to them.

None of the computers that the book uses has half precision in its Go compiler. So the package `fpa` rounds a double precision number to any binary format in software. A number $x$ in the normal range of the format lies between two neighbours with the gap $q = 2^{e - p + 1}$, where $2^e \le \lvert x \rvert < 2^{e + 1}$. In the subnormal range the gap is $q = 2^{e_{\min} - p + 1}$. Rounding to nearest picks the multiple of $q$ nearest to $x$, and in a tie the one whose last bit is 0.

::: algorithm alg:bks-half (Rounding to a binary format)
1. if $x = 0$ or $x$ is infinite, return $x$
2. $q \leftarrow$ the gap of the format at $x$
3. $r \leftarrow q \cdot (x/q \text{ rounded to the nearest integer, ties to even})$
4. if $\lvert r \rvert >$ the largest number of the format, return $\pm \infty$
5. return $r$
:::

```go file=examples/C3/fpa/fpa.go region=round
if x == 0 || math.IsInf(x, 0) || math.IsNaN(x) {
    return x
}
q := f.spacing(x)
r := math.RoundToEven(x/q) * q // x/q and the product are exact: q is a power of 2
if math.Abs(r) > f.Max() {
    return math.Copysign(math.Inf(1), x)
}
return r
```

Since $q$ is a power of 2, the division and the product in line 3 are exact in double precision, so the program rounds once. The test checks the edges of half precision: $65519$ rounds to $65504$, and $65520$, the midpoint between $65504$ and the next value $65536$ that the format lacks, rounds to $\infty$.

## The fused multiply-add

Most processors since about 2010 have a **fused multiply-add**: an instruction that computes $xy + z$ with one rounding,
$$ \operatorname{fl}(xy + z) = (xy + z)(1 + \delta) , \qquad \lvert \delta \rvert \le u . $$ {#eq:bks-fma}
It is faster than a product and a sum, and its error is smaller. The bounds of this chapter count two roundings for $xy + z$, so they hold with or without the [[fused-multiply-add|FMA]]. One fact of the model fails, though: with an FMA the same expression can give different results on two machines. The Go specification allows the compiler to fuse $x * y + z$. An explicit conversion such as `float64(x * y)` forces the rounding of the product. The programs of the package `fpa` use such conversions where they measure rounding errors, so their tests give the same numbers on every machine.

## Products of rounding factors

An analysis of rounding errors collects factors $1 + \delta_i$ and their inverses. A2 bounded their product by
$$ \gamma_n = \frac{nu}{1 - nu} \qquad (nu < 1) $$ {#eq:bks-gamma}
(@lem:nla-gamma). We write $\theta_n$ for any number with $\lvert \theta_n \rvert \le \gamma_n$ that is a product of $n$ such factors minus 1. Like $O(\cdot)$, the notation hides the exact value: two numbers called $\theta_n$ need not be equal. The following rules make the bookkeeping short.

::: lemma lem:bks-gamma-rules (Rules for $\gamma_n$)
Let $\lvert \delta_i \rvert \le u$ and $\rho_i = \pm 1$ for $i = 1, \dots, n$, and let $nu < 1$. Then

1. $\prod_{i = 1}^{n} (1 + \delta_i)^{\rho_i} = 1 + \theta_n$ with $\lvert \theta_n \rvert \le \gamma_n$;
2. $(1 + \theta_k)(1 + \theta_j) = 1 + \theta_{k + j}$ and $(1 + \theta_k)/(1 + \theta_j) = 1 + \theta_{k + j}$;
3. $\gamma_k + \gamma_j + \gamma_k \gamma_j \le \gamma_{k + j}$;
4. $j \gamma_k \le \gamma_{jk}$ for every integer $j \ge 1$, and $\gamma_k + u \le \gamma_{k + 1}$;

where in 2 to 4 all the indices that appear satisfy $(\text{index}) \cdot u < 1$.
:::

::: proof
1. Each factor lies between $1 - u$ and $1/(1 - u)$. For $\rho_i = 1$ this is $1 - u \le 1 + \delta_i \le 1 + u \le 1/(1 - u)$. For $\rho_i = -1$ it is $1 - u \le 1/(1 + u) \le 1/(1 + \delta_i) \le 1/(1 - u)$. So the product lies between $(1 - u)^n$ and $(1 - u)^{-n}$. By Bernoulli's inequality $(1 - u)^n \ge 1 - nu$. So the product minus 1 lies between $-nu \ge -\gamma_n$ and $1/(1 - nu) - 1 = \gamma_n$.
2. The product and the quotient of the two products are products of $k + j$ factors $(1 + \delta)^{\pm 1}$, so part 1 applies to them.
3. Since $1 + \gamma_k = 1/(1 - ku)$, the left side is $(1 + \gamma_k)(1 + \gamma_j) - 1 = 1/((1 - ku)(1 - ju)) - 1$. Now $(1 - ku)(1 - ju) = 1 - (k + j)u + kju^2 \ge 1 - (k + j) u$, so the left side is at most $1/(1 - (k + j)u) - 1 = \gamma_{k + j}$.
4. First, $j \gamma_k = jku/(1 - ku) \le jku/(1 - jku) = \gamma_{jk}$. Second, $\gamma_k + u = (ku + u - ku^2)/(1 - ku) \le (k + 1)u/(1 - ku) \le (k + 1)u/(1 - (k + 1)u) = \gamma_{k + 1}$.
:::

::: lean lem:bks-gamma-rules
:::

The test `TestGammaRules` checks rules 3 and 4 for the four formats of @sec:bks-model and for $k$ and $j$ up to 20. @exr:bks-lean-gamma-two checks the case $n = 2$ of part 1 with both exponents $+1$ in Lean. In practice $nu$ is tiny: in double precision $\gamma_n \le 1.01 \, nu$ for $n \le 10^{13}$. Then $\gamma_n$ is $nu$ to every digit that matters, and the bounds of this volume read as "$n$ roundings of relative size $u$".

::: check chk:bks-model
1. Compute $u$, the largest number and the smallest positive normal number of the binary format with $p = 4$, $e_{\min} = -2$ and $e_{\max} = 3$.
2. Round $2049$, $2050$ and $2051$ to half precision. Which ties occur?
3. Show that $(1 + \theta_2)(1 + \theta_3)/(1 + \theta_1) = 1 + \theta_6$, and bound $\lvert \theta_6 \rvert$ for $u = 2^{-11}$.
:::
