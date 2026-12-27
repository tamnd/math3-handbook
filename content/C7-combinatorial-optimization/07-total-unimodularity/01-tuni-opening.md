---
title: A program that answers with whole numbers
---

Look at @fig:tuni-opening again. Can you see that the plan is a cheapest one? The shifts have the names A to F. The plan hires 2, 1, 1, 0, 2, 2 people, and it pays $2 \cdot 9 + 8 + 9 + 2 \cdot 4 + 2 \cdot 7 = 57$. Try to save one euro before you read on.

## Prices for the hours

Imagine a rival who sells single hours of work. She asks 3 for hour 1, 4 for hour 3, 2 for hour 4, 2 for hour 5 and 7 for hour 7, and nothing for the other hours. Would the owner hire a shift, or buy its hours one by one? The hours of A cost $3 + 0 + 4 + 2 = 9$, which is the pay of A. The hours of B cost $4 + 2 + 2 + 0 = 8$, those of C cost $2 + 0 + 7 + 0 = 9$, those of D cost 3, those of E cost 4, and those of F cost 7. So no shift costs less than the price of its hours.

Now take any plan. Its pay is at least the price of all its hours. It has at least the people that are needed in each hour, so this price is at least
$$ 2 \cdot 3 + 3 \cdot 4 + 5 \cdot 2 + 4 \cdot 2 + 3 \cdot 7 = 57 . $$
So no plan costs less than 57. The prices are a proof that anybody can check. They are the solution of the dual program.

## The matrix of the shifts

Let $x_j$ be the number of people on shift $j$. Let $M$ be the matrix with a row for each hour and a column for each shift, and with a 1 where the shift covers the hour:
$$ M = \begin{pmatrix} 1 & 0 & 0 & 1 & 0 & 0 \\ 1 & 0 & 0 & 1 & 0 & 0 \\ 1 & 1 & 0 & 0 & 0 & 0 \\ 1 & 1 & 0 & 0 & 1 & 0 \\ 0 & 1 & 1 & 0 & 1 & 0 \\ 0 & 1 & 1 & 0 & 0 & 1 \\ 0 & 0 & 1 & 0 & 0 & 1 \\ 0 & 0 & 1 & 0 & 0 & 1 \end{pmatrix} . $$ {#eq:tuni-shifts}
With the needs $d = (2, 2, 3, 5, 4, 3, 3, 2)$ and the pay $c = (9, 8, 9, 5, 4, 7)$ the linear program is
$$ \min cx \quad \text{subject to} \quad Mx \ge d, \quad x \ge 0 . $$ {#eq:tuni-staff}
In each column of $M$ the ones stand together, because a shift has no break. We call such a matrix an *interval matrix*.

The simplex method found the plan above. Was this luck? We gave the program 300 random needs with entries from 0 to 9. Each time the plan and the prices had only whole entries. Section 7.4 proves that this must be so for each interval matrix. Whole needs give a whole plan for any pay $c \ge 0$, and whole pay gives whole prices.

::: example ex:tuni-by-hand (A corner by hand)
Take only the hours 3, 4, 5 and the shifts A, B, E. With equality in the three rows we get
$$ x_A + x_B = 3, \qquad x_A + x_B + x_E = 5, \qquad x_B + x_E = 4 . $$
Subtract the first equation from the second one: $x_E = 2$. Then $x_B = 2$ and $x_A = 1$. We only added and subtracted, and we never divided. A division by 2 would be the place where a half can come in. The determinant of the three equations is $-1$, and the rule of Cramer divides by it.
:::

## Around midnight

What if the shop never closes? Divide the day into three blocks, and let each shift cover two blocks. One of the shifts goes over midnight: it covers the last block and the first one. Each block needs one person. The matrix and its determinant are
$$ \det \begin{pmatrix} 1 & 0 & 1 \\ 1 & 1 & 0 \\ 0 & 1 & 1 \end{pmatrix} = 2 . $$
Half a person on each shift covers everything, and the linear program pays for 1.5 people. With whole people two shifts are needed. The ones in the last column do not stand together, and this is enough to lose the whole corner.

## A program without this luck

::: example ex:tuni-plane (Tables and shelves)
A workshop makes $x$ tables and $y$ shelves in a week. A table brings 5 and a shelf 8. Each piece needs one day of a machine, and there are 6 days. A table needs 5 boards and a shelf 9 boards, and there are 45 boards. So we look for
$$ \max 5x + 8y \quad \text{subject to} \quad x + y \le 6, \quad 5x + 9y \le 45, \quad x, y \ge 0 . $$ {#eq:tuni-plane}
The two lines meet at $(\frac94, \frac{15}{4})$. There the value is $\frac{45}{4} + 30 = 41.25$, and this is the best value of the linear program. But nobody buys a quarter of a table.
:::

Can we round the corner? The nearest whole point is $(2, 4)$, and it needs $10 + 36 = 46$ boards. This is one too many. Rounding down gives $(2, 3)$ with the value 34. All 25 whole points of the polygon are few enough to try them one by one. The best one is $(0, 5)$ with the value 40. It makes no table at all, and it is far from the corner.

So the two linear programs behave in different ways. In the first one all corners are whole. In the second one the best corner is not, and it does not even tell us where to look. The determinant of its two rows is $1 \cdot 9 - 1 \cdot 5 = 4$, and the fractions of the corner are quarters.

::: pitfall pit:tuni-rounding (Rounding a solution)
A rounded corner can break a condition, and it can also be far from the best. With many unknowns there is more bad news. A point with $n$ entries that are not whole has $2^n$ whole neighbors when we round each entry up or down. All of them may be infeasible, although whole solutions exist elsewhere.
:::

::: check chk:tuni-opening
1. The owner needs 6 people in hour 4 instead of 5. Use the prices of the hours to find a lower bound for the pay. Is it reached?
2. Which rows and columns of the matrix @eq:tuni-shifts are equal? What does this say about the need in the first two hours?
3. In the program of the workshop, let a table bring 7 and a shelf 8. What is the value of the linear program at the corner $(\frac94, \frac{15}{4})$? Why is $(3, 3)$ a best whole point?
4. In the shop that never closes, each block needs $k$ people. What are the best values of the linear program and of a whole plan?
:::
