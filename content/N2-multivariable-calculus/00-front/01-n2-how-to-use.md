---
title: How to use this book
---

The unit ball has the volume 2 on the line, $\pi$ in the plane and $\frac43 \pi$ in space. In $\mathbb{R}^5$ its volume is about $5.264$, and from there on it falls: in $\mathbb{R}^{20}$ it is about $0.0258$. A polyhedron of $256$ triangles with all its corners on a cylinder of radius 1 and height 1 has the area $9.65$, but the cylinder has the area $2\pi \approx 6.28$. With more triangles of the same kind, the area grows without bound. Newton's method finds a point where the circle $x^2 + y^2 = 4$ meets the hyperbola $xy = 1$. From the start $(2, 1)$ its errors are about $0.49$, $0.070$, $0.0018$, $1.5 \cdot 10^{-6}$ and $1.1 \cdot 10^{-12}$, so the number of correct digits roughly doubles at each step. Gradient descent with backtracking needs about $6400$ steps on Rosenbrock's function from $(-1.2, 1)$ before the length of the gradient falls below $10^{-4}$. The function $xy(x^2 - y^2)/(x^2 + y^2)$ has two mixed partial derivatives at the origin, $-1$ and $1$, one for each order. The field $(-y, x)/(x^2 + y^2)$ passes the test $\partial P / \partial y = \partial Q / \partial x$ at each point of the plane without the origin. Its line integral around the unit circle is $2\pi$ and not 0, so it is not the gradient of a function there. This book explains each of these facts. It carries the calculus of N1 Calculus to functions of several variables, with limits, derivatives, extrema, integrals and the integral theorems of vector calculus. Its milestone is the theorems of Green, Stokes and Gauss, with the change of variables theorem behind them, in Chapters 11, 13 and 15. Section 16.6 writes them as one theorem, Stokes's theorem for cubes. In the language of differential forms it says that $\int_c d\omega = \int_{\partial c} \omega$ for each smooth image $c$ of a cube. For such sets this one formula contains the gradient theorem, Green's theorem and the theorems of Stokes and Gauss. @fig:n2-chapter-graph shows the four parts of the book and how they depend on each other.

::: figure fig:n2-chapter-graph {fig=n2-front-chapter-graph width=0.95}
The sixteen chapters of this book in four parts. Every part uses Part I, so Part I is drawn as a band under the others. Every part after Part I is used by Part IV, so Part IV is drawn as a band over Parts II and III. An arrow from one part to another says that a chapter of the second part uses a chapter of the first. Each chapter uses only chapters before it.
:::

## Why read it

A function of several variables is the normal case in science and in engineering. The temperature in a room depends on three coordinates, the cost of a product on the prices of its parts, and the error of a model on all its parameters. The forces of physics are vector fields, and the laws of Gauss and of conservation of mass are statements about integrals over surfaces and solids. This book gives the tools that these questions need, with proofs. It asks what the derivative of a map from $\mathbb{R}^n$ to $\mathbb{R}^m$ is, and when it exists. It asks how to find the extreme values of a function, with and without constraints, and when an equation defines one variable as a function of the others. Then it asks how to integrate over a region of the plane or of space, and how to change the variables in such an integral. The last part relates an integral over a region to an integral over its boundary.

In this book the derivative of a map at a point is a linear map, the best linear approximation of the change of the map near that point. This is the idea of N1, Section 7.2, with a matrix in place of a number, and it is the reason for the linear algebra of A1. The chain rule becomes a product of matrices, the second derivative becomes a symmetric matrix, and the change of variables needs a determinant. The book is honest about what it proves. It proves Fubini's theorem on a box, the change of variables theorem, and Green's theorem for regions that can be cut into elementary pieces. It proves Stokes's theorem for a surface given by one map on a rectangle, and Gauss's theorem for a box and for elementary solids. The general forms of the theorems of Green, Stokes and Gauss are stated with their hypotheses. G4 Manifolds proves them when the field and the boundary are smooth, without edges or corners. The Jordan curve theorem is stated without proof.

When you finish the book, you can:

