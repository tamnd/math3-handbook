---
title: Notes
---

## History

Problems about rectangles that lead to quadratic equations are almost 4000 years old: the Old Babylonian period lasted from about 1900 to 1600 BC [@oconnor2000py]. An Old Babylonian clay tablet asks for the sides of a rectangle with the area 60, whose length is 7 more than its breadth [@oconnor2000z]. In our notation this is $x(x + 7) = 60$. The scribe takes half of 7, squares it, adds 60, takes the square root, and subtracts half of 7 again, and so finds the breadth 5 [@oconnor2000z]. This is a recipe that works for each problem of this kind, and Chapter 7 explains why it works. The scribe gives only the positive answer, because a side is positive. In @exr:zp-babylonian you follow the scribe's steps.

Muhammad ibn Musa al-Khwarizmi wrote his book on al-jabr and al-muqabala in Baghdad in the early 800s. He wrote everything in words. He called the unknown the "root", and he sorted the equations into six standard forms, such as "squares equal to roots" and "roots equal to numbers" [@oconnor1999a].

The method of this chapter needs two ideas that came much later: to bring every term to one side, so that the other side is 0, and to see the polynomial as a product. Thomas Harriot, in England around 1600, used both. He wrote equations with 0 on one side, and he saw that the cubic with the roots $a$, $b$ and $c$ is $(x - a)(x - b)(x - c) = 0$ [@oconnor2000b]. His book on algebra, Artis Analyticae Praxis, came out in 1631, ten years after his death, and its editors did not fully understand his work [@oconnor2000b].

::: note {for=history}
Did you know? Harriot is often named as the first person who used the signs $<$ and $>$. MacTutor says that the editor of his book brought them in [@oconnor2000b].
:::

## Where it goes

The zero-product property is a property of the real numbers, and it is not true in every system of numbers. On a clock with 12 hours, we add and multiply hours and keep only the remainder after division by 12. On this clock $3 \cdot 4 = 12$, which is the same as 0, but neither 3 nor 4 is 0. So on the clock, the method of this chapter fails, and an equation of degree 2 can have more than two roots (@exr:zp-clock). Later volumes call a number system with the zero-product property an integral domain.

Factoring is a fast method, but many quadratic equations do not factor with whole numbers. Chapter 7 completes the square, and Chapter 8 turns this into a formula that solves every quadratic equation. Chapter 9 draws the parabola $y = ax^2 + bx + c$, whose meeting points with the $x$-axis are the roots. Chapter 11 starts from @prop:zp-given-roots and finds the sum and the product of the roots. S17 shows that a polynomial of degree $n$ has at most $n$ roots, with the same kind of proof as @prop:zp-at-most-two.

In the Lean library of this book, the zero-product property for real numbers is the Mathlib rule `mul_eq_zero`, which says that $ab = 0$ exactly when $a = 0$ or $b = 0$.

## Other books

Gelfand and Shen [@gelfand1993] solve quadratic equations by factoring and have many short problems that need a careful look at each step. Rusczyk [@rusczyk2007] gives many more word problems of the kind in Section 4, at the level of mathematical contests. Jacobs [@jacobs1979] is slow and clear, with many pictures and practice problems. Kodaira [@kodaira1992b] shows how Japanese schools teach the same method in grade 9.
