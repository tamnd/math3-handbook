---
title: The subject of a formula
---

A carpet has an area of $24$ square metres and a length of $6$ m. How wide is it? The formula $A = lw$ gives the area from the sides, but here we know the area and need a side. @fig:for-area-rect shows the carpet.

::: figure fig:for-area-rect {fig=s11-for-area-rect width=0.55}
A carpet of area $A = 24$ and length $l = 6$. The width is the number of rows: $24$ squares in rows of $6$ make $4$ rows.
:::

We put the numbers into the formula: $24 = 6w$. This is an [[equation]] with one unknown, and we solve it as in Chapter 6: divide both sides by 6, and get $w = 4$. If we have many carpets, we can do the same division once with letters, and get a formula for $w$.

::: definition def:for-subject (Subject of a formula) {lean="none: a word of school language for the letter that stands on its own on the left"}
The letter that stands on its own on one side of a formula, usually the left side, is the **subject** of the formula. To **change the subject** is to change the formula into an equivalent formula that has another letter as its subject.
:::

The subject of $A = lw$ is $A$. The subject of $F = 1.8C + 32$ is $F$. A formula gives its subject when you know the other letters. To find another letter, you change the subject.

## Letters and numbers side by side

To change the subject, you use the moves that turn an equation into [[equivalent-equations]]. You do the same thing to both sides. The letters that are not the new subject behave as numbers. @fig:for-side-by-side changes the subject of $A = lw$ to $w$, next to the equation $15 = 5w$ for the rectangle of @fig:for-rectangle.

::: figure fig:for-side-by-side {fig=s11-for-side-by-side width=0.75}
The same steps with numbers and with letters. (a) Start. (b) Divide both sides by the number in front of $w$. (c) Cancel. (d) Turn the equation round, so that $w$ is on the left.
:::

So $w = \frac{A}{l}$. For the carpet, $w = \frac{24}{6} = 4$ m, as before. In each row of the figure the two columns have the same form. The step "divide both sides by $l$" needs $l \ne 0$, as the step "divide by 5" needs $5 \ne 0$. A rectangle has $l > 0$, so the step is allowed.

## Undo the steps in reverse order

The formula $F = 1.8C + 32$ makes $F$ from $C$ in two steps: multiply by $1.8$, then add $32$. To get $C$ back, we undo the steps with their inverse operations, in the reverse order. @fig:for-temp-machine shows the two rows of machines.

::: figure fig:for-temp-machine {fig=s11-for-temp-machine width=0.75}
(a) The formula $F = 1.8C + 32$ as two machines, and the machines that undo them, in the reverse order. (b) The two rows for $C = 100$: forward to $212$, and back to $100$.
:::

::: example ex:for-temp-subject (Make C the subject)
Change the subject of $F = 1.8C + 32$ to $C$.

$$
\begin{aligned} F&=1.8C+32&& \text{start}\\ F-32&=1.8C&& \text{take away 32}\\ \frac{F-32}{1.8}&=C&& \text{divide by 1.8}\\ C&=\frac{F-32}{1.8}&& \text{turn round} \end{aligned}
$$

Test with numbers that you know: $F = 212$ gives $C = \frac{180}{1.8} = 100$. Cover the right side and redo the steps.
:::

Now Sam can bake. For $F = 350$ the formula gives $C = \frac{350 - 32}{1.8} = \frac{318}{1.8} \approx 176.7$. Sam sets the oven to about $177$ degrees Celsius. This is the number with the question mark in @fig:for-opening.

The same steps work for every formula of this form. We state them once with letters.

::: proposition prop:for-linear-subject (Change the subject of y = ax + b)
Let $a$, $b$, $x$, $y$ be numbers with $a \ne 0$. Then $y = ax + b$ is true exactly when $x = \frac{y - b}{a}$ is true.
:::

::: proof
Suppose that $y = ax + b$. Take away $b$ from both sides: $y - b = ax$. Divide both sides by $a$, which is allowed because $a \ne 0$: $\frac{y - b}{a} = x$. Now suppose that $x = \frac{y - b}{a}$. Multiply both sides by $a$: $ax = y - b$. Add $b$ to both sides: $ax + b = y$. So each equation follows from the other.
:::

::: lean prop:for-linear-subject
:::

For $F = 1.8C + 32$ take $a = 1.8$ and $b = 32$. The proposition gives $C = \frac{F - 32}{1.8}$ again.

::: example ex:for-perimeter-subject (Make w the subject of the perimeter)
Change the subject of $P = 2l + 2w$ to $w$.

$$
\begin{aligned} P&=2l+2w&& \text{start}\\ P-2l&=2w&& \text{take away } 2l\\ \frac{P-2l}{2}&=w&& \text{divide by 2}\\ w&=\frac{P-2l}{2}&& \text{turn round} \end{aligned}
$$

Test with @fig:for-rectangle: $P = 16$ and $l = 5$ give $w = \frac{16 - 10}{2} = 3$. That is right.
:::

::: pitfall pit:for-wrong-order (Undo the last step first)
Some learners write $C = \frac{F}{1.8} - 32$. This undoes the multiplication first and the addition last, which is the wrong order. Test with $F = 212$: you get $\frac{212}{1.8} - 32 \approx 85.8$, not $100$. In $F = 1.8C + 32$ the last step is "add 32", so the first step back is "take away 32".
:::

::: check chk:for-subject
1. What is the subject of $d = vt$? Of $C = 3 + 2k$?
2. Change the subject of $P = 4s$ to $s$.
3. Change the subject of $C = 3 + 2k$ to $k$. Test it with $C = 15$ and $k = 6$.
4. Use $C = \frac{F - 32}{1.8}$ to find $C$ for $F = 50$.
:::
