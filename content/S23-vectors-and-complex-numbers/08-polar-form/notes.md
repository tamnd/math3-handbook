---
title: Notes
---

## History

The first geometric picture of the complex numbers came from the Norwegian surveyor Caspar Wessel. He presented his paper to the Royal Danish Academy in 1797, and it was printed in 1799 [@oconnor2000w]. Wessel worked with directed segments in the plane. He added them head to tail, as in Chapter 1, and he multiplied them by multiplying the lengths and adding the angles [@nahin2010]. That is @thm:polar-product.

Wessel wrote in Danish, and his paper had few readers. Jean-Robert Argand found the same picture in 1806, and Carl Friedrich Gauss published it in 1831 [@oconnor2000w]. Wessel's work became known only in 1895, almost a century later, and a French translation appeared in 1897 [@oconnor2000w]. For this reason many books call the complex plane the Argand diagram.

## Where it goes

Chapter 9 multiplies a number by itself many times. With @thm:polar-product the powers have a simple polar form, and this gives De Moivre's formula and the exponential form $e^{i\theta}$. Chapter 10 solves $z^n = 1$ and finds the corners of regular polygons as powers of one number. Chapter 11 follows the argument of a polynomial around a circle to prove that each polynomial has a root.

In A1 Linear Algebra a rotation of the plane about $0$ is a linear map, with the matrix
$$ \begin{bmatrix} \cos\alpha & -\sin\alpha \\ \sin\alpha & \cos\alpha \end{bmatrix}. $$
Multiplication by $\cos\alpha + i\sin\alpha$ is the same map, written with one complex number.

In the Lean library of this book the principal argument is `Complex.arg` of Mathlib. Mathlib proves that it lies in $(-\pi, \pi]$, and it writes the modulus as $\lVert z \rVert$. Mathlib states the rule for the argument of a product with angles taken modulo $2\pi$, as in @rem:polar-arg-product.

## Other books

Needham [@needham2023, Chapter 1] explains multiplication as a turn and a stretch with many pictures, and uses it throughout complex analysis. Andreescu and Andrica [@andreescu2005] have a chapter on the trigonometric form, with many problems on rotations and regular polygons. Nahin [@nahin2010] tells the story of Wessel and Argand in detail. Stillwell [@stillwell2010] places the geometric picture in the history of algebra. Coxeter and Greitzer [@coxeter1967] prove Napoleon's theorem of @exr:polar-napoleon with plane geometry.
