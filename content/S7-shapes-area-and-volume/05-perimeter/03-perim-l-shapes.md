---
title: Shapes with steps
---

Many rooms and gardens have a step, as the letter L does. Their sides go across or up and down. A plan often gives some sides but not all of them. Here you find the missing sides, and then the perimeter.

## The missing sides of an L shape

The school has a second garden in the shape of an L. Look at @fig:perim-l-shape (a). The plan gives four sides: the bottom is 10 m, the left side is 7 m, the top is 4 m and the right side is 3 m. Two sides of the step are missing.

::: figure fig:perim-l-shape {fig=s7-perim-l-shape width=0.85}
A garden in the shape of an L. (a) The bottom is 10 m, the left side 7 m, the top 4 m and the right side 3 m. The two sides of the step have a question mark. (b) The sides that go across at the top, 4 m and 6 m, are thick: together they are as long as the bottom. The sides that go up on the right, 3 m and 4 m, are thick too: together they are as long as the left side.
:::

Look at the sides that go across. The bottom goes across the whole garden, 10 m. At the top, two sides go across: the top side of 4 m and the side of the step. Together they also go across the whole garden. So the side of the step is $10 - 4 = 6$ m.

Now look at the sides that go up. The left side goes up the whole garden, 7 m. On the right, two sides go up: the right side of 3 m and the side of the step. Together they also go up the whole garden. So the side of the step is $7 - 3 = 4$ m.

::: example ex:perim-l-garden (The L garden)
Now all six sides are known: 10 m, 3 m, 6 m, 4 m, 4 m and 7 m. Walk around and add them: $10 + 3 + 6 + 4 + 4 + 7 = 34$ m. The fence around the L garden is 34 m long.
:::

::: pitfall pit:perim-wrong-side (Subtract the right sides)
Lan finds the missing side across the step as $7 - 4 = 3$ m. But 7 m is the left side, which goes up, and the step side goes across. Compare a side only with the sides that go the same way: sides across with sides across, sides up with sides up. Colour them in two colours, as in @fig:perim-l-shape (b).
:::

## The staircase trick

Look at @fig:perim-l-shape (b) again. The thick sides at the top add up to 10 m, the bottom. The thick sides on the right add up to 7 m, the left side. So the perimeter of the L garden is $2 \times (10 + 7) = 34$ m, the perimeter of a rectangle 10 m by 7 m. We did not need the missing sides at all!

This works for every shape with steps that go down from left to right, as a staircase does. @fig:perim-push shows a shape with three steps.

::: figure fig:perim-push {fig=s7-perim-push width=0.85}
(a) A shape with three steps at its top right corner, inside a dashed rectangle 6 cm by 5 cm. Arrows push each side across up to the top, and each side up out to the right. (b) The pushed sides make the whole rectangle, 6 cm by 5 cm.
:::

::: proposition prop:perim-staircase (The staircase trick)
Take a rectangle and cut steps out of one corner, so that the sides of the steps go across or up and down. Then the shape that is left has the same perimeter as the rectangle.
:::

::: proof (Why it works)
Look at @fig:perim-push (a). Push each side that goes across at the top straight up, to the top of the rectangle. Each one keeps its length. The pushed sides do not overlap, and together they cover the whole top of the rectangle, because each step starts where the step before it ends. In the same way, push each side that goes up on the right straight out to the right. Together they cover the whole right side of the rectangle. The bottom and the left side do not move. So the sides of the shape, after the push, are exactly the four sides of the rectangle. A push does not change a length, so the perimeter of the shape is the perimeter of the rectangle.
:::

::: example ex:perim-stairs (A shape with three steps)
The shape in @fig:perim-push fits in a rectangle 6 cm by 5 cm, with its steps at one corner. By @prop:perim-staircase its perimeter is $2 \times (6 + 5) = 22$ cm. You can check it by adding the eight sides: $6 + 2 + 2 + 1 + 1 + 2 + 3 + 5 = 22$ cm.
:::

## A cut in the middle of a side

The staircase trick needs the steps at a corner. When you cut a piece out of the middle of a side, the perimeter grows. @fig:perim-notch shows two cards of 6 cm by 4 cm. From each card a square of 2 cm is cut.

::: figure fig:perim-notch {fig=s7-perim-notch width=0.75}
Two cards, each 6 cm by 4 cm, with a square of 2 cm cut out. (a) The square comes from a corner. (b) The square comes from the middle of the top side. The two thick sides of the gap are new.
:::

::: example ex:perim-two-cuts (A corner cut and a middle cut)
In @fig:perim-notch (a) the square comes from a corner. That is a shape with one step, so its perimeter is still $2 \times (6 + 4) = 20$ cm. In @fig:perim-notch (b) the square comes from the middle of the top. The top still goes across 6 cm in three pieces: 2 cm, 2 cm across the floor of the gap, and 2 cm. But the walk now goes down into the gap and up out of it again. These two sides of 2 cm are new. So the perimeter is $20 + 2 + 2 = 24$ cm.
:::

::: pitfall pit:perim-notch (Not every shape with steps)
Kim uses the staircase trick for every shape with square corners. But a gap in the middle of a side makes the walk go in and out again, and the trick misses these extra sides. So test the shape first. Lay a pencil across the shape at any height, and then up and down at any place. If the pencil always crosses the shape in one piece, the steps sit at the corners of the rectangle, and the push of the proof works at each corner. In @fig:perim-notch (b), a pencil across near the top crosses the card in two pieces, so add all the sides.
:::

::: check chk:perim-l-shapes
1. An L shape has a bottom of 12 m, a left side of 8 m, a top of 5 m and a right side of 3 m. Find the two missing sides and the perimeter.
2. A shape has steps at one corner and fits in a rectangle 9 cm by 4 cm. What is its perimeter?
3. A square of 3 cm is cut from the middle of the bottom side of a card 10 cm by 6 cm, so that the gap goes 3 cm into the card. What is the perimeter of the card now?
:::
