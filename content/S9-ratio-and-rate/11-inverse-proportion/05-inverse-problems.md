---
title: Solving inverse problems
---

A school camp has food for 6 people for 10 days. After 2 days, 2 more people join the group. How many more days does the food last? This problem has a change in the middle, so the formula $y = c \div x$ is not enough by itself. But one idea solves it and all the other problems of this section: find the total first.

## Find the total first

The constant product of an inverse proportion is the total of the story. When you know the total, each question becomes a division.

::: proposition prop:ivp-total-first (Find the total first)
Let $x$ and $y$ be inversely proportional, and let one pair $(x_1, y_1)$ be known. Then for each value $x_2$ of the first quantity, the matching value of the second quantity is $y_2 = (x_1 \times y_1) \div x_2$.
:::

::: proof
The quantities are inversely proportional, so the product is the same for each pair: $x_2 \times y_2 = x_1 \times y_1$. Divide both sides by $x_2$, which is larger than 0. This gives $y_2 = (x_1 \times y_1) \div x_2$.
:::

The method has three steps. First, ask if the answer should be larger or smaller. Second, find the total $x_1 \times y_1$ and name its unit. Third, divide the total by the new value. A unit such as "worker-days" or "person-days" helps you to see what the total means.

## Workers and days

::: example ex:ivp-workers (Builders on a wall)
Six builders build a wall in 8 days. How long do 4 builders take? Assume that all the builders work at the same [[rate]], every day.

Step 1. Fewer builders take more time, so the answer is larger than 8 days.

Step 2. The total is $6 \times 8 = 48$ builder-days. This is the work in the wall.

Step 3. Four builders share it: $48 \div 4 = 12$ days.

Step 4. Check: 12 is larger than 8, as Step 1 said, and $4 \times 12 = 48$.
:::

## Speed and time

::: example ex:ivp-train (A slower train)
A train goes from one city to another at 90 km/h in 4 hours. On a day with work on the track, it can only go at 60 km/h. How long does the trip take?

Step 1. A slower train takes more time, so the answer is larger than 4 hours.

Step 2. The total is the distance: $90 \times 4 = 360$ km.

Step 3. At 60 km/h: $360 \div 60 = 6$ hours.

The assumption is that the train goes at the same speed for the whole trip. A real train is slower when it starts and stops, so 6 hours is a good estimate, not an exact time.
:::

## People and days of food

Now go back to the camp. @fig:ivp-food draws the food as squares: one square is the food for one person for one day.

::: figure fig:ivp-food {fig=s9-ivp-food width=1}
The food of the camp as squares, one square for one person for one day. There are $6 \times 10 = 60$ squares. In the first 2 days, 6 people eat 12 squares. The 48 squares that are left feed 8 people for 6 days.
:::

::: example ex:ivp-food-steps (Food for a camp)
A camp has food for 6 people for 10 days. After 2 days, 2 more people join. How many more days does the food last?

Step 1. Find the total food: $6 \times 10 = 60$ person-days.

Step 2. In the first 2 days, 6 people eat $6 \times 2 = 12$ person-days.

Step 3. The food left is $60 - 12 = 48$ person-days.

Step 4. Now there are $6 + 2 = 8$ people. They share the food left: $48 \div 8 = 6$ days.

The food lasts 6 more days. The camp lasts $2 + 6 = 8$ days in all, not 10. The assumption is that each person eats the same amount each day.
:::

The wrong path here is to compute $60 \div 8 = 7.5$ days. It forgets the food that the 6 people ate before the others came. The squares of @fig:ivp-food show why: the first 2 columns are gone.

## The size and the number of tiles

The tiles of a floor give a total of another sort: an area. Tiles of one size cover the floor; tiles of a larger size cover it with fewer pieces. @fig:ivp-tiles shows one floor with three sizes of tile.

::: figure fig:ivp-tiles {fig=s9-ivp-tiles width=1}
A floor of 120 cm by 180 cm with square tiles. (a) Tiles with a side of 20 cm: 6 by 9, so 54 tiles. (b) Tiles with a side of 30 cm: 4 by 6, so 24 tiles. (c) Tiles with a side of 60 cm: 2 by 3, so 6 tiles.
:::

::: example ex:ivp-tiles (Tiles on a floor)
The floor of @fig:ivp-tiles has an area of $120 \times 180 = 21{,}600$ square centimetres.

- A tile of 20 cm has an area of $20 \times 20 = 400$ square centimetres, and $21{,}600 \div 400 = 54$ tiles.
- A tile of 30 cm has an area of 900 square centimetres, and $21{,}600 \div 900 = 24$ tiles.
- A tile of 60 cm has an area of 3600 square centimetres, and $21{,}600 \div 3600 = 6$ tiles.

The area of one tile and the number of tiles are inversely proportional: $400 \times 54$, $900 \times 24$ and $3600 \times 6$ are all $21{,}600$.
:::

Look at the side of a tile instead of its area. From 30 cm to 60 cm, the side doubles, but the number of tiles goes from 24 to 6: it is divided by 4, not by 2. So the side of a tile and the number of tiles are not inversely proportional. The area of a tile is the quantity that goes with the number of tiles. The assumption is that the tiles fit with no gaps and no cut tiles.

## Assumptions

Each problem of this section rests on an assumption. Write it down with the answer.

- Workers: all the workers work at the same rate, and more workers do not get in the way of each other.
- Speed and time: the speed stays the same for the whole trip.
- Food: each person eats the same amount each day.
- Tiles: the tiles fit the floor with no gaps and no cut tiles.

If an assumption is false, the answer is only an estimate. A wall cannot be built in a few minutes by 1000 builders, because they do not all fit next to the wall.

::: pitfall pit:ivp-wrong-total (The wrong total)
Rosa reads: "3 taps fill a tank in 20 minutes. How long do 5 taps take?" She computes $3 + 20 = 23$ and $23 \div 5 = 4.6$ minutes. The total of an inverse proportion is a product, not a sum. The total is $3 \times 20 = 60$ tap-minutes, and 5 taps take $60 \div 5 = 12$ minutes.
:::

::: check chk:ivp-problems
1. Eight workers dig a ditch in 15 days. How many days do 12 workers take? Say your assumption.
2. A bus goes at 75 km/h and takes 2 hours. How fast must it go to take 1.5 hours?
3. A ship has food for 20 sailors for 30 days. After 10 days, 4 sailors leave the ship. How many more days does the food last?
4. A wall is covered by 72 square tiles with a side of 10 cm. How many square tiles with a side of 20 cm cover the same wall?
:::
