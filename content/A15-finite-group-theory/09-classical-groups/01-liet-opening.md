---
title: Fifteen points and fifteen lines
---

Let $V = \mathbb{F}_2^4$, and for $x, y \in V$ let
$$
B(x, y) = x_1y_2 + x_2y_1 + x_3y_4 + x_4y_3 .
$$ {#eq:liet-b}
This is a bilinear form, and $B(x, x) = 2x_1x_2 + 2x_3x_4 = 0$ for each $x$. So it is an [[alternating-form]]. For $x \ne 0$ the condition $B(x, y) = 0$ is one linear equation for $y$ that is not trivial. It has 8 solutions, and among them are $0$ and $x$.

We draw the picture. The *points* are the 15 nonzero vectors. The *lines* are the sets $\{x, y, x + y\}$ with $x \ne y$ and $B(x, y) = 0$. Then also $B(x, x + y) = B(y, x + y) = 0$, so it does not matter which two of the three points we start with. A point $x$ has $8 - 2 = 6$ other points $y$ with $B(x, y) = 0$, and they form three pairs $\{y, x + y\}$. So each point lies on 3 lines. There are $15 \cdot 3/3 = 15$ lines. Count them in @fig:liet-opening.

::: example ex:liet-no-triangle (No triangles)
Three points of the picture that are pairwise joined by lines lie on one line. Let us see why. Let $x \ne y$ with $B(x, y) = 0$. The two equations $B(x, z) = 0$ and $B(y, z) = 0$ are independent, so they have $4$ solutions $z$. These are $0, x, y, x + y$. So a point $z$ that is joined to $x$ and to $y$ is already on their line.

Next take a line $L = \{x, y, x + y\}$ and a point $z$ that is not on it. By what we just saw, $B(z, x)$, $B(z, y)$ and $B(z, x + y) = B(z, x) + B(z, y)$ are not all 0. So exactly two of these three numbers are 1. Hence $z$ is joined to exactly one point of $L$.
:::

Now we look for the symmetries. Let $G$ be the group of the matrices $g \in \mathrm{GL}_4(2)$ with $B(gx, gy) = B(x, y)$ for all $x, y$. These matrices map lines to lines. Conversely, let $g$ be a permutation of the points that maps lines to lines. For $x \ne y$ we have $B(x, y) = 0$ exactly if $x$ and $y$ lie on a common line, so $B(gx, gy) = B(x, y)$. We show at the end of this section that such a $g$ is linear.

::: example ex:liet-order-720 (The order of the group)
Let $e_1 = 1000$, $f_1 = 0100$, $e_2 = 0010$, $f_2 = 0001$, where we write a vector as a word. Then $B(e_1, f_1) = B(e_2, f_2) = 1$, and all other pairs of these vectors have the value 0. An element $g \in G$ is determined by the four images, and the images have the same values of $B$. Conversely, let $e_1', f_1', e_2', f_2'$ be vectors with the same values of $B$ as $e_1, f_1, e_2, f_2$. They are independent: if $ae_1' + bf_1' + ce_2' + df_2' = 0$, then the value of $B$ with $f_1'$ gives $a = 0$, and in the same way $b = c = d = 0$. So exactly one matrix sends $e_i$ to $e_i'$ and $f_i$ to $f_i'$, and it lies in $G$. We count the choices.

- The vector $e_1'$ is any of the 15 points.
- For $f_1'$ we need $B(e_1', f_1') = 1$, which has $16 - 8 = 8$ solutions.
- For $e_2'$ we need a nonzero solution of $B(e_1', y) = B(f_1', y) = 0$. There are $4 - 1 = 3$.
- The vector $f_2'$ lies in the same set of 4 vectors, and $B(e_2', f_2') = 1$. There are 2 choices.

So $|G| = 15 \cdot 8 \cdot 3 \cdot 2 = 720$.
:::

This count is the model for the whole chapter. A pair like $(e_1, f_1)$ is a *hyperbolic pair*. We choose such pairs one after the other, and each choice leaves a smaller space of the same kind. Two things must be clear before this works in general. We must know the possible forms, and we must know that the smaller space does not depend on the choice. Sections 9.2 and 9.3 give both.

There is a second reason for the number 720. Take six letters, and let the points be their 15 pairs. Join two pairs if they are disjoint. Then the lines are the 15 divisions of the letters into three pairs. A pair $\{1, 2\}$ lies in three divisions, because the other four letters can be divided into two pairs in three ways. This picture has the same numbers as the first one, and it has the $6! = 720$ permutations of the letters as symmetries. In Section 9.7 we give the map between the two pictures. It sends a pair of letters to a vector of $V$.

::: example ex:liet-linear (Symmetries are linear)
Let $g$ be a permutation of the 15 points that maps lines to lines, with $g(0) = 0$ in addition. We have $B(gx, gy) = B(x, y)$ for all $x, y$. So for all $x, y, z$
$$
B(g(x + y) - g(x) - g(y), g(z)) = B(x + y, z) - B(x, z) - B(y, z) = 0 .
$$
Here $g(z)$ runs through all of $V$, and only 0 has the value 0 with all vectors. So $g(x + y) = g(x) + g(y)$, and $g$ is linear.
:::

So the group of all symmetries of @fig:liet-opening is $G$, the group of the $4 \times 4$ matrices over $\mathbb{F}_2$ that keep $B$. The drawing itself shows only 10 of them, the rotations and reflections of a pentagon.

::: check chk:liet-opening
1. Which points lie on a line with $1100$? Give the three lines.
2. Let $z = 0101$. Which point of the marked line in @fig:liet-opening is joined to $z$?
3. The group $\mathrm{GL}_4(2)$ has $20160$ elements. How many alternating forms are there on $\mathbb{F}_2^4$ that we get from $B$ by a change of the basis?
:::
