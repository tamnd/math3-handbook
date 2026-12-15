---
title: "The exponent $\\frac{1}{n}$"
---

In S15 the exponent counted factors: $2^3 = 2 \cdot 2 \cdot 2$. Then the laws of exponents gave a meaning to $2^0$ and $2^{-3}$, where nothing is counted. We chose $2^0 = 1$ and $2^{-3} = \frac{1}{8}$ because no other choice keeps the laws true. We now do the same for the exponent $\frac{1}{2}$.

## What the laws demand

Suppose that the number $2^{1/2}$ has a meaning, and that the law $\left(a^m\right)^n = a^{mn}$ stays true for it. Then

$$\left(2^{1/2}\right)^2 = 2^{\frac{1}{2} \cdot 2} = 2^1 = 2.$$

So $2^{1/2}$ must be a number with the square 2: either $\sqrt{2}$ or $-\sqrt{2}$. The powers $2^n$ of S15 are all positive, so we take the positive one, $2^{1/2} = \sqrt{2}$. In the same way, $\left(2^{1/3}\right)^3 = 2$ forces $2^{1/3} = \sqrt[3]{2}$, the edge of the tank at the start of the chapter.

The law $a^m \cdot a^n = a^{m+n}$ gives the same answer: $2^{1/2} \cdot 2^{1/2} = 2^{1/2 + 1/2} = 2^1$. @fig:rtx-side-edge shows the meaning in pictures. The power $a^{1/2}$ is the side of a square of area $a$, and $a^{1/3}$ is the edge of a cube of volume $a$.

::: figure fig:rtx-side-edge {fig=s18-rtx-side-edge width=0.85}
(a) A square of area 5 has the side $5^{1/2} = \sqrt{5} \approx 2.24$. (b) A cube of volume 5 has the edge $5^{1/3} = \sqrt[3]{5} \approx 1.71$.
:::

::: definition def:rtx-unit-fraction (The exponent $\frac{1}{n}$)
Let $a > 0$ and let $n \ge 2$ be a whole number. Then $a^{1/n} = \sqrt[n]{a}$.
:::

So $81^{1/4} = 3$, $1000^{1/3} = 10$, $\left(\frac{1}{32}\right)^{1/5} = \frac{1}{2}$ and $7^{1/2} = \sqrt{7}$. By the definition, $a^{1/n}$ is positive and $\left(a^{1/n}\right)^n = a$.

We ask $a > 0$, even when $n$ is odd and $\sqrt[n]{a}$ makes sense for negative $a$. Section 4 shows what goes wrong with a negative base. For a negative number we keep the root sign, as in $\sqrt[3]{-8}$. For the base 0 we write $\sqrt[n]{0} = 0$ when we need it.

## Steps of a quarter

Take the base 16 and the exponents $0, \frac{1}{4}, \frac{1}{2}, \frac{3}{4}, 1$. Now $16^0 = 1$ and $16^1 = 16$. Next, $16^{1/4} = \sqrt[4]{16} = 2$ and $16^{1/2} = 4$. If the law $a^m \cdot a^n = a^{m+n}$ is to stay true, then $16^{3/4} = 16^{1/2} \cdot 16^{1/4} = 8$. Section 4 defines $16^{3/4}$ and gives the same value. So the values are $1, 2, 4, 8, 16$. Each step of $\frac{1}{4}$ in the exponent multiplies the value by the same factor 2, as @fig:rtx-quarters shows.

::: figure fig:rtx-quarters {fig=s18-rtx-quarters width=0.9}
Above, the exponents $0, \frac{1}{4}, \frac{1}{2}, \frac{3}{4}, 1$ in equal steps. Below, the powers of 16 at these exponents. Adding $\frac{1}{4}$ to the exponent multiplies the power by $16^{1/4} = 2$.
:::

This is the main idea of the chapter. Equal steps in the exponent give equal factors in the value. Chapter 4 builds the exponential functions on this idea.

## Roots of a number larger than 1

::: proposition prop:rtx-roots-to-one (The roots of a number larger than 1)
Let $a > 1$ and let $n \ge 1$ be a whole number. Then $a^{1/(n+1)} < a^{1/n}$, and all these roots are larger than 1. (For $n = 1$ we read $a^{1/1}$ as $a$.)
:::

::: proof
Let $x = a^{1/n}$ and $y = a^{1/(n+1)}$. Then $x > 1$: otherwise $0 < x \le 1$, and then $a = x^n \le 1$ by @prop:rtx-power-order, which is false. In the same way $y > 1$. Suppose that $y \ge x$. Then $y^{n+1} \ge x^{n+1}$ by @prop:rtx-power-order, and $x^{n+1} = x \cdot x^n > x^n$ because $x > 1$. So $a = y^{n+1} > x^n = a$, which is impossible. So $y < x$.
:::

So $2 > \sqrt{2} > \sqrt[3]{2} > \sqrt[4]{2} > \ldots > 1$. @fig:rtx-roots-of-two shows the first twelve roots of 2. They come closer and closer to 1. For example, $2^{1/12} \approx 1.0595$, and $2^{1/100} \approx 1.0070$.

::: figure fig:rtx-roots-of-two {fig=s18-rtx-roots-of-two width=0.8}
The roots $2^{1/n}$ for $n = 1, 2, \ldots, 12$. Each is smaller than the one before, and all are larger than 1.
:::

## Twelve equal steps in music

The root $2^{1/12}$ is in every piano. When a string vibrates twice as fast, its note sounds one octave higher. A piano splits each octave into 12 steps, and in the usual tuning each step multiplies the frequency by the same factor $f$. Twelve steps make one octave, so $f^{12} = 2$ and $f = 2^{1/12} \approx 1.0595$.

::: example ex:rtx-piano
The note A above the middle C of a piano has the frequency 440 hertz. Find the frequencies of the A one octave higher, and of the note 7 steps above the first A.

One octave higher, the frequency is $440 \cdot 2 = 880$ hertz. Seven steps multiply it by $\left(2^{1/12}\right)^7 = 2^{7/12} \approx 1.4983$. So the note has about $440 \cdot 1.4983 \approx 659.3$ hertz. The factor is close to $\frac{3}{2}$, and two notes with this ratio sound well together.
:::

@fig:rtx-semitones shows the twelve steps of one octave. The frequencies grow by equal factors, not by equal amounts.

::: figure fig:rtx-semitones {fig=s18-rtx-semitones width=0.95}
The frequencies of the 13 notes from A at 440 hertz to A at 880 hertz. Each bar is $2^{1/12}$ times as high as the bar before it, so the bars grow by equal factors. The dashed line joins the first and the last bar. All bars between them lie below it.
:::

::: check chk:rtx-unit-fractions
1. Compute $49^{1/2}$, $125^{1/3}$, $\left(\frac{16}{81}\right)^{1/4}$ and $0.00001^{1/5}$.
2. Explain with the laws of exponents why $10^{1/2}$ must be $\sqrt{10}$.
3. Which is larger, $3^{1/3}$ or $3^{1/4}$? Give a reason.
4. Use $2^{1/12} \approx 1.0595$ to find the frequency of the note one step above A at 440 hertz.
:::
