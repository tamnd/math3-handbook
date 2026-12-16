---
title: Solutions
---

## Check yourself

::: answer chk:flp-numbers
1. The normal numbers $(1.d_1)_2 \cdot 2^{e}$ are $1/2, 3/4$ for $e = -1$, then $1, 3/2$ and $2, 3$. The only positive subnormal number is $(0.1)_2 \cdot 2^{-1} = 1/4$.
2. $\operatorname{ulp}(3) = 2^{1 - 52} = 2^{-51} \approx 4.4 \cdot 10^{-16}$. Since $2^{9} \le 1000 < 2^{10}$, $\operatorname{ulp}(1000) = 2^{-43} \approx 1.1 \cdot 10^{-13}$. The number $2^{-1030}$ is below $2^{-1022}$, so its gap is $2^{-1074}$.
3. $2^{24} + 1 = 16777217$. Every integer up to $2^{24}$ has at most 24 binary digits, and $2^{24} + 1$ needs 25.
:::

::: answer chk:flp-rounding
1. In $[2, 4)$ the gap is $1/2$, so $2.6$ goes to $2.5$. In $[4, 8)$ the gap is $1$, and $4.5$ is a tie between $4 = (1.00)_2 \cdot 2^2$ and $5 = (1.01)_2 \cdot 2^2$. The last digit of $4$ is even, so $4.5$ goes to $4$.
2. $1 + 3u$ lies halfway between $1 + 2u$ and $1 + 4u$, so it is a tie. The integer $M$ is $2^{52} + 1$ for the first and $2^{52} + 2$ for the second, so $\operatorname{fl}(1 + 3u) = 1 + 4u = 1 + 2^{-51}$.
3. No, $7 > 2 \cdot 3$. But $7 - 3 = 4$ is in every binary system, so the result is exact anyway: the lemma is sufficient, not necessary.
:::

::: answer chk:flp-sums
1. $\gamma_{999999} = 999999 u / (1 - 999999 u) \approx 1.1 \cdot 10^{-10}$.
2. The small terms first: their sums stay exact for a long time, and by @eq:flp-sum-partial small partial sums give a small error. If $1$ comes first, $1 + 2^{-60}$ rounds to $1$ each time.
3. Step 1: $y = 1$, $t = 1$, $c = 0$, $s = 1$. Step 2: $y = u$, $t = \operatorname{fl}(1 + u) = 1$, $c = (1 - 1) - u = -u$, $s = 1$. Step 3: $y = u - (-u) = 2u$, $t = 1 + 2u$, $c = 2u - 2u = 0$, $s = 1 + 2u$, the exact sum.
:::

::: answer chk:flp-cancellation
1. $\sqrt{x^2 + 1} - x = 1/(\sqrt{x^2 + 1} + x)$.
2. $\cos 10^{-4} \approx 1 - 5 \cdot 10^{-9}$, so the factor is about $4 \cdot 10^{8}$: about 8 of the 16 digits are lost, as in @fig:flp-cancellation.
3. For $b > 0$. Then $\sqrt{b^2 - 4ac} \approx b$, and $-b + \sqrt{b^2 - 4ac}$ subtracts nearly equal numbers.
:::

::: answer chk:flp-conditioning
1. For $1/x$, $\kappa = \lvert x \cdot (-1/x^2) \cdot x \rvert = 1$. For $\sin$, $\kappa = \lvert x \cos x / \sin x \rvert$. At $\operatorname{fl}(\pi)$ the sine is about $1.22 \cdot 10^{-16}$, so $\kappa \approx 2.6 \cdot 10^{16}$, and no correct digit of $\sin \pi = 0$ can be expected.
2. For $x$ near 1, where $\lvert x/(x - 1) \rvert$ is large.
3. $\Delta r \approx 2^{-23} \cdot 20^{19} / 19! \approx 5.1$. The true root moves to $20.847$: a shift of $5$ is far outside the range where the first order estimate holds.
:::

