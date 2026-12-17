---
title: How to use this book
---

Press a button of a calculator again and again. With the cosine button the numbers settle at 0.739085. With a button for $x \mapsto 4x(1 - x)$ they jump about forever and never repeat. Two starting values that agree to ten digits give numbers that disagree after forty presses. A dynamical system is a rule that moves a state forward in time, and this book studies what happens when the rule is applied many times. N4 Ordinary Differential Equations studied the flows of differential equations and proved the Poincaré-Bendixson theorem, which says that the bounded solutions in the plane are tame. This book goes on to maps and to flows in higher dimensions, where they need not be tame. @fig:n10-chapter-graph shows the five parts of the book, the chapters in each, and how the parts depend on each other.

::: figure fig:n10-chapter-graph {fig=n10-front-chapter-graph width=0.95}
The five parts of this book and the chapters in each. An arrow from one part to another says that the second part uses the first. An arrow that follows from a chain of other arrows is not drawn, so the parts form a chain. Part I, shaded, is the core.
:::

## Why read it

Iteration is everywhere. Newton's method iterates a map to find a root, and a population model iterates a map from one year to the next. The return map of a periodic orbit turns the flow of a differential equation into an iterated map. The planets, the weather and the heart are dynamical systems, and so are the shift of a sequence of digits and the rotation of a circle. Dynamical systems also connect parts of pure mathematics. Number theory meets dynamics in the rotation of a circle, probability meets it in the averages of an orbit, and complex analysis meets it in the Julia sets of a polynomial.

The book asks two kinds of question. The first kind is local: what do the orbits near a fixed point or a periodic orbit do, and does the picture survive when the system is changed a little? Its answers are the Hartman-Grobman theorem, the stable manifold theorem and the theory of bifurcations. The second kind is global: how complicated can the orbits of one map be? Its answers are symbolic dynamics, topological entropy and the Smale horseshoe, the milestone of the book. The horseshoe is a map of the plane that contains a copy of every sequence of two symbols. So a small region of the plane holds orbits as random as the tosses of a coin.

When you finish the book, you can:

- compute fixed points, periodic points and their stability for maps of the line, the circle and the plane, and draw cobwebs and phase portraits;
- state and use the Hartman-Grobman theorem and the stable manifold theorem for maps and flows, and prove them by the contraction mapping principle;
- decide whether a system is structurally stable in the simple cases, and find the saddle-node, flip, pitchfork, Hopf and Neimark-Sacker bifurcations of a family;
- compute the rotation number of a circle homeomorphism and decide when it is conjugate to a rotation;
- explain the period-doubling route to chaos in the logistic family, and use Sharkovskii's theorem and the Schwarzian derivative;
- code the orbits of a map by sequences of symbols, count periodic points of a subshift by powers of a matrix, and prove that the horseshoe is conjugate to the shift;
- compute topological entropy and Lyapunov exponents, and say what chaos means;
- compute time averages along orbits, prove Weyl's equidistribution theorem, and use it on the digits of $2^n$;
- recognize area-preserving maps, draw the phase portrait of the standard map and of a billiard;
- draw the Julia sets of $z^2 + c$ and the Mandelbrot set, and prove the first facts about them.

## Who this book is for

The book is for students in the third year of university who have finished N4 Ordinary Differential Equations and G1 Topology. It is also for adults who learn on their own and want the theory of dynamical systems with full proofs and many pictures. Scientists and engineers who meet chaos in models can read a shorter path through the book (see "Reading paths" below). N16 Ergodic Theory and N41 Holomorphic Dynamics start from this book. A23 Orderable Groups, C20 Mathematics of the Earth and the Sky, C23 Mathematical Biology and C24 Control Theory use it.

You need the fixed points and iterations of N1, the derivative and the inverse function theorem of N2, and the metric spaces, compactness, Cantor set and contraction mapping principle of N3. You need the linear systems, the flows, the linearization at an equilibrium, the Lyapunov functions and the Poincaré map of N4. From G1 you need product topologies and the Cantor cube, and from A2 the Jordan form, the spectral radius and the Perron-Frobenius theorem. Take the test @sec:n10-are-you-ready first. It takes about 45 minutes. Each answer names the section of N1, N2, N3, N4, G1 or A2 that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section gives definitions, theorems with full proofs, and examples. A theorem that the book states without proof says so, and names a source. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Each chapter gives algorithms with programs in the language Go. Examples are the orbits and cobwebs of a map, the continuation of a fixed point in a parameter and the rotation number of a circle map. Others draw the bifurcation diagram of the logistic family, count the periodic points of a subshift and find the escape time of a Julia set. The programs are in the folder `examples/N10` of the source of the book, with tests that check their numbers against exact values. Most figures of the book are drawn from the output of such a program.
6. Boxes with the name "In Lean". Some theorems of the book are also proved in Lean, a computer program that checks every step of a proof. The box gives the name of the theorem in Lean and its statement as Lean reads it. You can skip these boxes. F1, Chapter 12 teaches how to read them.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from research papers and classic books. Every exercise has a solution or a hint at the end of its chapter.

