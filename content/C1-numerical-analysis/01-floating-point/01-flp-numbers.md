---
title: Numbers in a computer
---

In Go, after `a, b := 0.1, 0.2` the line `fmt.Println(a+b == 0.3, a+b)` prints `false 0.30000000000000004`. The binary expansion $0.000110011001100\ldots$ of $0.1$ does not end, so the computer stores a number near it. The stored values are
$$ \begin{aligned} \operatorname{fl}(0.1) &= 0.1000000000000000055511151231257827021181583404541015625 , \\ \operatorname{fl}(0.2) &= 0.200000000000000011102230246251565404236316680908203125 , \end{aligned} $$
both a little too large. Their sum lies between two stored numbers, and the computer keeps the upper one, $0.3000000000000000444\ldots$, while the stored $0.3$ is the lower one, $0.2999999999999999888\ldots$. This section describes the stored numbers, and the next one proves how far they can be from the real numbers they replace.

## Floating point systems

N1 described the numbers of `float64` (@def:num-float). Other formats differ only in four parameters, so we define them all at once.

::: definition def:flp-system (Floating point system)
Let $\beta \ge 2$ and $p \ge 1$ be integers, and let $e_{\min} < e_{\max}$ be integers. The floating point system $F(\beta, p, e_{\min}, e_{\max})$ is the set of the real numbers
$$ x = \pm (d_0 . d_1 d_2 \ldots d_{p - 1})_\beta \cdot \beta^{e} = \pm \Bigl( d_0 + \frac{d_1}{\beta} + \dots + \frac{d_{p - 1}}{\beta^{p - 1}} \Bigr) \beta^{e} , $$ {#eq:flp-system}
with digits $d_i \in \{0, 1, \dots, \beta - 1\}$ and an exponent $e_{\min} \le e \le e_{\max}$. The number is normal if $d_0 \ne 0$. It is subnormal if $d_0 = 0$ and $e = e_{\min}$. The number $0$ is in the system. The integer $\beta$ is the base and $p$ is the precision.
:::

::: lean def:flp-system
:::

A normal number $x$ has $\beta^{e} \le \lvert x \rvert < \beta^{e + 1}$. Write $x = \pm M \beta^{e - p + 1}$ with the integer $M = (d_0 d_1 \ldots d_{p - 1})_\beta$; then $\beta^{p - 1} \le M < \beta^{p}$ if $x$ is normal and $0 < M < \beta^{p - 1}$ if it is subnormal. In base 2 the leading digit of a normal number is 1 and is not stored.

::: example ex:flp-toy (A toy system)
Take $F(2, 3, -1, 2)$, the system of @fig:flp-opening. The positive normal numbers $(1.d_1 d_2)_2 \cdot 2^{e}$ are $1/2, 5/8, 3/4, 7/8$ for $e = -1$, then $1, 5/4, 3/2, 7/4$, then $2, 5/2, 3, 7/2$, and $4, 5, 6, 7$ for $e = 2$. The subnormal numbers $(0.d_1 d_2)_2 \cdot 2^{-1}$ are $1/8, 1/4, 3/8$.
:::

::: example ex:flp-ieee (IEEE single and double precision)
The standard IEEE 754 [@ieee2019] fixes the formats that almost every computer uses. Both have the base 2.

| Format | $p$ | $e_{\min}$ | $e_{\max}$ | largest number | smallest normal | smallest subnormal |
| --- | --- | --- | --- | --- | --- | --- |
| single, `float32` | 24 | $-126$ | $127$ | $3.40 \cdot 10^{38}$ | $1.18 \cdot 10^{-38}$ | $1.40 \cdot 10^{-45}$ |
| double, `float64` | 53 | $-1022$ | $1023$ | $1.80 \cdot 10^{308}$ | $2.23 \cdot 10^{-308}$ | $4.94 \cdot 10^{-324}$ |

The second format is IEEE **double precision**, also called binary64, stored in 64 bits: one for the sign, 11 for the exponent and 52 for $d_1, \dots, d_{52}$. It is the type `float64` of Go and of N1, and the format of this book unless a section says otherwise. Its smallest normal number is $2^{-1022}$ and its smallest subnormal number is $2^{-1074}$.
:::

A non-example: $0.1$ is in no system with base 2. Each element of such a system is $M \cdot 2^{k}$ with integers $M$ and $k$, while $1/10$ has the factor $5$ in its denominator. In base 10, as in some calculators, $0.1$ is a floating point number, but $1/3$ is not.

## The gaps between the numbers

In each interval $[\beta^{e}, \beta^{e + 1})$ the numbers of the system are equally spaced with the gap $\beta^{e - p + 1}$, and the gap is multiplied by $\beta$ from one interval to the next.

::: definition def:flp-ulp (Unit in the last place)
Let $x$ be a real number with $\lvert x \rvert \ge \beta^{e_{\min}}$, and let $e$ be the integer with $\beta^{e} \le \lvert x \rvert < \beta^{e + 1}$. The **unit in the last place** of $x$ is $\operatorname{ulp}(x) = \beta^{e - p + 1}$. For $\lvert x \rvert < \beta^{e_{\min}}$ it is $\operatorname{ulp}(x) = \beta^{e_{\min} - p + 1}$.
:::

::: lean def:flp-ulp
:::

So $\operatorname{ulp}(x)$ is the gap between the two numbers of the system next to $x$. In double precision $\operatorname{ulp}(1) = 2^{-52}$ and $\operatorname{ulp}(10^{16}) = 2$; above $2^{53}$ the gap exceeds 1, and $2^{53} + 1$ is not stored. For a normal $x$, $\beta^{-p} \lvert x \rvert < \operatorname{ulp}(x) \le \beta^{1 - p} \lvert x \rvert$: the relative spacing is the same near $10^{-300}$ as near $10^{300}$, and this is the reason for the name floating point. @fig:flp-spacing shows the staircase of the gaps.

::: figure fig:flp-spacing {fig=c1-flp-spacing width=0.95}
The gap $\operatorname{ulp}(x)$ of double precision. (a) For $x$ from $1/4$ to $16$, in powers of 2: the gap is constant on each $[2^{e}, 2^{e + 1})$ and doubles at each power of 2. (b) The whole range, in powers of 10: above $2^{-1022}$ the gap is about $2.2 \cdot 10^{-16} x$; below it the gap is $2^{-1074}$ (accent).
:::

::: definition def:flp-unit-roundoff (Unit roundoff)
The machine epsilon of $F(\beta, p, e_{\min}, e_{\max})$ is $\varepsilon_{\mathrm{mach}} = \operatorname{ulp}(1) = \beta^{1 - p}$. The **unit roundoff** is
$$ u = \frac{1}{2} \beta^{1 - p} = \frac{\varepsilon_{\mathrm{mach}}}{2} . $$ {#eq:flp-u}
:::

::: lean def:flp-unit-roundoff
:::

This agrees with the [[machine-epsilon|machine epsilon]] of A2 (@def:nla-machine-epsilon). In double precision $u = 2^{-53} \approx 1.11 \cdot 10^{-16}$, and in single precision $u = 2^{-24} \approx 5.96 \cdot 10^{-8}$. A format keeps about $-\log_{10} u$ decimal digits: 16 in double and 7 in single precision. In Go, `math.Nextafter(x, y)` is the next number after `x` towards `y`, which gives the gap:

```go file=examples/C1/floating/floating.go region=ulp
x = math.Abs(x)
if math.IsInf(x, 0) || math.IsNaN(x) {
    return math.NaN()
}
if x == math.MaxFloat64 { // no larger number: use the gap below
    return x - math.Nextafter(x, 0)
}
return math.Nextafter(x, math.Inf(1)) - x
```

The calls `Ulp(1)`, `Ulp(1e16)` and `Ulp(0)` print

```text
2.220446049250313e-16 2 5e-324
```

and the last value is $2^{-1074}$, the smallest subnormal number.

## Subnormal numbers, overflow and special values

A **subnormal number** is a nonzero element of @eq:flp-system with $d_0 = 0$ and $e = e_{\min}$. The subnormal numbers fill the gap between $0$ and $\beta^{e_{\min}}$ with the spacing $\beta^{e_{\min} - p + 1}$; in double precision they are $k \cdot 2^{-1074}$ for $k = 1, \dots, 2^{52} - 1$. With them, $x - y = 0$ holds only for $x = y$ (@exr:flp-exact). They have fewer significant digits, so in their range only the absolute error bound $2^{-1075}$ holds.

The standard has special values too [@overton2001, Chapters 4 and 7]. A result above the largest number overflows to $\pm\infty$, and $1/0 = +\infty$. An undefined result, as $0/0$ or $\sqrt{-1}$, gives NaN, "not a number". The number $0$ has a sign, so $1/(-0) = -\infty$. A NaN equals nothing, itself included, so `x != x` is true exactly when `x` is NaN. A long computation can go on after an exception and test its result at the end.

::: pitfall pit:flp-go-constants
In Go a constant expression is computed exactly and rounded only when it is stored. So `fmt.Println(0.1+0.2 == 0.3)` prints `true`, although the test with variables gives `false`. Test floating point code with variables.
:::

::: pitfall pit:flp-decimal-print
A printed number is a decimal string, not the stored number. Go prints the shortest string that reads back as the same number, so `0.1` prints as `0.1`. Do not conclude from the printed digits that a number is exact.
:::

::: check chk:flp-numbers
1. List the positive numbers of $F(2, 2, -1, 1)$, normal and subnormal.
2. Find $\operatorname{ulp}(x)$ in double precision for $x = 3$, $x = 1000$ and $x = 2^{-1030}$.
3. What is the smallest positive integer that single precision cannot store?
:::
