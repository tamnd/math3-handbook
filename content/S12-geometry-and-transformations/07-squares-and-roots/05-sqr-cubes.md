---
title: Cubes and cube roots
---

A cube with the edge $s$ has the volume $s \cdot s \cdot s = s^3$. This is the cube of $s$, the power of $s$ with the exponent 3. @fig:sqr-cubes shows the cubes with the edges 1 to 4, built of unit cubes. A cube of edge 3 is 3 layers of 3 rows of 3 unit cubes, so its volume is $3^3 = 27$.

::: figure fig:sqr-cubes {fig=s12-sqr-cubes width=0.85}
The cubes with the edges 1, 2, 3 and 4 hold 1, 8, 27 and 64 unit cubes.
:::

The cubes of the whole numbers are $0, 1, 8, 27, 64, 125, 216, 343, 512, 729$ and $1000$. They grow faster than the squares. When the edge doubles, the area of a face is multiplied by 4, but the volume is multiplied by $2^3 = 8$.

## Cubes of negative numbers

A negative number has a negative cube. For example, $(-2)^3 = (-2) \cdot (-2) \cdot (-2) = 4 \cdot (-2) = -8$. The first two factors give a positive number, and the third makes it negative again. So squares and cubes behave differently. The numbers 2 and $-2$ have the same square, but they have different cubes: 8 and $-8$.

::: proposition prop:sqr-cube-order (Cubes keep the order)
Let $x < y$ be any two numbers. Then $x^3 < y^3$.
:::

::: proof
There are three cases.

If $0 \le x < y$, then $x^2 < y^2$ by @prop:sqr-order. Multiply $x \le y$ by $x^2 \ge 0$, and multiply $x^2 < y^2$ by $y > 0$. This gives $x^3 = x^2 \cdot x \le x^2 \cdot y < y^2 \cdot y = y^3$.

If $x < 0 \le y$, then $x^3$ is negative and $y^3$ is 0 or positive, so $x^3 < y^3$.

If $x < y < 0$, then $0 < -y < -x$. By the first case, $(-y)^3 < (-x)^3$, that is $-y^3 < -x^3$. Take the opposite of both sides, which turns the inequality around: $x^3 < y^3$.
:::

## The cube root

::: definition def:sqr-cube-root (Cube root)
The **cube root** of a number $a$ is the number whose cube is $a$. We write it $\sqrt[3]{a}$. So $\left(\sqrt[3]{a}\right)^3 = a$.
:::

For a cube root, $a$ can be negative, and the root has no condition on its sign. So $\sqrt[3]{64} = 4$, $\sqrt[3]{-27} = -3$, $\sqrt[3]{0.001} = 0.1$ and $\sqrt[3]{\frac{8}{125}} = \frac{2}{5}$. Again the definition says "the number", and again this is a claim.

::: theorem thm:sqr-one-cube-root (One cube root)
For each number $a$, there is exactly one number $x$ with $x^3 = a$.
:::

::: proof
There is at most one such number: by @prop:sqr-cube-order, two different numbers have different cubes. There is at least one. For $a \ge 0$, take the edge of a cube of volume $a$. For $a < 0$, take the edge $e$ of a cube of volume $-a$. Then $(-e)^3 = -e^3 = -(-a) = a$.
:::

@fig:sqr-cube-graph shows the graph of $y = x^3$. It rises from the left to the right with no gaps, and it goes below 0 on the left. So each horizontal line meets it exactly once. The line $y = 8$ meets it at $x = 2$, and the line $y = -8$ at $x = -2$. Compare @fig:sqr-equation, where a line below 0 did not meet the graph of $y = x^2$.

::: figure fig:sqr-cube-graph {fig=s12-sqr-cube-graph width=0.55}
The curve $y = x^3$ meets the line $y = 8$ once, at $x = 2$, and the line $y = -8$ once, at $x = -2$. So $\sqrt[3]{8} = 2$ and $\sqrt[3]{-8} = -2$.
:::

A cube root that is not a whole number lies between two whole numbers, in the same way as a square root. Since $4^3 = 64 < 100 < 125 = 5^3$, the root $\sqrt[3]{100}$ lies between 4 and 5. Squeezing gives more digits: $4.6^3 = 97.336$ and $4.7^3 = 103.823$, so $4.6 < \sqrt[3]{100} < 4.7$.

::: example ex:sqr-tank (The edge of a cube tank)
A water tank in the shape of a cube holds $27\,000$ litres. One cubic metre is 1000 litres, so the tank holds $27\ \text{m}^3$. Its edge is $\sqrt[3]{27} = 3$ m.
:::

::: example ex:sqr-double-cube (Double the volume)
A cube has the edge 1 m and the volume $1\ \text{m}^3$. A second cube must have twice the volume, $2\ \text{m}^3$. Its edge is $\sqrt[3]{2}$ m, not 2 m. A cube of edge 2 m has 8 times the volume. Since $1.25^3 \approx 1.95$ and $1.26^3 \approx 2.0004$, the edge is about $1.26$ m.
:::

::: pitfall pit:sqr-cube-third (The cube root is not a third)
The cube root of 27 is 3, and $27 \div 3 = 9$. So the cube root is not the number divided by 3. The same holds for the square root: $\sqrt{16} = 4$ is not $16 \div 2 = 8$. Test each root: its cube must give the number back.
:::

::: check chk:sqr-cubes
1. Compute $5^3$, $(-4)^3$ and $0.2^3$.
2. Find $\sqrt[3]{125}$, $\sqrt[3]{-1}$ and $\sqrt[3]{\frac{1}{8}}$.
3. Between which two whole numbers does $\sqrt[3]{50}$ lie?
4. A cube has the volume $216\ \text{cm}^3$. How long is an edge?
:::
