---
title: "Rational exponents"
---

We know $a^{1/n}$. What should $8^{2/3}$ be? The exponent $\frac{2}{3}$ is $2 \cdot \frac{1}{3}$, so the law $\left(a^m\right)^n = a^{mn}$ suggests $8^{2/3} = \left(8^{1/3}\right)^2 = 2^2 = 4$. It also suggests $8^{2/3} = \left(8^2\right)^{1/3} = \sqrt[3]{64} = 4$. Both ways give 4, and @prop:rtx-power-root of Section 2 says that they always agree.

## The definition

::: definition def:rtx-rational-exponent (Rational exponent)
Let $a > 0$. Let $m$ be an integer and $n \ge 1$ a whole number. The power of $a$ with the **rational exponent** $\frac{m}{n}$ is

$$a^{m/n} = \left(\sqrt[n]{a}\right)^m = \sqrt[n]{a^m}.$$
:::

For $n = 1$ this is the power $a^m$ of S15, and for $m = 1$ it is $a^{1/n}$ of Section 3. The two forms in the definition are equal by @prop:rtx-power-root. Every power $a^{m/n}$ is positive.

::: example ex:rtx-compute
Compute (a) $8^{2/3}$, (b) $27^{-4/3}$, (c) $\left(\frac{1}{16}\right)^{3/4}$ and (d) $32^{0.4}$.

(a) $8^{2/3} = \left(\sqrt[3]{8}\right)^2 = 2^2 = 4$.

(b) $27^{-4/3} = \left(\sqrt[3]{27}\right)^{-4} = 3^{-4} = \frac{1}{81}$.

(c) $\left(\frac{1}{16}\right)^{3/4} = \left(\frac{1}{2}\right)^3 = \frac{1}{8}$.

(d) $0.4 = \frac{2}{5}$, so $32^{0.4} = \left(\sqrt[5]{32}\right)^2 = 2^2 = 4$.
:::

## One fraction, many names

The fraction $\frac{2}{3}$ is also $\frac{4}{6}$ and $\frac{-6}{-9}$. A definition that uses $m$ and $n$ must give the same power for every name of the fraction. Otherwise $8^{2/3}$ would have two values.

::: proposition prop:rtx-well-defined (The power does not depend on the name of the fraction)
Let $a > 0$. If $\frac{m}{n} = \frac{p}{q}$, with whole numbers $n, q \ge 1$, then $a^{m/n} = a^{p/q}$.
:::

::: proof
Let $x = a^{m/n}$ and $y = a^{p/q}$. By the definition, $x > 0$ and $x^n = a^m$, and in the same way $y > 0$ and $y^q = a^p$. Then $x^{nq} = \left(x^n\right)^q = a^{mq}$ and $y^{nq} = \left(y^q\right)^n = a^{pn}$. From $\frac{m}{n} = \frac{p}{q}$ we get $mq = pn$. So $x^{nq} = y^{nq}$, and $x$ and $y$ are positive. By @prop:rtx-power-order, $x = y$.
:::

## The laws for rational exponents

::: theorem thm:rtx-laws (The laws of exponents for rational exponents)
Let $a > 0$ and $b > 0$, and let $r$ and $s$ be rational numbers. Then

1. $a^r \cdot a^s = a^{r+s}$;
2. $\dfrac{a^r}{a^s} = a^{r-s}$;
3. $\left(a^r\right)^s = a^{rs}$;
4. $(ab)^r = a^r b^r$;
5. $\left(\dfrac{a}{b}\right)^r = \dfrac{a^r}{b^r}$.
:::

::: proof
The idea is to write every power as an integer power of one root, and then use the laws for integer exponents (@thm:exp-laws-integers).

1 and 2. Write $r = \frac{m}{n}$ and $s = \frac{p}{n}$ with one denominator $n$, and let $u = \sqrt[n]{a}$. By the definition, $a^r = u^m$ and $a^s = u^p$. So $a^r a^s = u^{m+p} = a^{(m+p)/n} = a^{r+s}$, and $\frac{a^r}{a^s} = u^{m-p} = a^{r-s}$.

3. Write $r = \frac{m}{n}$ and $s = \frac{p}{q}$, and let $u = \sqrt[nq]{a}$, so $u^{nq} = a$. Then $a^r = a^{mq/(nq)} = u^{mq}$ by @prop:rtx-well-defined. Let $v = \left(a^r\right)^{1/q}$. It is positive and $v^q = a^r = u^{mq} = \left(u^m\right)^q$, so $v = u^m$ by @prop:rtx-power-order. So $\left(a^r\right)^s = v^p = u^{mp} = a^{mp/(nq)} = a^{rs}$.

4. Write $r = \frac{m}{n}$. By @prop:rtx-product, $\sqrt[n]{ab} = \sqrt[n]{a} \cdot \sqrt[n]{b}$. Take the power $m$ of both sides, and use $(uv)^m = u^m v^m$.

5. The same proof with @prop:rtx-quotient.
:::

So all the laws of S15 stay true. We use them to simplify expressions with roots.

