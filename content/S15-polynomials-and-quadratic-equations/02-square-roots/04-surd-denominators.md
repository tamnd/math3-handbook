---
title: Surds in the denominator
---

What is $\frac{1}{\sqrt{2}}$ as a decimal? Before calculators, people had to divide 1 by $1.41421356$ by hand, which is long work. But $\frac{1}{\sqrt{2}} = \frac{\sqrt{2}}{2}$, since $\frac{1}{\sqrt{2}} \cdot \frac{\sqrt{2}}{\sqrt{2}} = \frac{\sqrt{2}}{2}$. Half of $1.41421356$ is $0.70710678$, and this is easy to find by hand. A fraction with a whole number in the denominator is easier to compute, to compare and to add.

::: definition def:surd-rationalize (Rationalize the denominator)
To **rationalize the denominator** of a fraction is to write the fraction in a form whose denominator is a rational number, with no root in it.
:::

## One root in the denominator

When the denominator is $k\sqrt{b}$ with $b > 0$, we multiply the numerator and the denominator by $\sqrt{b}$. The value does not change, because we multiply by $\frac{\sqrt{b}}{\sqrt{b}} = 1$. The denominator becomes $k\sqrt{b}\sqrt{b} = kb$.

::: example ex:surd-one-root
(a) $\dfrac{6}{\sqrt{3}} = \dfrac{6\sqrt{3}}{\sqrt{3}\sqrt{3}} = \dfrac{6\sqrt{3}}{3} = 2\sqrt{3}$.

(b) $\dfrac{5}{2\sqrt{5}} = \dfrac{5\sqrt{5}}{2 \cdot 5} = \dfrac{\sqrt{5}}{2}$.

(c) $\sqrt{\dfrac{2}{3}} = \dfrac{\sqrt{2}}{\sqrt{3}} = \dfrac{\sqrt{2}\sqrt{3}}{3} = \dfrac{\sqrt{6}}{3}$.

(d) $\dfrac{1}{\sqrt{8}} = \dfrac{1}{2\sqrt{2}} = \dfrac{\sqrt{2}}{4}$. Here we first simplify $\sqrt{8}$. Then a factor $\sqrt{2}$ is enough, and the numbers stay small.
:::

::: example ex:surd-not-rationalized
The fraction $\frac{\sqrt{3}}{\sqrt{12}}$ has a root in its denominator, so its denominator is not rationalized. But it is not a surd at all: by the quotient rule, $\frac{\sqrt{3}}{\sqrt{12}} = \sqrt{\frac{3}{12}} = \sqrt{\frac{1}{4}} = \frac{1}{2}$. Always simplify first.
:::

## A sum in the denominator

What about $\frac{1}{\sqrt{3} - 1}$? If we multiply by $\sqrt{3}$, the denominator becomes $3 - \sqrt{3}$, which still has a root. The trick is to multiply by $\sqrt{3} + 1$. In @ex:surd-expand (d) we saw that such a product loses its roots. Here,
$$ \left(\sqrt{3} - 1\right)\left(\sqrt{3} + 1\right) = 3 + \sqrt{3} - \sqrt{3} - 1 = 2. $$

::: definition def:surd-conjugate (Conjugate surd)
Let $p$, $q$ and $r$ be rational numbers with $r > 0$, $q \ne 0$, and $\sqrt{r}$ a surd. The **conjugate surd** of $p + q\sqrt{r}$ is $p - q\sqrt{r}$. In the same way, the conjugate of $\sqrt{a} + \sqrt{b}$ is $\sqrt{a} - \sqrt{b}$.
:::

So the conjugate of $2 + 3\sqrt{5}$ is $2 - 3\sqrt{5}$, the conjugate of $\sqrt{3} - 1 = -1 + \sqrt{3}$ is $-1 - \sqrt{3}$, and the conjugate of $\sqrt{7} - \sqrt{2}$ is $\sqrt{7} + \sqrt{2}$. The sign changes only in front of the surd part. For $\sqrt{3} - 1$ we may use $\sqrt{3} + 1$ too: it is $-1$ times the conjugate, and it does the same job.

::: example ex:surd-not-conjugate
The number $-2 - 3\sqrt{5}$ is not the conjugate of $2 + 3\sqrt{5}$: both signs changed, so it is the opposite number. The product $\left(2 + 3\sqrt{5}\right)\left(-2 - 3\sqrt{5}\right) = -\left(2 + 3\sqrt{5}\right)^2 = -49 - 12\sqrt{5}$ still has a root.
:::

::: proposition prop:surd-conjugate-product (A surd times its conjugate)
Let $p$, $q$ and $r$ be rational numbers with $r \ge 0$. Then
$$ \left(p + q\sqrt{r}\right)\left(p - q\sqrt{r}\right) = p^2 - q^2 r, $$
and this number is rational. If $\sqrt{r}$ is a surd and $p$ and $q$ are not both 0, the number is not 0.
:::

