---
title: Notes
---

## History

The letters $\mathbf{i}$, $\mathbf{j}$ and $\mathbf{k}$ for the three axes, which many books use instead of $\mathbf{e}_1$, $\mathbf{e}_2$ and $\mathbf{e}_3$, come from the quaternions of William Rowan Hamilton. He found their rules on 16 October 1843, while he walked along a canal in Dublin, and he cut them into the stone of a bridge [@crowe1967]. A quaternion has a number part and a part with three components along $i$, $j$ and $k$. Hamilton called the second part a vector [@crowe1967].

The product of two quaternion vectors has a number part and a vector part. In the 1880s Josiah Willard Gibbs and Oliver Heaviside took these two parts apart and made them two products of their own [@crowe1967]. The first is the dot product of this chapter, up to its sign. The second is the cross product of A1 Linear Algebra. A long quarrel followed in the journals of the 1890s, between the friends of quaternions and the friends of vectors, and the vectors won [@crowe1967].

Coordinates in the plane came first, with Fermat and Descartes in the 1630s [@stillwell2010, Chapter 7]. In space, the step from two numbers to three is easy to make, but drawings become harder. That is why this chapter draws boxes.

## Where it goes

A1 Linear Algebra adds the cross product, which gives a normal vector of a plane through three points in one step. It also asks where three planes meet. This is a system of three equations in three unknowns, and the cases of @thm:space-two-lines return there in a new form.

Nothing in the formulas of this chapter needs exactly three components. A list of four numbers has a length $\sqrt{x_1^2 + x_2^2 + x_3^2 + x_4^2}$ and a dot product with four terms. In A1 these lists form the space $\mathbb{R}^4$, and lines, planes and distances work there too, although nobody can draw them. Physics uses a fourth coordinate for time, and computer graphics uses one to move and project pictures.

## Other books

Gelfand, Glagoleva and Kirillov [@gelfand1990] go from coordinates on a line to the plane, to space and then to four dimensions, with problems for school students. Strang and Herman [@strang2016, Sections 2.2 and 2.5] treat vectors in space, lines and planes, with many worked examples. Hefferon [@hefferon2020, Chapter One, Section II] describes lines and planes in space with vectors, as the first step of linear algebra.
