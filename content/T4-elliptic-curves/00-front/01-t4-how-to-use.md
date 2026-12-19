---
title: How to use this book
---

Diophantus asked for a square that is a cube plus a number. Take the curve $y^2 = x^3 - 2$ and its point $(3, 5)$, since $25 = 27 - 2$. The tangent at $(3, 5)$ meets the curve again at $(129/100, 383/1000)$, and its reflection $2(3,5) = (129/100, -383/1000)$ is a new rational point. Newton saw the geometry behind this: a line meets a cubic in three points, so two rational points give a third. This book turns that rule into a group. Take a nonsingular cubic curve with a chosen point $O$. Its points with coordinates in a field form an abelian group, with $O$ as its identity. Over $\mathbb{Q}$ the group is finitely generated, and this is Mordell's theorem, the milestone of the book. Over a finite field the group is finite, and its size is close to the size of the field. Over $\mathbb{C}$ the group is a torus, the one that N5 built from a lattice. @fig:t4-chapter-graph shows the five parts of the book and how they depend on each other.

::: figure fig:t4-chapter-graph {fig=t4-front-chapter-graph width=0.95}
The twelve chapters of this book in five parts, with short titles. Every part uses Part I, so Part I is drawn as a band under the others. An arrow from one part to another says that a chapter of the second part uses a chapter of the first. A part also uses every part from which a path of arrows reaches it, so each upper part uses every part before it.
:::

## Why read it

Elliptic curves sit where three roads meet. The first is the oldest: the rational solutions of equations. The congruent number problem asks which whole numbers are the areas of right triangles with rational sides, and it is a question about the rational points of $y^2 = x^3 - n^2x$. The second road is cryptography. The group of points of a curve over a finite field has a discrete logarithm problem, and on a well-chosen curve the best known attacks take exponential time. So many of the secret exchanges of your phone and your browser compute with points on elliptic curves. The same groups give Lenstra's factoring method. The third road is Fermat's last theorem. Frey attached a curve to a solution of $a^p + b^p = c^p$, and Ribet proved that this curve could not be modular. Wiles, with Taylor, proved that it must be modular, so the solution cannot exist. The book ends with this theorem and with the conjecture of Birch and Swinnerton-Dyer, one of the Millennium Problems.

When you finish the book, you can:

- add points on a cubic by the chord-and-tangent rule over $\mathbb{Q}$, $\mathbb{R}$, $\mathbb{C}$ and $\mathbb{F}_p$, and prove that the rule gives a group;
- put a cubic with a rational point into Weierstrass form, and compute its discriminant and its j-invariant;
- find all the rational points of finite order on a curve with integer coefficients, by the Nagell-Lutz theorem and by reduction modulo primes;
- prove Mordell's theorem for curves with a rational point of order 2, by heights and descent;
- compute the rank of $y^2 = x^3 - n^2x$ for small $n$ by 2-descent, and say where the method can fail;
- count the points of a curve over $\mathbb{F}_p$, prove Hasse's bound, and use it to find the order of a point;
- run elliptic curve Diffie-Hellman and Lenstra's factoring method, and explain why the best known attacks on the discrete logarithm of a curve take exponential time;
- pass between a lattice in $\mathbb{C}$ and a curve $y^2 = 4x^3 - g_2x - g_3$, and read the points of finite order of the curve from the lattice;
- compute isogenies of small degree with Vélu's formulas, and the Weil pairing on small examples;
- list the j-invariants of the curves over $\mathbb{Q}$ with complex multiplication, one for each order of class number one;
- decide whether a number $n < 1000$ is a congruent number by Tunnell's criterion, and say what the criterion depends on;
- state the Birch and Swinnerton-Dyer conjecture and the modularity theorem, check both on the curve of conductor 37, and follow the outline of the proof of Fermat's last theorem.

## Who this book is for

The book is for students in the third year of university who have finished T1 Elementary Number Theory, A5 Galois Theory and N5 Complex Analysis. It is also for adults who learn on their own. It is the number theory book of the third year. T10 Abelian Varieties, T12 Galois Representations, T16 Arithmetic of Elliptic Curves and C9 Cryptography start from it.

