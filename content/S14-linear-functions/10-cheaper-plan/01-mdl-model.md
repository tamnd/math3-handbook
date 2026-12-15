---
title: Linear models
---

A water tank holds 600 litres. A tap at the bottom drains 25 litres each minute. How much water is in the tank after $t$ minutes? The water starts at 600 and goes down by 25 each minute, so after $t$ minutes it is $V = 600 - 25t$. This is a [[linear-function]] of $t$, with the slope $-25$ and the start value 600.

The rule needs more than its formula. The tank is empty when $600 - 25t = 0$, that is, at $t = 24$. After that the formula gives negative volumes, but the tank stays empty. So the rule holds only for the times from 0 to 24 minutes. @fig:mdl-tank shows the rule as a piece of a line.

::: figure fig:mdl-tank {fig=s14-mdl-tank width=0.6}
The water in the tank, $V = 600 - 25t$, for $t$ from 0 to 24 minutes. The model is the solid piece of the line from $(0, 600)$ to $(24, 0)$. The dashed part of the line, with negative volumes, does not belong to the story.
:::

## A model with a line

In S11 a [[model]] turned a word problem into an equation. Here a story becomes a function.

::: definition def:mdl-linear (Linear model) {lean="none: the school name for a linear function x to m times x plus b together with the meaning of x and y in a story and the inputs that make sense"}
A **linear model** of a story is a linear function $y = mx + b$ for two quantities of the story, together with three facts. The first is the meaning of $x$ and $y$, with their units. The second is the meaning of the rate $m$ and the start value $b$. The third is the set of inputs $x$ for which the function describes the story.
:::

A linear model fits a story in which one quantity changes at a constant [[rate]]. The rate $m$ is the change of $y$ for each unit of $x$, as in Chapter 2. The start value $b$ is the value of $y$ at $x = 0$, the [[y-intercept]] of Chapter 3.

::: example ex:mdl-tank (The tank)
The model of the tank is $V = -25t + 600$. Here $t$ is the time in minutes, and $V$ is the volume of water in litres. The rate $-25$ says that the tank loses 25 litres each minute. The start value 600 is the volume at the start. The model holds for $0 \leq t \leq 24$.
:::

::: example ex:mdl-parking (A non-example: parking by the hour)
A car park charges 3 for each hour or part of an hour. Parking for 20 minutes costs 3, and parking for 1 hour and 20 minutes costs 6. The cost jumps at each full hour and stays the same in between, so its graph is a staircase, not a line. No linear model fits this story. A linear model with the rate 3 for each hour gives 4 for 1 hour and 20 minutes, but the car park charges 6.
:::

## Sums and differences of models

Many costs are made of parts. A family pays for a gym and for a pool, and the total is the sum of the two costs. The next proposition says that the sum is again a linear model.

::: proposition prop:mdl-sum (Sums and differences of linear models)
For all numbers $x$,
$$(m_1 x + b_1) + (m_2 x + b_2) = (m_1 + m_2)x + (b_1 + b_2)$$
and
$$(m_1 x + b_1) - (m_2 x + b_2) = (m_1 - m_2)x + (b_1 - b_2).$$
So the sum and the difference of two linear models in the same input are linear models. The rates add or subtract, and so do the start values.
:::

::: proof
Remove the brackets and collect the terms in $x$ and the numbers, as in S11: $m_1 x + m_2 x = (m_1 + m_2)x$ and $b_1 + b_2$ stays. For the difference, the minus sign changes the signs of $m_2 x$ and $b_2$, so we get $m_1 x - m_2 x = (m_1 - m_2)x$ and $b_1 - b_2$.
:::

For example, a gym costs 40 to join and 15 each month, and a pool costs 20 to join and 10 each month. After $x$ months the family has paid $(15x + 40) + (10x + 20) = 25x + 60$. Together they pay 25 each month, after a start of 60.

## A model from two facts

Often a story does not give the rate. It gives two facts, two points of the line. Then we find the model with the method of Chapter 4.

::: example ex:mdl-print (Posters)
A shop prints posters. An order of 20 posters costs 110, and an order of 50 posters costs 230. The shop uses one fixed charge for each order and one price for each poster. Write a linear model for the cost.

Step 1. Name the quantities. Let $x$ be the number of posters and $y$ the cost of the order. The facts are the points $(20, 110)$ and $(50, 230)$.

Step 2. Find the rate. The slope is $\frac{230 - 110}{50 - 20} = \frac{120}{30} = 4$. So each poster costs 4.

Step 3. Find the start value. From $110 = 4 \times 20 + b$ we get $b = 30$. The fixed charge for an order is 30.

Step 4. Write the model and its inputs. The model is $y = 4x + 30$, for whole numbers $x \geq 1$. Check: $4 \times 50 + 30 = 230$.
:::

::: pitfall pit:mdl-swap (Rate and start value swapped)
A taxi charges 4 at the start and 3 for each kilometre. Nam writes $y = 4x + 3$. Then a ride of 10 km costs 43 by his model, but the taxi charges $4 + 3 \times 10 = 34$. The number that goes with $x$ is the rate, the amount for each kilometre. The right model is $y = 3x + 4$. Test a model with one input that you can compute by hand.
:::

::: check chk:mdl-model
1. A bike rental charges 8 at the start and 3 for each hour. Write a linear model for the cost, and say what the slope and the start value mean. What do 5 hours cost?
2. A pool holds 1200 litres of water, and a pump adds 150 litres each minute. The pool is full at 3000 litres. Write a model for the water in the pool, and give the times for which it holds.
3. A magazine costs 50 for 3 months and 100 for 8 months, with a fixed fee and a price for each month. Find a linear model for the cost.
4. A taxi charges 5 for each kilometre or part of a kilometre. Is there a linear model for the fare? Explain.
:::
