---
title: Exercises
---

::: exercise exr:flp-single {level=1}
IEEE single precision has $\beta = 2$, $p = 24$, $e_{\min} = -126$ and $e_{\max} = 127$.

1. Find $\varepsilon_{\mathrm{mach}}$, $u$, the largest number, the smallest normal number and the smallest subnormal number, as powers of 2 and in decimal.
2. How many bits does this format need for the sign, the exponent and the digits after $d_0$?
3. About how many correct decimal digits does a number in this format keep?
:::

::: exercise exr:flp-count {level=1}
1. Count the numbers of the system $F(2, 3, -1, 2)$ of @ex:flp-toy, with the negative numbers and $0$.
2. Show that $F(\beta, p, e_{\min}, e_{\max})$ has $(e_{\max} - e_{\min} + 1)(\beta - 1) \beta^{p - 1}$ positive normal numbers and $\beta^{p - 1} - 1$ positive subnormal numbers.
3. Count the numbers of double precision. Compare with the $2^{64}$ patterns of 64 bits, and explain the difference.
:::

::: exercise exr:flp-tenth {level=1}
1. Find the binary expansion of $0.1$. Which block of digits repeats?
2. Round it to 53 significant binary digits, and show that $\operatorname{fl}(0.1) = (1.1001\,1001 \ldots 1001\,1010)_2 \cdot 2^{-4}$, written in Go as `0x1.999999999999ap-4`.
3. Is $\operatorname{fl}(0.1)$ larger or smaller than $0.1$? Its relative error is $5.55 \cdot 10^{-17}$. Express it in units of $u$.
:::

::: exercise exr:flp-exact {level=1}
1. Which of these results in double precision equal the exact real number: $\operatorname{fl}(2^{60} + 1)$, $\operatorname{fl}(3/2)$, $\operatorname{fl}(0.75 - 0.5)$, $\operatorname{fl}(1/3)$ and $\operatorname{fl}(2^{-1074}/2)$? Give a reason for each.
2. Show that for numbers $x \ne y$ of double precision, $\operatorname{fl}(x - y) \ne 0$. Use that every number of the format is an integer multiple of $2^{-1074}$.
3. A processor that flushes subnormal results to $0$ breaks the statement of part 2. Find $x \ne y$ with $x - y$ below $2^{-1022}$ in size.
:::

::: exercise exr:flp-delta-sharp {level=2}
Prove the sharper form of @thm:flp-rounding: $\operatorname{fl}(x) = x(1 + \delta)$ with $\lvert \delta \rvert \le u/(1 + u)$. Treat the cases $\beta^{e} \le \lvert x \rvert < \beta^{e}(1 + u)$ and $\lvert x \rvert \ge \beta^{e}(1 + u)$ apart, and show that $x = 1 + u$ attains the bound.
:::

::: exercise exr:flp-product {level=2}
1. Let $x_1, \dots, x_n$ be numbers of $F$, and let $\hat{P}$ be their product computed in any order under the standard model, with no overflow and no result below the normal range. Show that $\hat{P} = x_1 \cdots x_n (1 + \theta)$ with $\lvert \theta \rvert \le \gamma_{n - 1}$.
2. Give the same kind of bound for the computed $x_1 x_2 / (x_3 x_4)$.
3. Compare with @thm:flp-recursive-sum. Why is the relative error of a product small for all data, while that of a sum is not?
:::

::: exercise exr:flp-sterbenz-fails {level=2}
1. In the system $F(2, 3, -1, 2)$ of @ex:flp-toy, find two numbers $x > y > 0$ whose difference is not in the system. Check that they do not satisfy $y/2 \le x \le 2y$.
2. Show that the condition of @lem:flp-sterbenz cannot be weakened to $y/2 \le x \le 3y$: find numbers of $F(2, 3, -1, 2)$ with $2y < x \le 3y$ whose difference is not in the system.
3. Check that the proof of @lem:flp-sterbenz works in any base $\beta$. Then find, in the decimal system with $p = 3$, numbers $x > 2y > 0$ whose difference needs more than three digits.
:::

::: exercise exr:flp-rewrite {level=2}
Rewrite each expression so that it does not cancel for the given $x$, and check your formula in Go at one value of $x$.

1. $\dfrac{1}{x + 1} - \dfrac{1}{x}$ for large $x$.
2. $\sqrt{x^2 + 1} - 1$ for small $x$.
3. $\sin(a + x) - \sin a$ for small $x$ and a fixed $a$.
:::

::: exercise exr:flp-condition-examples {level=2}
1. Find $\kappa_f(x)$ for $f(x) = \log x$. Where is it large?
2. Find $\kappa_f(x)$ for $f(x) = x^{n}$. Why does it not depend on $x$?
3. For the sum $f(x) = x_1 + \dots + x_n$, measure a change of the data by $\varepsilon = \max_i \lvert \Delta x_i \rvert / \lvert x_i \rvert$. Show that the condition number is $\sum_i \lvert x_i \rvert / \lvert \sum_i x_i \rvert$, and that @ex:flp-backward-sum and @thm:flp-forward-backward give back @eq:flp-sum-forward.
:::

