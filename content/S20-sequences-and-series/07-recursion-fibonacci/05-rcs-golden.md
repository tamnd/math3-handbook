---
title: "The golden ratio"
---

The Fibonacci numbers grow fast, but they grow in a steady way. Divide each Fibonacci number by the one before it. The table shows the ratios $F_{n+1} / F_n$.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| $F_{n+1} / F_n$ | $\frac11$ | $\frac21$ | $\frac32$ | $\frac53$ | $\frac85$ | $\frac{13}{8}$ | $\frac{21}{13}$ | $\frac{34}{21}$ | $\frac{55}{34}$ | $\frac{89}{55}$ |
| decimal | 1 | 2 | 1.5 | 1.6667 | 1.6 | 1.625 | 1.6154 | 1.6190 | 1.6176 | 1.6182 |

The ratios jump up and down, and the jumps get smaller. @fig:rcs-ratios shows that the ratios settle near the number 1.618.

::: figure fig:rcs-ratios {fig=s20-rcs-ratios width=0.75}
The ratios $F_{n+1} / F_n$ for $n = 1$ to $12$. They lie on the two sides of the dashed line at $\phi \approx 1.618$, in turn above and below, and they come closer to it at each step.
:::

## The number that the ratios approach

Let $x_n = F_{n+1} / F_n$. Divide the rule $F_{n+2} = F_{n+1} + F_n$ by $F_{n+1}$:
$$ x_{n+1} = \frac{F_{n+2}}{F_{n+1}} = 1 + \frac{F_n}{F_{n+1}} = 1 + \frac{1}{x_n}. $$
So the ratios follow a recursive rule of their own: they are the iterates of the function $g(x) = 1 + \frac1x$, from the start $x_1 = 1$. If the ratios settle near a number $x$, then $x$ must be a fixed point of $g$, with $x = 1 + \frac1x$. Multiply by $x$:
$$ x^2 = x + 1, \qquad x^2 - x - 1 = 0. $$
By @thm:qf-formula, this [[quadratic-equation]] has the roots $\frac{1 + \sqrt5}{2}$ and $\frac{1 - \sqrt5}{2}$. The ratios are positive, so only the first root can be their limit.

::: definition def:rcs-golden (Golden ratio)
The **golden ratio** is the number
$$ \phi = \frac{1 + \sqrt5}{2} \approx 1.6180339887. $$
It is the positive root of $x^2 = x + 1$. We write $\psi = \frac{1 - \sqrt5}{2} \approx -0.6180339887$ for the other root.
:::

The two roots have the sum $\phi + \psi = 1$ and the product $\phi\psi = -1$. So $\psi = -\frac{1}{\phi}$ and $\phi - 1 = \frac{1}{\phi}$. In decimals, $\frac{1}{\phi} \approx 0.618$ and $\phi^2 = \phi + 1 \approx 2.618$: the three numbers have the same digits after the point.

A rectangle with sides in the ratio $\phi : 1$ is a golden rectangle. Cut a square from it, and the rectangle that stays has sides $1$ and $\phi - 1 = \frac1\phi$. Its ratio is again $\phi : 1$. @fig:rcs-rectangle shows the cuts. The rectangles of squares in @fig:rcs-squares are near to golden rectangles: $\frac{13}{8} = 1.625$.

::: figure fig:rcs-rectangle {fig=s20-rcs-rectangle width=0.5}
A golden rectangle with sides $\phi$ and 1. Cut a square of side 1 from it. The rectangle that stays is again golden, and so we can cut again and again.
:::

The name is younger than the number. Euclid, in Book VI of his Elements, cut a line in "extreme and mean ratio": the whole is to the longer part as the longer part is to the shorter part. This ratio is $\phi$. Kepler wrote in a letter of 1609 that the ratios of neighbour Fibonacci numbers come near to this ratio. The term "golden section" appears in print in 1835, in a book of Martin Ohm [@oconnor2001gr].

## Binet's formula