::: answer chk:flp-stability
1. $\operatorname{fl}(xy) = xy(1 + \delta) = \bigl( x(1 + \delta) \bigr) y$, so a relative change $\lvert \delta \rvert \le u$ of $x$ only makes the result exact.
2. Both errors are $0$. By @lem:flp-sterbenz the difference $2^{-52}$ is computed exactly, so no change of the data is needed.
3. By @prop:flp-recurrence-unstable it is at most $\frac{1}{31} \cdot 10!/30! \approx 4.4 \cdot 10^{-28}$, far below the rounding errors of the last steps.
:::

::: answer chk:flp-horner
1. $q_3 = 1$, $q_2 = -2$, $q_1 = (-2)(-2) - 2 = 2$, $q_0 = (-2)(2) + 5 = 1$. So $p(-2) = 1$ and $p(x) = (x + 2)(x^2 - 2x + 2) + 1$.
2. Two in each of the $n$ steps, so $2n$: one product and one sum.
3. All the terms are positive at $x = 1$, so $\operatorname{cond}(p, 1) = 3/3 = 1$. A sum of positive terms does not cancel.
:::

## Exercises

::: solution exr:flp-single
1. $\varepsilon_{\mathrm{mach}} = 2^{-23} \approx 1.19 \cdot 10^{-7}$ and $u = 2^{-24} \approx 5.96 \cdot 10^{-8}$. The largest number is $(2 - 2^{-23}) \cdot 2^{127} \approx 3.40 \cdot 10^{38}$, the smallest normal number is $2^{-126} \approx 1.18 \cdot 10^{-38}$, and the smallest subnormal number is $2^{-126 - 23} = 2^{-149} \approx 1.40 \cdot 10^{-45}$.
2. One bit for the sign, 23 for $d_1, \dots, d_{23}$, and 8 for the 254 exponents and the two special patterns: 32 bits.
3. About $-\log_{10} u \approx 7.2$ decimal digits.
:::

::: solution exr:flp-count
1. There are 16 positive normal numbers and 3 positive subnormal numbers. With the negative numbers and $0$ there are $2 \cdot 19 + 1 = 39$.
2. A normal number has $\beta - 1$ choices for $d_0$, $\beta$ for each other digit and $e_{\max} - e_{\min} + 1$ exponents. A subnormal number has $\beta^{p - 1} - 1$ choices of nonzero digits $d_1, \dots, d_{p - 1}$.
3. Double precision has $2046 \cdot 2^{52}$ positive normal numbers and $2^{52} - 1$ positive subnormal ones, so $2(2047 \cdot 2^{52} - 1) + 1 = 2^{64} - 2^{53} - 1$ numbers. The difference is the $2^{53}$ patterns of the infinities and NaNs and the second zero $-0$.
:::

::: solution exr:flp-tenth
1. $0.1 = (0.0\,0011\,0011\,0011\ldots)_2$, and the block $0011$ repeats. So $0.1 = (1.1001\,1001\,1001\ldots)_2 \cdot 2^{-4}$, with the block $1001$ after the point.
2. We keep 13 blocks after the point. The digits that follow, $1001\ldots$, are more than half a unit in the last place, so the last block rounds up to $1010$. In hexadecimal this is `0x1.999999999999ap-4`.
3. It is larger, since we rounded up. The relative error $5.55 \cdot 10^{-17}$ is about $u/2$.
:::

::: solution exr:flp-exact
1. Exact: $3/2$, and $0.75 - 0.5$ by @lem:flp-sterbenz. Not exact: $2^{60} + 1$ (the gap at $2^{60}$ is $2^{8}$), $1/3$ (an infinite binary expansion), and $2^{-1075}$, a tie that goes to $0$.
2. $x - y = k \cdot 2^{-1074}$ with an integer $k \ne 0$, so $\lvert x - y \rvert \ge 2^{-1074}$, and rounding keeps this bound, since $2^{-1074}$ is in the format.
3. $x = 1.5 \cdot 2^{-1022}$ and $y = 2^{-1022}$ are normal, and $x - y = 2^{-1023}$ is subnormal. Flushed to $0$, it gives $\operatorname{fl}(x - y) = 0$ with $x \ne y$.
:::