You need Chapters 1 to 4 and 6 to 9 of T1: congruences, primitive roots, quadratic residues and reciprocity, and the Diophantine equations of Chapter 9, which matters most. It found the rational points of a circle by a line through one point, and it proved by descent that $x^4 + y^4 = z^2$ has no solution in positive integers. Both ideas come back in the first four chapters of this book. Chapter 3 also uses the $p$-adic valuation of T1, Section 10.2, and Chapter 7 uses the factoring methods of T1, Chapter 11.

You need the core of A5, Chapters 1, 2, 4 and 6, and its Chapters 5, 7, 10 and 12. These cover field extensions and their degrees, splitting fields, the fundamental theorem of Galois theory, the finite fields and their Frobenius automorphism, the discriminant of a polynomial, and inverse limits. Chapter 4 of this book also uses the Kummer extensions of A5, Chapter 8. Chapter 1 also uses the algebraic closure and Lüroth's theorem of A5, Chapter 11. From A3 you need the structure theorem for finitely generated abelian groups, A3, Chapter 8.

You need the core of N5, Chapters 1 to 6, and its Chapters 11 to 13. You also need N5, Section 8.6 and Sections 9.1 and 9.2, which N5, Chapters 12 and 13 use. Chapter 13 of N5 built the lattice of periods, the Weierstrass function $\wp$ and its differential equation, the elliptic curve over $\mathbb{C}$ and the j-invariant of a lattice. Chapter 8 of this book starts from there. Chapters 6 and 12 use the Riemann zeta function and its Euler product from N5, Chapter 12.

The closure of this book also holds A1 to A4, F1, N1 to N3, and the school volumes. Take the test @sec:t4-are-you-ready first. It takes about 45 minutes. Each answer names the section of T1, A3, A5 or N5 that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section starts with a curve that you can compute on by hand, and then gives definitions, theorems with full proofs, and more examples. A long proof starts with its plan in numbered steps, and the proof follows the plan. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Some sections give an algorithm, with a program in the language Go. The programs are in the folder `examples/T4` of the source of the book, with tests that check them.
6. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
7. Notes: the history of the ideas, where they go in later mathematics, and other books.
8. A summary.
9. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from classic papers and books. Every exercise has a solution or a hint at the end of its chapter.

A few theorems are stated without proof, because their proofs need the tools of graduate books. Mazur's theorem on the torsion of curves over $\mathbb{Q}$, the modularity theorem and Tunnell's theorem are among them. The text marks each of them, says where to find its proof, and checks it on examples.

This book has no boxes with Lean code. Lean is a computer program that checks every step of a proof. Many definitions of this book are written in Lean in the library of the series, and each chapter has one exercise in Lean. F1, Chapter 12 teaches how to read Lean. The Lean library Mathlib has Weierstrass equations, their invariants and the group of points. It does not have Hasse's bound, the Nagell-Lutz theorem or Mordell's theorem over $\mathbb{Q}$, so these have no Lean proof yet.

## How to read

Proofs are the main content of this book. Read each proof with a pencil. Before you read a proof, try to find the idea yourself for a few minutes. After you read it, close the book and write the proof again in your own words.

Four curves come back in every chapter.

- On $y^2 = x^3 - 2$ the point $(3, 5)$ has infinite order, and $2(3, 5) = (129/100, -383/1000)$.
- On $y^2 = x^3 + 1$ the rational points are $O$, $(-1, 0)$, $(0, \pm 1)$ and $(2, \pm 3)$. They form a cyclic group of order 6.
- On $y^2 = x^3 - x$ the rational points are $O$, $(0, 0)$ and $(\pm 1, 0)$. That there are no others says that 1 is not a congruent number.
- On $y^2 + y = x^3 - x$, the curve of conductor 37, the point $(0, 0)$ generates all the rational points. Its multiples $2P$ to $6P$, for $P = (0, 0)$, are $(1, 0)$, $(-1, -1)$, $(2, -3)$, $(1/4, -5/8)$ and $(6, 14)$.

Before you read a general theorem, check it on one of them.

Draw every group law. Over $\mathbb{R}$, draw the curve, the line through two points, and its third point on the curve. Over $\mathbb{F}_p$, draw the points as dots in a $p$ by $p$ grid, and the line through two of them wrapped modulo $p$. The curve $y^2 = x^3 + x + 1$ over $\mathbb{F}_5$ has 9 points, and its group is cyclic of order 9. It is small enough to draw in full.

