---
title: "Estimating logarithms by hand"
---

Before calculators, people found logarithms by comparing powers. The method is still the fastest way to check a calculator, and it leads to a proof that some logarithms are not fractions.

## Catching a logarithm between two fractions

::: proposition prop:logd-estimate (A logarithm and a fraction)
Let $b > 1$ and $y > 0$, and let $p$ and $q$ be whole numbers with $q \ge 1$. Then $\frac{p}{q} < \log_b y$ if and only if $b^p < y^q$. The same holds with $>$ or $=$ in place of $<$.
:::

::: proof
The logarithmic function with the base $b > 1$ is increasing (@thm:logd-inverse), and so is $x \mapsto b^x$. So $\frac{p}{q} < \log_b y$ if and only if $b^{p/q} < b^{\log_b y} = y$. By @prop:logd-compare, this holds if and only if $b^p < y^q$. The same steps work for $>$ and $=$.
:::

So each comparison of two whole powers gives a bound for a logarithm. We need only multiplication.

::: example ex:logd-log2-3
Catch $\log_2 3$ between two fractions.

(a) $3^2 = 9 > 8 = 2^3$. With $p = 3$ and $q = 2$, @prop:logd-estimate gives $\log_2 3 > \frac{3}{2}$.

(b) $3^5 = 243 < 256 = 2^8$. With $p = 8$ and $q = 5$, it gives $\log_2 3 < \frac{8}{5}$.

So $1.5 < \log_2 3 < 1.6$. Better bounds need larger powers: $3^{12} = 531\,441 > 524\,288 = 2^{19}$ gives $\log_2 3 > \frac{19}{12} \approx 1.5833$. A calculator gives $\log_2 3 = 1.58496\ldots$
:::

::: example ex:logd-log2
Catch $\log 2$ between two fractions. Here $b = 10$ and $y = 2$, so we compare powers of 10 with powers of 2. Since $10^3 = 1000 < 1024 = 2^{10}$, we get $\log 2 > \frac{3}{10}$. Since $10^4 = 10\,000 > 8192 = 2^{13}$, we get $\log 2 < \frac{4}{13} \approx 0.3077$. So $0.3 < \log 2 < 0.308$.
:::

@fig:logd-squeeze shows the bounds for $\log_2 3$ on a number line. Each pair of powers that are close to each other gives a fraction close to the logarithm.

::: figure fig:logd-squeeze {fig=s18-logd-squeeze width=1}
Fractions around $\log_2 3 = 1.58496\ldots$ (a) The first bounds: $\frac{3}{2}$ from $3^2 > 2^3$ and $\frac{8}{5}$ from $3^5 < 2^8$. (b) A zoom into a part of length $0.005$: $\frac{19}{12}$ from $3^{12} > 2^{19}$ and $\frac{65}{41}$ from $3^{41} < 2^{65}$.
:::

## A logarithm that is not a fraction

The bounds for $\log_2 3$ come closer and closer, but no fraction is ever equal to it.

::: proposition prop:logd-irrational (log base 2 of 3 is irrational)
The number $\log_2 3$ is not a fraction.
:::

::: proof
Suppose that $\log_2 3 = \frac{p}{q}$ with whole numbers $p$ and $q \ge 1$. Since $2 < 3$, @prop:logd-estimate gives $\log_2 3 > 1$, so $p > q \ge 1$. By @prop:logd-estimate with the sign $=$, we get $2^p = 3^q$. The left side is even, because $p \ge 1$. The right side is odd, because it is a product of odd numbers. An even number is never equal to an odd number. So the assumption is false, and $\log_2 3$ is not a fraction.
:::

The same proof works for many logarithms. For example, $\log 2$ is not a fraction: $\log 2 = \frac{p}{q}$ would give $10^p = 2^q$ with $p \ge 1$, and 5 divides the left side but not the right side (@exr:logd-irrational-log2).

::: pitfall pit:logd-calculator-fraction
A student says: "My calculator shows $\log_2 3 = 1.584962501$. That is the fraction $\frac{1\,584\,962\,501}{1\,000\,000\,000}$, so $\log_2 3$ is a fraction." The screen shows a rounded value. The true number has infinitely many decimals that never repeat, by @prop:logd-irrational. The fraction on the screen is close to $\log_2 3$, but it is not equal to it.
:::

## Fifths and octaves

In music, two notes an octave apart have frequencies in the ratio $2 : 1$. Two notes a fifth apart have frequencies in the ratio $3 : 2$. Start at a note and go up by fifths. After 12 fifths the frequency has been multiplied by $\left(\frac{3}{2}\right)^{12} \approx 129.7$. This is close to $2^7 = 128$, seven octaves, but not equal to it.

For the $m$-th fifth, let $t_m$ be the exponent with $2^{t_m} = \left(\frac{3}{2}\right)^m$. Then $t_m$ counts the octaves that the $m$ fifths span. @fig:logd-fifths shows $t_0, t_1, \ldots, t_{12}$ on a number line. The point $t_{12} \approx 7.02$ lies a little past 7.

::: figure fig:logd-fifths {fig=s18-logd-fifths width=1}
Twelve fifths and seven octaves. The marks above the line show the exponents $t_m$ with $2^{t_m} = \left(\frac{3}{2}\right)^m$, for $m = 0, 1, \ldots, 12$, at steps of about $0.585$. The marks below the line show the octaves $0, 1, \ldots, 7$. The twelfth fifth lands at about $7.02$, a little past the seventh octave.
:::

Can some number $m \ge 1$ of fifths span a whole number $n$ of octaves? Then $\left(\frac{3}{2}\right)^m = 2^n$, so $3^m = 2^{m + n}$. Again the left side is odd and the right side is even. So no chain of fifths ever closes exactly. Pianos split the octave into 12 equal steps of the ratio $2^{1/12}$, and they use 7 steps, $2^{7/12} \approx 1.4983$, in place of the fifth $1.5$. The small error is the price of a closed circle of 12 notes.

::: check chk:logd-estimate
1. Use $5^2 = 25 < 32 = 2^5$ to give a bound for $\log_2 5$. Is it a lower or an upper bound?
2. Use $3^4 = 81 < 100 = 10^2$ to give a bound for $\log 3$.
3. Why is $\log_2 8$ a fraction, while $\log_2 3$ is not?
4. Is $\left(\frac{3}{2}\right)^{12}$ larger or smaller than $2^7$? Compare $3^{12}$ with $2^{19}$.
:::
