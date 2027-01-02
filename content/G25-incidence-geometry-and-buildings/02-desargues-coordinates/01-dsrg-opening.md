---
title: A sum made with a ruler
---

You have a sheet of paper with a line $m$ and two points $O$ and $I$ on it. They stand for the numbers $0$ and $1$. Two more points $A$ and $B$ of $m$ stand for the numbers $a$ and $b$. You may draw straight lines, and you may draw the parallel to a line through a point. Where is the point for $a + b$?

A parallel to a line $k$ goes through the point where $k$ meets the line at infinity. So in the language of planes you have a line $l$, the line at infinity, and you join points and meet lines. The line $m$ meets $l$ in a point $X$. Here are the steps.

1. Choose a helping point $P$ that is not on $m$ and not on $l$.
2. Let $Y = OP \cap l$. The lines $PX$ and $AY$ meet in a point $Q$.
3. Let $Z = PB \cap l$. The lines $QZ$ and $m$ meet in the point $S$.

On paper $OPQA$ is a parallelogram, and so is $BPQS$. The two opposite sides on $m$ have the same length and direction, so $S$ is the point for $a + b$. You need five lines besides $m$ and $l$. The point $I$ is not used. It is needed for a product, in @sec:dsrg-drawing.

The paper knows lengths, but the steps do not. They make sense in each plane with a line $l$ and a line $m \ne l$. Is $S$ still a sum there? The first test is the choice of $P$. A friend may choose another helping point. Does your friend get the same $S$?

::: example ex:dsrg-moulton-sum (Two helping points)
Let $m$ be the $y$-axis with $O = (0, 0)$, $A = (0, 2)$ and $B = (0, -1)$. You choose $P = (1, 0)$, and your friend chooses $P' = (-1, 0)$.

First take the usual plane. For $P$ the point $Q$ is $(1, 2)$, since $OP$ is horizontal and $PX$ is the vertical line through $P$. The line $PB$ has the slope $1$. The line of slope $1$ through $Q$ is $y = x + 1$, and it meets $m$ in $S = (0, 1)$. For $P'$ the point $Q'$ is $(-1, 2)$, and $P'B$ has the slope $-1$. The line through $Q'$ is $y = 1 - x$, and it meets $m$ in $(0, 1)$ as well. The result is $2 + (-1) = 1$ in both cases.

Now take Moulton's plane of @sec:plax-moulton. For $P$ nothing changes, since the two lines of slope $1$ do not bend. For $P'$ the line through $P' = (-1, 0)$ and $B = (0, -1)$ is bent. Its lower half has the slope $-1$, so its upper half has the slope $-2$. The parallel through $Q' = (-1, 2)$ is $y = -2x$ for $y \ge 0$. It meets $m$ in the point $(0, 0)$. So you find $2 + (-1) = 1$, and your friend finds $2 + (-1) = 0$. @fig:dsrg-sum shows both planes.
:::

What makes the sum well defined on paper? Move the sheet along $m$ so that $O$ comes to $A$. This translation moves $P$ to $Q$ and $B$ to $S$. It does not know which helping point was chosen, so $S$ cannot depend on $P$. In Moulton's plane there is no such translation. With one, you and your friend would get the same point, and @ex:dsrg-moulton-sum shows that you do not. The shift by $2$ in the direction of the $y$-axis is no collineation there (@ex:plax-moulton-elations).

The translation is an [[elation|elation]] with the axis $l$ and the centre $X$. So the question is this: when does a plane have all the central collineations that it could have? The answer of this chapter has three parts.

- A plane has all possible central collineations if and only if the theorem of Desargues holds in it (@thm:dsrg-baer).
- In this case the points of a line can be added and multiplied. They form a division ring $D$, and the plane is $\mathbf{P}^2(D)$ (@thm:dsrg-coordinates).
- The product commutes if and only if the theorem of Pappus holds. And the theorem of Pappus gives the theorem of Desargues (@thm:dsrg-hessenberg).

::: check chk:dsrg-opening
1. In @ex:dsrg-moulton-sum the friend adds in the other order: $A = (0, -1)$ and $B = (0, 2)$, with the same $P' = (-1, 0)$. Which point does the friend find in Moulton's plane?
2. Show that the steps give $S = A$ for $B = O$ in each plane, and $S = B$ for $A = O$.
3. Let $m$ be the $x$-axis of Moulton's plane. Why does the result not depend on the helping point there?
:::
