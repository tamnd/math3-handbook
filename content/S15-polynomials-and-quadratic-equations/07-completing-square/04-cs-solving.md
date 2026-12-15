---
title: Solving any quadratic equation
---

Chapter 6 solved [[quadratic-equation|quadratic equations]] by factoring. That method needs a factorization, and many polynomials have none with whole numbers, such as $x^2 + 6x + 4$. Completing the square needs no factorization. It solves every quadratic equation.

## The method

To solve $ax^2 + bx + c = 0$ with $a \ne 0$:

1. If $a \ne 1$, divide both sides by $a$.
2. Move the constant term to the right side.
3. Add the square of half the coefficient of $x$ to both sides.
4. Write the left side as the square of a bracket, and simplify the right side.
5. Solve the equation $(x + h)^2 = k$ with @prop:cs-shifted-square.
6. Check the solutions in the first equation.

Steps 1 to 4 change the equation, but they do not change its solutions. We prove this below. First we use the method.

::: example ex:cs-solve-whole
Solve $x^2 - 4x - 12 = 0$.

Step 2: $x^2 - 4x = 12$. Step 3: half of $-4$ is $-2$, and $(-2)^2 = 4$. So $x^2 - 4x + 4 = 16$. Step 4: $(x - 2)^2 = 16$. Step 5: $x - 2 = \pm 4$, so $x = 6$ or $x = -2$.

Step 6: $36 - 24 - 12 = 0$ and $4 + 8 - 12 = 0$. The factorization $(x - 6)(x + 2)$ gives the same roots.
:::

::: example ex:cs-solve-surd
Solve $x^2 + 6x + 4 = 0$.

$x^2 + 6x = -4$, so $x^2 + 6x + 9 = 5$ and $(x + 3)^2 = 5$. So $x + 3 = \pm\sqrt{5}$, and $x = -3 \pm \sqrt{5}$.

As decimals, $x \approx -0.76$ or $x \approx -5.24$. Check for $x = -3 + \sqrt{5}$: $x^2 = 9 - 6\sqrt{5} + 5 = 14 - 6\sqrt{5}$ and $6x = -18 + 6\sqrt{5}$. So $x^2 + 6x + 4 = 14 - 18 + 4 = 0$.
:::

::: example ex:cs-solve-fraction
Solve $2x^2 - 3x - 1 = 0$.

Step 1: $x^2 - \frac{3}{2}x - \frac{1}{2} = 0$. Step 2: $x^2 - \frac{3}{2}x = \frac{1}{2}$. Step 3: half of $-\frac{3}{2}$ is $-\frac{3}{4}$, and its square is $\frac{9}{16}$. Step 4: $\left(x - \frac{3}{4}\right)^2 = \frac{1}{2} + \frac{9}{16} = \frac{17}{16}$. Step 5:
$$ x - \frac{3}{4} = \pm\frac{\sqrt{17}}{4}, \quad\text{so}\quad x = \frac{3 \pm \sqrt{17}}{4}. $$
As decimals, $x \approx 1.78$ or $x \approx -0.28$.
:::

::: example ex:cs-solve-none
Solve $x^2 - 2x + 5 = 0$.

$x^2 - 2x = -5$, so $x^2 - 2x + 1 = -4$ and $(x - 1)^2 = -4$. A square is never negative, so the equation has no solution.
:::

::: example ex:cs-solve-double
Solve $4x^2 - 12x + 9 = 0$.

Step 1: $x^2 - 3x + \frac{9}{4} = 0$. Here the left side is already a square: $\left(x - \frac{3}{2}\right)^2 = 0$. So there is one solution, $x = \frac{3}{2}$. We could also see $4x^2 - 12x + 9 = (2x - 3)^2$, a [[perfect-square-trinomial|perfect square trinomial]] of Chapter 5.
:::

These five examples show all the possible outcomes. There can be two roots that are whole numbers, two roots with surds, one root, or no root. Fractions in Step 1 are not a problem, only more work.

## Why the steps keep the solutions

Two equations are *equivalent* when they have the same solutions. Each step of the method gives an equivalent equation, for one of two reasons. We add the same number to both sides, or we multiply both sides by the same number that is not 0. Both moves can be undone: subtract the number again, or divide by it again. So a solution of the new equation is a solution of the old one, and the other way round. Step 4 only writes the left side in another form, by @thm:cs-complete.

We collect the result for the general equation.