::: example ex:rtx-laws
Simplify, for $x > 0$: (a) $\sqrt{x} \cdot \sqrt[3]{x}$, (b) $\dfrac{x^{3/4}}{x^{1/4}}$, (c) $\left(x^{2/3}\right)^{9}$ and (d) $\sqrt[3]{x\sqrt{x}}$.

(a) $x^{1/2} \cdot x^{1/3} = x^{1/2 + 1/3} = x^{5/6} = \sqrt[6]{x^5}$.

(b) $x^{3/4 - 1/4} = x^{1/2} = \sqrt{x}$.

(c) $x^{(2/3) \cdot 9} = x^6$.

(d) $x\sqrt{x} = x^{1} \cdot x^{1/2} = x^{3/2}$, so $\sqrt[3]{x\sqrt{x}} = \left(x^{3/2}\right)^{1/3} = x^{1/2} = \sqrt{x}$.
:::

## Paper sizes

A sheet of A4 paper measures about 210 mm by 297 mm. The sizes A0, A1, A2 and so on follow two rules. A0 has the area $1 \text{ m}^2$. Cutting a sheet into two equal halves, with a cut across the middle of its long side, gives the next size, and the halves have the same shape as the sheet. @fig:rtx-paper shows the cuts.

::: figure fig:rtx-paper {fig=s18-rtx-paper width=0.75}
A sheet of A0 cut into A1, A2, A3, A4 and A5. Each cut halves the area and keeps the shape: the long side is $\sqrt{2}$ times the short side.
:::

::: example ex:rtx-paper
Find the sides of A0 and of A4.

Let the sides of a sheet be $x$ and $y$, with $y > x$. Half the sheet has the sides $\frac{y}{2}$ and $x$, and the same shape means $\frac{y}{x} = \frac{x}{y/2}$. So $y^2 = 2x^2$ and $y = 2^{1/2} x$. For A0, $xy = 2^{1/2}x^2 = 1$, so $x^2 = 2^{-1/2}$ and

$$x = 2^{-1/4} \approx 0.841 \text{ m}, \qquad y = 2^{1/2} \cdot 2^{-1/4} = 2^{1/4} \approx 1.189 \text{ m}.$$

A4 comes after 4 cuts, and two cuts halve each side. So A4 has the sides $2^{-1/4} \cdot 2^{-2} = 2^{-9/4} \approx 0.210$ m and $2^{1/4} \cdot 2^{-2} = 2^{-7/4} \approx 0.297$ m, the 210 mm by 297 mm of the sheet.
:::

## Why the base must be positive

::: pitfall pit:rtx-negative-base (What is $(-8)^{1/3}$?)
It is tempting to write $(-8)^{1/3} = \sqrt[3]{-8} = -2$. But $\frac{1}{3} = \frac{2}{6}$, and the definition with $\frac{2}{6}$ would give $(-8)^{2/6} = \sqrt[6]{(-8)^2} = \sqrt[6]{64} = 2$. One power cannot have the two values $-2$ and 2. For a negative base, @prop:rtx-well-defined fails, and so do the laws: $\left((-8)^2\right)^{1/2} = 8$, not $-8$. So the book uses rational exponents only for a positive base. For the cube root of a negative number, write $\sqrt[3]{-8}$ with the root sign.
:::

@fig:rtx-negative-base shows the two paths from $-8$ that end at different numbers.

::: figure fig:rtx-negative-base {fig=s18-rtx-negative-base width=0.9}
Two paths from $-8$. Above, the cube root gives $-2$. Below, the square gives 64 and the sixth root gives 2. The exponents $\frac{1}{3}$ and $\frac{2}{6}$ are equal, but the paths end at different numbers.
:::

Many calculators give an error for $(-8)^{1/3}$, and some give a complex number, which you meet in S23. Both answers respect the rule of this section.

## Points on a curve

For the base 2 we now know $2^x$ at every rational $x$. @fig:rtx-points shows the points $(x, 2^x)$ for $x$ in steps of $\frac{1}{4}$. They lie on a smooth rising curve. Between them are gaps, at irrational numbers such as $x = \sqrt{2}$. Chapter 3 fills the gaps.

::: figure fig:rtx-points {fig=s18-rtx-points width=0.8}
The points $\left(x, 2^x\right)$ for $x = -2, -\frac{7}{4}, \ldots, 3$, in steps of $\frac{1}{4}$. The large dots have whole exponents. What is $2^x$ at $x = \sqrt{2}$, between two dots?
:::

::: check chk:rtx-rational
1. Compute $9^{3/2}$, $16^{-3/4}$, $\left(\frac{27}{8}\right)^{2/3}$ and $100^{0.5}$.
2. Write as a power of $x$, for $x > 0$: $\sqrt[4]{x^3}$, $\dfrac{1}{\sqrt[3]{x}}$ and $x^2\sqrt{x}$.
3. Simplify $\left(a^{1/2} b^{1/3}\right)^6$ for $a, b > 0$.
4. Which of $2^{2/3}$, $4^{1/3}$ and $8^{2/9}$ are equal? Give a reason.
:::
