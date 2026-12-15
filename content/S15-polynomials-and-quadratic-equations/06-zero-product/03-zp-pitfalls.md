---
title: Steps that lose or add roots
---

When we solve an equation, we change it step by step into simpler equations. In S11 we called two equations equivalent when they have the same solutions, and we saw that some steps keep the solutions and some steps do not (@sec:steps-that-change-solutions). Adding the same number to both sides is safe. Multiplying both sides by the same number is safe when the number is not 0. With quadratic equations, three other steps are tempting, and each of them can change the solutions. This section looks at each of them and gives a safe step to use instead.

## Dividing by an expression

Look at the equation $x^2 = 3x$. A quick student divides both sides by $x$ and gets $x = 3$. The number 3 is a root, since $9 = 9$. But the number 0 is a root too, since $0 = 0$, and the quick student has lost it.

The error is in the division. We can divide both sides by $x$ only when $x \ne 0$, and the student did not know whether $x$ is 0. The safe method moves every term to one side and factors:
$$ x^2 - 3x = 0, \qquad x(x - 3) = 0, \qquad x = 0 \ \text{or} \ x = 3. $$
@fig:zp-lost-root shows the two roots as the two points where the graphs of $y = x^2$ and $y = 3x$ meet.

::: figure fig:zp-lost-root {fig=s15-zp-lost-root width=0.5}
The parabola $y = x^2$ and the line $y = 3x$ meet at two points, at $x = 0$ and at $x = 3$. Division by $x$ finds only the point $(3, 9)$.
:::

::: pitfall pit:zp-divide (Do not divide by the unknown)
Do not divide both sides of an equation by an expression that contains the unknown. If the expression can be 0, the division loses the roots that make it 0. Move all terms to one side and factor out the expression.
:::

The next proposition says exactly what happens when the two sides have a common factor.

::: proposition prop:zp-cancel (Cancelling a common factor)
Let $A$, $B$ and $C$ be real numbers. Then $AC = BC$ exactly when $A = B$ or $C = 0$.
:::

::: proof
We write the equation in a different form and use the zero-product property.

| Step | Reason |
|---|---|
| $AC = BC$ is true exactly when $AC - BC = 0$ | subtract $BC$ from both sides, or add it back |
| $AC - BC = (A - B)C$ | distributive law |
| $(A - B)C = 0$ exactly when $A - B = 0$ or $C = 0$ | @thm:zp-zero-product |
| $A - B = 0$ exactly when $A = B$ | add $B$ to both sides, or subtract it |

The four lines together give: $AC = BC$ exactly when $A = B$ or $C = 0$.
:::

So when we cancel $C$, we keep the solutions of $A = B$, but we must add the solutions of $C = 0$ by hand.

::: example ex:zp-cancel-1
Solve $x(x - 5) = 2(x - 5)$.

The common factor is $C = x - 5$. By @prop:zp-cancel, $x = 2$ or $x - 5 = 0$. So the roots are 2 and 5. Check: $2 \cdot (-3) = 2 \cdot (-3)$, and $5 \cdot 0 = 2 \cdot 0$.

The quick student who divides by $x - 5$ finds only 2.
:::

::: example ex:zp-cancel-2
Solve $(x + 1)^2 = 4(x + 1)$.

Write the left side as $(x + 1)(x + 1)$. By @prop:zp-cancel, $x + 1 = 4$ or $x + 1 = 0$. So $x = 3$ or $x = -1$. Check: $16 = 4 \cdot 4$, and $0 = 4 \cdot 0$.
:::

## Treating a nonzero product like a zero product

The zero-product property is about the number 0 only. Look at the equation
$$ (x - 2)(x + 3) = 6. $$
A student who copies the method of Section 1 writes "$x - 2 = 6$ or $x + 3 = 6$", and gets 8 and 3. Test them. For $x = 8$, the product is $6 \cdot 11 = 66$, not 6. For $x = 3$, the product is $1 \cdot 6 = 6$, so 3 is a root. But this is luck, not logic: a product of 6 does not tell us that one factor is 6. It can be $2 \cdot 3$, or $12 \cdot \frac{1}{2}$, or $(-1) \cdot (-6)$, and so on.

The safe method first makes the right side 0:
$$ x^2 + x - 6 = 6, \qquad x^2 + x - 12 = 0, \qquad (x + 4)(x - 3) = 0. $$
So $x = -4$ or $x = 3$. Check $x = -4$: $(-6) \cdot (-1) = 6$. The student who wrote 8 and 3 lost the root $-4$ and added the false root 8.