- work with the Euclidean norm, the max norm and the 1-norm on $\mathbb{R}^n$, and with the operator norm of a linear map;
- decide whether a set is open, closed, compact or path-connected, and use the extreme value theorem and uniform continuity on compact sets;
- compute the length, the curvature and the torsion of a curve, and reparametrize a curve by its arc length;
- compute partial and directional derivatives, decide whether a map is differentiable, and write its Jacobian matrix and its tangent plane;
- use the chain rule in three forms, the mean value inequality, and polar, cylindrical and spherical coordinates;
- write Taylor's formula of order two with the Hessian matrix, and classify critical points as minima, maxima and saddles;
- find extreme values on compact sets, fit data by least squares, and run gradient descent;
- apply the inverse and implicit function theorems, find the tangent space of a level set, and solve systems of equations by Newton's method;
- find extreme values under one or several constraints with Lagrange multipliers;
- compute multiple integrals by Fubini's theorem, by a change of variables and by a computer, and find areas, volumes, masses and centres of mass;
- compute line integrals and surface integrals, decide whether a field is conservative, and find the winding number of a closed curve;
- apply the theorems of Green, Stokes and Gauss, and read curl and divergence as circulation and flux;
- compute with differential forms, their exterior derivative and their pullback, and state Stokes's theorem for cubes and the Poincaré lemma.

## Who this book is for

The book is for students in the first year of university who have finished N1 Calculus and A1 Linear Algebra. It is also for engineers, physicists, economists and programmers who use gradients, Jacobian matrices and multiple integrals in their work and want to see why the rules hold. Eight books start from this one, and all eight are written. They are N4 Ordinary Differential Equations, N5 Complex Analysis, N6 Measure, G3 Curves and Surfaces, G4 Manifolds, P2 Statistics, C1 Numerical Analysis and C4 Optimization. "Where to go next" at the end of the book says which chapters of this book each of them uses.

You need N1 and A1. From N1 the book uses Chapters 1 to 3 on the real numbers, completeness and sequences, with the theorem of Bolzano and Weierstrass. It uses Chapters 5 and 6 on continuity, with the intermediate value theorem, the extreme value theorem and uniform continuity. It uses Chapters 7 to 9 on the derivative, the mean value theorem and Taylor's theorem, and Chapters 10 to 12 on the Riemann integral, the fundamental theorem, substitution, improper integrals and the Gaussian integral. It also uses Sections 13.3 to 13.5 on fixed point iteration, Newton's method and Simpson's rule, and Sections 16.5 and 16.6 on the sine, the cosine and the number $\pi$. From A1 the book uses Chapter 1 on the dot product, lines, planes and the cross product, and Chapter 3 on products, transposes and the LU factorization of matrices. It uses Chapter 6 on linear maps and their matrices, and Chapter 7 on determinants and how they scale volumes. It also uses Chapter 12 on the spectral theorem, quadratic forms and positive definite matrices. Three single sections complete the list: orthogonal complements in Section 10.3, the normal equations in Section 11.2, and norms of matrices in Section 13.4. One part of the book uses a third book. The second half of Section 10.7 estimates an integral by random points. It uses the variance of P1 Probability, Section 4.5, the weak law of large numbers of P1, Section 10.2, and the Monte Carlo method of P1, Section 10.5. P1 is not needed for the rest of the book. You can skip that half of the section and the few exercises of Chapters 10 and 11 that use it. Take the test @sec:n2-are-you-ready first. It takes about 45 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section gives definitions, theorems with full proofs, and examples. The book has $100$ sections, $155$ worked examples and $139$ figures. A box with the name "Pitfall" names an error that is easy to make, such as the belief that a function with all its partial derivatives at a point is continuous there.
5. Algorithms. Six algorithms are written in pseudocode and as programs in the language Go. They are arc length in Section 3.2, gradient descent in Section 7.7, and Newton's method in $\mathbb{R}^n$ in Section 8.7. Then come two methods to compute multiple integrals in Section 10.7, and the shoelace formula in Section 13.5. The programs are in the folder `examples/N2` of the source of the book, in nine packages with tests that check the numbers of the text.
6. Boxes with the name "In Lean". Some theorems of the book are also proved in Lean, a computer program that checks every step of a proof. The box gives the name of the theorem in Lean and its statement as Lean reads it. Each chapter has such boxes. You can skip these boxes. F1 teaches how to read them, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps, $253$ in all. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, and $16$ of them come from research papers and classic books, such as the four vertex theorem. Exercises marked (Compute) ask you to run a program, change it, and explain what you see, and exercises marked (Lean) ask you to write a short proof in Lean. Every exercise has a solution or a hint at the end of its chapter.

