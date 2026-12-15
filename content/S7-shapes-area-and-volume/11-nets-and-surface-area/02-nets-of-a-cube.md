---
title: Nets of a cube
---

Cut a cube box along some of its edges and open it out flat. You get six squares that hang together. In this section you learn which patterns of six squares fold back into a cube.

## Open a cube

A flat shape that folds up into a solid, with no gaps and no overlaps, is a **net** of the solid. @fig:nets-fold (a) shows a net of a cube. It looks like a cross. The square in the middle is the bottom of the cube. Fold the four squares round it up, and they make the front, the back, the left and the right. The last square folds over to make the top.

::: figure fig:nets-fold {fig=s7-nets-fold width=0.65}
(a) A net of a cube in the shape of a cross. Each square has the name of the face that it makes. (b) The cube after you fold it. You can see the top, the front and the right.
:::

The net has 6 squares, one for each face of the cube. When you fold it, two edges of the net come together to make one edge of the cube. In @fig:nets-fold (a) the net has 5 edges inside it, where two squares are joined, and 14 edges round its outside. The 14 outside edges come together in pairs to make 7 edges of the cube, and $5 + 7 = 12$.

## Fold it in your head

You can test a pattern without scissors. Choose one square to be the bottom. Then fold the other squares up, one at a time, and say which face each one makes. If two squares want to make the same face, the pattern is not a net. Two facts make the test quick.

::: proposition prop:nets-opposite (Opposite faces in a net)
In a net of a cube, take three squares in a straight row. The first and the third square make opposite faces of the cube.
:::

::: proof (Why it works)
Let the middle square be the bottom of the cube. The first square folds up along one edge of the bottom and makes a side face. The third square folds up along the opposite edge of the bottom. So it makes the side face across from the first one.
:::

::: proposition prop:nets-not-net (Two patterns that never fold)
A pattern of six squares is not a net of a cube when it has five squares in a straight row, or four squares round one point.
:::

::: proof (Why it works)
Take five squares in a row. By @prop:nets-opposite, the first and the third make opposite faces. The third and the fifth also make opposite faces. So the first and the fifth make the same face, and they overlap. Now take four squares round one point. At a vertex of a cube only three faces meet, so four squares cannot fold round one vertex. Two of them overlap.
:::

::: example ex:nets-test (Test a pattern)
Look at pattern (b) of @fig:nets-not. It is a row of four squares, with one square above the first square and one square below the third. Let the second square of the row be the bottom. The first and the third squares fold up to make the left and the right. The fourth square is in a row of three with the bottom, so it makes the top by @prop:nets-opposite. The square above the first square hangs from the left face and folds round to make the back. The square below the third square hangs from the right face and folds round to make the front. All six faces are different, so the pattern is a net.
:::

## Which faces are opposite?

The numbers on a die are on a cube. The numbers on opposite faces always add up to 7: 1 is opposite 6, 2 is opposite 5, and 3 is opposite 4. Look at @fig:nets-dice. The nets have some numbers on them. Use @prop:nets-opposite to find the missing numbers.

::: figure fig:nets-dice {fig=s7-nets-dice width=0.7}
Two nets of a die. (a) A cross with the numbers 1, 2 and 3 on it. (b) A row of four with one square above the second square and one square below the third, with the numbers 1, 2 and 4 on it. The other squares are empty.
:::

::: example ex:nets-dice (Finish the die)
In net (a), the 1 is at the top of the long row. The square two places below it is in a row of three with it, so it is opposite the 1 and shows 6. The 2 is at the left end of the short row, so the right end is opposite it and shows 5. The 3 is at the bottom of the long row. The middle square of the cross is two places above it, so it shows 4. In net (b), the 1 and the 4 are in the long row, and the squares two places to their right are opposite them. These show 6 and 3. Two squares are left, the 2 and the square below the row. They must be the last pair of opposite faces, so the last square shows 5.
:::

## All the nets of a cube

There are 35 different patterns of six squares, joined edge to edge. We count a pattern that you turn or flip over as the same pattern. Only 11 of the 35 patterns are nets of a cube. @fig:nets-eleven shows all of them.

::: figure fig:nets-eleven {fig=s7-nets-eleven width=1}
The 11 nets of a cube. In the first row there are six nets with a row of four squares. In the second row there are three nets with a row of three squares in the middle, one net with two rows of three, and one net with three rows of two.
:::

Look at the nets in the first row. Each one has a row of four squares, which go round the cube as the front, the right, the back and the left. One square goes above the row and one goes below it, as the top and the bottom. There are 6 ways to place them.

::: figure fig:nets-not {fig=s7-nets-not width=0.85}
Four patterns of six squares. (a) Two rows of three. (b) A row of four with a square above the first square and a square below the third. (c) A row of five with one square above. (d) A row of four with two squares above it, side by side.
:::

::: pitfall pit:nets-six-is-not-enough (Six squares are not enough)
Every net of a cube has six squares, but not every pattern of six squares is a net. Look at @fig:nets-not. Pattern (a) has four squares round a point, and pattern (c) has five squares in a row, so by @prop:nets-not-net they do not fold. Pattern (d) has four squares round a point too. Only pattern (b) is a net.
:::

::: check chk:nets-cube
1. A net of a cube is a row of four squares with one square above the first and one square below the last. Does it fold into a cube? Which square is opposite the first square of the row?
2. Is a row of six squares a net of a cube? Say why.
3. How many squares must a net of a cube have? How many edges of the cube are inside the net, where two squares join?
:::
