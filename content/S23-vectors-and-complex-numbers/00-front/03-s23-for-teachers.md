---
title: A note for teachers
---

This book is for students in the last two years of school. It assumes the trigonometry of S19 and the sequences and induction of S20, and it prepares S24 Precalculus and the first university courses in linear algebra, geometry and analysis. The students read the text by themselves. The proofs are complete, and the exercises go from direct use to hard problems.

## What the book teaches

The book builds two ideas. A vector is a quantity with a size and a direction, which you add by putting arrows end to end. A complex number is a point of the plane, which you add like a vector and also multiply. Chapters 1 to 5 build the vectors from moves of the plane, then give them components, the dot product, and the equations of lines and planes. Chapters 6 to 11 build the complex numbers from the equation $i^2 = -1$, put them in the plane, and show that a product turns and stretches. De Moivre's formula and the roots of unity follow from this picture.

Two results carry the most weight. The first is the formula $\mathbf{u} \cdot \mathbf{v} = \lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert \cos\theta$ of Chapter 3. It joins the algebra of components to the geometry of lengths and angles, and the book proves it from the cosine rule. The second is the rule of Chapter 8 that the moduli multiply and the arguments add. The book proves it from the addition formulas of S19. Chapter 11 states the fundamental theorem of algebra and shows the winding argument with pictures. Its full proof needs facts about continuous functions that later volumes prove, and the text says where they come in.

## Four usual difficulties

### A vector confused with a point

Students write $A = (1, 2)$ and $\overrightarrow{AB} = (3, -4)$, and then add points as if they were vectors, or say that a vector "starts at $A$". The book keeps the two apart: a point has a position, and a vector is a move that you can make from any point. The position vector $\overrightarrow{OA}$ ties a point to a vector, and the book names the origin $O$ in it. Ask students to say, for each symbol, if it is a point or a vector.

### The dot product taken as a vector

The dot product of two vectors is a number. Students who meet it after the sum and the multiple of vectors often write $\mathbf{u} \cdot \mathbf{v} = (u_1 v_1, u_2 v_2)$, or they compute $(\mathbf{u} \cdot \mathbf{v})\,\mathbf{w}$ and $\mathbf{u}\,(\mathbf{v} \cdot \mathbf{w})$ as if they were equal. Chapter 3 starts from work in physics, where the answer is a number with no direction. A useful habit is to say the type of every expression aloud: vector, or number.

### $\sqrt{-4} \cdot \sqrt{-9}$ computed as $\sqrt{36}$

The rule $\sqrt{a}\sqrt{b} = \sqrt{ab}$ is true for $a, b \ge 0$ and false for negative numbers: $\sqrt{-4} \cdot \sqrt{-9} = 2i \cdot 3i = -6$. Students who learnt the rule as a law of algebra apply it everywhere. Chapter 6 defines $\sqrt{-a}$ as $i\sqrt{a}$ for $a > 0$ and has a pitfall box on this error. Ask students to write each square root of a negative number as a multiple of $i$ first.

### The range of the argument

The principal argument in this book lies in $(-\pi, \pi]$, as in Mathlib and most calculators. Some school books use $[0, 2\pi)$, and students who learnt the other range will give other answers. A second error is the angle $\arctan\frac{b}{a}$ taken in the wrong quadrant: the argument of $-1 - i$ is $-\frac{3\pi}{4}$, and not $\frac{\pi}{4}$. A third is the belief that $\arg(zw) = \arg z + \arg w$ always holds for principal arguments. Chapter 8 gives a pitfall box and exercises for all three. Ask students to draw the point before they name its argument.

## How to use the book in a course

- The two halves can be taught in either order, or side by side, because Chapter 6 does not use Chapters 1 to 5. Chapter 7 needs both halves.
- Chapter 5 on space and Chapter 11 on the fundamental theorem can be shortened in a short course. The milestone check has only one question on each.
- The four-star exercises and the "Talk about it" projects suit stronger students and clubs. Many of them come from Coxeter and Greitzer [@coxeter1967] and from Andreescu and Andrica [@andreescu2005].
- The "In Lean" boxes give the name of each theorem in the Lean library of the book. Students who know some programming can read the statements, and they need not read the proofs.

## The sources

The approach to vectors through coordinates follows Gelfand, Glagoleva and Kirillov [@gelfand1990]. The treatment of complex numbers, and many of the problems, follow Andreescu and Andrica [@andreescu2005]. Rusczyk [@rusczyk2009] gives the same topics for strong students, with more problems. Stillwell [@stillwell2010] and Crowe [@crowe1967] tell the history: how the complex numbers came from cubic equations, and how the vectors grew out of them in the nineteenth century.
