---
title: Points, segments, lines and rays
---

Every shape in this book is made from points and straight paths. In this section you learn the names of these parts, and you learn how to draw them and how to name them with letters.

## Points

A **point** marks a place. It has no length and no width. It tells us where, and nothing more. On paper we show a point with a small dot, and we give it a capital letter as its name. The stars in @fig:pla-opening stand for the points A, B, C and D.

## Line segments

Kim's paths in @fig:pla-opening stop at the stars. A **line segment** is the straight path between two points. The two points are its ends. We name a line segment by its two ends, so the path from A to B is the line segment AB. The same path is also the line segment BA.

A line segment has a [[length]]. You measure it with a ruler, as in S2, Chapter 9: put the 0 mark on one end and read the mark at the other end. The sides of a [[triangle]] and of a [[square]] are line segments.

## Lines and rays

The edge of the sea in @fig:pla-opening does not stop. In mathematics a **line** is a straight path that goes on and on in both directions. It has no ends, so it has no length. We can draw only a part of a line. So we draw a part and put an arrow head at each end. The arrow heads say: "This goes on." We name a line by two points on it, so the line through C and D is the line CD.

The beam of the lighthouse is between the two. It starts at the lamp and goes on in one direction. A **ray** is a straight path that starts at one point and goes on and on in one direction. We draw it with one arrow head. We name a ray by its start point and one more point on it, with the start point first. @fig:pla-three-kinds shows the three kinds of straight path.

::: figure fig:pla-three-kinds {fig=s7-pla-three-kinds width=0.85}
(a) The line segment AB stops at both ends. (b) The line CD goes on past both points. (c) The ray EF starts at E and goes on past F.
:::

::: pitfall pit:pla-ray-order (The start of a ray comes first)
The line segment AB and the line segment BA are the same path. But the ray EF and the ray FE are not the same. The ray EF starts at E and goes through F and on. The ray FE starts at F and goes through E and on, in the other direction. So when you name a ray, write the start point first.
:::

::: example ex:pla-name-paths (Name the paths)
In @fig:pla-opening Kim draws four line segments: AB, BC, CD and DA. The beam is a ray: it starts at the lamp. If we call the lamp L and a star on the beam S, the beam is the ray LS. The edge of the sea is a line, because it goes on in both directions.
:::

## Two points, one line

Mark two points on a page and draw a straight line through them. Now try to draw a second straight line through the same two points. You cannot: it lies on top of the first one. Through two points there is exactly one line.

So a builder needs only two pegs and a tight string to mark a straight wall.

## How many line segments?

Kim joins four stars. She can join each star to each of the others. How many line segments are there? @fig:pla-count-segments shows the answer for 2, 3, 4 and 5 points.

::: figure fig:pla-count-segments {fig=s7-pla-count-segments width=0.8}
Every pair of points joined by a line segment. No three of the points lie on one line.
:::

We can count the segments without a picture.

::: proposition prop:pla-count-segments (Counting line segments)
Take some points where no three lie on one line, and join every pair of them with a line segment. When there are $n$ points, there are $n \times (n - 1) \div 2$ line segments.
:::

::: proof (Why it works)
Stand at one of the points. It is joined to every other point, so $n - 1$ segments start there. There are $n$ points, so if we count the segments at each point, we count $n \times (n - 1)$ ends of segments. But each segment has two ends, so we count each segment two times. So the number of segments is half of $n \times (n - 1)$, which is $n \times (n - 1) \div 2$.
:::

For Kim's 4 stars, the rule gives $4 \times 3 \div 2 = 6$ segments. These are the 4 sides of the kite, AB, BC, CD and DA, and 2 more, AC and BD. For 5 points it gives $5 \times 4 \div 2 = 10$, as in @fig:pla-count-segments.

::: check chk:pla-points
1. Draw a line segment PQ that is 6 cm long. Then draw the ray QP. Which way does its arrow head point?
2. Is a line longer than a line segment? Say why.
3. Six towns lie near a lake, and no three of them lie on one straight line. A road joins each pair of towns. How many roads are there?
:::
