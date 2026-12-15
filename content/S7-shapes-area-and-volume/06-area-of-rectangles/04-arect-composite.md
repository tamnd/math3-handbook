---
title: Shapes made of rectangles
---

Many floors, gardens and walls are not rectangles. But often we can cut them into rectangles. In this section you find their areas in two ways: by adding parts and by taking a part away.

## Add the parts

A **composite shape** is a shape that is made of simpler shapes, such as rectangles. The L in @fig:arect-composite is a composite shape. All its corners are right angles. In S3 you cut an L into two rectangles and added their areas. Here we do it with lengths, not with squares that we can count.

::: figure fig:arect-composite {fig=s7-arect-composite width=0.95}
Three ways to find the area of the same L. (a) Cut across. (b) Cut up and down. (c) Take the dashed corner away from the big rectangle.
:::

In (a), a cut across makes a rectangle 9 m by 3 m at the bottom and a rectangle 4 m by 4 m on top. Where does the 4 m on the side of the top part come from? The L is 7 m high, and the bottom part is 3 m high, so the top part is $7 - 3 = 4$ m high. The area is $9 \times 3 + 4 \times 4 = 27 + 16 = 43\ \text{m}^2$.

In (b), a cut up and down makes a rectangle 4 m by 7 m and a rectangle 5 m by 3 m. The 5 m comes from $9 - 4$. The area is $28 + 15 = 43\ \text{m}^2$. The two cuts give the same area, as they must: the shape is the same.

## Take a part away

In (c), we do not cut the L. We see it as a big rectangle, 9 m by 7 m, with a corner taken away. The corner is $9 - 4 = 5$ m wide and $7 - 3 = 4$ m high. So the area of the L is $9 \times 7 - 5 \times 4 = 63 - 20 = 43\ \text{m}^2$. Again we get 43.

::: proposition prop:arect-take-away (Take a part away)
If a shape is a bigger shape with a part taken away, then its area is the area of the bigger shape minus the area of the part.
:::

::: proof (Why it works)
Put the part back. The shape and the part do not overlap, and together they make the bigger shape. So, by the rule of S3 for adding parts, the area of the shape plus the area of the part is the area of the bigger shape. Take the area of the part away from both sides of this sum, and you get the rule.
:::

Taking away is often faster than adding. It is the best way when the shape has a hole in it, as in the next example.

::: example ex:arect-path (A path round a lawn)
A lawn is 8 m long and 5 m wide. A path 1 m wide goes all round it, as in @fig:arect-frame. What is the area of the path? The outside edge of the path is $8 + 1 + 1 = 10$ m long and $5 + 1 + 1 = 7$ m wide. The big rectangle is $10 \times 7 = 70\ \text{m}^2$, and the lawn is $8 \times 5 = 40\ \text{m}^2$. The path is $70 - 40 = 30\ \text{m}^2$.
:::

::: figure fig:arect-frame {fig=s7-arect-frame width=0.5}
A lawn 8 m by 5 m with a path 1 m wide all round it.
:::

::: pitfall pit:arect-path-corners (Do not forget the corners)
Ben finds the path another way: two long strips of 8 m by 1 m and two short strips of 5 m by 1 m, which make $8 + 8 + 5 + 5 = 26\ \text{m}^2$. He forgot the four corners of the path, each 1 m by 1 m. With them, the area is $26 + 4 = 30\ \text{m}^2$. Draw the parts on the picture to make sure that they cover the whole path, with no gaps and no overlaps.
:::

## Missing lengths

Often a plan gives only some of the lengths, and you find the others from them. Look at @fig:arect-missing-lengths. All the corners of the garden bed are right angles.

::: figure fig:arect-missing-lengths {fig=s7-arect-missing-lengths width=0.5}
A U shaped garden bed. Two of its lengths are missing.
:::

The top edge has three pieces: 3 m, the notch, and 3 m. Together they are as long as the bottom, 10 m. So the notch is $10 - 3 - 3 = 4$ m wide. The right side is as high as the left side, 6 m, because the top pieces are at the same height. Now take the notch away from the big rectangle: the area is $10 \times 6 - 4 \times 2 = 60 - 8 = 52\ \text{m}^2$.

::: example ex:arect-plan (A floor plan)
@fig:arect-plan is the plan of Ben's flat. The flat is 10 m long and 7 m wide, so its floor is $70\ \text{m}^2$. The rooms are the living room, $6 \times 4 = 24\ \text{m}^2$, the kitchen, $4 \times 4 = 16\ \text{m}^2$, the bedroom, $5 \times 3 = 15\ \text{m}^2$, the hall, $3 \times 3 = 9\ \text{m}^2$, and the bathroom, $2 \times 3 = 6\ \text{m}^2$. Add them: $24 + 16 + 15 + 9 + 6 = 70\ \text{m}^2$. The sum of the rooms is the whole floor, which is a good check.
:::

::: figure fig:arect-plan {fig=s7-arect-plan width=0.55}
The plan of Ben's flat, with five rooms.
:::

::: check chk:arect-composite
1. Cut the L of @fig:arect-composite into three parts: a square 4 m by 4 m, a rectangle 4 m by 3 m and a rectangle 5 m by 3 m. Find its area again.
2. A photo 15 cm by 10 cm is in a frame that is 2 cm wide all round. Find the area of the frame.
3. In @fig:arect-plan, the bedroom gets new carpet that costs 20 coins for each square metre. What is the cost?
:::