::: solution exr:flp-delta-sharp
Let $x > 0$ and $\beta^{e} \le x < \beta^{e + 1}$, so $\lvert \operatorname{fl}(x) - x \rvert \le \frac{1}{2} \beta^{e - p + 1} = u \beta^{e}$. If $x \ge \beta^{e} (1 + u)$, then $\lvert \delta \rvert \le u \beta^{e} / x \le u/(1 + u)$. If $\beta^{e} \le x < \beta^{e}(1 + u)$, then $x$ is less than half a gap above $\beta^{e}$, so $\operatorname{fl}(x) = \beta^{e}$ and $\lvert \delta \rvert = 1 - \beta^{e}/x < 1 - 1/(1 + u) = u/(1 + u)$. For $x = 1 + u$ the tie goes to $1$, and $\lvert \delta \rvert = u/(1 + u)$ exactly.
:::

::: solution exr:flp-product
1. By induction on $n$. Any order of the $n - 1$ multiplications forms the product from two partial products, each of fewer factors. A partial product of $m$ numbers carries at most $m - 1$ factors $1 + \delta$, and the last multiplication adds one more. So the whole product carries $n - 1$ factors, and @lem:nla-gamma gives $\lvert \theta \rvert \le \gamma_{n - 1}$.
2. Write each operation in the form @eq:flp-model, the division too: $\operatorname{fl}(a/b) = (a/b)(1 + \delta)$. The computed value is $\hat{z} = z(1 + \delta_1)(1 + \delta_2)(1 + \delta_3)$ for the two products and the quotient, so $\hat{z} = z(1 + \theta)$ with $\lvert \theta \rvert \le \gamma_3$.
3. Relative errors of factors add to first order, while a sum adds absolute errors and can be much smaller than its terms.
:::

::: solution exr:flp-sterbenz-fails
1. $x = 7$ and $y = 5/4$: $x - y = 23/4 = (101.11)_2$ needs four digits, so it is not in the system. Here $x > 2y$.
2. $x = 7$ and $y = 5/2$: $2y = 5 < 7 \le 7.5 = 3y$, and $x - y = 9/2 = (100.1)_2$ needs four digits.
3. The proof uses only that $x$ and $y$ are integer multiples of $\beta^{e - p + 1}$ and that $0 \le M_x - M_y \le M_y < \beta^{p}$. Both hold in any base. In base 10 with $p = 3$, take $x = 100$ and $y = 0.123$: $x - y = 99.877$ needs five digits.
:::

::: solution exr:flp-rewrite
1. $\dfrac{1}{x + 1} - \dfrac{1}{x} = \dfrac{-1}{x(x + 1)}$.
2. $\sqrt{x^2 + 1} - 1 = \dfrac{x^2}{\sqrt{x^2 + 1} + 1}$.
3. $\sin(a + x) - \sin a = 2 \cos\bigl(a + \tfrac{x}{2}\bigr) \sin \tfrac{x}{2}$.

The new formulas subtract no nearly equal numbers. At $x = 10^{8}$ the first form of item 1 gives $-1.0000000003187713 \cdot 10^{-16}$, wrong in the eighth digit, and the second gives $-9.999999900000002 \cdot 10^{-17}$, the true value rounded.
:::

