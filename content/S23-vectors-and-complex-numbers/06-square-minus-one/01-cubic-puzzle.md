---
title: A puzzle from 1572
---

The quadratic formula solves each equation $ax^2 + bx + c = 0$ with a square root. In the 1500s, Italian mathematicians looked for a formula of the same kind for cubic equations, with cube roots and square roots. They found one. Here is the history in short form, and the Notes give more.

Scipione del Ferro solved a type of cubic first, but he kept his method secret. Before he died in 1526, he told it to his student Antonio Maria Fior. Tartaglia found the method again, and in 1535 he beat Fior in a public contest of problems. In 1539 Girolamo Cardano got the method from Tartaglia, after an oath not to publish it. Later Cardano saw the notes of del Ferro. He published the method in his book Ars Magna in 1545, with credit to del Ferro and Tartaglia [@oconnor2005].

## The formula for a cubic

We take the cubic in the form $x^3 = px + q$. The idea of del Ferro is to look for a solution of the form $x = u + v$. Expand the cube:
$$ (u + v)^3 = u^3 + 3u^2 v + 3uv^2 + v^3 = 3uv\,(u + v) + (u^3 + v^3). $$
So $x = u + v$ satisfies $x^3 = 3uv \cdot x + (u^3 + v^3)$. This is our equation if
$$ 3uv = p \qquad \text{and} \qquad u^3 + v^3 = q. $$
Then the two numbers $u^3$ and $v^3$ have the sum $q$ and the product $u^3 v^3 = (p/3)^3$. Two numbers with a known sum and a known product are the two solutions of a quadratic equation, here $t^2 - qt + (p/3)^3 = 0$. The quadratic formula gives $t = \frac{q}{2} \pm \sqrt{\frac{q^2}{4} - \frac{p^3}{27}}$. Take a cube root of each value of $t$ and add:
$$ x = \sqrt[3]{\frac{q}{2} + \sqrt{\frac{q^2}{4} - \frac{p^3}{27}}} + \sqrt[3]{\frac{q}{2} - \sqrt{\frac{q^2}{4} - \frac{p^3}{27}}}. $$ {#eq:cx-cardano}
Today this is called the [formula of Cardano]{.idx}. The steps above show how the formula was found. They do not prove that it always gives a solution, and we do not need that proof here.

::: example ex:cx-cardano-works
Solve $x^3 = 6x + 9$. Here $p = 6$ and $q = 9$, so
$$ \frac{q^2}{4} - \frac{p^3}{27} = \frac{81}{4} - 8 = \frac{49}{4}, \qquad \sqrt{\frac{49}{4}} = \frac{7}{2}. $$
The two values of $t$ are $\frac{9}{2} + \frac{7}{2} = 8$ and $\frac{9}{2} - \frac{7}{2} = 1$. Their cube roots are 2 and 1, so $x = 2 + 1 = 3$. Check: $3^3 = 27 = 6 \cdot 3 + 9$. The graphs of $y = x^3$ and $y = 6x + 9$ meet at one point, with $x = 3$ (@fig:cx-cubic-line).
:::

::: figure fig:cx-cubic-line {fig=s23-cx-cubic-line width=0.9}
The solutions of $x^3 = px + q$ are the $x$ of the points where the graph of $y = x^3$ meets the line $y = px + q$. (a) For $x^3 = 6x + 9$ there is one point, and the number under the square root in @eq:cx-cardano is $\frac{49}{4}$. (b) For $x^3 = 15x + 4$ there are three points, and the number under the square root is $-121$.
:::

## Bombelli's equation

::: example ex:cx-bombelli
Now take the equation of Bombelli, $x^3 = 15x + 4$. Here $p = 15$ and $q = 4$, so
$$ \frac{q^2}{4} - \frac{p^3}{27} = 4 - 125 = -121. $$
The formula gives
$$ x = \sqrt[3]{2 + \sqrt{-121}} + \sqrt[3]{2 - \sqrt{-121}}. $$
But $x = 4$ is a solution, because $64 = 60 + 4$, and the graphs in @fig:cx-cubic-line (b) meet at three points.
:::

Bombelli did not stop at $\sqrt{-121}$. He supposed that there is a number $\sqrt{-1}$ with $\left(\sqrt{-1}\right)^2 = -1$, and he computed with it by the usual rules of algebra. He guessed that the cube root of $2 + \sqrt{-121}$ has the form $2 + n\sqrt{-1}$ with a whole number $n$, and he tried $n = 1$. With $(a + b)^3 = a^3 + 3a^2 b + 3ab^2 + b^3$,
$$ \left(2 + \sqrt{-1}\right)^3 = 8 + 12\sqrt{-1} + 6\left(\sqrt{-1}\right)^2 + \left(\sqrt{-1}\right)^3 = 8 + 12\sqrt{-1} - 6 - \sqrt{-1} = 2 + 11\sqrt{-1}. $$
By his rules $11\sqrt{-1} = \sqrt{121}\sqrt{-1} = \sqrt{-121}$. So $(2 + \sqrt{-1})^3 = 2 + \sqrt{-121}$, and in the same way $(2 - \sqrt{-1})^3 = 2 - \sqrt{-121}$. Then
$$ x = \left(2 + \sqrt{-1}\right) + \left(2 - \sqrt{-1}\right) = 4. $$
The square roots of negative numbers cancel, and the formula gives the true solution 4.

Bombelli published this work in his Algebra of 1572. He called $\sqrt{-1}$ "plus of minus" and gave rules such as "plus of minus times plus of minus makes minus" [@oconnor2000d]. He was the first to write down rules for adding, subtracting and multiplying such numbers. With them he showed that the formula of Cardano gives real solutions through square roots of negative numbers [@oconnor2000d].

So a square root of a negative number was not a sign that there is no solution. It was a step on the way to a real solution. In fact the formula needs the square root of a negative number exactly when the cubic has three different real solutions, as in @fig:cx-cubic-line (b). We do not prove this here. Sections 2 and 3 give the numbers of Bombelli a name and exact rules.

::: check chk:cx-cubic
1. Use @eq:cx-cardano to solve $x^3 = 9x + 28$, and check the solution.
2. Compute $\frac{q^2}{4} - \frac{p^3}{27}$ for $x^3 = 6x + 2$ and for $x^3 = 3x + 5$. For which equation does the formula need the square root of a negative number?
3. Expand $\left(1 + \sqrt{-1}\right)^2$ with the rule $\left(\sqrt{-1}\right)^2 = -1$.
:::
