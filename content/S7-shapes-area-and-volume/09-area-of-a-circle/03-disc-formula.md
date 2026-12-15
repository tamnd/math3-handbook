---
title: Using the rule
---

In this section you use the rule with a radius, with a diameter and with decimals, and you meet the two most common errors.

## Four steps

To find the area of a circle, do these four steps:

1. Find the radius. If you know the diameter, halve it.
2. Multiply the radius by itself: $r \times r$.
3. Multiply the answer by 3.14.
4. Write the unit. If the radius is in centimetres, the area is in square centimetres.

::: example ex:disc-ten (A radius of 10 cm)
The radius is 10 cm. Then $r \times r = 10 \times 10 = 100$, and $3.14 \times 100 = 314$. The area is $314\ \text{cm}^2$. It is good to remember this one: a circle with a radius of 10 cm covers a little more than 3 squares of 10 cm by 10 cm.
:::

::: example ex:disc-play-circle (The play circle)
Back to the playground. The radius of the play circle is 3 m. Then $r \times r = 3 \times 3 = 9$, and $3.14 \times 9 = 28.26$. The area is $28.26\ \text{m}^2$. One tin covers $5\ \text{m}^2$, and $28.26 \div 5 = 5.652$. Five tins are not enough, so the class needs 6 tins.
:::

To multiply by 3.14, you can split it: $3.14 \times 9 = 3 \times 9 + 0.14 \times 9 = 27 + 1.26 = 28.26$. Or you can multiply $314 \times 9 = 2826$ and then put the decimal point back, two places from the right (S6).

## From a diameter

Many things are measured across: a plate, a pipe, a pizza, a coin. Then you know the diameter, not the radius. Halve the diameter first.

::: example ex:disc-plate (A plate)
A plate has a diameter of 24 cm. Its radius is $24 \div 2 = 12$ cm. Then $12 \times 12 = 144$ and $3.14 \times 144 = 452.16$. The plate has an area of about $452\ \text{cm}^2$.
:::

::: pitfall pit:disc-diameter (Halve the diameter first)
Ben uses the diameter of the plate in the rule: $3.14 \times 24 \times 24 = 1808.64\ \text{cm}^2$. This is 4 times too big. The rule needs the radius. When a question gives you the diameter, write "$r = \ldots$" before you start.
:::

::: pitfall pit:disc-times-two (r times r is not r times 2)
Lan finds the area of a circle with a radius of 3 cm as $3.14 \times 3 \times 2 = 18.84\ \text{cm}^2$. But $r \times 2$ is the diameter, which is a length. The rule needs $r \times r$, the area of the radius square. Look at @fig:disc-pitfall. The radius square has $3 \times 3 = 9$ squares of $1\ \text{cm}^2$, not 6. The area is $3.14 \times 9 = 28.26\ \text{cm}^2$.
:::

::: figure fig:disc-pitfall {fig=s7-disc-pitfall width=0.6}
(a) A circle of radius 3 cm with its radius square, cut into 9 squares of 1 square centimetre. (b) The same circle with its diameter, $3 \times 2 = 6$ cm.
:::

A quick test catches both errors. By @prop:disc-trap the area must be between $2 \times r \times r$ and $4 \times r \times r$. For a radius of 3 cm, that is between 18 and 36. Lan's answer of 18.84 is too close to 18, so check it again. Ben's answer of 1808.64 for the plate is far above $4 \times 12 \times 12 = 576$.

## Decimals and other units

The rule works for any radius, also a decimal one.

::: example ex:disc-decimal (A round rug)
A round rug has a radius of 1.5 m. Then $1.5 \times 1.5 = 2.25$, and $3.14 \times 2.25 = 7.065$. The rug covers about $7.07\ \text{m}^2$, rounded to two decimal places.
:::

Keep all the lengths in one unit. If a radius is 50 cm and you want the area in square metres, write the radius as 0.5 m first: $3.14 \times 0.5 \times 0.5 = 0.785\ \text{m}^2$. In square centimetres it is $3.14 \times 50 \times 50 = 7850\ \text{cm}^2$. Both answers are right, because $1\ \text{m}^2 = 10\,000\ \text{cm}^2$ (Chapter 6).

## One big pizza or two small ones?

A shop sells round pizzas in two sizes. A big pizza is 30 cm across, and a small one is 20 cm across. Two small pizzas cost the same as one big pizza. Which gives you more pizza? Look at @fig:disc-pizzas.

::: figure fig:disc-pizzas {fig=s7-disc-pizzas width=0.7}
(a) One pizza with a diameter of 30 cm. (b) Two pizzas with a diameter of 20 cm. All three are drawn to the same scale.
:::

::: example ex:disc-pizza (Compare the pizzas)
The big pizza has a radius of 15 cm. Its area is $3.14 \times 15 \times 15 = 3.14 \times 225 = 706.5\ \text{cm}^2$. A small pizza has a radius of 10 cm, so its area is $314\ \text{cm}^2$, and two of them make $628\ \text{cm}^2$. The one big pizza gives $78.5\ \text{cm}^2$ more. Two small pizzas have more crust round the edge, but less pizza.
:::

Many people think that two pizzas of 20 cm are more, because $20 + 20 = 40$ is more than 30. But areas do not add like lengths. Section 5 shows why.

## From the area back to the radius

Sometimes you know the area and want the radius. Then do the steps in the other order. Divide the area by 3.14 to get $r \times r$. Then find the number that gives $r \times r$ when you multiply it by itself.

::: example ex:disc-back (A pond)
A round pond has an area of $78.5\ \text{m}^2$. Then $r \times r = 78.5 \div 3.14 = 25$. The number that times itself makes 25 is 5, because $5 \times 5 = 25$. So the radius is 5 m, and the diameter is 10 m.
:::

::: check chk:disc-formula
1. Find the area of a circle with a radius of 4 cm.
2. Find the area of a coin with a diameter of 2 cm.
3. A circle has a radius of 0.1 m. Find its area in square metres and in square centimetres.
4. A round lid has an area of $1256\ \text{cm}^2$. Find its radius.
:::