::: solution exr:flp-condition-examples
1. $\kappa = \lvert x \cdot (1/x) / \log x \rvert = 1/\lvert \log x \rvert$, which is large near $x = 1$, where $\log x$ is near $0$.
2. $\kappa = \lvert x \cdot n x^{n - 1} / x^{n} \rvert = n$, since $(1 + \varepsilon)^{n} \approx 1 + n\varepsilon$.
3. With $\lvert \Delta x_i \rvert \le \varepsilon \lvert x_i \rvert$ we get $\lvert \sum_i \Delta x_i \rvert \le \varepsilon \sum_i \lvert x_i \rvert$, with equality for $\Delta x_i = \varepsilon \lvert x_i \rvert \operatorname{sign}(s)$. So $\kappa = \sum_i \lvert x_i \rvert / \lvert s \rvert$. The function is linear, so @thm:flp-forward-backward holds with $C = 0$, and the backward error $\gamma_{n - 1}$ of @ex:flp-backward-sum gives @eq:flp-sum-forward divided by $\lvert s \rvert$.
:::

::: solution exr:flp-backward-subtraction
1. $\operatorname{fl}(x - y) = (x - y)(1 + \delta) = x(1 + \delta) - y(1 + \delta)$ with $\lvert \delta \rvert \le u$. Each datum changes by the relative amount $\lvert \delta \rvert \le u$.
2. We need $\hat{x} - y = (x - y)(1 + \delta)$, so $\hat{x} = x + \delta(x - y)$, a relative change $\lvert \delta \rvert \lvert x - y \rvert / \lvert x \rvert$. For $x = 2^{-60}$ and $y = 1$ the result $\operatorname{fl}(2^{-60} - 1) = -1$ has $\delta = 2^{-60}/(1 - 2^{-60})$, and the relative change of $x$ is about $2^{-60} / 2^{-60} = 1$, far larger than $u$.
3. The backward error depends on which data may change, so a claim of backward stability must say which.
:::

::: solution exr:flp-float32-sum
1. The recursive sum has a relative error near $0.66$, for the reason of part 2. The pairwise and compensated sums have errors near $u = 2^{-24}$ or less.
2. Once the running sum reaches $2^{24}$, the gap is $2$ and half of it is $1$. A term below $1$ rounds away, so the sum stays at $2^{24} = 16777216$, while the true sum is near $5 \cdot 10^{7}$.
3. The recursive bound $(n - 1)u \approx 6$ is useless here. The pairwise error is below $\gamma_{31} \approx 1.8 \cdot 10^{-6}$, and the compensated error is within $2u$.
:::

::: hint exr:flp-dekker
For part 1, $s \le s + y \le 2s$, and rounding keeps the order and the numbers $s$ and $2s$. For part 2, $t - s$ is exact, so $(t - s) - y = t - (s + y)$ is minus the rounding error of $\operatorname{fl}(s + y)$, in $F$ by @lem:flp-two-sum. The subtraction of line 5 then rounds an element of $F$, which changes nothing.
:::

::: hint exr:flp-running-bound
Keep $\lvert t_i \rvert \le \lvert x \rvert \lvert \hat{q}_{i + 1} \rvert / (1 - u)$ from $t_i (1 + \epsilon_i) = x \hat{q}_{i + 1}$, and bound $\lvert \hat{q}_i \rvert \le \lvert \hat{q}_i \rvert / (1 - u)$. For the example, $\hat{q}_2 = 1$, $\hat{q}_1 = -1 + 2^{-27}$ and $\hat{q}_0 = 0$, so the bound is about $3u \approx 3.3 \cdot 10^{-16}$, and the true error $2^{-54} \approx 5.6 \cdot 10^{-17}$ is below it.
:::

::: hint exr:flp-root-condition
For part 1, $p$ changes sign at $r$ because $p'(r) \ne 0$. Choose $\rho > 0$ with $p(r - \rho) p(r + \rho) < 0$ and $p' \ne 0$ on $[r - \rho, r + \rho]$. For small $\lvert t \rvert$ the same holds for $p_t$, which gives exactly one root by the intermediate value theorem and monotony. Then $0 = p_t(r(t)) - p(r) = p'(\xi)(r(t) - r) + t\, r(t)^{k}$ by the mean value theorem; divide by $t$ and let $t \to 0$. For part 3, near a double root $p(x) \approx \frac{1}{2} p''(r)(x - r)^2$.
:::
