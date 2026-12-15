---
title: Same perimeter, different shapes
---

Now we turn the question around. You know the perimeter. What can the sides be? And does the perimeter tell you how much ground a fence holds in?

## Half the perimeter

The walk half way around a rectangle goes along one length and one width, as you saw in @fig:perim-half-way. So half the perimeter is the length plus the width.

::: proposition prop:perim-half (Half the perimeter)
For each rectangle, $\text{length} + \text{width} = \text{perimeter} \div 2$.
:::

::: proof (Why it works)
By @prop:perim-rectangle the perimeter is two copies of length + width. So one copy of length + width is half the perimeter, $\text{perimeter} \div 2$.
:::

This rule finds a missing side. First halve the perimeter. Then take away the side you know.

::: example ex:perim-missing-width (A missing width)
A rectangle has a perimeter of 30 cm and a length of 9 cm. How wide is it? Half the perimeter is $30 \div 2 = 15$ cm, which is length + width. So the width is $15 - 9 = 6$ cm. Check: $2 \times (9 + 6) = 30$ cm.
:::

::: example ex:perim-missing-square (A missing side of a square)
A square has a perimeter of 36 cm. Its four sides are equal, so each side is $36 \div 4 = 9$ cm. In the same way, an equilateral triangle with a perimeter of 27 cm has sides of $27 \div 3 = 9$ cm.
:::

::: pitfall pit:perim-half-first (Halve first)
Kim finds the width of a rectangle with a perimeter of 30 cm and a length of 9 cm. She writes $30 - 9 = 21$ cm. But 30 cm goes around the whole rectangle, with two lengths in it, not one. Take away both lengths, $30 - 9 - 9 = 12$ cm, and that is two widths, so the width is 6 cm. Or halve first, as in @ex:perim-missing-width.
:::

## Twenty centimetres of fence

Ben has a string 20 cm long. He lays it on square paper as a rectangle, along the lines, with whole centimetres for the sides. Which rectangles can he make? By @prop:perim-half, the length and the width add up to $20 \div 2 = 10$ cm. So the sides are two whole numbers that make 10. @fig:perim-same-twenty shows all of them.

::: figure fig:perim-same-twenty {fig=s7-perim-same-twenty width=0.62}
The five rectangles with whole sides and a perimeter of 20 cm, on square paper: 9 by 1, 8 by 2, 7 by 3, 6 by 4 and 5 by 5. The number in each rectangle counts its squares.
:::

The perimeter is the same, 20 cm, for all five. But count the squares inside each of them, as you did in S3, Chapter 9: 9, 16, 21, 24 and 25.

The long thin rectangle holds only 9 squares. The square holds 25 squares, almost three times as many. So the same fence can hold in different amounts of ground. The number of squares inside is the [[area]] of the shape, and in Chapter 6 you find it with a multiplication. There you also see why the square holds the most.

## Twelve squares, different fences

Now turn it around. Kim has 12 paper squares of 1 cm. She lays them as a rectangle in three ways. Look at @fig:perim-same-area.

::: figure fig:perim-same-area {fig=s7-perim-same-area width=0.8}
Three rectangles, each made of the same 12 squares of 1 cm. Their perimeters are 26 cm for 12 by 1, 16 cm for 6 by 2 and 14 cm for 4 by 3.
:::

::: example ex:perim-twelve-squares (The same squares)
Each rectangle has 12 squares inside. The perimeters are $2 \times (12 + 1) = 26$ cm, $2 \times (6 + 2) = 16$ cm and $2 \times (4 + 3) = 14$ cm. The long thin rectangle needs almost twice as much fence as the rectangle 4 by 3.
:::

So the perimeter and the area are two different measures, and one does not tell you the other.

::: pitfall pit:perim-not-area (A longer fence, more ground?)
Ben has two gardens to choose from. The first has a fence of 26 m and the second a fence of 14 m. "The first is bigger," he says, "because its fence is longer." But look at @fig:perim-same-area with metres for centimetres: both gardens can hold the same 12 squares of 1 m. Compare the squares inside, not the fences. People made this mistake two thousand years ago, as the notes at the end of the chapter tell.
:::

## Game: Twelve sticks

A game for two players. You need 12 matchsticks or 12 strips of paper, all of the same length, and a sheet of square paper whose squares are as long as a stick. @fig:perim-game shows four fences that you can make.

::: figure fig:perim-game {fig=s7-perim-game width=0.8}
Four shapes, each with a fence of 12 sticks along the lines of square paper. (a) A square of 3 by 3, with 9 squares inside. (b) A rectangle of 4 by 2, with 8 squares. (c) A square of 3 by 3 with one corner square out, with 8 squares. (d) A cross, with 5 squares.
:::

1. The first player lays all 12 sticks on the lines of the paper, as a closed fence with no stick inside it. The fence must not cross itself.
2. The player counts the squares inside the fence. That number is the score.
3. Now the second player makes a fence with all 12 sticks. The fence must have a shape that was not made before.
4. Play 3 rounds each. Add your scores. The player with the larger total wins.

The perimeter is 12 each time, because every fence uses all 12 sticks. But the scores in the four fences of the picture go from 5 to 9. Can any shape give more than 9? For a harder game, use 16 or 18 sticks.

::: check chk:perim-same
1. A rectangle has a perimeter of 24 cm and a width of 5 cm. How long is it?
2. A square has a perimeter of 6 m. How long is each side?
3. List all the rectangles with whole sides and a perimeter of 16 cm. Which one has the most squares inside?
4. Two rectangles each have 18 squares inside: 9 by 2 and 6 by 3. Which one has the shorter perimeter?
:::