The powers of $\phi$ and $\psi$ follow the Fibonacci rule. From $\phi^2 = \phi + 1$, multiply by $\phi^n$ and get $\phi^{n+2} = \phi^{n+1} + \phi^n$. The same holds for $\psi$. This gives an explicit formula for the Fibonacci numbers.

::: theorem thm:rcs-binet (Binet's formula)
For every $n \ge 1$,
$$ F_n = \frac{\phi^n - \psi^n}{\sqrt5}. $$
:::

::: proof
Let $G_n = \frac{\phi^n - \psi^n}{\sqrt5}$. Then $G_1 = \frac{\phi - \psi}{\sqrt5} = \frac{\sqrt5}{\sqrt5} = 1$. Also $\phi^2 - \psi^2 = (\phi - \psi)(\phi + \psi) = \sqrt5 \cdot 1$, so $G_2 = 1$. And
$$ G_{n+1} + G_n = \frac{(\phi^{n+1} + \phi^n) - (\psi^{n+1} + \psi^n)}{\sqrt5} = \frac{\phi^{n+2} - \psi^{n+2}}{\sqrt5} = G_{n+2}. $$
So $(G_n)$ has the first terms 1 and 1 and follows the Fibonacci rule. By @prop:rcs-two-start, $G_n = F_n$ for every $n$. Chapter 8 writes this argument as a proof by induction.
:::

The formula is a surprise: the roots of 5 cancel, and each $G_n$ is a whole number. Jacques Binet published the formula in 1843, in a memoir on linear difference equations [@binet1843]. Abraham de Moivre knew it earlier, in 1718 [@oconnor2015bi].

Since $|\psi| < 1$, the powers $\psi^n$ get small fast: $|\psi^n| / \sqrt5 < \frac12$ for every $n \ge 1$. So $F_n$ is the whole number nearest to $\frac{\phi^n}{\sqrt5}$. @fig:rcs-binet shows how near.

::: figure fig:rcs-binet {fig=s20-rcs-binet width=0.75}
The Fibonacci numbers $F_n$ for $n = 1$ to $10$ as squares on the axis, and the numbers $\frac{\phi^n}{\sqrt5}$ as dots, at the height $\frac{\phi^n}{\sqrt5} - F_n$ above or below the squares. These distances change sign at each step and get smaller.
:::

::: example ex:rcs-f30 (A Fibonacci number from a power)
On a calculator, $\phi^{30} / \sqrt5 \approx 832\,040.0000002$. The nearest whole number is $F_{30} = 832\,040$. The Fibonacci rule gives the same number after 28 additions.
:::

Binet's formula also tells us why the ratios settle near $\phi$. @exr:rcs-gap shows that $F_{n+1} - \phi F_n = \psi^n$. Divide by $F_n$:
$$ \frac{F_{n+1}}{F_n} - \phi = \frac{\psi^n}{F_n}. $$
The powers $\psi^n$ get small and the $F_n$ get large, so the distance to $\phi$ gets small. The sign of $\psi^n$ changes at each step. So the ratios are in turn above and below $\phi$, as in @fig:rcs-ratios.

::: pitfall pit:rcs-rounding (Do not round the golden ratio too early)
With $\phi \approx 1.618$, the value of $\phi^{30} / \sqrt5$ is about $831\,516$, and the nearest whole number is not $F_{30}$. The rounding changes $\phi$ by about $0.002\,\%$ of its size. The power $\phi^{30}$ multiplies 30 factors of $\phi$, so the change grows to about $0.06\,\%$, which is about 500 here. To find $F_{30}$ by the formula, use $\phi$ with at least 8 digits after the point.
:::

::: check chk:rcs-golden
1. Compute $F_{13} / F_{12}$ to four decimal places. Is it above or below $\phi$?
2. Show that $\phi^2 = \phi + 1$ by squaring $\frac{1 + \sqrt5}{2}$.
3. Use $\phi^2 = \phi + 1$ to write $\phi^3$ and $\phi^4$ in the form $a\phi + b$.
4. Use Binet's formula with a calculator to compute $F_{20}$.
:::
