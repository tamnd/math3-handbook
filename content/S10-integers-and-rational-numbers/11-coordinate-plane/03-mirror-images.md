---
title: Mirror images
---

Fold a sheet of squared paper along the $x$-axis, with a drop of wet ink at the point $(3, 2)$. The ink prints a second point on the other half of the sheet. That point is 3 units to the right and 2 units down: it is $(3, -2)$. The fold keeps the move across and turns the move up into the same move down. In Chapter 2 the opposite of a number was its mirror image in 0 on the number line. In the plane, the opposites of the coordinates give mirror images in the axes.

::: proposition prop:quad-mirror (Mirror images of a point)
Let $A(a, b)$ be a point of the coordinate plane.

1. The mirror image of $A$ in the $x$-axis is $(a, -b)$.
2. The mirror image of $A$ in the $y$-axis is $(-a, b)$.
3. The mirror image of $A$ in the origin is $(-a, -b)$. It is the image of $A$ in one axis, followed by the image in the other axis.
:::

::: proof
The mirror image of $A$ in the $x$-axis is on the same vertical line as $A$, at the same distance from the $x$-axis, but on the other side. The same vertical line means the same first coordinate $a$. The second coordinate $b$ is the place of $A$ on a vertical number line. The point at the same distance on the other side of 0 is the opposite $-b$. So the image is $(a, -b)$. For the $y$-axis, the image is on the same horizontal line, so the second coordinate stays $b$. The first coordinate changes to its opposite $-a$, so the image is $(-a, b)$. For the origin, take the image in the $x$-axis, $(a, -b)$, and then its image in the $y$-axis. That changes the first coordinate to $-a$ and keeps $-b$, so the result is $(-a, -b)$.
:::

@fig:quad-mirror shows the three images of $A(3, 2)$. The four points make the corners of a rectangle with its centre at the origin.

::: figure fig:quad-mirror {fig=s10-quad-mirror width=0.62}
The point $A(3, 2)$ and its mirror images: $(3, -2)$ in the $x$-axis, $(-3, 2)$ in the $y$-axis, and $(-3, -2)$ in the origin. The dashed lines show the folds.
:::

::: example ex:quad-mirror (Mirror images)
1. The image of $(4, 1)$ in the $x$-axis is $(4, -1)$.
2. The image of $(-5, 3)$ in the $y$-axis is $(5, 3)$, because the opposite of $-5$ is 5.
3. The image of $(-2, -6)$ in the origin is $(2, 6)$.
4. The image of $(0, 4)$ in the $y$-axis is $(0, 4)$ again. A point on the mirror line is its own image, because $-0 = 0$.
:::

The images also move a point from one quadrant to another. The image in the $x$-axis changes the sign of the second coordinate, so it moves a point of quadrant I to quadrant IV and a point of quadrant II to quadrant III. The image in the origin changes both signs, so it moves quadrant I to quadrant III and quadrant II to quadrant IV.

::: example ex:quad-mirror-non (A non-example)
Sara says that the image of $(3, 2)$ in the origin is $(2, 3)$. She swaps the two coordinates. But $(2, 3)$ is still in quadrant I, on the same side of both axes as $(3, 2)$. A mirror image in the origin is on the other side of both axes, so both signs must change. The image is $(-3, -2)$.
:::

## A method for mirror images

::: example ex:quad-method-mirror (Finding an image step by step)
Find the image of $P(-4, 1.5)$ in the $x$-axis, and check it on a drawing.

Step 1. Name the mirror line: the $x$-axis. The first coordinate stays.

Step 2. Change the second coordinate to its opposite: the opposite of 1.5 is $-1.5$.

Step 3. Write the image and give it a new name: $Q(-4, -1.5)$.

Step 4. Check: $P$ is 1.5 units above the $x$-axis and $Q$ is 1.5 units below it, both on the vertical line through $-4$. The image of $Q$ in the $x$-axis is $P$ again.
:::

A mirror image of a mirror image in the same line is the point you started from, because the opposite of the opposite of a number is the number: $-(-b) = b$.

::: pitfall pit:quad-which-sign (Which coordinate changes)
The image in the $x$-axis changes the second coordinate, not the first. This feels the wrong way round, because the name of the axis is $x$. But the mirror line is the $x$-axis, and the point moves up or down across it. The move up or down is the second coordinate. If in doubt, make a quick sketch.
:::

::: check chk:quad-mirror-images
1. Give the image of $(2, -7)$ in the $x$-axis, in the $y$-axis and in the origin.
2. The image of a point in the $y$-axis is $(6, -1)$. What is the point?
3. A point is in quadrant II. In which quadrant is its image in the origin?
4. Which points are their own image in the $x$-axis?
:::