## How to read

Draw the picture first. Most ideas of the book live in the plane or in space, where you can see them. A derivative is a tangent plane, a critical point is a bowl, a cap or a saddle, and at an extreme value under a constraint, the constraint touches a level curve. An integral is a sum of thin columns, and a change of variables stretches a small square into a near parallelogram. Each chapter starts with such a picture. Before you read a theorem, draw its picture for a function of two variables, and find where its hypotheses matter.

Read each proof with a pencil. Many proofs of the book reduce a question in $\mathbb{R}^n$ to a question in one variable, and then use a theorem of N1. Taylor's formula follows from the restriction of the function to a segment, and Fubini's theorem computes a double integral as two integrals in one variable. Green's theorem for a rectangle follows from Fubini's theorem and the fundamental theorem of calculus. When a proof does this, find the function of one variable and the theorem of N1 that it uses. After you read a proof, close the book and write it again in your own words.

Look for the counterexamples. A function can have the limit 0 along every line through a point and no limit at the point. A function can have all its partial derivatives at a point and jump there, and its two mixed partial derivatives can differ. The angle field passes the test for a gradient and is not a gradient. The book gives these examples next to the theorems that they limit. Learn each example with its theorem.

Compute. Work the examples by hand, and then run the Go programs of the chapter on your own functions. Newton's method, gradient descent and the rules for multiple integrals show their rates in a few lines of output, and a wrong formula shows up as a wrong number.

## Notation

Points and vectors of $\mathbb{R}^n$ are bold: $\mathbf{x} = (x_1, \dots, x_n)$, and $\mathbf{e}_1, \dots, \mathbf{e}_n$ is the standard basis. $\mathbf{x} \cdot \mathbf{y}$ is the dot product, and $\lVert \mathbf{x} \rVert$ is the Euclidean norm. $\lVert \mathbf{x} \rVert_\infty$ and $\lVert \mathbf{x} \rVert_1$ are the max norm and the 1-norm, and $\lVert T \rVert$ is the operator norm of a linear map $T$. $B(\mathbf{a}, r)$ is the open ball with centre $\mathbf{a}$ and radius $r$, and $\overline{B}(\mathbf{a}, r)$ is the closed ball. For a set $A$, $\operatorname{int} A$ is its interior, $\overline{A}$ its closure and $\partial A$ its boundary. A curve is $\boldsymbol{\gamma}(t)$ and a parametrized surface is $\mathbf{r}(u, v)$. A function with real values is $f$, and a map with values in $\mathbb{R}^m$ is bold, $\mathbf{f} = (f_1, \dots, f_m)$.

$\partial_i f$, $\frac{\partial f}{\partial x_i}$ and, in two variables, $f_x$ and $f_y$ are partial derivatives. $D_{\mathbf{u}} f(\mathbf{a})$ is the directional derivative along $\mathbf{u}$. $D\mathbf{f}(\mathbf{a})$ is the total derivative, a linear map, and $J_{\mathbf{f}}(\mathbf{a})$ is its matrix, the Jacobian matrix. $\nabla f$ is the gradient, $H_f$ the Hessian matrix, and $\Delta u$ the Laplacian. $C^k$ is the class of functions whose partial derivatives up to the order $k$ exist and are continuous. A multi-index is $\alpha = (\alpha_1, \dots, \alpha_n)$, with order $|\alpha|$. For a box $Q$, $v(Q)$ is its volume and $\int_Q f$ the integral of $f$ over it. $\int_{\boldsymbol{\gamma}} f \, ds$ is a line integral with respect to arc length, and $\int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r}$ is the line integral of a field. A circle on the sign, $\oint$, marks a closed curve. $\iint_S \mathbf{F} \cdot d\mathbf{S}$ is the flux of $\mathbf{F}$ through a surface $S$ with the unit normal $\mathbf{n}$. $\operatorname{curl} \mathbf{F} = \nabla \times \mathbf{F}$ and $\operatorname{div} \mathbf{F} = \nabla \cdot \mathbf{F}$ are the curl and the divergence. In Chapter 16, $dx \wedge dy$ is a wedge product, $d\omega$ the exterior derivative of a form $\omega$, and $\boldsymbol{\varphi}^{*} \omega$ its pullback by a map $\boldsymbol{\varphi}$. A reference such as "N1, Section 8.3" points to a section of N1.

