---
title: Half circles, quarter circles and curved shapes
---

Many shapes have a curved edge that is a part of a circle. A window can have a round top, a running track has two round ends, and a door swings along a quarter of a circle. In this section you find the perimeter of such shapes.

## Half a circle

A diameter cuts a circle into two equal halves. Each half, with its diameter as the straight edge, is a **semicircle**. Its curved edge is half of the circumference, so it is $\pi \times d \div 2$ long. The perimeter of the semicircle is the curved edge and the straight edge together. Look at @fig:circum-half-quarter.

::: figure fig:circum-half-quarter {fig=s7-circum-half-quarter width=0.9}
(a) A semicircle with a diameter of 10 cm. Its curved edge is about 15.7 cm. (b) A quarter circle with a radius of 4 cm. Its curved edge is about 6.28 cm.
:::

::: example ex:circum-semicircle (A semicircle 10 cm across)
In @fig:circum-half-quarter (a), the full circle would have a circumference of about $3.14 \times 10 = 31.4$ cm. The curved edge is half of this: $31.4 \div 2 = 15.7$ cm. The straight edge is the diameter, 10 cm. So the perimeter of the semicircle is about $15.7 + 10 = 25.7$ cm.
:::

## A quarter of a circle

Two radii at a right angle cut a quarter out of a circle. The curved edge of a quarter circle is a quarter of the circumference. Its straight edges are two radii.

::: example ex:circum-quarter (A quarter circle with a radius of 4 cm)
In @fig:circum-half-quarter (b), the full circle would have a circumference of about $2 \times 3.14 \times 4 = 25.12$ cm. A quarter of this is $25.12 \div 4 = 6.28$ cm. The two straight edges are $4 + 4 = 8$ cm. So the perimeter is about $6.28 + 8 = 14.28$ cm.
:::

::: pitfall pit:circum-straight-edge (Do not forget the straight edges)
The curved edge of a semicircle with a diameter of 10 cm is 15.7 cm. But "the perimeter of the semicircle" asks for the length all the way around. That includes the straight edge, so the answer is 25.7 cm. Trace the edge with your finger, and list every part.
:::

## Shapes with straight and curved edges

Look at @fig:circum-window. A window is a rectangle 1 m wide and 1.5 m high, with a semicircle on top. How long is the frame all the way around it?

::: figure fig:circum-window {fig=s7-circum-window width=0.45}
A window 1 m wide with a semicircle on top. The frame is about 5.57 m long.
:::

Trace the edge. The two sides are 1.5 m each, and the bottom is 1 m. The top is the curved edge of a semicircle 1 m across, so it is about $3.14 \times 1 \div 2 = 1.57$ m. The top edge of the rectangle is inside the window, so it is not part of the frame. The frame is about $1.5 + 1.5 + 1 + 1.57 = 5.57$ m long.

## A running track

A running track has two straight parts and two round ends. Each end is a semicircle, so the two ends together make one whole circle. Look at @fig:circum-track. In lane 1, each straight part is 85 m long, and the round ends have a diameter of 70 m.

::: figure fig:circum-track {fig=s7-circum-track width=0.85}
A track with straight parts of 85 m. The round ends of lane 1 are 70 m across, and those of lane 2 are 72 m across. The lanes are drawn wider than they are. Lane 2 starts ahead of lane 1.
:::

One lap of lane 1 is about $85 + 85 + 3.14 \times 70 = 170 + 219.8 = 389.8$ m. Lane 2 is outside lane 1, 1 m further out on each side. So its round ends are $70 + 2 = 72$ m across, and one lap is about $170 + 3.14 \times 72 = 170 + 226.08 = 396.08$ m. That is $396.08 - 389.8 = 6.28$ m more than lane 1.

So in a race the runner in lane 2 starts about 6.28 m ahead of the runner in lane 1. Each lane further out adds 2 m to the diameter and 6.28 m to the lap.

## Many small semicircles

Look at @fig:circum-arcs. A and B are 8 cm apart. Kim goes from A to B along one big semicircle. Lan cuts AB into 2 equal parts and draws a semicircle on each. Ben cuts AB into 4 equal parts. Whose way is the shortest?

::: figure fig:circum-arcs {fig=s7-circum-arcs width=0.8}
Three ways from A to B, 8 cm apart: one semicircle 8 cm across, two semicircles 4 cm across, and four semicircles 2 cm across. Each way is about 12.56 cm long.
:::

Kim's way is about $3.14 \times 8 \div 2 = 12.56$ cm. Lan's way is two half circles 4 cm across: $2 \times 3.14 \times 4 \div 2 = 12.56$ cm. Ben's way is four half circles 2 cm across: $4 \times 3.14 \times 2 \div 2 = 12.56$ cm. All three ways are the same length.

::: proposition prop:circum-equal-parts (Semicircles on equal parts)
Cut a line segment AB into equal parts, and draw a semicircle on each part. The curved edges together have the same length as one semicircle on AB, $\pi \times AB \div 2$.
:::

::: proof (Why it works)
Say there are $n$ equal parts. Each part is $AB \div n$ long, so the curved edge of each small semicircle is $\pi \times (AB \div n) \div 2$. There are $n$ of them, and $n$ times $AB \div n$ is $AB$. So together they are $\pi \times AB \div 2$ long, the same as the big semicircle.
:::

::: check chk:circum-parts-of-circles
1. Find the perimeter of a semicircle with a diameter of 20 cm.
2. Find the perimeter of a quarter circle with a radius of 2 cm.
3. A track has straight parts of 100 m and round ends 60 m across. How long is one lap?
4. A and B are 6 cm apart. How long is the path made of 3 equal semicircles from A to B?
:::
