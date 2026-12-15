---
title: An even middle coefficient
---

In the equation $x^2 - 6x + 4 = 0$ the coefficient of $x$ is even. The formula gives
$$ x = \frac{6 \pm \sqrt{36 - 16}}{2} = \frac{6 \pm \sqrt{20}}{2} = \frac{6 \pm 2\sqrt{5}}{2} = 3 \pm \sqrt{5}. $$
The factor 2 appeared under the root, came out as $2\sqrt{5}$, and then cancelled with the 2 below. When $b$ is even, this always happens. A shorter formula does the cancelling before we start.

## The reduced formula

Let $b = 2b'$, so that $b' = \frac{b}{2}$ is half the middle coefficient. Then
$$ D = b^2 - 4ac = 4b'^2 - 4ac = 4\left(b'^2 - ac\right). $$

::: definition def:qf-reduced (Reduced discriminant)
For the equation $ax^2 + 2b'x + c = 0$, the number
$$ D' = b'^2 - ac $$
is the **reduced discriminant**. It is a quarter of the discriminant: $D = 4D'$.
:::

::: proposition prop:qf-reduced (The reduced formula)
Let $a \ne 0$, and consider $ax^2 + 2b'x + c = 0$ with $D' = b'^2 - ac$.

1. If $D' > 0$, the equation has the two roots
$$ x = \frac{-b' \pm \sqrt{D'}}{a}. $$
2. If $D' = 0$, it has the double root $x = -\frac{b'}{a}$.
3. If $D' < 0$, it has no root.
:::

::: proof
Since $D = 4D'$, the numbers $D$ and $D'$ have the same sign. So @thm:qf-discriminant gives the three cases. If $D' > 0$, then $\sqrt{D} = \sqrt{4D'} = 2\sqrt{D'}$, and the quadratic formula gives
$$ x = \frac{-2b' \pm 2\sqrt{D'}}{2a} = \frac{2\left(-b' \pm \sqrt{D'}\right)}{2a} = \frac{-b' \pm \sqrt{D'}}{a}. $$
If $D' = 0$, the double root is $-\frac{b}{2a} = -\frac{2b'}{2a} = -\frac{b'}{a}$.
:::

The reduced formula has no 2 and no 4. The numbers stay smaller, and there is less to cancel. In the school books of Vietnam the reduced discriminant $\Delta'$ is taught next to $\Delta$, and students use it whenever $b$ is even.

::: example ex:qf-reduced
Solve $x^2 - 6x + 4 = 0$ with the reduced formula.

Here $a = 1$, $b' = -3$, $c = 4$. So $D' = 9 - 4 = 5 > 0$, and
$$ x = \frac{3 \pm \sqrt{5}}{1} = 3 \pm \sqrt{5}. $$
This agrees with the long computation above.
:::

::: example ex:qf-reduced-fraction
Solve $5x^2 + 8x - 4 = 0$.

Here $a = 5$, $b' = 4$, $c = -4$. So $D' = 16 + 20 = 36$, and $\sqrt{D'} = 6$:
$$ x = \frac{-4 \pm 6}{5}, \quad\text{so}\quad x = \frac{2}{5} \quad\text{or}\quad x = -2. $$
Check $x = -2$: $5 \cdot 4 - 16 - 4 = 0$. Check $x = \frac{2}{5}$: $5 \cdot \frac{4}{25} + \frac{16}{5} - 4 = \frac{4}{5} + \frac{16}{5} - \frac{20}{5} = 0$.
:::

::: example ex:qf-reduced-surd
Solve $3x^2 - 2\sqrt{3}\,x + 1 = 0$.

The middle coefficient is $-2\sqrt{3}$, so $b' = -\sqrt{3}$. Then $D' = 3 - 3 = 0$. There is a double root,
$$ x = \frac{\sqrt{3}}{3}. $$
Indeed $3x^2 - 2\sqrt{3}\,x + 1 = \left(\sqrt{3}\,x - 1\right)^2$.
:::

The last example shows that "even" means "twice something simple". The coefficient $-2\sqrt{3}$ is not a whole number, but it is twice $-\sqrt{3}$, and the reduced formula saves work.

::: pitfall pit:qf-reduced-denominator
The reduced formula has $a$ in the denominator, not $2a$. The value $\frac{-b' \pm \sqrt{D'}}{2a}$ mixes the two formulas and gives half the true roots. For $x^2 - 6x + 4 = 0$ it would give $\frac{3 \pm \sqrt{5}}{2}$, and these numbers are not roots.
:::

::: pitfall pit:qf-reduced-sign
The number $b'$ is half of $b$ with its sign. In $x^2 - 10x + 21 = 0$, $b' = -5$, so $-b' = 5$ and $D' = 25 - 21 = 4$. The roots are $5 \pm 2$, that is, 7 and 3.
:::

## Monic equations with an even middle coefficient

When $a = 1$ the formula is shorter still. The roots of $x^2 + 2b'x + c = 0$ are
$$ x = -b' \pm \sqrt{b'^2 - c}. $$
In words: take minus half the middle coefficient, and add or subtract the root of its square minus the constant term. This is the form in which many people solve monic equations in their heads. For $x^2 + 4x - 1 = 0$: $x = -2 \pm \sqrt{4 + 1} = -2 \pm \sqrt{5}$.

::: check chk:qf-even
1. Solve with the reduced formula: (a) $x^2 + 8x + 11 = 0$ (b) $3x^2 - 4x - 4 = 0$ (c) $4x^2 - 12x + 9 = 0$.
2. For $ax^2 + 2b'x + c = 0$, how many roots are there when $D' = -1$?
3. A student solves $x^2 - 8x + 13 = 0$ and writes $x = \frac{4 \pm \sqrt{3}}{2}$. Find the error and the correct roots.
:::
