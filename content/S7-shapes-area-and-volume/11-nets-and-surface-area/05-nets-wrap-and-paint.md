---
title: Wrapping, painting and stacking
---

Surface area tells you how much paper wraps a present, how much paint covers a wall, and how much card makes a box. In this section you solve problems like these. Before you add, always ask which faces you need.

## Not every face

Sometimes a problem uses only some of the faces. A box with no lid has five faces. A room has walls, a floor and a ceiling, but we do not paint the floor.

::: example ex:nets-no-lid (A box with no lid)
A box with no lid is 20 cm long, 10 cm wide and 5 cm high. The bottom is $20 \times 10 = 200\ \text{cm}^2$. The front and the back are $2 \times 20 \times 5 = 200\ \text{cm}^2$. The two ends are $2 \times 10 \times 5 = 100\ \text{cm}^2$. The card for the box is $200 + 200 + 100 = 500\ \text{cm}^2$.
:::

A room is a box too. @fig:nets-room shows the net of a room.

::: figure fig:nets-room {fig=s7-nets-room width=0.55}
The net of a room 5 m long, 4 m wide and 2.5 m high. The floor is in the middle, and the four walls fold up round it. The ceiling hangs from the back wall. One wall has a door 2 m high and 1 m wide, and another has a window 1.5 m wide and 1 m high.
:::

::: example ex:nets-room (Paint a room)
Ben wants to paint the four walls and the ceiling of the room in @fig:nets-room, but not the door, the window or the floor. The long walls are $5 \times 2.5 = 12.5\ \text{m}^2$ each, and the short walls are $4 \times 2.5 = 10\ \text{m}^2$ each. The four walls make $2 \times 12.5 + 2 \times 10 = 45\ \text{m}^2$. The ceiling is $5 \times 4 = 20\ \text{m}^2$. Take away the door, $2 \times 1 = 2\ \text{m}^2$, and the window, $1.5 \times 1 = 1.5\ \text{m}^2$. Ben paints $45 + 20 - 2 - 1.5 = 61.5\ \text{m}^2$. One tin of paint covers $10\ \text{m}^2$, so 6 tins are not enough. He needs 7 tins.
:::

## Wrapping a present

Paper for a present must cover all the faces, and a little more so that the edges overlap. First find the surface area. It is the least paper that you can use.

::: example ex:nets-present (A present)
A present is a box 30 cm long, 20 cm wide and 10 cm high. By @prop:nets-box-surface, its surface area is $2 \times (600 + 300 + 200) = 2 \times 1100 = 2200\ \text{cm}^2$. A sheet of paper 50 cm by 40 cm has an area of $2000\ \text{cm}^2$. This is less than the surface area, so the sheet cannot cover the box.
:::

## Twelve cubes in different boxes

Kim has 12 cubes with edges of 1 cm. She makes four different boxes with all 12 cubes, as in @fig:nets-twelve. Every box has the same volume, 12 cubes. Do they have the same surface area?

::: figure fig:nets-twelve {fig=s7-nets-twelve width=1}
Four boxes, each made of 12 cubes with edges of 1 cm. (a) 12 by 1 by 1. (b) 6 by 2 by 1. (c) 4 by 3 by 1. (d) 3 by 2 by 2.
:::

::: example ex:nets-twelve (Compare the boxes)
Use @prop:nets-box-surface for each box.

- (a) $2 \times (12 + 12 + 1) = 50\ \text{cm}^2$.
- (b) $2 \times (12 + 6 + 2) = 40\ \text{cm}^2$.
- (c) $2 \times (12 + 4 + 3) = 38\ \text{cm}^2$.
- (d) $2 \times (6 + 6 + 4) = 32\ \text{cm}^2$.

The boxes all have the same volume, but their surface areas are different. The long thin box has the most surface. The box that is closest to a cube has the least.
:::

## Stick cubes together

Stick two cubes together face to face. Each cube has 6 faces, which makes 12. But the two faces that touch are now inside, so the new solid has $12 - 2 = 10$ faces on the outside.

::: proposition prop:nets-tower (A row of cubes)
A row of $n$ cubes, stuck together face to face, has $4 \times n + 2$ squares on its outside.
:::

::: proof (Why it works)
The $n$ cubes have $6 \times n$ squares. In a row of $n$ cubes there are $n - 1$ places where two cubes touch, and each place hides 2 squares. So the outside has $6 \times n - 2 \times (n - 1) = 6 \times n - 2 \times n + 2 = 4 \times n + 2$ squares.
:::

For 12 cubes in a row, this gives $4 \times 12 + 2 = 50$, the same answer as box (a) of @fig:nets-twelve.

## The painted cube

Make a big cube from 27 small cubes, 3 along each edge, as in @fig:nets-cube-grid. Paint the outside of the big cube. Then take it apart. How many small cubes have paint on 3 faces, on 2 faces, on 1 face, or on no face?

::: example ex:nets-painted (Count the painted faces)
A small cube at a vertex of the big cube has paint on 3 faces. There are 8 vertices, so 8 cubes. A small cube in the middle of an edge has paint on 2 faces. There are 12 edges, so 12 cubes. A small cube in the middle of a face has paint on 1 face. There are 6 faces, so 6 cubes. One cube is in the centre, with no paint. Check: $8 + 12 + 6 + 1 = 27$. The painted faces add up to $8 \times 3 + 12 \times 2 + 6 \times 1 = 54$, the surface area of the big cube in squares.
:::

::: check chk:nets-wrap
1. A box with no lid is 10 cm long, 10 cm wide and 6 cm high. How much card does it use?
2. Find the surface area of a row of 5 cubes with edges of 1 cm.
3. Kim has 8 cubes with edges of 1 cm. Which box made of all 8 cubes has the least surface area? Find it.
:::
