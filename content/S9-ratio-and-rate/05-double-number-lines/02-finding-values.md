---
title: Finding values on the lines
---

A tap fills a tank at a steady rate: 12 L of water in 8 minutes. How much water comes out in 5 minutes? The number 5 is not a multiple of 8, so no whole number of copies of the pair (8 min, 12 L) gives 5 min. A double number line lets you reach 5 min in small steps that you can trust.

## Four moves

You start from a pair that you know and make new pairs. Each move does the same thing to both lines, and @prop:dnl-same-ratio tells you that the new pair is on the same double number line.

- Multiply. Go 2, 3 or more times as far along both lines. From 8 min and 12 L you get 16 min and 24 L.
- Halve, or divide by another number. Go half as far along both lines. From 8 min and 12 L you get 4 min and 6 L.
- Go to one. Divide both values by the top value. From 8 min and 12 L you get 1 min and $12 \div 8 = 1.5$ L.
- Add pieces. Put two known pairs end to end. From 4 min and 6 L and from 1 min and 1.5 L you get 5 min and 7.5 L.

@fig:dnl-strategies shows the three moves that answer the question of the tap.

::: figure fig:dnl-strategies {fig=s9-dnl-strategies width=1}
Three moves on a double number line of minutes and litres. Top: halve 8 min and 12 L to get 4 min and 6 L. Middle: divide by 8 to get 1 min and 1.5 L. Bottom: add the pairs for 4 min and for 1 min to get 5 min and 7.5 L.
:::

So the tap gives 7.5 L in 5 minutes. You can reach the same answer in other ways. The pair for 1 minute is 1 min and 1.5 L, and 5 minutes are 5 copies of it, so they give $5 \times 1.5 = 7.5$ L. Two ways to the same answer are a good check.

The move "add pieces" needs a reason, because it is not a multiplication. The proposition below gives it.

::: proposition prop:dnl-add (Adding two pairs)
Two pairs $x_1$ over $y_1$ and $x_2$ over $y_2$ are on the same double number line. Then the pair $x_1 + x_2$ over $y_1 + y_2$ is on it too. So is the pair $x_1 - x_2$ over $y_1 - y_2$ when $x_1$ is larger than $x_2$.
:::

::: proof
Let the known pair of the line be $a$ over $b$, and let $k = \tfrac{b}{a}$. By @prop:dnl-same-ratio, $y_1 = k \times x_1$ and $y_2 = k \times x_2$. Add the two equations: $y_1 + y_2 = k \times x_1 + k \times x_2 = k \times (x_1 + x_2)$. This is the rule of @prop:dnl-same-ratio for the top value $x_1 + x_2$, so its partner on the bottom line is $y_1 + y_2$. Subtract the equations in place of adding them, and you get the second claim.
:::

The proof uses the distributive law: $k \times x_1 + k \times x_2 = k \times (x_1 + x_2)$. On the picture, put a step of $x_1$ and a step of $x_2$ end to end on the top line. They sit over a step of $y_1$ and a step of $y_2$ on the bottom line.

## Values between two ticks

A car uses fuel at a steady rate: 6 L for every 100 km. How much fuel does it use on a trip of 250 km? @fig:dnl-part-step shows the double number line.

::: figure fig:dnl-part-step {fig=s9-dnl-part-step width=1}
A car uses 6 L of fuel for every 100 km. The ticks are at steps of 100 km and 6 L. The trip of 250 km is halfway between 200 km and 300 km, so its fuel is halfway between 12 L and 18 L.
:::

The value 250 km is halfway between the ticks 200 km and 300 km. The bottom line has equal steps too, so the fuel is halfway between 12 L and 18 L, which is 15 L. In the language of the four moves: 200 km are 2 steps, so they use 12 L. 50 km are half a step, so they use 3 L. Add the pieces: $12 + 3 = 15$ L.

::: example ex:dnl-pencils (Pencils in a box)
A box of 4 pencils costs 10. What do 6 pencils cost? What do 14 pencils cost?

If you go to one, the price of 1 pencil is $10 \div 4$, which is not a whole number. So go to two in place of one: halve the pair to get 2 pencils for 5. Six pencils are 4 pencils and 2 pencils, so they cost $10 + 5 = 15$. Fourteen pencils are 7 steps of 2 pencils, so they cost $7 \times 5 = 35$. Check with another path: 14 pencils are $3 \times 4 + 2$ pencils, so they cost $3 \times 10 + 5 = 35$.
:::

::: example ex:dnl-flour (Flour for bread)
A baker uses 750 g of flour for 2 loaves of bread. How much flour does she use for 5 loaves? How many loaves can she bake from 6 kg of flour?

Draw loaves on the top line and grams on the bottom line, and mark 2 over 750. Halve to get 1 loaf over 375 g. Then 5 loaves are 2 loaves, 2 loaves and 1 loaf, so they use $750 + 750 + 375 = 1875$ g. For the second question, write 6 kg as 6000 g, so that both values on the bottom line have one unit. Count the steps of 750 g in 6000 g: $6000 \div 750 = 8$ steps. Each step is 2 loaves on the top line, so 6 kg give $8 \times 2 = 16$ loaves.
:::

The second question of @ex:dnl-flour goes from the bottom line to the top line. A double number line works in both directions. You can start from a value on either line.

::: pitfall pit:dnl-add-same (Do not add the same number to both lines)
The tap gives 12 L in 8 minutes. Leo says: "10 minutes are 2 minutes more than 8, so the tap gives $12 + 2 = 14$ L." This is wrong. A step of 2 min on the top line does not go with a step of 2 L on the bottom line. It goes with a step of $2 \times 1.5 = 3$ L, so the tap gives $12 + 3 = 15$ L in 10 minutes. The two lines have different scales. A move on the top line goes with a move of the same factor on the bottom line, not of the same amount.
:::

::: check chk:dnl-finding
1. A printer prints 45 pages in 3 minutes. Use a double number line to find the pages in 1 minute, in 4 minutes and in 7 minutes.
2. 8 m of rope have a mass of 2 kg. Find the mass of 12 m of rope by adding pieces.
3. A plant grows 6 cm in 4 weeks at a steady rate. Leo says that in 6 weeks it grows 8 cm. Find the right length and say what he did wrong.
:::