@fig:zp-product-six shows the roots as the points where the graph of $y = (x - 2)(x + 3)$ meets the line $y = 6$.

::: figure fig:zp-product-six {fig=s15-zp-product-six width=0.5}
The graph of $y = (x - 2)(x + 3)$ meets the line $y = 6$ at $x = -4$ and at $x = 3$. The number 8, from the wrong method, is not there.
:::

::: pitfall pit:zp-not-zero (Only a zero product splits)
From $PQ = 6$ you cannot say "$P = 6$ or $Q = 6$". The zero-product property splits a product only when it is equal to 0. First move every term to one side so that the other side is 0, then expand and factor again.
:::

## Squaring both sides

The third step goes the other way: it does not lose roots, but it can add them. If $A = B$, then $A^2 = B^2$. But $A^2 = B^2$ does not give $A = B$: for example $3^2 = (-3)^2$. The next proposition says exactly what $A^2 = B^2$ gives.

::: proposition prop:zp-squaring (Equal squares)
Let $A$ and $B$ be real numbers. Then $A^2 = B^2$ exactly when $A = B$ or $A = -B$.
:::

::: proof
| Step | Reason |
|---|---|
| $A^2 = B^2$ is true exactly when $A^2 - B^2 = 0$ | subtract $B^2$ from both sides, or add it back |
| $A^2 - B^2 = (A - B)(A + B)$ | difference of two squares (Chapter 4) |
| $(A - B)(A + B) = 0$ exactly when $A - B = 0$ or $A + B = 0$ | @thm:zp-zero-product |
| $A - B = 0$ exactly when $A = B$, and $A + B = 0$ exactly when $A = -B$ | add $B$, or subtract $B$, on both sides |

So $A^2 = B^2$ exactly when $A = B$ or $A = -B$.
:::

So when we square both sides of $A = B$, we get the solutions of $A = B$ and also the solutions of $A = -B$. These extra solutions are not solutions of the first equation.

::: example ex:zp-squaring
Solve $x = \sqrt{2x + 3}$.

Square both sides: $x^2 = 2x + 3$, so $x^2 - 2x - 3 = 0$ and $(x - 3)(x + 1) = 0$. This gives $x = 3$ or $x = -1$.

Now we must check, because squaring can add roots. For $x = 3$: $\sqrt{9} = 3$, so 3 is a root. For $x = -1$: $\sqrt{1} = 1$, which is not $-1$. So $-1$ is not a root. It is a root of $x = -\sqrt{2x + 3}$, the equation $A = -B$ of @prop:zp-squaring. The only root is 3.
:::

@fig:zp-extra-root shows why. The line $y = x$ meets the solid curve $y = \sqrt{2x + 3}$ only once. Squaring also brings in the dashed curve $y = -\sqrt{2x + 3}$, and the line meets that curve at the false root.

::: figure fig:zp-extra-root {fig=s15-zp-extra-root width=0.5}
The line $y = x$ meets $y = \sqrt{2x + 3}$ (solid) at $(3, 3)$. The point $(-1, -1)$ (hollow) is on the dashed curve $y = -\sqrt{2x + 3}$, so $-1$ is an extra root that squaring added.
:::

::: pitfall pit:zp-check-squares (Check after squaring)
After you square both sides, the check of Step 5 is not optional. Each number that you find must go back into the first equation, and you must remove the numbers that fail.
:::

## A table of steps

The table collects the steps of this section and of S11.

| Step on both sides | Effect on the solutions |
|---|---|
| add or subtract the same expression | no change |
| multiply or divide by a nonzero number | no change |
| divide by an expression with the unknown | can lose the roots that make it 0 |
| split $PQ = k$ with $k \ne 0$ into $P = k$ or $Q = k$ | wrong: can lose roots and add false ones |
| square both sides | can add roots of $A = -B$ |

The first two rows are safe steps. After a step from the last three rows, think again: find the lost roots by @prop:zp-cancel, or check every root in the first equation.

::: check chk:zp-pitfalls
1. A student solves $x^2 = 5x$ and gets only $x = 5$. Which root is missing, and why?
2. Solve $x(x + 4) = 3(x + 4)$.
3. Solve $(x - 1)(x + 2) = 4$.
4. Solve $x = \sqrt{x + 6}$. Which number fails the check?
:::
