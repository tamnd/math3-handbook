---
title: Models in pieces, and the limits of a model
---

An electricity company charges 2 for each of the first 100 kilowatt hours in a month, and 3 for each kilowatt hour above 100. A family uses 160 kilowatt hours. What is the bill? The first 100 cost $2 \times 100 = 200$, and the other 60 cost $3 \times 60 = 180$. So the bill is 380. The rate changes at 100, so one line does not describe the whole bill.

## Two rates that join

For $x \leq 100$ the bill is $y = 2x$. For $x \geq 100$ the bill is 200 for the first 100 units and 3 for each of the other $x - 100$ units: $y = 200 + 3(x - 100) = 3x - 100$. Both rules give 200 at $x = 100$. @fig:mdl-pieces shows the bill as two pieces of lines that join at $(100, 200)$.

::: figure fig:mdl-pieces {fig=s14-mdl-pieces width=0.65}
The electricity bill: the piece of $y = 2x$ from 0 to 100 kilowatt hours, and the piece of the steeper line $y = 3x - 100$ after 100. The pieces join at $(100, 200)$. The dashed line continues the first piece, and it lies below the bill for more than 100 kilowatt hours.
:::

::: proposition prop:mdl-pieces (Two rates that join)
A plan charges $a$ for each unit up to $k$ units, and $b$ for each unit above $k$. Then the cost of $x$ units is $y = ax$ for $0 \leq x \leq k$, and
$$y = bx - (b - a)k$$
for $x \geq k$. Both rules give $ak$ at $x = k$.
:::

::: proof
For $x \leq k$, all $x$ units cost $a$ each, so $y = ax$. For $x \geq k$, the first $k$ units cost $ak$, and the other $x - k$ units cost $b$ each. So $y = ak + b(x - k) = bx - bk + ak = bx - (b - a)k$. At $x = k$ this gives $bk - bk + ak = ak$, the same as $ak$ from the first rule.
:::

So the bill has no jump at $k$. Each piece is a linear model, with its own inputs. To use the model, first decide which piece holds.

::: example ex:mdl-bill (A bill of 290)
A family pays 290 for electricity in a month. How many kilowatt hours did it use?

Step 1. Decide the piece. The first piece gives at most $2 \times 100 = 200$. The bill 290 is more than 200, so the family used more than 100 kilowatt hours, and the second piece holds.

Step 2. Solve $3x - 100 = 290$. This gives $3x = 390$ and $x = 130$.

Step 3. Check: the first 100 cost 200, and the other 30 cost 90. The total is 290. The family used 130 kilowatt hours.
:::

::: example ex:mdl-one-line (A non-example: one line for the bill)
Mai has two bills, 100 for 50 kilowatt hours and 380 for 160 kilowatt hours, and she draws the line through $(50, 100)$ and $(160, 380)$. Its slope is $\frac{280}{110} = \frac{28}{11}$, which is not a rate of the company. At 100 kilowatt hours her line gives about 227, but the bill is 200. The rate of the bill changes at 100, so no single line fits it. With the step test of Chapter 1: from 0 to 100 the bill grows by 200, but from 100 to 200 it grows by 300.
:::

## The limits of a model

A model is a function and a story together. Before we use a model, we ask three questions.

- Which inputs make sense? The number of posters is a whole number, and the tank has water only for the first 24 minutes.
- Is the rate the same for all these inputs? If it changes, as for the electricity, we need pieces.
- Are the units of the input the units of the rate? A rate for each hour needs the time in hours.

The last question is the most common source of errors.

::: pitfall pit:mdl-units (Minutes for hours)
A bike rental charges 5 at the start and 12 for each hour: $y = 12x + 5$ with $x$ in hours. Bao rents a bike for 45 minutes and computes $12 \times 45 + 5 = 545$. But 45 minutes is $\frac{3}{4}$ of an hour, so the cost is $12 \times \frac{3}{4} + 5 = 14$. Change the input to the unit of the rate first. For $t$ minutes the model is $y = 12 \times \frac{t}{60} + 5 = \frac{t}{5} + 5$.
:::

::: check chk:mdl-pieces
1. With the electricity plan of this section, find the bill for 80 kilowatt hours and for 120 kilowatt hours.
2. A family pays 350 for electricity. How many kilowatt hours did it use?
3. A water company charges 6 for each of the first 10 cubic metres in a month and 9 for each cubic metre above 10. Write the bill for $x \geq 10$ with @prop:mdl-pieces, and check that both rules agree at 10.
4. A model for the cost of a boat ride is $y = 20x + 10$, with $x$ in hours. What does a ride of 30 minutes cost?
:::
