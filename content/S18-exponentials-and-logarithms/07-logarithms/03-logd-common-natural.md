---
title: "The two logarithms on a calculator"
---

Every base $b > 0$ with $b \ne 1$ gives a logarithm. Two bases are special. The base 10 matches our numerals, and the base $e$ of Chapter 6 matches calculus. Each has its own button on a calculator.

## The common logarithm

::: definition def:logd-common (Common logarithm)
The **common logarithm** of a number $y > 0$ is its logarithm to the base 10. We write it $\log y$, with no base:
$$\log y = \log_{10} y.$$
:::

The common logarithms of the powers of 10 are whole numbers: $\log 10^k = k$, by @prop:logd-cancel. So $\log 1000 = 3$, $\log 1 = 0$ and $\log 0.01 = -2$. Between two powers of 10 the common logarithm lies between two whole numbers. For example, $10 < 50 < 100$, so $1 < \log 50 < 2$. A calculator gives $\log 50 \approx 1.699$.

@fig:logd-common shows the common logarithm as a scale. The numbers $1, 10, 100, 1000$ stand at equal distances. The numbers between them crowd together towards the right end of each step.

::: figure fig:logd-common {fig=s18-logd-common width=1}
A scale of common logarithms. Each number $y$ stands at the distance $\log y$ from the left end. The powers $1, 10, 100, 1000$ are at $0, 1, 2, 3$. The numbers $2, 3, \ldots, 9$ stand at $\log 2 \approx 0.301$, $\log 3 \approx 0.477$, and so on, closer and closer together.
:::

The value $\log 2 \approx 0.301$ can be found without a calculator. Since $2^{10} = 1024$ is a little more than $10^3 = 1000$, the power $2^{10}$ is close to $10^3$, and so $2$ is close to $10^{0.3}$. In fact $10^{0.3} < 2$, because $10^3 < 2^{10}$ (@prop:logd-compare). So $\log 2$ is a little more than $0.3$.

## The number of digits

Scientific notation (S15) writes a positive number as $a \cdot 10^k$ with $1 \le a < 10$ and a whole number $k$. The common logarithm reads off the exponent $k$, and so it counts the digits of a whole number.

::: proposition prop:logd-digits (The number of digits)
Let $n \ge 1$ be a whole number, and let $k$ be the whole number with $k \le \log n < k + 1$. Then $n$ has exactly $k + 1$ digits.
:::

::: proof
A whole number $n$ has exactly $k + 1$ digits when $10^k \le n < 10^{k+1}$. The smallest number with $k + 1$ digits is $10^k$, a 1 with $k$ zeros, and the largest is $10^{k+1} - 1$. So we show that $k \le \log n < k + 1$ implies $10^k \le n < 10^{k+1}$.

By @prop:logd-cancel, $n = 10^{\log n}$. The rule of order for the base 10 (@prop:rexp-order-real) turns $k \le \log n$ into $10^k \le 10^{\log n} = n$, and $\log n < k + 1$ into $n < 10^{k+1}$.
:::

In words: the number of digits of $n$ is the whole part of $\log n$, plus 1. For example, $\log 365 \approx 2.56$, and 365 has 3 digits. @fig:logd-digits shows the rule as a staircase.

::: figure fig:logd-digits {fig=s18-logd-digits width=0.85}
The number of digits of $n$ against $\log n$. The count jumps by 1 each time $\log n$ passes a whole number, at $n = 10$, $100$, $1000$ and $10\,000$. Between the jumps the count stays the same.
:::

::: example ex:logd-power-digits
How many digits does $2^{100}$ have? Since $2 = 10^{\log 2}$, the law of the power of a power gives $2^{100} = 10^{100 \log 2}$. So $\log 2^{100} = 100 \log 2$, by @prop:logd-cancel. With $\log 2 = 0.30103\ldots$ we get $\log 2^{100} = 30.103\ldots$ The whole part is 30, so $2^{100}$ has 31 digits. In fact $2^{100} = 1\,267\,650\,600\,228\,229\,401\,496\,703\,205\,376$.
:::

The same steps count the digits of numbers too large for any screen. In 2024 the largest known prime number was $2^{136\,279\,841} - 1$. Its common logarithm is a little less than $136\,279\,841 \cdot \log 2 \approx 41\,024\,319.95$, and its whole part is $41\,024\,319$. So the prime has $41\,024\,320$ digits.