::: proof
We expand by the distributive law:
$$ \left(p + q\sqrt{r}\right)\left(p - q\sqrt{r}\right) = p^2 - pq\sqrt{r} + pq\sqrt{r} - q^2\left(\sqrt{r}\right)^2 = p^2 - q^2 r. $$
The middle terms cancel. The result is made of rational numbers by products and a difference, so it is rational. Now suppose that $\sqrt{r}$ is a surd and $p^2 - q^2 r = 0$. If $q \ne 0$, then $r = \frac{p^2}{q^2}$, so $\sqrt{r} = \left|\frac{p}{q}\right|$ by @prop:surd-sqrt-square. This is a rational number, which is false for a surd. So $q = 0$, and then $p^2 = 0$ gives $p = 0$.
:::

@fig:surd-conjugate shows the identity behind the proof, for positive numbers $x > y$: $(x + y)(x - y) = x^2 - y^2$. Chapter 4 studies this identity, the difference of squares, in full.

::: figure fig:surd-conjugate {fig=s15-surd-conjugate width=0.9}
(a) A square of side $x$ with a square of side $y$ cut from its corner leaves the area $x^2 - y^2$. (b) Cut the dark strip off, turn it, and put it at the right end of the light part. The result is a rectangle with the sides $x + y$ and $x - y$. So $(x + y)(x - y) = x^2 - y^2$. With $x = \sqrt{3}$ and $y = 1$ it gives $\left(\sqrt{3} + 1\right)\left(\sqrt{3} - 1\right) = 2$.
:::

To rationalize a denominator $p + q\sqrt{r}$, we multiply the numerator and the denominator by its conjugate surd. The proposition says that the new denominator is rational and not 0.

::: example ex:surd-conjugate
(a) $\dfrac{1}{\sqrt{3} - 1} = \dfrac{\sqrt{3} + 1}{\left(\sqrt{3} - 1\right)\left(\sqrt{3} + 1\right)} = \dfrac{\sqrt{3} + 1}{3 - 1} = \dfrac{\sqrt{3} + 1}{2}$.

(b) $\dfrac{4}{3 + \sqrt{5}} = \dfrac{4\left(3 - \sqrt{5}\right)}{9 - 5} = 3 - \sqrt{5}$.

(c) $\dfrac{\sqrt{2}}{\sqrt{6} + \sqrt{2}} = \dfrac{\sqrt{2}\left(\sqrt{6} - \sqrt{2}\right)}{6 - 2} = \dfrac{\sqrt{12} - 2}{4} = \dfrac{2\sqrt{3} - 2}{4} = \dfrac{\sqrt{3} - 1}{2}$.

(d) $\dfrac{1 + \sqrt{2}}{1 - \sqrt{2}} = \dfrac{\left(1 + \sqrt{2}\right)^2}{1 - 2} = -\left(3 + 2\sqrt{2}\right) = -3 - 2\sqrt{2}$.
:::

Let us check (a) with decimals. The left side is $\frac{1}{0.7320508} \approx 1.3660$, and the right side is $\frac{2.7320508}{2} \approx 1.3660$. They agree.

::: pitfall pit:surd-conjugate-sign (Does the denominator always become positive?)
No, and that is not a fault. In @ex:surd-conjugate (d) the new denominator is $1 - 2 = -1$. A negative denominator is fine; we move its sign to the front. The fault to avoid is to change the sign only in the denominator: the numerator must be multiplied by the same conjugate.
:::

## Comparing surds with a conjugate

The conjugate also helps to compare surds that are close together.

::: example ex:surd-compare-conjugate
Which is larger, $\sqrt{11} - \sqrt{10}$ or $\sqrt{10} - \sqrt{9}$? Each difference $\sqrt{n + 1} - \sqrt{n}$ is positive, and we multiply it by $\frac{\sqrt{n + 1} + \sqrt{n}}{\sqrt{n + 1} + \sqrt{n}} = 1$:
$$ \sqrt{n + 1} - \sqrt{n} = \frac{(n + 1) - n}{\sqrt{n + 1} + \sqrt{n}} = \frac{1}{\sqrt{n + 1} + \sqrt{n}}. $$
For $n = 10$ the denominator $\sqrt{11} + \sqrt{10}$ is larger than the denominator $\sqrt{10} + \sqrt{9}$ for $n = 9$. A larger denominator gives a smaller fraction. So $\sqrt{11} - \sqrt{10} < \sqrt{10} - \sqrt{9}$.
:::

The example explains @fig:surd-graph. The steps $\sqrt{n + 1} - \sqrt{n}$ become smaller as $n$ grows, so the graph of $y = \sqrt{x}$ rises more and more slowly.

::: check chk:surd-denominators
1. Rationalize the denominators: $\dfrac{10}{\sqrt{5}}$, $\dfrac{3}{2\sqrt{6}}$, $\dfrac{1}{\sqrt{12}}$.
2. Write the conjugate surd of $5 - 2\sqrt{3}$, and compute the product of the two.
3. Rationalize the denominator of $\dfrac{2}{\sqrt{5} + 1}$.
:::
