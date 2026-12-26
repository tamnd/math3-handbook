---
title: Floating point numbers
---

Type `0.1 + 0.2` into Go, Python or a spreadsheet that shows all digits. The answer is `0.30000000000000004`, and the test `0.1 + 0.2 == 0.3` is false. The computer stores most real numbers with a small error, and every operation adds another small error. This section proves one bound on these errors, and the rest of the chapter needs only this bound.

A program in Go stores a real number in the type `float64`, which is the format binary64 of the standard IEEE 754. The format has 64 bits: one for the sign, 11 for a power of 2, and 52 for the digits.

::: definition def:num-float (Floating point number)
A **floating point number** of `float64` is $0$ or a number $x = \pm m \cdot 2^{e}$ with integers $m$ and $e$, where $2^{52} \le m < 2^{53}$ and $-1074 \le e \le 971$. The integer $m$ has 53 binary digits; they are the significant digits of $x$.
:::

::: lean def:num-float
:::

Each power of 2 is a floating point number, and so is $3$. The number $0.1$ is not: its binary expansion $0.000110011001100\ldots$ does not end, and $m \cdot 2^e$ with integers $m$ and $e$ always has a finite one. The largest floating point number is $(2^{53} - 1) \cdot 2^{971} \approx 1.8 \cdot 10^{308}$, and the smallest positive one in the definition is $2^{52} \cdot 2^{-1074} = 2^{-1022}$. The format also has smaller numbers with fewer digits, two infinities and the value NaN ("not a number"), which this chapter does not need.

Between $2^E$ and $2^{E+1}$ the floating point numbers are $2^E + k \cdot 2^{E - 52}$ for $k = 0, 1, \dots, 2^{52}$. They are equally spaced, with the spacing $2^{E - 52}$. Between 1 and 2 the spacing is $2^{-52} \approx 2.22 \cdot 10^{-16}$. Between $2^{53}$ and $2^{54}$ it is 2. So the spacing grows with the number, but the spacing divided by the number stays between $2^{-53}$ and $2^{-52}$. This is the meaning of "53 significant binary digits", about 16 decimal digits.

A real number $x$ between the smallest and the largest floating point number is stored as $\operatorname{fl}(x)$, the floating point number nearest to $x$. When $x$ lies exactly halfway between two of them, the rule picks the one whose $m$ is even.

::: proposition prop:num-rounding (The rounding error is relative)
Let $u = 2^{-53}$. For each real $x$ with $2^{-1022} \le \lvert x \rvert \le (2^{53} - 1) \cdot 2^{971}$ there is a $\delta$ with $\lvert \delta \rvert \le u$ and
$$ \operatorname{fl}(x) = x (1 + \delta) . $$ {#eq:num-rounding}
:::

::: proof
Let $x > 0$; for $x < 0$ use $-x$. Choose the integer $E$ with $2^E \le x < 2^{E+1}$. The floating point numbers in $[2^E, 2^{E+1}]$ are spaced $2^{E - 52}$ apart (at the top end, $x$ is at most the largest floating point number, which then serves as the upper neighbour). So $x$ lies between two neighbours at the distance $2^{E - 52}$, and the nearer one is at most half of this distance away:
$$ \lvert \operatorname{fl}(x) - x \rvert \le 2^{E - 53} \le 2^{-53} x . $$
Put $\delta = (\operatorname{fl}(x) - x)/x$. Then $\lvert \delta \rvert \le 2^{-53} = u$, and $\operatorname{fl}(x) = x(1 + \delta)$.
:::

::: lean prop:num-rounding
:::

The number $u$ is the unit roundoff of `float64`. The bound is relative: a number near $10^{20}$ is stored with an error near $10^{4}$, and a number near $10^{-20}$ with an error near $10^{-36}$. Both errors are about $u$ times the number.

::: remark rem:num-ieee (Each operation is rounded once)
The standard IEEE 754 asks more than @prop:num-rounding [@goldberg1991; @higham2002, Chapter 2]. For two floating point numbers $x$ and $y$, the computed sum is $\operatorname{fl}(x + y)$, the exact sum rounded once; the same holds for $x - y$, $xy$, $x/y$ and $\sqrt{x}$. So each operation has a relative error of at most $u$, as long as the result stays inside the range of @prop:num-rounding.
:::

The stored values of $0.1$ and $0.2$ are a little too large, and their exact sum is rounded to the upper of its two neighbours near $0.3$, which prints as `0.30000000000000004`. The number $1 + 2^{-53}$ lies exactly halfway between $1$ and $1 + 2^{-52}$, and it rounds to $1$, whose $m = 2^{52}$ is even. So addition is not associative:
$$ (1 + 2^{-53}) + 2^{-53} = 1 , \qquad 1 + (2^{-53} + 2^{-53}) = 1 + 2^{-52} . $$

One rounding error is small, but the difference of two numbers that are almost equal keeps their absolute error and loses most of their size. For $f(x) = x^3$ the quotient
$$ q(h) = \frac{(1 + h)^3 - 1}{h} = 3 + 3h + h^2 $$
tends to $f'(1) = 3$ as $h \to 0$. The truncation error $3h + h^2$ falls as $h$ falls. In `float64` the number $(1 + h)^3$ carries an error of about $u$, the subtraction keeps it, and the division by $h$ turns it into a rounding error of about $u/h$, which grows as $h$ falls (@fig:num-float-difference).

::: figure fig:num-float-difference {fig=n1-float-difference width=0.75}
The error $\lvert q(h) - 3 \rvert$ of the computed quotient $q(h) = ((1 + h)^3 - 1)/h$ in `float64`, for $h$ from $1$ to $10^{-15}$, both on scales of powers of ten. On the right the error follows the truncation $3h$; on the left it follows the rounding error $2u/h$. The smallest error, $4.0 \cdot 10^{-9}$, is at $h = 10^{-8}$, near $\sqrt{u}$. At $h = 10^{-15}$ the error is $0.33$.
:::

The best step balances the two errors: $3h \approx u/h$ gives $h \approx \sqrt{u/3} \approx 6 \cdot 10^{-9}$, and an error near $\sqrt{u} \approx 10^{-8}$. So a difference quotient in `float64` gives about 8 correct digits, not 16, however small we take $h$.

Every numerical method has these two kinds of error. The theorems of this chapter bound the method error, a statement about exact real numbers. The rounding errors of most methods in this chapter stay near $u$ times the size of the numbers, and the text says so where they do not.

::: pitfall pit:num-equality
Do not test two computed numbers for equality. The test `x == 0.3` fails for `x = 0.1 + 0.2`, and a loop `for x != 1 { x += 0.1 }` that starts at 0 never stops. Compare with a tolerance that fits the size of the numbers: $\lvert x - y \rvert \le \tau$ with $\tau$ a few units of $u \lvert y \rvert$ or more, and stop loops by a count or by an inequality.
:::

::: check chk:num-floating
1. What is the spacing of the floating point numbers near $10^6$? Near $10^{-3}$?
2. Is $1 + 2^{-52}$ a floating point number? What is $\operatorname{fl}(1 + 3 \cdot 2^{-54})$?
3. In @fig:num-float-difference the error at $h = 10^{-12}$ is $2.7 \cdot 10^{-4}$. Compare this with $2u/h$.
:::
