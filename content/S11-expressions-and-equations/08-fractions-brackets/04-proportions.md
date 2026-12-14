---
title: Proportions
---

A photo is 3 cm wide and 2 cm high. You make it larger, with the same shape, and the new photo is 9 cm wide. How high is it? @fig:fra-ratios shows rectangles of the same shape. In each one the height divided by the width is the same number, $\frac{2}{3}$. Their corners lie on one line through the corner at the origin.

::: figure fig:fra-ratios {fig=s11-fra-ratios width=0.55}
Rectangles of $3$ by $2$, $6$ by $4$ and $9$ by $6$ have the same shape. For each one, the height divided by the width is $\frac{2}{3} = \frac{4}{6} = \frac{6}{9}$, and the far corner lies on the dashed line.
:::

With $x$ for the new height, the same shape gives the equation $\frac{x}{9} = \frac{2}{3}$. An equation that says that two fractions are equal is a [proportion]{.idx}. Multiply both sides by 9: $x = \frac{18}{3} = 6$. The new photo is 6 cm high.

## Cross-multiplication

In the proportion $\frac{4}{6} = \frac{10}{15}$, multiply each numerator by the denominator on the other side: $4 \cdot 15 = 60$ and $6 \cdot 10 = 60$. The two products are equal. @fig:fra-cross shows the two products as two crossing arrows.

::: figure fig:fra-cross {fig=s11-fra-cross width=0.8}
(a) In $\frac{4}{6} = \frac{10}{15}$, multiply along each arrow: $4 \cdot 15 = 60$ and $6 \cdot 10 = 60$. (b) The same rule with letters: $\frac{a}{b} = \frac{c}{d}$ gives $ad = bc$.
:::

::: definition def:fra-cross (Cross-multiplication) {lean="none: a name for a step; the fact behind it is the proposition below"}
In a proportion $\frac{a}{b} = \frac{c}{d}$, to **cross-multiply** is to replace the proportion by the equation $ad = bc$. This step is **cross-multiplication**.
:::

The step is allowed because of the next proposition.

::: proposition prop:fra-cross (Cross-multiplication)
Let $a$, $b$, $c$ and $d$ be numbers with $b \ne 0$ and $d \ne 0$. Then $\frac{a}{b} = \frac{c}{d}$ is true exactly when $ad = bc$ is true.
:::

::: proof
Suppose that $\frac{a}{b} = \frac{c}{d}$. Multiply both sides by $bd$. On the left, $\frac{a}{b} \cdot bd = ad$, because $b$ cancels. On the right, $\frac{c}{d} \cdot bd = bc$, because $d$ cancels. So $ad = bc$. Now suppose that $ad = bc$. The number $bd$ is not 0, because $b \ne 0$ and $d \ne 0$. Divide both sides by $bd$. On the left you get $\frac{ad}{bd} = \frac{a}{b}$, and on the right $\frac{bc}{bd} = \frac{c}{d}$. So $\frac{a}{b} = \frac{c}{d}$.
:::

::: lean prop:fra-cross
:::

So cross-multiplication gives an [[equivalent-equations|equivalent equation]]. It is the same as clearing the fractions with the common multiple $bd$.

::: example ex:fra-syrup (A recipe)
A drink uses 2 cups of syrup for 5 cups of water. How much syrup goes with 20 cups of water? The ratio of syrup to water stays the same, so $\frac{x}{20} = \frac{2}{5}$.

$$
\begin{aligned} \frac{x}{20} &= \frac{2}{5} && \text{the proportion} \\ 5x &= 40 && \text{cross-multiply: } x \cdot 5 = 20 \cdot 2 \\ x &= 8 && \text{divide by } 5 \end{aligned}
$$

Check: $\frac{8}{20} = \frac{2}{5}$, because both are $0.4$. So 8 cups of syrup.
:::

The letter can also be in a denominator. Then some numbers are not allowed, because a denominator must not be 0.

::: example ex:fra-letter-below (The letter in the denominator)
Solve $\frac{3}{x + 1} = \frac{2}{x}$. The denominators $x + 1$ and $x$ must not be 0, so $x \ne -1$ and $x \ne 0$.

$$
\begin{aligned} \frac{3}{x + 1} &= \frac{2}{x} && \text{the proportion} \\ 3x &= 2(x + 1) && \text{cross-multiply} \\ 3x &= 2x + 2 && \text{expand} \\ x &= 2 && \text{take away } 2x \end{aligned}
$$

The number 2 is allowed. Check: $\frac{3}{2 + 1} = 1$ and $\frac{2}{2} = 1$.
:::

::: pitfall pit:fra-not-proportion (Cross-multiply only one fraction equal to one fraction)
The equation $\frac{x}{2} + 1 = \frac{x}{3}$ is not a proportion: the left side is a sum. If you cross-multiply the parts you see, you get $3(x + 1) = 2x$, so $x = -3$. Check: $\frac{-3}{2} + 1 = -\frac{1}{2}$, but $\frac{-3}{3} = -1$. The answer is wrong. Clear the fractions with 6: $3x + 6 = 2x$, so $x = -6$. Check: $-3 + 1 = -2$ and $\frac{-6}{3} = -2$.
:::

Before you cross-multiply, look at each side. Each side must be one fraction. If a side is a sum, write it as one fraction first, or clear the fractions of the whole equation.

::: check chk:fra-prop
1. Solve $\frac{x}{15} = \frac{4}{6}$.
2. Solve $\frac{4}{x - 2} = \frac{6}{x}$. Which numbers can $x$ not be?
3. Can you cross-multiply in $\frac{x}{4} = \frac{3}{2} + 1$? Solve the equation.
:::
