---
title: The fence and the field
---

Kim's family has 20 m of fence for a rabbit run. The run must be a rectangle with sides of whole metres. "Does the shape matter?" asks Kim. "The fence is always 20 m." In this section you see that the length round a shape and its area are different things.

## Same fence, different areas

The length all the way round a shape is its [[perimeter]]. For a rectangle it is the length plus the width plus the length plus the width. A fence of 20 m goes round a rectangle when the length and the width add up to 10 m. @fig:arect-same-perimeter shows all the rectangles that Kim can make.

::: figure fig:arect-same-perimeter {fig=s7-arect-same-perimeter width=0.95}
Five rectangles, each with a perimeter of 20 cm. For Kim's run, read each centimetre as 1 m. Under each rectangle is its area.
:::

The fence is the same for each run, but the areas go from $9\ \text{m}^2$ to $25\ \text{m}^2$. The long thin run, 9 m by 1 m, has an area of only $9\ \text{m}^2$. The square run, 5 m by 5 m, has an area of $25\ \text{m}^2$, almost three times as much. So the shape is important for the rabbits.

::: proposition prop:arect-square-wins (The square wins)
Of all the rectangles with the same perimeter, the square has the biggest area.
:::

::: proof (Why it works)
Take a rectangle that is not a square, such as 7 m by 3 m in @fig:arect-square-wins (a). The square with the same perimeter has sides halfway between the two sides, here 5 m. The rectangle is 2 m longer and 2 m narrower than this square. Cut off the end strip, 2 m by 3 m. Turn it and put it on top of the rest, as in (b). The pieces now fill the 5 by 5 square, except for a corner of 2 by 2. So the rectangle has the area of the square minus a small square: $21 = 25 - 4$. The same cut works for any rectangle that is not a square, so its area is always less than the area of the square.
:::

::: figure fig:arect-square-wins {fig=s7-arect-square-wins width=0.75}
(a) A rectangle 7 by 3 with a strip 2 by 3 at its end. (b) The strip is turned and moved to the top: the pieces fill a 5 by 5 square except a 2 by 2 corner.
:::

## Same area, different fences

Now go back to the rectangles of area $24\ \text{cm}^2$ in @fig:arect-area-24. They all have the same area. Their perimeters are:

- 24 by 1: $24 + 1 + 24 + 1 = 50$ cm;
- 12 by 2: $12 + 2 + 12 + 2 = 28$ cm;
- 8 by 3: $8 + 3 + 8 + 3 = 22$ cm;
- 6 by 4: $6 + 4 + 6 + 4 = 20$ cm.

The long thin strip needs the longest fence, and the rectangle that is closest to a square needs the shortest. So two shapes with the same area can have different perimeters, and two shapes with the same perimeter can have different areas. Area and perimeter measure different things: area counts the squares inside, and perimeter measures the edge.

::: pitfall pit:arect-mix (Area is not perimeter)
Ben says, "My rectangle has a bigger perimeter than Lan's, so it has a bigger area too." This is not always true. In @fig:arect-game, Lan's 6 by 1 rectangle has the bigger perimeter, 14, but the smaller area, 6. Also take care with units: a perimeter is a length, in cm or m, and an area is in square units, such as $\text{cm}^2$ or $\text{m}^2$.
:::

::: example ex:arect-same-numbers (Same number, different things)
Look at shape C in @fig:arect-practice. Its area is $24\ \text{cm}^2$ and its perimeter is 24 cm. The two numbers are the same, but they are not the same thing. Draw the shape with sides in millimetres: the area becomes $2400\ \text{mm}^2$ and the perimeter 240 mm.
:::

## Game: Area or fence?

A game for two players, with two dice, a coin, square paper and a pencil for each player. In each round, each player rolls the two dice and draws a rectangle with these sides on the square paper. Then one player tosses the coin. Heads: the player with the bigger area wins the round. Tails: the player with the bigger perimeter wins. If the two numbers are equal, nobody wins the round. Play 10 rounds. @fig:arect-game shows one round. If the coin shows heads, Ben wins with an area of 9. If it shows tails, Lan wins with a fence of 14.

::: figure fig:arect-game {fig=s7-arect-game width=0.75}
A round of the game: Lan rolls 6 and 1, and Ben rolls 3 and 3.
:::

After some rounds, talk about it. Which rolls are good for area? Which are good for the fence? Can a rectangle win for both?

::: check chk:arect-perimeter-area
1. Find the area and the perimeter of a rectangle 8 m by 2 m, and of a square 4 m by 4 m. What do you notice?
2. A rectangle has a perimeter of 16 cm and whole centimetre sides. Which one has the biggest area?
3. Draw two rectangles with an area of $12\ \text{cm}^2$ and different perimeters.
:::
