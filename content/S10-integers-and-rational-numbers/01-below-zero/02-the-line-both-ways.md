---
title: The number line both ways
---

A thermometer is a number line that stands up. The number lines of the earlier books lie down, and they start at 0. Where do the [[negative-number|negative numbers]] go on a number line that lies down? And which numbers do we get if we count in steps of 1 in both directions from 0?

## A mirror image of the half line

@fig:bz-line-build shows how to make the full number line. Start with the line that you know (a). It begins at 0, and the numbers 1, 2, 3, ... lie to the right, one unit apart. Now hold a mirror at 0 (b). Each mark on the right gets an image on the left, at the same distance from 0. The image of 1 is $-1$, the image of 2 is $-2$, and so on. The result (c) is a line that goes on without end in both directions.

::: figure fig:bz-line-build {fig=s10-bz-line-build width=1}
The number line with two sides. (a) The half line of the earlier books, from 0 to the right. (b) Each mark is copied to the left of 0, at the same distance: 1 to $-1$, 2 to $-2$ and 3 to $-3$. (c) The full line, here from $-6$ to $6$. The tint marks the negative side.
:::

So the line has two sides. The positive numbers are on the right of 0, and the negative numbers are on the left. The number 0 is the point in the middle, where the mirror stands. This picture is the thermometer of @fig:bz-opening turned on its side, with up becoming right.

Read the negative side of the line carefully. From 0 to the left, the marks are $-1$, $-2$, $-3$, and so on. From left to right, the marks are $\dots, -3, -2, -1, 0, 1, 2, 3, \dots$. Each step to the right moves one unit toward the positive side.

::: definition def:bz-integer (Integers) {lean="none: school language for the whole numbers and their negatives on the line; Lean's integers are the type Int"}
The **integers** are the whole numbers $0, 1, 2, 3, \dots$ and the negative numbers $-1, -2, -3, \dots$. On the number line they are the points that you reach from 0 with whole steps of one unit, to the right or to the left.
:::

The positive integers are $1, 2, 3, \dots$, and the negative integers are $-1, -2, -3, \dots$. The number 0 is an integer too, and it is neither positive nor negative. @fig:bz-integers shows the integers from $-8$ to $8$ as dots.

::: figure fig:bz-integers {fig=s10-bz-integers width=1}
The integers from $-8$ to $8$ are the dots at the whole steps. The rings at $-2.5$, $\tfrac{1}{2}$ and $3.75$ mark numbers that are not integers: they lie between two dots.
:::

::: example ex:bz-integers (Integers and non-integers)
The numbers $-7$, $0$, $15$ and $-100$ are integers. The number $-2.5$ is not an integer: it lies halfway between $-3$ and $-2$. The number $\tfrac{1}{2}$ is not an integer, and neither is $3.75$. A negative sign does not make a number an integer, and it does not stop a number from being one.
:::

::: example ex:bz-not-integer (A non-example)
Leo says: "$-\tfrac{8}{4}$ is not an integer, because it is a fraction." But $\tfrac{8}{4} = 2$, so $-\tfrac{8}{4} = -2$, which is an integer. A number is an integer because of where it lies on the line, not because of the way we write it.
:::

## Counting to the right

On the right side, a step of one unit to the right takes 3 to 4: the number gets one larger. On the left side, a step to the right takes $-4$ to $-3$. The negative numbers come closer to 0 as you go right. The mirror gives the rule.

::: proposition prop:bz-next (The next integer to the right)
Let $n$ be a whole number larger than 1. The integer one step to the right of $-n$ is $-(n - 1)$, the negative number with one unit less. The integer one step to the right of $-1$ is $0$.
:::

::: proof
The point $-n$ is the mirror image of $n$, at $n$ units to the left of 0. A step to the right brings it one unit closer to 0, so it is now $n - 1$ units to the left of 0. The point at $n - 1$ units to the left of 0 is the mirror image of $n - 1$, which is $-(n - 1)$. When $n = 1$, the point $-1$ is one unit from 0, and a step to the right reaches 0 itself.
:::

So the integers to the right of $-5$ are $-4, -3, -2, -1, 0, 1, 2, \dots$, each one step after the one before. The same picture works for any number, not only for integers. A number $-2.5$ is 2.5 units to the left of 0, so it lies halfway between $-3$ and $-2$.

::: example ex:bz-place (Placing a number on the line)
Place $-1.5$ and $-\tfrac{1}{2}$ on the number line.

Step 1. Use the sign to choose the side. Both numbers are negative, so they lie to the left of 0.

Step 2. Count the whole units from 0. The number $-1.5$ is 1 whole unit and a half from 0. So it lies between $-1$ and $-2$.

Step 3. Place the part of a unit. Halfway between $-1$ and $-2$ is $-1.5$. The number $-\tfrac{1}{2}$ is half a unit from 0, so it is halfway between 0 and $-1$. @fig:bz-halves in the next section shows both points.
:::

::: pitfall pit:bz-wrong-half (Count from 0, not from the left)
Leo puts $-2.5$ between $-2$ and $-1$, because "2.5 comes after 2". On the negative side, the distance from 0 grows as you go left. The number $-2.5$ is 2.5 units from 0, so it is further from 0 than $-2$. It lies between $-3$ and $-2$. Always count from 0, then go in the direction that the sign tells you.
:::

::: check chk:bz-the-line-both-ways
1. Draw a number line from $-6$ to $6$, and mark the integers $-5$, $-1$, $0$ and $4$ on it.
2. Which of these numbers are integers: $-9$, $4.5$, $-\tfrac{6}{3}$, $0$, $-0.1$?
3. Which integer is one step to the right of $-10$? Which integer is one step to the left of $-10$?
4. Between which two integers does $-3.7$ lie?
:::
