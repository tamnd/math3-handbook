---
title: A constant product
---

A cyclist rides 120 km from one town to the next. At 20 km/h the trip takes 6 hours. At 40 km/h it takes 3 hours. At 60 km/h it takes 2 hours. In each case the speed times the time is $120$, the distance. The distance does not change when the cyclist goes faster: it is shared among fewer hours. @fig:ivp-trip shows the speeds and the times in a table.

::: figure fig:ivp-trip {fig=s9-ivp-trip width=0.9}
A trip of 120 km at four speeds. When the speed is multiplied by a number (the arrows above the table), the time is divided by the same number (the arrows below the table). The speed times the time is 120 in each column.
:::

The painters, the cookies and the trip have the same pattern. In each story there are two quantities, and their product is a fixed total: 24 hours of painting, 12 cookies, 120 km. This pattern has a name.

## The definition

::: definition def:ivp-inverse (Inverse proportion) {lean="none: a name for a pattern in a story, which a learner tests on a table of values"}
Two quantities $x$ and $y$, both larger than 0, are **inversely proportional** if their product is the same number $c$ for every pair of values that belong together:
$$x \times y = c.$$
The number $c$ is the constant product. We also say that $x$ and $y$ are in **inverse proportion**.
:::

The constant product is the total of the story. For the painters it is the work, 24 hours of painting. For the trip it is the distance, 120 km. For a store of food it is the food, counted in "days of food for one person".

From $x \times y = c$ you can find $y$ for each $x$: divide both sides by $x$, and $y = c \div x$. In the same way, $x = c \div y$. So if you know the constant product and one of the two quantities, you can find the other one.

::: example ex:ivp-c-from-pair (Find the constant, then the missing value)
Five pumps empty a pond in 12 hours. All the pumps are the same. How long do 6 pumps take?

The constant product is $5 \times 12 = 60$ pump-hours. It is the work that the pond needs. Six pumps share it, so each one works $60 \div 6 = 10$ hours. The 6 pumps empty the pond in 10 hours.
:::

::: example ex:ivp-not-inverse (A non-example: the ages of two sisters)
Ana is 4 years old and her sister is 10. Next year they are 5 and 11, and the year after, 6 and 12. The products are $4 \times 10 = 40$, $5 \times 11 = 55$ and $6 \times 12 = 72$. They are not the same, so the ages are not inversely proportional. Here the difference stays the same: the sister is always 6 years older. Both ages grow, so this is not even a "more means less" story.
:::

## Doubling halves

The arrows of @fig:ivp-trip show a rule. From 20 km/h to 40 km/h the speed is multiplied by 2, and the time goes from 6 hours to 3 hours: it is divided by 2. From 40 km/h to 60 km/h the speed is multiplied by $1.5$, and the time goes from 3 to 2 hours: it is divided by $1.5$.

::: proposition prop:ivp-double-half (Multiply one, divide the other)
Let $x$ and $y$ be inversely proportional. If $x$ is multiplied by a number $n$ larger than 0, then $y$ is divided by $n$. In particular, if $x$ is doubled, then $y$ is halved.
:::

::: proof
Let $c$ be the constant product, so $x \times y = c$. The new value of $x$ is $n \times x$, and the new value of $y$ must give the same product $c$ with it. So the new $y$ is $c \div (n \times x)$. Now try the number $y \div n$: $(n \times x) \times (y \div n) = x \times y = c$, because multiplying by $n$ and dividing by $n$ cancel. Only one number gives the product $c$ with $n \times x$, so the new $y$ is $y \div n$.
:::

The proof uses the product. You can also see the rule with the area of a rectangle. The area model of the opening uses one square for one painter working for one hour. Then the team is a rectangle: the number of painters is its width, the number of hours is its height, and the work is its area.

Cut the rectangle of 4 by 6 into a top half and a bottom half, as in @fig:ivp-double-half. Each half is 4 wide and 3 high. Put the two halves side by side. The new rectangle is 8 wide and 3 high. The squares are the same squares, so the area is still 24. The width doubled and the height halved. In the story: 8 painters do the same work as 4 painters, in half the time.

::: figure fig:ivp-double-half {fig=s9-ivp-double-half width=0.9}
Doubling the width halves the height. (a) A rectangle 4 squares wide and 6 squares high, cut along the dashed line into two halves. (b) The two halves side by side: 8 squares wide and 3 squares high. No square is lost or added, so the area is 24 in both.
:::

## A worked example

::: example ex:ivp-worked-product (A table with gaps)
The quantities $x$ and $y$ are inversely proportional. Fill in the table.

| $x$ | 2 | 3 | 5 | ? |
| --- | --- | --- | --- | --- |
| $y$ | 15 | ? | ? | 1 |

Step 1. Find a pair that is complete. The first column has $x = 2$ and $y = 15$.

Step 2. Find the constant product: $c = 2 \times 15 = 30$.

Step 3. For $x = 3$: $y = 30 \div 3 = 10$. For $x = 5$: $y = 30 \div 5 = 6$.

Step 4. For $y = 1$: $x = 30 \div 1 = 30$.

Step 5. Check each column: $2 \times 15$, $3 \times 10$, $5 \times 6$ and $30 \times 1$ are all 30.
:::

::: pitfall pit:ivp-direct-method (The direct method on an inverse story)
"4 painters take 6 hours. So 8 painters take 12 hours." This answer doubles the time because the painters doubled. That is the rule of direct proportion. Here more painters mean less time, so the time must go down. Before you compute, say in words if the answer should be larger or smaller. Then find the constant product: $4 \times 6 = 24$ and $24 \div 8 = 3$ hours.
:::

::: check chk:ivp-product
1. The quantities $x$ and $y$ are inversely proportional, and $y = 8$ when $x = 6$. Find $y$ when $x = 4$, $x = 12$ and $x = 16$.
2. A car takes 3 hours for a trip at 80 km/h. How long does it take at 60 km/h? What is the constant product, and what does it mean in the story?
3. Draw a rectangle of 3 by 8 squares. Cut it and put the pieces together into a rectangle of 6 by 4. Which rule of this section does it show?
:::
