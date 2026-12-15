---
title: Rectangles and squares
---

Many shapes around us are rectangles: a page, a door, a table, a football pitch. You can find the perimeter of a rectangle by adding its four sides. But a rectangle has only two different lengths, so there is a shorter way.

## Half way around and back

Look at the [[rectangle]] in @fig:perim-half-way. It is 8 cm long and 5 cm wide.

::: figure fig:perim-half-way {fig=s7-perim-half-way width=0.62}
A rectangle 8 cm long and 5 cm wide. The bottom and the right side are thick: they go from one dot to the other, 8 + 5 = 13 cm. The top and the left side are dashed: they go back, 8 + 5 = 13 cm too. The marks show the pairs of equal sides.
:::

In a rectangle the opposite sides have the same length. Cut a rectangle out of paper and fold it in half, so that the left side lies on the right side. The two sides match, end to end. Then fold it the other way, so that the top lies on the bottom. They match too. So the top is as long as the bottom, and the left side is as long as the right side.

Now walk from the bottom left corner to the top right corner, along the bottom and up the right side. That is half the way around, and it is $8 + 5 = 13$ cm. The way back, along the top and down the left side, has the same two lengths, so it is 13 cm too. The whole way is $2 \times 13 = 26$ cm.

::: proposition prop:perim-rectangle (The perimeter of a rectangle)
The perimeter of a rectangle is two times the sum of its length and its width:

$$\text{perimeter} = 2 \times (\text{length} + \text{width}).$$
:::

::: proof (Why it works)
The four sides of a rectangle are the length, the width, the length again and the width again, because the opposite sides are equal. So the perimeter is length + width + length + width. The first two sides are one copy of length + width, and the last two sides are a second copy. Two copies of length + width make $2 \times (\text{length} + \text{width})$. In @fig:perim-half-way the thick half is one copy and the dashed half is the second copy.
:::

The rule says "add first, then double". The brackets tell you to do the addition first. You may also double each side first and add the results: $2 \times 8 + 2 \times 5 = 16 + 10 = 26$ cm. Both ways give the same perimeter, because both count each side once.

::: example ex:perim-card (A card)
A birthday card is 15 cm long and 10 cm wide. Its perimeter is $2 \times (15 + 10) = 2 \times 25 = 50$ cm.
:::

::: pitfall pit:perim-no-brackets (Double both sides)
Ben finds the perimeter of the rectangle 8 cm by 5 cm. He writes $2 \times 8 + 5 = 21$ cm. He doubled the length, but he did not double the width, so one side of 5 cm is missing. Put the brackets around the sum: $2 \times (8 + 5) = 26$ cm.
:::

## Squares and other shapes with equal sides

A [[square]] is a rectangle whose length and width are the same. So all four sides of a square are equal, and the perimeter is the side four times.

::: proposition prop:perim-square (The perimeter of a square)
The perimeter of a square is four times its side: $\text{perimeter} = 4 \times \text{side}$.
:::

::: proof (Why it works)
A square is a rectangle with length = width = side. By @prop:perim-rectangle its perimeter is $2 \times (\text{side} + \text{side}) = 2 \times 2 \times \text{side} = 4 \times \text{side}$.
:::

The same idea works for every shape whose sides are all equal. A [[regular-polygon|regular polygon]] has all its sides equal, so its perimeter is the number of sides times the length of one side. @fig:perim-regular shows three of them.

::: figure fig:perim-regular {fig=s7-perim-regular width=0.9}
Three shapes with all sides equal. Each side has one mark, which shows that the sides have the same length. (a) A square with sides of 7 cm. (b) An equilateral triangle with sides of 5 cm. (c) A regular hexagon with sides of 3 cm.
:::

::: example ex:perim-equal-sides (Count the sides, then multiply)
The square has 4 sides of 7 cm: $4 \times 7 = 28$ cm. The equilateral triangle has 3 sides of 5 cm: $3 \times 5 = 15$ cm. The regular hexagon has 6 sides of 3 cm: $6 \times 3 = 18$ cm.
:::

::: check chk:perim-rectangles
1. Find the perimeter of a rectangle 9 cm long and 4 cm wide.
2. Find the perimeter of a square with sides of 12 m.
3. A regular octagon has sides of 2.5 cm. What is its perimeter?
4. Kim writes the perimeter of a rectangle 6 m by 3 m as $6 + 3 = 9$ m. What did she forget?
:::
