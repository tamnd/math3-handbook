---
title: "Completing the square"
---

Around the year 825, in Baghdad, Muhammad al-Khwarizmi wrote a book on calculation that gave algebra its name. One of his problems reads: "a square and ten roots are equal to thirty-nine units" [@oconnor1999a]. In our letters, the square is $x^2$, a root is $x$, and the problem is the equation
$$ x^2 + 10x = 39. $$
The left side does not factor in an easy way, and the equation is not of the form $x^2 = c$. How can we find $x$?

::: figure fig:cs-opening {fig=s15-cs-opening width=1}
(a) A square of side $x$ and two strips of $5$ by $x$ have the area $x^2 + 10x = 39$. (b) A corner of $5$ by $5$ is missing; add it. The area is now $39 + 25 = 64$. (c) The completed figure is a square of side $x + 5$, so $x + 5 = 8$ and $x = 3$.
:::

Draw the square $x^2$ and cut the $10x$ into two strips of $5$ by $x$. Put one strip along the right side of the square and one along the top (@fig:cs-opening). The figure has the area 39. One piece is missing to make a large square: a corner of $5$ by $5$. Add it. Now the figure is a square of side $x + 5$, and its area is $39 + 25 = 64$. So
$$ (x + 5)^2 = 64, $$
and a square of area 64 has the side 8. So $x + 5 = 8$ and $x = 3$. Check: $3^2 + 10 \cdot 3 = 9 + 30 = 39$.

The step from $x^2 + 10x$ to $(x + 5)^2$ is the subject of this chapter. We add the missing corner, and an equation with $x^2$ and $x$ becomes an equation with one square. Then the methods of Chapter 2 solve it. The picture also hides a second answer. In algebra $(x + 5)^2 = 64$ also holds for $x + 5 = -8$, so $x = -13$ is a solution too: $169 - 130 = 39$. A length cannot be negative, so the picture does not show it.

::: note {for=teachers}
This chapter is the bridge between factoring and the general formula. Section 1 solves equations of the form $(x + h)^2 = k$ with the square roots of Chapter 2. Section 2 completes the square in $x^2 + bx$, with the picture of al-Khwarizmi and a two-line proof. Section 3 treats a leading coefficient $a \ne 1$ and proves that the form $a(x - h)^2 + k$ is unique. Section 4 solves any quadratic equation by a list of steps, each of which gives an equivalent equation. Section 5 reads the least value of a quadratic from the completed square, as a preview of Chapters 9 and 10. Tiles and paper squares help with the picture. The most common error is to add the corner to one side of an equation and not to the other.
:::

## Goals

After this chapter you can:

1. solve an equation of the form $(x + h)^2 = k$, and tell from the sign of $k$ whether it has two, one or no solutions;
2. complete the square in $x^2 + bx + c$, with a picture and with algebra, also when $b$ is odd;
3. write $ax^2 + bx + c$ in the form $a(x - h)^2 + k$, and prove that $h$ and $k$ are unique;
4. solve any quadratic equation by completing the square, and explain why each step keeps the same solutions;
5. find the least or the greatest value of a quadratic polynomial from its completed square.

## What you need

From Chapter 2 you need the square root and the solutions of $x^2 = c$ (@prop:surd-square-equation). From Chapter 4 you need $(a + b)^2 = a^2 + 2ab + b^2$ and $(a - b)^2 = a^2 - 2ab + b^2$. From Chapter 6 you need quadratic equations, their roots and the zero-product property. From earlier years you need fractions and the rules for equivalent equations.
