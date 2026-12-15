---
title: Cut the circle into sectors
---

Counting squares gives an estimate, but not a rule. In Chapter 7 you found rules by cutting a shape and moving the pieces. Now you do the same with a circle.

## Sectors

Cut a round cake from the centre to the edge, again and again, and you get slices. A **sector** is a part of a circle between two straight lines from the centre to the edge. Its two straight sides are radii of the circle, and its third side is a part of the circle.

In @fig:disc-sectors (a), a circle is cut into 8 sectors that are the same. One of them is outlined. Each sector has an angle of $360^\circ \div 8 = 45^\circ$ at the centre. In (b) the circle is cut into 16 sectors, each with an angle of $22.5^\circ$.

::: figure fig:disc-sectors {fig=s7-disc-sectors width=0.75}
(a) A circle cut into 8 sectors, with one sector outlined. (b) The same circle cut into 16 sectors. The top half is dark and the bottom half is light.
:::

## Lay the sectors side by side

Now cut out the 8 sectors and lay them in a row. Put a light sector with its point up and its curved side down. Next to it, put a dark sector with its point down and its curved side up. Go on like this, light and dark in turn. The straight sides of neighbours fit together, because all the straight sides are radii, and all radii of a circle have the same length. Look at the first row of @fig:disc-rearrange.

::: figure fig:disc-rearrange {fig=s7-disc-rearrange width=0.75}
The sectors of one circle laid side by side, with their points up and down in turn. Top row: 8 sectors. Middle row: 16 sectors. Bottom row: 32 sectors.
:::

The new shape has the same area as the circle, because we only cut and moved the pieces. With 8 sectors its top and bottom are wavy. The more sectors you cut, the closer the shape comes to a parallelogram.

::: example ex:disc-paper (Do it with paper)
Draw a circle with a radius of 6 cm on stiff paper. Draw 8 lines through the centre, $22.5^\circ$ apart, with a protractor (Chapter 2). They cut the circle into 16 sectors. Colour the top half, cut out the sectors and glue them on a sheet in a row, points up and down in turn. Measure the row. Its base is a little less than 19 cm long, and it is almost 6 cm high.
:::

## The sides of the new shape

How long is the base of the new shape? Look at the bottom of a row in @fig:disc-rearrange. It is made of the curved sides of the light sectors. These came from the bottom half of the circle. So the base is half of the circumference. The top is made of the curved sides of the dark sectors, the top half of the circle, so it is the other half of the circumference.

How high is the shape? Each sector stands from its point to its curved side, so the height is almost the radius $r$. With more sectors the curved sides get flatter, and the height comes closer to $r$. @fig:disc-limit shows what the shape becomes with more and more sectors: a rectangle, with the radius as its height and half the circumference as its length.

::: figure fig:disc-limit {fig=s7-disc-limit width=0.85}
(a) A circle of radius $r$. The top half of its edge is dark, and the bottom half is grey. (b) With more and more sectors, the shape becomes a rectangle with a height of $r$. Its top side is the dark half of the edge and its bottom side is the grey half.
:::

In Chapter 8 you learned that the circumference is about $2 \times 3.14 \times r$. Half of it is $3.14 \times r$. So the rectangle is $3.14 \times r$ long and $r$ high, and its area is $3.14 \times r \times r$.

::: proposition prop:disc-area (The area of a circle)
The area of a circle with radius $r$ is
$$\text{area} = 3.14 \times r \times r.$$
More exactly, the area is the number pi times $r \times r$. The number pi is the same one that gives the circumference, and 3.14 is a value close to it.
:::

::: proof (Why it works)
Cut the circle into many sectors that are the same, and lay them side by side with their points up and down in turn. The pieces keep their area, so the new shape has the area of the circle. Its base is half of the circumference, which is pi times $r$, and its height is almost $r$. The more sectors we cut, the closer the shape comes to a parallelogram with this base and this height. So the area of the circle is as close as we like to base times height, pi times $r$ times $r$ (Chapter 7). The area cannot be bigger or smaller than this, so it is equal to it.
:::

The rule says that a circle covers about 3.14 radius squares, as in @fig:disc-radius-squares (b).

::: example ex:disc-check-count (Check the count)
The circle in @fig:disc-grid has a radius of 5 cm. By the rule, its area is $3.14 \times 5 \times 5 = 3.14 \times 25 = 78.5\ \text{cm}^2$. The count of squares gave about 80. The rule agrees with the count, and it is more exact. It also agrees with @prop:disc-trap, because 78.5 is between 50 and 100.
:::

::: note {for=history}
The Greek scientist Archimedes proved a rule like this one about 2,200 years ago. He showed that a circle has the same area as a right triangle with one side as long as the radius and the other side as long as the circumference [@heath1897]. That triangle has the area $r \times \text{circumference} \div 2$, which is the area of our rectangle.
:::

::: check chk:disc-cut
1. A circle is cut into 12 sectors that are the same. What is the angle of each sector at the centre?
2. A circle has a radius of 10 cm, and its circumference is 62.8 cm. The sectors are laid side by side. About how long and how high is the new shape? What is its area?
3. Why do the straight sides of two neighbour sectors fit together?
:::