::: exercise exr:flp-backward-subtraction {level=2}
1. Show that the computed difference $\operatorname{fl}(x - y)$ of two numbers of $F$ is the exact difference of $x(1 + \delta)$ and $y(1 + \delta)$, so its backward error is at most $u$ when both data may change.
2. Now let only $x$ change. Find the relative change of $x$ that makes $\operatorname{fl}(x - y)$ exact, and show by an example that it can be much larger than $u$.
3. What does this say about the choice of the norm in @eq:flp-backward-error?
:::

::: exercise exr:flp-float32-sum {level=2 compute=true}
Copy `SumRecursive`, `SumPairwise` and `SumKahan` of `examples/C1/floating` into versions for `float32`. Draw $n = 10^{8}$ numbers uniformly from $[0, 1]$, store them in `float32`, and sum them with the three methods in `float32` and with `SumKahan` in `float64`.

1. Take the `float64` compensated sum as the exact value, and print the relative error of each `float32` result.
2. The recursive sum in `float32` stops growing near $2^{24} \approx 1.7 \cdot 10^{7}$. Explain why, with $\operatorname{ulp}$.
3. Compare the three errors with the bounds of @thm:flp-recursive-sum, @prop:flp-pairwise and @thm:flp-kahan, and with @fig:flp-summation.
:::

::: exercise exr:flp-dekker {level=3}
This exercise proves the main case of the claim behind @thm:flp-kahan. Let $s \ge y \ge 0$ be numbers of a system with $\beta = 2$, and let $t = \operatorname{fl}(s + y)$.

1. Show that $s \le t \le 2s$, and conclude by @lem:flp-sterbenz that $\operatorname{fl}(t - s) = t - s$.
2. Show that $(t - s) - y$ is in $F$, so that line 5 of @alg:flp-kahan is exact.
3. Conclude that for nonnegative terms the proof of @thm:flp-kahan needs no assumption, as long as each partial sum is at least the next term.
:::

::: exercise exr:flp-running-bound {level=3}
Redo the derivation of @eq:flp-running without dropping any term. Show that
$$ \lvert \hat{q}_0 - p(x) \rvert \le \frac{u}{1 - u} \Bigl( 2 \sum_{i = 0}^{n} \lvert \hat{q}_i \rvert \lvert x \rvert^{i} - \lvert \hat{q}_0 \rvert - \lvert \hat{q}_n \rvert \lvert x \rvert^{n} \Bigr) $$
when $\mu$ is computed exactly. Then compute the bound by hand for $p(x) = x^2 - 2x + 1$ at $x = 1 + 2^{-27}$, where the computed value is $0$ and the true value is $2^{-54}$.
:::

::: exercise exr:flp-root-condition {level=3}
Let $r$ be a simple root of a polynomial $p$, and let $p_t(x) = p(x) + t x^{k}$.

1. Show that for all small $\lvert t \rvert$ the polynomial $p_t$ has exactly one root $r(t)$ in a fixed interval around $r$, and that $r(t)$ is differentiable at $t = 0$ with $r'(0) = -r^{k}/p'(r)$.
2. Conclude @eq:flp-root-shift, and that the relative condition number of $r$ as a function of $a_k \ne 0$ is $\lvert a_k r^{k - 1}/p'(r) \rvert$.
3. For a root $r$ of multiplicity 2, show that a change $t$ can move the root by about $\sqrt{\lvert t \rvert}$.
:::

::: exercise exr:flp-kahan-full {level=4 source=kahan1965}
Prove @thm:flp-kahan in full, with no assumption on line 5 of @alg:flp-kahan, and find the constant in the $O(nu^2)$ term. Then read Kahan's one-page note, which gave the method, and the proof of [@goldberg1991, Theorem 8].
:::

::: exercise exr:flp-wilkinson-roots {level=4 source=wilkinson1959}
Use @eq:flp-root-shift to compute the relative condition number of each root of Wilkinson's polynomial @eq:flp-wilkinson with respect to $a_{19}$. Explain why the roots from 10 to 19 become complex under a change of $2^{-23}$, while the roots up to 8 stay real, and compare with Wilkinson's account.
:::

## Talk about it

- Explain to a friend why `0.1 + 0.2 == 0.3` is false in a program, and why the printed value `0.1` does not mean that the stored number is exact.
- A program gives a wrong answer. Discuss how you would decide whether the problem is ill conditioned or the algorithm is unstable, with @fig:flp-error-model and the examples of this chapter.
- Is it better to use a slow method of summation that is always accurate, or a fast one that is accurate for most data? Discuss with the costs and the bounds of @sec:flp-sums.
- Small project: write a Go program that evaluates $(x - 2)^9$ in expanded form at many points near 2, with Horner's method and the running error bound. Make a plot like @fig:flp-horner, and show where the sign of the computed value can be trusted.
