---
title: Four pictures in the plane
---

We look at the pictures first and ask for their rules afterwards.

## Roots that we know

In Chapter 6 the roots of three algebras were vectors in a plane.

- $\mathfrak{so}_4$ has the four roots $\pm(\varepsilon_1 - \varepsilon_2)$ and $\pm(\varepsilon_1 + \varepsilon_2)$ on two orthogonal lines (@ex:rtsp-so4). This is picture (a) of @fig:rsys-opening, up to a turn. Its name is $A_1 \times A_1$.
- $\mathfrak{sl}_3$ has six roots, the corners of a regular hexagon (@ex:rtsp-hexagon). This is picture (b), with the name $A_2$.
- $\mathfrak{so}_5$ has four short roots on the axes and four long roots on the diagonals (@ex:rtsp-so5). This is picture (c), with the name $B_2$.

Picture (d) has the name $G_2$. Its twelve vectors came out of a computation with strings in @exr:rtsp-g2. We have not built a Lie algebra for them, and Chapter 9 does so. As a set of vectors we can study it now.

## Mirrors

Let $\alpha$ be one of the vectors in a picture. The reflection in the line orthogonal to $\alpha$ sends the picture to itself. For $\mathfrak{so}_4$, $\mathfrak{sl}_3$ and $\mathfrak{so}_5$ this is part 3 of @thm:rtsp-euclidean. @fig:rsys-a2 shows the three mirrors of the hexagon. The mirror of $\alpha$ is also the mirror of $-\alpha$, so six roots give three lines.

::: figure fig:rsys-a2 {fig=a9-rsys-a2 width=0.5}
The six roots of $A_2$ and the three mirror lines, dashed. The dotted path shows the reflection in the mirror of $\alpha$: it sends $\beta$ to $\alpha + \beta$.
:::

The hexagon has six lines of symmetry. Only three of them are orthogonal to a root. The other three pass through opposite corners, and they are the mirror of no root.

## Angles and lengths

The table lists what we can measure.

| Picture | Roots | Smallest angle | Angles between roots | Ratio of lengths |
| --- | --- | --- | --- | --- |
| $A_1 \times A_1$ | $4$ | $90^\circ$ | multiples of $90^\circ$ | any |
| $A_2$ | $6$ | $60^\circ$ | multiples of $60^\circ$ | $1$ |
| $B_2$ | $8$ | $45^\circ$ | multiples of $45^\circ$ | $1$ or $\sqrt2$ |
| $G_2$ | $12$ | $30^\circ$ | multiples of $30^\circ$ | $1$ or $\sqrt3$ |

Every angle in the table is a multiple of $30$ or of $45$ degrees. A regular pentagon has mirrors too, and the ten vectors to the corners of a regular decagon go to themselves under each of their mirrors. But $36$ degrees is not in the table, and no semisimple Lie algebra has these ten roots. What excludes them? In a set of roots the reflection moves $\beta$ by an integer multiple of $\alpha$. In the decagon with vectors of length $1$, the mirror of $\alpha$ moves a neighbor $\beta$ by $2\cos36^\circ = 1.618\ldots$ times $\alpha$.

So we have two questions.

- Which axioms give these pictures and exclude the decagon?
- How many pictures do the axioms allow, in the plane and in other dimensions?

Section 7.2 answers the first question, and Section 7.4 answers the second one for the plane. Chapter 9 answers it in all dimensions.

::: check chk:rsys-opening
1. In the picture of $B_2$, let $\alpha = \varepsilon_1$ and $\beta = \varepsilon_1 + \varepsilon_2$. Find the images of $\beta$ in the mirror of $\alpha$ and of $\alpha$ in the mirror of $\beta$.
2. Which roots of $A_2$ lie on a mirror line of $A_2$? Answer the same question for $B_2$.
3. The eight vectors to the corners of a regular octagon have equal lengths. By what multiple of $\alpha$ does the mirror of $\alpha$ move a neighbor of $\alpha$?
:::
