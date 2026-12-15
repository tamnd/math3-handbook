---
title: Exercises
---

::: exercise exr:xtr-choose {level=1}
For each statement, name an extremal object that proves it, and give the proof. (a) Every tree with at least two vertices has a vertex of degree 1. (b) In a finite set of points of the plane, not all on one line, there are three points whose triangle has no other point of the set inside it or on its sides. (c) No nonempty set of positive integers has the property that each of its elements is the sum of two smaller elements.
:::

::: exercise exr:xtr-integer-board {level=1}
In @ex:xtr-board, let the squares hold integers instead of natural numbers. (a) Show that the result still holds if every number is at least $-10$. (b) Give a labelling by integers, other than the one in the text, in which no row and no column is constant, and say which step of the proof fails.
:::

::: exercise exr:xtr-path-length {level=1}
Let $G$ be a graph with $\delta(G) = d \ge 1$. Show that $G$ has a path with at least $d$ edges. Give a graph with $\delta(G) = d$ in which no path has more than $d$ edges.
:::

::: exercise exr:xtr-imo1988-chain {level=1}
Check that $(240, 27)$ satisfies $a^2 + b^2 = k(ab + 1)$ for an integer $k$, and find $k$. Run the descent of Section 4 from it, and check that it ends at $(0, \sqrt k)$ or at $(\sqrt k, 0)$.
:::

::: exercise exr:xtr-rearrange-small {level=1}
For $a = (1, 2, 3, 4)$, find the least and the largest of $a_1 c_1 + a_2 c_2 + a_3 c_3 + a_4 c_4$ over all orders $c$ of the numbers $1, 2, 3, 4$. How many orders give the least value?
:::

::: exercise exr:xtr-pie-even {level=1}
Show that with an even number of people in the pie fight of @ex:xtr-pie, it can happen that everybody is hit.
:::

::: exercise exr:xtr-descent-three {level=2}
Show that the equation $x^2 + y^2 = 3z^2$ has no solution in integers other than $x = y = z = 0$. (Look at squares modulo 3, and take a solution with the least positive $\lvert z \rvert$.)
:::

::: exercise exr:xtr-sqrt-three {level=2}
Prove that $\sqrt3$ is irrational by a descent in the style of Section 4: from $\sqrt3 = a/b$, build a fraction for $\sqrt3$ with a smaller positive denominator.
:::

::: exercise exr:xtr-pie-five {level=2}
In the pie fight of @ex:xtr-pie, show that nobody is hit by more than five pies. (If $A$ and $B$ both throw at $P$, look at the angle $APB$.)
:::

::: exercise exr:xtr-polygon {level=2}
Finitely many points lie in the plane, at least three, and no three on a line. Show that there is a polygon whose corners are exactly these points and whose sides do not cross. (Start at the lowest point.)
:::

::: exercise exr:xtr-max-principle {level=2}
Each square of an $m \times n$ board holds a real number. Each number that is not on the border of the board is the average of its four neighbours. Show that the largest number on the board stands on the border.
:::

::: exercise exr:xtr-rearrange-max {level=2}
In @ex:xtr-rearrange, show that the sum $a_1 c_1 + \dots + a_n c_n$ is largest when $c_1 \le c_2 \le \dots \le c_n$. Deduce that $a_1 b_1 + a_2 b_2 + \dots + a_n b_n \ge a_1 b_n + a_2 b_{n-1} + \dots + a_n b_1$ when both lists rise.
:::

::: exercise exr:xtr-matching-code {level=2 compute=true}
Use the program examples/D11/uncross. For random sets of $n$ red and $n$ blue points with $n$ from 3 to 7, find how often the uncrossing process, started from a random matching, stops at the matching of least length. Also find the largest number of swaps that you meet.
:::

::: exercise exr:xtr-lean {level=2 lean=true}
In Lean 4 with Mathlib, use `Finset.exists_max_image` to prove that a nonempty finite set of real numbers has an element that is at least every element. Then use `WellFounded.min` to state that every nonempty set of natural numbers has a least element, and compare the two statements with step 2 of @def:xtr-extremal-principle.
:::

::: exercise exr:xtr-area-four {level=3}
Finitely many points lie in the plane, not all on one line, and every triangle with corners among them has area at most 1. Show that all the points lie in a triangle of area at most 4. (Take a triangle of largest area.)
:::

::: exercise exr:xtr-de-bruijn-erdos {level=3}
Let $S$ be a set of $n \ge 3$ points in the plane, not all on one line. Show that $S$ has at least $n$ lines. (Use @thm:xtr-sylvester-gallai and induction on $n$: remove one point of an ordinary line.)
:::

::: exercise exr:xtr-empty-circle {level=3}
Finitely many points lie in the plane, at least three and not all on one line. Show that there is a circle through three of the points with none of the points inside it. (Take a closest pair $A$, $B$, and then a point $C$ that makes the angle $ACB$ largest.)
:::

::: exercise exr:xtr-even-cycle {level=3}
Let $G$ be a graph with $\delta(G) \ge 3$. Show that $G$ has a cycle of even length. (Take a longest path and three neighbours of its first vertex.)
:::

::: exercise exr:xtr-imo2007 {level=3}
Let $a$ and $b$ be positive integers such that $4ab - 1$ divides $(4a^2 - 1)^2$. Show that $a = b$. This is Problem 5 of IMO 2007 [@imo2007].
:::

::: exercise exr:xtr-hesse {level=4 source=kelly1986}
A point of the complex projective plane is a triple $(x, y, z)$ of complex numbers, not all 0, where triples that are multiples of each other give the same point. Three points lie on a line when the $3 \times 3$ determinant of their triples is 0. Let $\omega = e^{2\pi i/3}$, and take the nine points $(0, 1, -\zeta)$, $(-\zeta, 0, 1)$ and $(1, -\zeta, 0)$ for $\zeta$ in $\{1, \omega, \omega^2\}$. Show that every line through two of the nine points holds a third, so that the Sylvester-Gallai theorem fails over the complex numbers. Find the number of lines.
:::

## Talk about it

- The three steps of the extremal principle are to choose a quantity, check that an extremal object exists, and use it. Take three proofs from this chapter, and talk with a friend about which step was the hardest in each, and which wrong quantities you would have tried first.
- Section 5 told one proof in two ways: a least matching, and a process that lowers the length. Find another proof of this chapter or of Chapter 3 that can be told both ways, and discuss what each way gives that the other does not.
- Teach Kelly's proof of the Sylvester-Gallai theorem to a friend. Before you show the choice of a point and a line, ask them to try a closest pair of points, and let them find why it fails.
- A small project: write a program that takes a random set of points, finds all its lines, and counts the ordinary lines. Compare the counts with $n/2$ for many sets with $n$ points, and look for sets with few ordinary lines, such as points on two lines.
