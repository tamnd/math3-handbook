---
title: Using sign charts
---

Many questions do not look like inequalities at first. Where does a formula with a square root have a value? Where is one graph above another? How large can a box be? In this section each of these questions becomes an inequality, and a sign chart answers it.

## Natural domains

The natural domain of a formula is the set of all $x$ at which the formula has a value (@def:dom-natural). A denominator must not be 0, and the number under a square root must not be negative. With a square root of a polynomial or of a quotient, this gives an inequality of Section 2 or Section 3.

::: example ex:sgn-domain (Three natural domains)
Find the natural domains of
$$ f(x) = \sqrt{x^3 - x^2 - 6x}, \qquad g(x) = \sqrt{\frac{x - 1}{x + 3}}, \qquad h(x) = \frac{1}{\sqrt{4 - x^2}}. $$

For $f$ we need $x^3 - x^2 - 6x \ge 0$. Since $x^3 - x^2 - 6x = x(x - 3)(x + 2)$, with the roots $-2$, 0 and 3 and the constant 1, the signs from right to left are $+$, $-$, $+$, $-$. So the natural domain is $[-2, 0] \cup [3, \infty)$.

For $g$ we need $\frac{x - 1}{x + 3} \ge 0$ and $x \ne -3$. By @prop:sgn-rational the quotient is positive on $(-\infty, -3)$ and on $(1, \infty)$, and 0 at 1. So the natural domain is $(-\infty, -3) \cup [1, \infty)$.

For $h$ we need $4 - x^2 \ge 0$ for the root, and $\sqrt{4 - x^2} \ne 0$ for the denominator. Together this is $4 - x^2 > 0$, or $(x - 2)(x + 2) < 0$. So the natural domain is $(-2, 2)$.
:::

## One graph above another

The point $(x, f(x))$ is above the point $(x, g(x))$ exactly when $f(x) > g(x)$, that is, when $f(x) - g(x) > 0$. So the set where the graph of $f$ is above the graph of $g$ is the solution set of $f(x) - g(x) > 0$. The two graphs meet where $f(x) - g(x) = 0$. We met this idea in @fig:sgn-compare and @fig:sgn-sqrt.

::: example ex:sgn-above (A cubic and a line)
Where is the graph of $y = x^3$ above the line $y = 4x$?

We solve $x^3 - 4x > 0$. Since $x^3 - 4x = x(x - 2)(x + 2)$, with the roots $-2$, 0 and 2, the signs from right to left are $+$, $-$, $+$, $-$. So the cubic is above the line on $(-2, 0) \cup (2, \infty)$, and below it on $(-\infty, -2) \cup (0, 2)$. The graphs meet at $x = -2$, 0 and 2.
:::

## Fences and boxes

::: example ex:sgn-fence (A fence)
A farmer has 40 m of fence for a rectangular pen. For which lengths of a side is the area at least 96 m²?

Let one side be $x$ metres. The two sides sum to half the fence, 20 m, so the other side is $20 - x$ metres, and $0 < x < 20$. We need $x(20 - x) \ge 96$, that is, $x^2 - 20x + 96 \le 0$. Since $x^2 - 20x + 96 = (x - 8)(x - 12)$, the solution set is $[8, 12]$. All of it lies in $(0, 20)$. So the side must be from 8 m to 12 m.
:::

::: example ex:sgn-box (The largest box)
From a sheet of card 16 cm by 10 cm, we cut a square of side $x$ cm at each corner. Then we fold up the sides to get an open box. Its volume is
$$ V(x) = x(16 - 2x)(10 - 2x) \text{ cm}^3, \qquad 0 < x < 5. $$
(a) Prove that $V(x) \le 144$, with equality only at $x = 2$. (b) For which $x$ is $V(x) \ge 112$?

(a) We expand: $V(x) = 4x^3 - 52x^2 + 160x$. Then
$$ V(x) - 144 = 4(x^3 - 13x^2 + 40x - 36). $$
The value of the cubic at 2 is $8 - 52 + 80 - 36 = 0$. Synthetic division by $x - 2$ gives the quotient $x^2 - 11x + 18 = (x - 2)(x - 9)$. So
$$ V(x) - 144 = 4(x - 2)^2(x - 9). $$
For $0 < x < 5$ the factor $x - 9$ is negative, and $(x - 2)^2 \ge 0$. So $V(x) - 144 \le 0$, with equality only when $x = 2$. The largest volume is 144 cm³, for $x = 2$ cm.

