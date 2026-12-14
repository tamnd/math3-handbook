---
title: Notes
---

## History

The story of the cubic in Section 1 follows the MacTutor biographies [@oconnor2005; @oconnor1998]. Cardano's Ars Magna of 1545 already has a computation with square roots of negative numbers. Cardano asked for two numbers with the sum 10 and the product 40. He found $5 + \sqrt{-15}$ and $5 - \sqrt{-15}$, and he multiplied them to get $25 - (-15) = 40$. He wrote that this is so subtle that it is useless [@oconnor1998].

Rafael Bombelli was born in Bologna in 1526. He worked as an engineer, and for many years he drained marshes in the Val di Chiana in central Italy [@oconnor2000d]. During a pause in this work he wrote his Algebra, and he wanted a clear book that readers with little training in mathematics could follow. Later he found the Arithmetica of Diophantus, and 143 of the 272 problems of Book III of the Algebra come from it. The first three books of the Algebra appeared in 1572, the year in which Bombelli probably died [@oconnor2000d].

For two centuries after Bombelli, many mathematicians used complex numbers in computations but did not trust them. The letter $i$ for $\sqrt{-1}$ goes back to Leonhard Euler [@nahin2010]. The Notes of Chapter 7 tell how complex numbers got a picture.

## Where it goes

Chapter 7 draws each complex number $a + bi$ as the point $(a, b)$ of a plane. The real number $z\overline{z} = a^2 + b^2$ of @prop:cx-conj-rules becomes the square of the distance from 0 to $z$, and the conjugate becomes a reflection. Chapter 8 shows that multiplication turns and stretches the plane. Chapter 9 computes powers such as $(1 + i)^8$ with De Moivre's formula, and Chapter 10 solves $z^n = 1$. Chapter 11 states that each polynomial equation has a complex solution, so no new numbers are needed after $\mathbb{C}$.

In the Lean library of this book, a complex number is a pair of real numbers with a real part and an imaginary part, as in @rem:cx-pairs, and $i$ is the number `Complex.I`.

## Other books

Nahin [@nahin2010, Chapter 1] tells the story of the cubic and of Bombelli at more length. Stillwell [@stillwell2010, Chapter 14] places the first uses of complex numbers in the history of algebra. Needham [@needham2023, Chapter 1] starts with the same history and turns to pictures at once. Andreescu and Andrica [@andreescu2005, Chapter 1] have many problems on the algebraic form, at the level of mathematical contests. Rusczyk [@rusczyk2009] gives more practice with the arithmetic of complex numbers and with quadratic equations.