::: proposition prop:cs-equivalent (The completed square of an equation)
Let $a \ne 0$. The equation $ax^2 + bx + c = 0$ has the same solutions as
$$ \left(x + \frac{b}{2a}\right)^2 = \frac{b^2 - 4ac}{4a^2}. $$ {#eq:cs-equivalent}
:::

::: proof
| Step | Reason |
|---|---|
| $ax^2 + bx + c = 0$ | the given equation |
| $x^2 + \frac{b}{a}x + \frac{c}{a} = 0$ | divide both sides by $a \ne 0$ |
| $x^2 + \frac{b}{a}x = -\frac{c}{a}$ | subtract $\frac{c}{a}$ from both sides |
| $x^2 + \frac{b}{a}x + \frac{b^2}{4a^2} = \frac{b^2}{4a^2} - \frac{c}{a}$ | add $\left(\frac{b}{2a}\right)^2$ to both sides |
| $\left(x + \frac{b}{2a}\right)^2 = \frac{b^2 - 4ac}{4a^2}$ | @thm:cs-complete on the left; $\frac{c}{a} = \frac{4ac}{4a^2}$ on the right |
:::

The denominator $4a^2$ is positive, since $a \ne 0$. So the sign of the right side is the sign of $b^2 - 4ac$. With @prop:cs-shifted-square, this number decides whether the equation has two roots, one root or none. Chapter 8 draws this conclusion in full, and turns @eq:cs-equivalent into a formula for the roots.

::: pitfall pit:cs-skip-check
The method has many steps, and an error in one of them changes the answer. A check at the end finds most errors. For roots with surds the check takes time, but a check with decimals is fast: for @ex:cs-solve-fraction, $2 \cdot 1.78^2 - 3 \cdot 1.78 - 1 \approx 0.0$.
:::

## A rectangle and a frame

Many problems of Chapter 6 lead to equations that do not factor. Completing the square solves them.

::: example ex:cs-rectangle
A rectangular field is 4 m longer than it is wide, and its area is $60\ \text{m}^2$. Find its sides.

Let the width be $x$ m. Then $x(x + 4) = 60$, so $x^2 + 4x = 60$. Add 4: $(x + 2)^2 = 64$. So $x + 2 = 8$ or $x + 2 = -8$, and $x = 6$ or $x = -10$. A width is positive, so the field is 6 m wide and 10 m long. Check: $6 \cdot 10 = 60$.
:::

::: example ex:cs-garden
A square garden of side 10 m gets a path of equal width $x$ m along two sides, as in a letter L. The garden with the path is a square of area $150\ \text{m}^2$. How wide is the path?

The new square has the side $10 + x$, so $(10 + x)^2 = 150$. So $10 + x = \pm\sqrt{150} = \pm 5\sqrt{6}$. Only the positive root gives a positive width: $x = 5\sqrt{6} - 10 \approx 2.25$. The path is about 2.25 m wide.
:::

The equation of this garden was already a square. The next problem needs the full method.

## The golden rectangle

A rectangle has the sides $x$ and 1, with $x > 1$. Cut off a square of side 1 (@fig:cs-golden). The piece that is left is a rectangle with the sides 1 and $x - 1$. For which $x$ has the small rectangle the same shape as the large one? Same shape means the same ratio of the long side to the short side.

::: figure fig:cs-golden {fig=s15-cs-golden width=0.65}
A rectangle of $x$ by 1. A square of side 1 is cut off on the left, and a rectangle of $x - 1$ by 1 is left. The two rectangles have the same shape when $\frac{x}{1} = \frac{1}{x - 1}$, so $x^2 - x - 1 = 0$ and $x = \frac{1 + \sqrt{5}}{2} \approx 1.618$.
:::

In the large rectangle the ratio is $\frac{x}{1} = x$. In the small one it is $\frac{1}{x - 1}$, because $x - 1 < 1$ for the $x$ we look for. So we need
$$ x = \frac{1}{x - 1}. $$
Multiply both sides by $x - 1$, which is not 0: $x^2 - x = 1$. Complete the square: half of $-1$ is $-\frac{1}{2}$, so
$$ \left(x - \frac{1}{2}\right)^2 = 1 + \frac{1}{4} = \frac{5}{4}, \quad\text{and}\quad x = \frac{1}{2} \pm \frac{\sqrt{5}}{2}. $$
The negative root $\frac{1 - \sqrt{5}}{2} \approx -0.618$ is not a length. The positive root is
$$ x = \frac{1 + \sqrt{5}}{2} \approx 1.618. $$
This number is the *golden ratio*. A rectangle with sides in this ratio is a golden rectangle. If we cut a square from it, the rest is again a golden rectangle, and we can cut a square from that one too, without end. @exr:cs-continued finds the same number in another way.

Check: $x - 1 = \frac{\sqrt{5} - 1}{2}$, and $x(x - 1) = \frac{(\sqrt{5} + 1)(\sqrt{5} - 1)}{4} = \frac{5 - 1}{4} = 1$. So $x = \frac{1}{x - 1}$, as we need.

::: check chk:cs-solving
1. Solve by completing the square: (a) $x^2 + 2x - 8 = 0$ (b) $x^2 - 8x + 13 = 0$ (c) $3x^2 + 6x - 1 = 0$.
2. Show that $x^2 + 4x + 9 = 0$ has no solution.
3. The product of two consecutive odd numbers is 143. Find the numbers.
4. Which steps of the method could add a solution that is false? Explain why none of them does.
:::