Run the program of the chapter after you have done a small case by hand. A computer helps with heights, with counts of points over large fields and with factoring. Lenstra's method, for example, finds the factor 599 of $455\,839 = 599 \cdot 761$ on the curve $y^2 = x^3 + 5x - 5$ with the point $(1, 1)$.

## Notation

$K$ is a field and $\overline{K}$ is an algebraic closure of $K$, as in A5. $\mathbb{P}^2(K)$ is the projective plane over $K$, and $[x : y : z]$ is a point of it in homogeneous coordinates, as in A1. $O = [0 : 1 : 0]$ is the point at infinity of a curve in Weierstrass form. $E$ is an elliptic curve and $E(K)$ is the group of its points with coordinates in $K$, together with $O$. $P + Q$ is the sum of two points in this group, and $P * Q$ is the third point of the line through $P$ and $Q$. $nP$ is the sum of $n$ copies of $P$.

A Weierstrass equation is $y^2 + a_1xy + a_3y = x^3 + a_2x^2 + a_4x + a_6$; there is no $a_5$. $b_2, b_4, b_6, b_8, c_4, c_6$ are the quantities that Chapter 2 builds from the $a_i$. $\Delta$ is the discriminant of the equation, and $j = c_4^3/\Delta$ is its j-invariant. For $y^2 = f(x)$, $\Delta = 16\,\Delta(f)$, where $\Delta(f)$ is the discriminant of A5. $\psi_n$ and $\varphi_n$ are the division polynomials of Chapter 3. $E[n]$ is the group of points $P$ with $nP = O$, and $E(\mathbb{Q})_{\mathrm{tors}}$ is the subgroup of points of finite order. $r$ is the rank of $E(\mathbb{Q})$. $H$ is the height of a rational number or a point and $h = \log H$, and $\hat h$ is the canonical height.

Over a finite field, $a_p = p + 1 - \#E(\mathbb{F}_p)$ is the trace of Frobenius, and $\varphi$ is the Frobenius endomorphism $(x, y) \mapsto (x^p, y^p)$. Elsewhere $\varphi$ is any isogeny, $\deg \varphi$ is its degree and $\hat\varphi$ is its dual. $\operatorname{End}(E)$ is the ring of endomorphisms of $E$. $e_n$ is the Weil pairing on $E[n]$, and $T_\ell(E)$ is the Tate module at a prime $\ell$. $h(D)$ is the class number of a discriminant $D$. $N$ is the conductor of a curve over $\mathbb{Q}$, and $L(E, s)$ is its L-function. The Cyrillic letter Ш names the Tate-Shafarevich group.

In this book $h$ is a height, not the step of a numerical method, and $h(D)$ in Chapter 10 is the class number of a discriminant $D$. $\varphi$ is a map of curves, not Euler's function, and $N$ is a conductor, not a null space or a norm. A reference such as "T1, Section 9.3" points to a section of T1.

## The five parts

Part I, Chapters 1 and 2, gives the curves and their group. It has the projective plane, lines meeting cubics, and singular and nonsingular cubics. Then come the chord-and-tangent rule, the proof that it gives a group, and Weierstrass equations. Part II, Chapters 3 to 5, is about rational points: the points of finite order and the Nagell-Lutz theorem, heights and Mordell's theorem, and ranks by 2-descent. Part III, Chapters 6 and 7, counts points over finite fields, gives Hasse's bound, whose proof Section 9.4 completes, and uses the groups for cryptography and for factoring. Part IV, Chapters 8 to 10, goes over to $\mathbb{C}$: the curve as a complex torus, isogenies and endomorphisms, and a first look at complex multiplication. Part V, Chapters 11 and 12, treats two famous problems. They are the congruent numbers with Tunnell's theorem, and the conjecture of Birch and Swinnerton-Dyer with modularity and Fermat's last theorem.

## Reading paths

You can read the book in order. The paths below are shorter, and each one leads to a group of later books.

- The core, for every reader: Chapters 1 to 4.
- The path to rational points: the core, then Chapters 5, 6, 8, 11 and 12.
- The path to cryptography and computation (C9): Chapters 1 to 4 and 6 to 9.
- The path to complex multiplication and modular forms (T12 and T16): the core, then Chapters 5, 6, 8, 9, 10 and 12.
- A course of one semester: Chapters 1 to 7, with Chapter 11 as a project. Section 9.4 completes the proof of Hasse's bound.