(b) In the same way, $V(x) - 112 = 4(x^3 - 13x^2 + 40x - 28)$, and the cubic has the root 1. Synthetic division gives the quotient $x^2 - 12x + 28$, with the roots $6 \pm 2\sqrt{2}$ by the quadratic formula. So
$$ V(x) - 112 = 4(x - 1)\left(x - 6 + 2\sqrt{2}\right)\left(x - 6 - 2\sqrt{2}\right). $$
The roots are $1 < 6 - 2\sqrt{2} < 6 + 2\sqrt{2}$, about 1, 3.17 and 8.83, and the signs from right to left are $+$, $-$, $+$, $-$. In $(0, 5)$ the solution set is $[1, 6 - 2\sqrt{2}]$. So the volume is at least 112 cm³ when $x$ is from 1 cm to about 3.17 cm. @fig:sgn-box shows both parts.
:::

::: figure fig:sgn-box {fig=s17-sgn-box width=0.8}
The volume $V(x) = x(16 - 2x)(10 - 2x)$ of the box for $0 < x < 5$. The graph touches the line $V = 144$ at $x = 2$ and is below it everywhere else. It is above the line $V = 112$ for $x$ from 1 to $6 - 2\sqrt{2} \approx 3.17$.
:::

::: pitfall pit:sgn-model-domain (Solutions that do not fit the problem)
In @ex:sgn-box (b), the inequality $V(x) \ge 112$ on the whole number line also has the solutions $x \ge 6 + 2\sqrt{2} \approx 8.83$. For example, $V(10) = 10 \cdot (-4) \cdot (-10) = 400$. But for $x = 10$ the sides $16 - 2x$ and $10 - 2x$ are negative, and there is no box. In a word problem, first write the conditions on $x$, here $0 < x < 5$. Then keep only the solutions that satisfy them.
:::

## The two means

In @ex:sgn-fence, the square pen with side 10 m has the largest area, 100 m². This is a case of an inequality between two means.

::: definition def:sgn-means (Geometric mean)
Let $a \ge 0$ and $b \ge 0$. The **geometric mean** of $a$ and $b$ is $\sqrt{ab}$. The average $\frac{a + b}{2}$ is also called the arithmetic mean of $a$ and $b$.
:::

For example, the geometric mean of 4 and 9 is $\sqrt{36} = 6$, and their average is 6.5. S15 proved that the average is never less than the geometric mean (@prop:mm-mean): $\frac{a + b}{2} \ge \sqrt{ab}$, with equality exactly when $a = b$. The proof is short: $\frac{a + b}{2} - \sqrt{ab} = \frac{1}{2}\left(\sqrt{a} - \sqrt{b}\right)^2 \ge 0$. A sign chart gives a related inequality.

::: proposition prop:sgn-reciprocal (A number and its reciprocal)
For every $x > 0$, $x + \frac{1}{x} \ge 2$, with equality only for $x = 1$. For every $x < 0$, $x + \frac{1}{x} \le -2$, with equality only for $x = -1$.
:::

::: proof
For $x \ne 0$,
$$ x + \frac{1}{x} - 2 = \frac{x^2 - 2x + 1}{x} = \frac{(x - 1)^2}{x}. $$
The numerator is positive for $x \ne 1$ and 0 for $x = 1$. By @prop:sgn-quotient the quotient has the sign of $x$ when $x \ne 1$. So for $x > 0$ it is not negative, and it is 0 only for $x = 1$. For $x < 0$, apply this to $-x > 0$: $(-x) + \frac{1}{-x} \ge 2$, with equality only for $-x = 1$. Multiply by $-1$ (@prop:ine-moves).
:::

The case $x > 0$ is also the inequality of the means for $a = x$ and $b = \frac{1}{x}$, since then $\sqrt{ab} = 1$.

::: example ex:sgn-means-non (Non-example: negative numbers)
The inequality of the means needs $a \ge 0$ and $b \ge 0$. For $a = b = -4$, the number $\sqrt{ab} = \sqrt{16} = 4$ has a value, but the average is $-4 < 4$. In the same way, $x + \frac{1}{x} \ge 2$ is false for $x = -1$, where the left side is $-2$. This is the second part of @prop:sgn-reciprocal.
:::

::: check chk:sgn-uses
1. Find the natural domain of $\sqrt{x^2 - 5x + 4}$.
2. Where is the graph of $y = x^2$ above the line $y = x + 2$?
3. A pen against a long wall has a fence on three sides, with 30 m of fence in all. The two sides that meet the wall are $x$ metres long. For which $x$ is the area at least 100 m²?
:::