## How to read

Draw the picture first. Before you read a proof about a map of the line, draw its graph and the diagonal and follow an orbit by a cobweb. Before you read a proof about a map of the plane, draw a square and its image. Most proofs in this book turn such a picture into estimates.

Run the programs. A dynamical system hides its behaviour until it is iterated many times, and a computer does that faster than a pencil. Change the parameter of a family and watch the picture change. Then ask why it changed, and find the theorem that says so.

Do not trust a computed orbit too far. A computer rounds every number, and in a chaotic system a small error grows fast. Chapter 10 shows why the pictures are still right: a computed orbit stays close to a true orbit, even when it is far from the true orbit with the same start.

## Notation

The map is $f$, and $f^n$ is its $n$-th iterate, $f \circ \cdots \circ f$ with $n$ factors; it is never a power. The orbit of $x$ is $x, f(x), f^2(x), \ldots$. The set of fixed points is $\operatorname{Fix}(f)$ and the set of points of period $n$ is $\operatorname{Per}_n(f)$. The flow of an autonomous system is $\varphi_t$, as in N4. The stable and unstable subspaces of a linear map are $E^s$ and $E^u$, and the stable and unstable manifolds of a fixed point $p$ are $W^s(p)$ and $W^u(p)$. The rotation number of a circle homeomorphism is $\rho(f)$; in A2 the same letter is the spectral radius, and this book says which one it means when both appear. The Schwarzian derivative is $Sf$. The shift is $\sigma$, the space of sequences of two symbols is $\Sigma_2$ and a subshift of finite type with matrix $A$ is $\Sigma_A$. The topological entropy is $h_{\mathrm{top}}(f)$ and the Lyapunov exponent at $x$ is $\lambda(x)$. The torus is $\mathbb{T}^2$. The filled Julia set and the Julia set of $z^2 + c$ are $K_c$ and $J_c$, and the Mandelbrot set is $M$. A reference such as "N4, Theorem 9.4" points to a numbered statement in N4.

## The five parts

Part I, Chapters 1 to 3, is the core. Chapter 1 sets up maps and flows, orbits, fixed points, periodic points and conjugacy, with the doubling map, the tent map and the logistic map as examples. Chapter 2 proves the Hartman-Grobman theorem for maps and flows in any dimension. Chapter 3 proves the stable manifold theorem and meets homoclinic points. Part II, Chapters 4 and 5, asks which systems keep their picture under small changes and what happens when the picture changes: structural stability, and the bifurcations of fixed points and periodic orbits. Part III, Chapters 6 and 7, is about maps of one dimension: the rotation number of a circle homeomorphism, and the logistic family with its cascade of period doublings. Part IV, Chapters 8 to 10, is about chaos: symbolic dynamics, the Smale horseshoe, the milestone of the book, and topological entropy and Lyapunov exponents. Part V, Chapters 11 to 13, looks at three other sides of the subject: the averages of an orbit, the maps that keep area, and the Julia sets of complex polynomials.

## Reading paths

You can read the book in order. Chapters 1 to 3 are the core, and most paths start with them. The paths below add chapters for the book that you read next.

- One-dimensional dynamics: Chapters 1, 6, 7, 8 and 10.
- To the horseshoe: the core, then Chapters 4, 7, 8 and 9.
- To N16 Ergodic Theory: Chapters 1, 6, 8, 10 and 11, with their Link sections.
- To N41 Holomorphic Dynamics: Chapters 1, 7, 8 and 13.
- For scientists and engineers: Chapters 1, 2, 3, 5, 7, 10 and 12.
- A course of one semester: Chapters 1 to 3, 5 and 7 to 9.

Some sections end a chapter with the word "Link" in their heading. They connect the chapter to a book that is not a prerequisite of this one: N5 Complex Analysis, N6 Measure or T1 Number Theory. You can skip them, and no later chapter needs them.
