---
title: Notes
---

## History

The dot product came out of the quaternions of William Rowan Hamilton, from 1843. Hamilton multiplied two vectors as quaternions, and the product had two parts. The number part was the dot product with a minus sign, and the vector part was the cross product of Chapter 5 [@crowe1967]. Hermann Grassmann had defined an inner product of two directed segments independently in his work of 1844 [@crowe1967].

In the 1880s Josiah Willard Gibbs split the product of Hamilton into two separate products, for use in physics. He wrote the first one with a dot and called it the direct product [@crowe1967]. Oliver Heaviside did the same in his work on electricity. The notation $\mathbf{u} \cdot \mathbf{v}$ comes from Gibbs.

## Where it goes

Chapter 4 uses a vector perpendicular to a line, a normal vector, to write the equation of the line, and computes the distance from any point to a line with a projection. Chapter 5 extends the dot product to three components, with the same rules and the same formula for the angle. In Chapter 7 the dot product appears again inside the product of two complex numbers.

In A1 Linear Algebra the dot product of two lists of $n$ numbers is $u_1 v_1 + u_2 v_2 + \dots + u_n v_n$. The length and the angle are defined from it, and @rem:dot-bound becomes the Cauchy-Schwarz inequality with a proof that needs no picture. The projection of @def:dot-projection grows into the projection onto a plane or a larger space, and that is the main tool of the method of least squares for fitting a line to data.

In the Lean library of this book the dot product is the inner product of Mathlib, written $\langle \mathbf{u}, \mathbf{v} \rangle$. The rules of @prop:dot-rules are the axioms of an inner product space.

## Other books

Strang [@strang2023, Section 1.2] starts linear algebra with lengths and dot products, and proves the formula for the angle in a different way. Strang and Herman [@strang2016, Section 2.3] give many examples of work and of projections from physics. Hefferon [@hefferon2020, Chapter One, Section II] defines length and angle for vectors with any number of components. Rusczyk [@rusczyk2009] has hard problems in which the dot product proves facts of geometry. Coxeter and Greitzer [@coxeter1967] prove the theorem on the altitudes of a triangle without vectors.