::: pitfall pit:logd-digits-round
A student says: "$\log 2^{100} \approx 30.1$, so $2^{100}$ has 30 digits." The number of digits is the whole part of the logarithm plus 1, not the logarithm rounded. The number 10 itself has $\log 10 = 1$ and 2 digits. Count small cases to check the rule.
:::

## The natural logarithm

::: definition def:logd-natural (Natural logarithm)
The **natural logarithm** of a number $y > 0$ is its logarithm to the base $e$. We write it $\ln y$:
$$\ln y = \log_e y.$$
:::

So $\ln y = x$ means $e^x = y$. In particular $\ln 1 = 0$, $\ln e = 1$ and $\ln e^x = x$ for every real $x$, by @prop:logd-cancel. The natural exponential function of Chapter 6, also written $\exp x$, and the natural logarithm undo each other. A calculator gives $\ln 2 \approx 0.693$, $\ln 3 \approx 1.099$ and $\ln 10 \approx 2.303$. The letters "ln" stand for the Latin words *logarithmus naturalis*, the natural logarithm.

## The slope of 2 to the x

Chapter 6 found the slope of $y = e^x$ at the point $(0, 1)$: it is 1. For the base 2, the chords from $(0, 1)$ to $(h, 2^h)$ have slopes that come close to $0.693$.

| $h$ | 1 | 0.5 | 0.1 | 0.01 | 0.001 |
|---|---|---|---|---|---|
| $\frac{2^h - 1}{h}$ | 1 | 0.828 | 0.718 | 0.696 | 0.6934 |

The natural logarithm explains this number. Since $2 = e^{\ln 2}$, every power of 2 is a power of $e$: $2^h = \left(e^{\ln 2}\right)^h = e^{h \ln 2}$. So the graph of $2^x$ is the graph of $e^x$ with the $x$-axis stretched, and its slope at $(0, 1)$ is $\ln 2$ times the slope of $e^x$. The next proposition makes this exact for a row of chords.

::: proposition prop:logd-slope (The chords of b to the x at (0, 1))
Let $b > 1$ and $c = \ln b$. For every whole number $k \ge 2$, put $h = \frac{1}{kc}$. Then
$$c < \frac{b^h - 1}{h} < c \cdot \frac{k}{k - 1}.$$
:::

::: proof
By @prop:logd-cancel, $b = e^c$. If $c \le 0$, the rule of order would give $b = e^c \le e^0 = 1$. So $c > 0$ and $h > 0$. The law of the power of a power gives $b^h = e^{ch} = e^{1/k}$. By @prop:enum-chord with the step $\frac{1}{k}$,
$$1 + \frac{1}{k} < e^{1/k} < \frac{k}{k - 1}.$$
Subtract 1: $\frac{1}{k} < b^h - 1 < \frac{1}{k - 1}$. Divide by $h = \frac{1}{kc}$, which multiplies by $kc$: $c < \frac{b^h - 1}{h} < \frac{kc}{k - 1}$.
:::

As $k$ grows, the factor $\frac{k}{k-1}$ comes close to 1, and both bounds come close to $\ln b$. So the slope of $y = b^x$ at $(0, 1)$ is $\ln b$: about $0.693$ for the base 2 and about $1.099$ for the base 3, as Chapter 6 promised. @fig:logd-slope shows the chords. N1 Calculus proves that every chord, not only this row, gives the same limit.

::: figure fig:logd-slope {fig=s18-logd-slope width=0.85}
The chords of $y = 2^x$ from $(0, 1)$ to the points at $h = 1$, $\frac{1}{2}$ and $\frac{1}{4}$, with the slopes $1$, $0.83$ and $0.76$. The dashed line through $(0, 1)$ has the slope $\ln 2 \approx 0.693$. It touches the curve at $(0, 1)$.
:::

::: check chk:logd-common-natural
1. Compute $\log 100\,000$, $\log 0.001$, $\ln e^5$ and $\ln 1$.
2. Between which two whole numbers lies $\log 4321$? How many digits does 4321 have?
3. Given $\log 3 \approx 0.4771$, how many digits does $3^{50}$ have?
4. Is $\ln 10$ larger or smaller than $\log 10$? Give a reason.
:::
