---
title: Moves on the number line
---

A lift is at floor 2. It goes 5 floors down. Where is it now? A diver is at $-1$ m and swims 4 m deeper. Where is she now? In the earlier books, a sum like $2 + 3$ meant "start at 2 and go 3 to the right". Now the moves can go left too. What does a sum mean when one of its numbers is negative?

## Start, move, end

In Chapter 1 you met changes with a sign: a change up is positive, and a change down is negative. A sum puts a start and a change together. We read $a + b$ as "start at $a$ and move by $b$". On a number line that lies down, up becomes right and down becomes left.

1. If $b$ is positive, move $b$ units to the right.
2. If $b$ is negative, move $\lvert b \rvert$ units to the left.
3. If $b$ is 0, do not move.

The sum $a + b$ is the number where the move ends. For two numbers that are 0 or more, this is the addition that you know. @fig:iad-moves shows four sums.

::: figure fig:iad-moves {fig=s10-iad-moves width=1}
Four sums as moves. The filled dot is the start and the ring is the end. A move to the right is solid, and a move to the left is dashed. (a) $2 + 3 = 5$. (b) $2 + (-5) = -3$. (c) $-3 + 5 = 2$. (d) $-1 + (-4) = -5$.
:::

We put a negative number in brackets when it comes after a sign of an operation, as in $2 + (-5)$. The brackets keep the two signs apart. A negative number at the start of a sum needs no brackets, as in $-3 + 5$.

::: example ex:iad-moves (Sums as moves)
1. The lift: $2 + (-5)$. Start at 2 and move 5 units left. You pass 0 after 2 units, and go 3 units more. So $2 + (-5) = -3$. The lift is at floor $-3$.
2. The diver: $-1 + (-4)$. Start at $-1$ and move 4 units left. So $-1 + (-4) = -5$. She is at $-5$ m.
3. The morning of @fig:iad-opening: $-7 + 4$. Start at $-7$ and move 4 units right. So $-7 + 4 = -3$.
4. $-2.5 + 1.5$. Start at $-2.5$ and move 1.5 units right. So $-2.5 + 1.5 = -1$.
:::

::: example ex:iad-moves-non (A non-example)
Leo says: "$2 + (-5)$ is 7, because I see a 2 and a 5 and a plus." But the 5 is a move to the left, not to the right. A move to the left of 5 units from 2 ends at $-3$, not at 7. The sign of the second number decides the direction of the move.
:::

## Larger or smaller

The picture of a move gives a rule that tells you at once if a sum is larger or smaller than its start.

::: proposition prop:iad-direction (Adding a positive or a negative number)
For each number $a$:

1. if $b$ is positive, then $a + b > a$;
2. if $b$ is negative, then $a + b < a$;
3. $a + 0 = a$.
:::

::: proof
The sum $a + b$ is the end of the move $b$ from $a$. If $b$ is positive, the move goes right, and the point on the right is the larger, so $a + b > a$. If $b$ is negative, the move goes left, and the point on the left is the smaller, so $a + b < a$. If $b = 0$, there is no move, so the end is $a$ itself.
:::

So adding a negative number makes a number smaller. In the earlier books, adding always made a number larger or kept it the same. That was true only because every number that you added was 0 or more.

::: example ex:iad-move-method (Adding with a move)
Find $4 + (-9)$.

Step 1. Put a dot at the first number, 4.

Step 2. Read the second number. It is negative, so the move goes left. Its size is $\lvert -9 \rvert = 9$ units.

Step 3. Move in two parts if you pass 0. From 4 to 0 is 4 units. There are $9 - 4 = 5$ units left to go, so go 5 units past 0.

Step 4. Read the end. The move ends at $-5$. So $4 + (-9) = -5$.
:::

::: pitfall pit:iad-first-sign (The direction comes from the second number)
The first number of a sum tells you where to start, and the second number tells you where to go. Leo sees $-3 + 5$ and moves left, "because of the minus". But the minus belongs to the start, $-3$. The move is $+5$, to the right, so $-3 + 5 = 2$.
:::

::: check chk:iad-moves-on-the-line
1. Draw moves on a number line to find $3 + (-7)$, $-4 + 6$ and $-2 + (-3)$.
2. Without calculating, say if each sum is larger or smaller than its first number: $8 + (-1)$, $-5 + 2$, $-5 + (-2)$.
3. A diver is at $-6$ m. She swims up 4 m. Write a sum for her new height, and find it.
4. Find $-1.5 + 3$ and $0.5 + (-2)$.
:::
