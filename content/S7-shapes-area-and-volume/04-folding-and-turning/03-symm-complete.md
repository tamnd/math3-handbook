---
title: Complete the picture
---

On square paper we can complete a picture without a fold and without a mirror. We count squares. @prop:symm-point-image tells us how: each point goes to a point as far from the line on the other side, straight across.

## A line along the grid

Look at @fig:symm-complete. Half a rocket is shaded on the left of an up and down line. To complete it, take one shaded square at a time.

1. Count how many squares it is from the line. The square at the top is 0 squares from the line: it touches the line.
2. Count the same number of squares from the line on the other side, in the same row. Shade that square.
3. Do this for every shaded square. Then check with a mirror on the line.

::: figure fig:symm-complete {fig=s7-symm-complete width=0.95}
(a) Half a rocket on the left of the line. (b) Each square is copied to the square as far from the line on the other side, in the same row.
:::

The copy is not the same as a slide of the half to the right. A square near the line stays near the line, and a square far from the line stays far from it. The left fin of the rocket becomes the right fin. If you slide the half instead of flipping it, both fins point the same way, and the rocket is not symmetric.

::: example ex:symm-count-squares (Count from the line)
A line of symmetry runs down a grid. A shaded square is in row 3, and there are 4 squares between it and the line. Where is its image? It is in row 3 too, on the other side of the line, with 4 squares between it and the line. Rows do not change when the line goes up and down. Columns do not change when the line goes across.
:::

## A line from corner to corner

A line of symmetry can also cross the squares from corner to corner, as in @fig:symm-diagonal-mirror. Now the counting is different. Number the columns from the left and the rows from the bottom, starting at 0. The point P is at the corner 5 across and 2 up. Its image $P'$ is 2 across and 5 up. The fold swaps the two numbers.

::: figure fig:symm-diagonal-mirror {fig=s7-symm-diagonal-mirror width=0.5}
A line of symmetry from corner to corner across a grid. Each shaded square has its image on the other side. The segment $PP'$ meets the line at a right angle.
:::

Why does this work? The segment from P to $P'$ goes across the squares from corner to corner, up and to the left. The line goes across them up and to the right. The two diagonals of a square cross at a right angle, so the segment crosses the line at a right angle. It meets the line at the corner 3.5 across and 3.5 up, half way along. This is what @prop:symm-point-image says about a point and its image.

::: check chk:symm-grid
1. On a grid with an up and down line, a shaded square touches the line on the left. Where is its image?
2. On a grid with a line from corner to corner, as in @fig:symm-diagonal-mirror, a point is 4 across and 1 up. Where is its image?
3. Draw a capital L on square paper, two squares to the left of an up and down line. Draw its image. Which way does the foot of the image point?
:::

## Game: Mirror pictures

A game for two players. Draw a grid of 8 by 6 squares and a line of symmetry down the middle, as in @fig:symm-game.

::: figure fig:symm-game {fig=s7-symm-game width=0.5}
A game in play. Player 2 put square 4 one square too close to the line. The dashed square is the right place.
:::

1. Player 1 shades a square on the left of the line and writes 1 in it.
2. Player 2 shades the image square on the right and writes 1 in it too.
3. They go on with 2, 3, 4 and so on, up to 10.
4. At the end, Player 1 checks each square of Player 2 with a mirror on the line. Player 2 scores a point for each square in the right place.
5. Then the players swap and play on a new grid. The player with more points wins.

For a harder game, draw the line from corner to corner across the grid.