## The four parts

Part I, Chapters 1 to 3, builds the space $\mathbb{R}^n$. Chapter 1 gives the norm and the distance, compares the Euclidean norm with other norms, and gives linear maps a norm of their own. Chapter 2 carries the topology of the line to $\mathbb{R}^n$: open and closed sets, sequences, compact sets, limits and continuity, and path-connected sets. Chapter 3 treats curves, the functions of one variable with values in $\mathbb{R}^n$. It defines arc length, curvature and torsion, and it ends with the length of the circle, which ties the number $\pi$ of N1 to the circumference of the unit circle. Every later part uses Part I.

Part II, Chapters 4 to 9, is differential calculus. Chapter 4 defines the total derivative as a linear map and shows why partial derivatives are not enough. Chapter 5 proves the chain rule and the mean value inequality, and gives the Jacobian matrices of polar, cylindrical and spherical coordinates. Chapter 6 proves Schwarz's theorem on mixed partial derivatives and Taylor's formula. Chapter 7 classifies critical points by the Hessian matrix and ends with least squares and gradient descent. Chapter 8 proves the inverse and implicit function theorems from the contraction principle, and gives Newton's method in $\mathbb{R}^n$. Chapter 9 proves the method of Lagrange multipliers.

Part III, Chapters 10 and 11, is integral calculus. Chapter 10 defines the integral over a box, proves Fubini's theorem on a box, integrates over regions whose boundary has content zero, and shows how a computer finds a multiple integral. Chapter 11 proves the change of variables theorem. With it the chapter finds the volume of the ball in $\mathbb{R}^n$ and the Gaussian integral in $n$ dimensions. Part III uses Part II: the change of variables needs the inverse function theorem.

Part IV, Chapters 12 to 16, is vector calculus. Chapter 12 defines line integrals, proves the gradient theorem, and gives the winding number of a closed curve. Chapter 13 proves Green's theorem, and Chapter 14 defines surfaces, their area and the flux through them. Chapter 15 proves the theorems of Stokes and Gauss in the cases above, and states their general forms. Chapter 16 writes the four theorems as one, in the language of differential forms. It proves Stokes's theorem for cubes and states the Poincaré lemma.

## Reading paths

You can read the book in order. Chapters 1, 2, 4 and 5 are the core, and every path starts with them. The paths below add chapters for the book that you read next.

- To C1 Numerical Analysis: the core, then Sections 6.1, 6.2 and 6.4, and Sections 7.1 to 7.3, 7.6 and 7.7 on gradient descent.
- To C4 Optimization: the core, then Chapters 6 to 9.
- To N4 Ordinary Differential Equations: the core, then Chapters 3, 6 to 8 and 10 to 13.
- To N5 Complex Analysis: the core, then Chapters 3, 6, 8, 10, 12 and 13.
- To N6 Measure: the core, then Chapters 8, 10 and 11.
- To P2 Statistics: the core, then Chapters 6 to 8, 10 and 11.
- To G3 Curves and Surfaces: the core, then Chapters 3 and 6 to 14.
- To G4 Manifolds: all chapters but Chapters 7 and 9.
- A course of two semesters: Chapters 1 to 9 in the first, on differential calculus, and Chapters 10 to 16 in the second.
