---
title: Notes
---

## History

René Descartes published his method of coordinates in 1637, as an appendix to his *Discourse on Method*. Pierre de Fermat had the same idea at about the same time, in a manuscript that circulated among friends [@stillwell2010, Chapter 7]. Both named points by pairs of numbers and turned curves into equations. Neither of them wrote vectors as pairs of numbers.

Components of vectors came with the quaternions of William Rowan Hamilton in 1843. A quaternion has a part made of three numbers with three unit symbols $i$, $j$ and $k$, and Hamilton called this part a vector [@crowe1967]. In the 1880s Josiah Willard Gibbs and Oliver Heaviside kept the letters $\mathbf{i}$, $\mathbf{j}$ and $\mathbf{k}$ for the unit vectors of the axes [@crowe1967]. That is why many books still use them today. This book writes $\mathbf{e}_1$, $\mathbf{e}_2$ and $\mathbf{e}_3$, as A1 Linear Algebra does (@rem:coord-ij).

## Where it goes

Chapter 3 uses components to compute angles between vectors with a new product, the dot product. Chapter 5 adds a third component for vectors in space. The section formula of @thm:coord-section has the same form in space.

In A1 Linear Algebra a vector is a list of $n$ numbers, written as a column, and the rules of @prop:coord-rules become the definition of sum and multiple. The number $u_1 v_2 - u_2 v_1$ of @prop:coord-parallel is the determinant of the two vectors. It measures the area of the parallelogram that they span (@exr:coord-area), and A1 Linear Algebra builds a whole chapter on it.

In the Lean library of this book a vector of the plane in components is a function that gives a real number for each of the two indices. The rules of @prop:coord-rules then hold by computing each component.

## Other books

Gelfand, Glagoleva and Kirillov [@gelfand1990] wrote a short book on the method of coordinates for school students, with many problems. Strang and Herman [@strang2016, Section 2.1] treat components with examples from physics. Rusczyk [@rusczyk2009] has problems on vectors in coordinates at the level of competitions. Hefferon [@hefferon2020, Chapter One, Section II] passes from arrows to columns of numbers, as A1 Linear Algebra does.
