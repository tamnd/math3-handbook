---
title: How to use this book
---

The function $\frac1z$ has one bad point in the plane. You want a function of two complex variables with one bad point, at the origin of $\mathbb{C}^2$. Try $\frac{1}{zw}$. It is bad on the two lines $z = 0$ and $w = 0$. Try $\frac{1}{z^2 + w^2}$. It is bad on the lines $w = iz$ and $w = -iz$. The function $\frac{1}{\lvert z \rvert^2 + \lvert w \rvert^2}$ has only one bad point, but it is not holomorphic. Each formula fails, and this is no lack of ideas. In 1906 Friedrich Hartogs proved that no such function exists. If $f$ is holomorphic near the origin of $\mathbb{C}^2$ except at the origin, then $f$ extends to the origin.

So the domain can force a function to live on a larger set than the one it was made for. A holomorphic function on the shell $1 < \lvert z \rvert^2 + \lvert w \rvert^2 < 4$ always extends to the full ball of radius 2. A function on this ball need not extend further. For example, $\frac{1}{2 - z}$ has no extension over the boundary point $(2, 0)$. This gives the main question of the book. Which domains of $\mathbb{C}^n$ have a holomorphic function that cannot be extended over any part of the boundary?

In 1910 Eugenio Levi found a test at the boundary. If the boundary is smooth, take a function $\rho$ that is negative inside and 0 at the boundary. The test asks for the sign of a matrix of second derivatives of $\rho$. Each domain with a function as in the main question passes the test. Is the test enough? To answer, you must build one holomorphic function on the whole domain from facts about single boundary points. This is the Levi problem. Oka solved it for two variables in 1942, and the general case was solved about ten years later.

This book solves the problem with one equation. First write down a smooth function with the wanted property. It is not holomorphic, and the form $f = \bar\partial v$ measures its error. Now solve $\bar\partial u = f$ with a small $u$, and take $v - u$. In 1965 Lars Hörmander proved a bound for this equation in integrals with a weight. For one variable the bound says that some solution has
$$ \int \lvert u \rvert^2 e^{-\varphi} \le \int \frac{\lvert f \rvert^2}{\varphi_{z \bar z}} \, e^{-\varphi} , \qquad \varphi_{z \bar z} = \frac{\partial^2 \varphi}{\partial z \, \partial \bar z} > 0 . $$
Test it on the plane with $f = 1$ and $\varphi = \lvert z \rvert^2$. The solution $u = \bar z$ has $\int \lvert z \rvert^2 e^{-\lvert z \rvert^2} = \pi$, and the right side is $\int e^{-\lvert z \rvert^2} = \pi$ too. So here the bound is sharp. You choose the weight, and a good weight makes $u$ vanish where you want it to vanish.

The theorem of Hörmander, with the solution of the Levi problem, is the milestone of the book. @fig:n15-chapter-graph shows the way to it and what follows.

::: figure fig:n15-chapter-graph {fig=n15-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles, in frames for the four parts. The shaded Chapters 1 to 6 lead to the milestone. An arrow from one chapter to another says that the second chapter uses the first. A chapter can also use chapters from which a path of arrows reaches it. Only the arrows that no other path of arrows gives are drawn. Often only a few sections of the earlier chapter are needed. For example, Chapter 12 needs Chapters 6 to 9 only for its Sections 12.7 and 12.8.
:::

## Why read it

A complex manifold looks near each point like a piece of $\mathbb{C}^n$. So the functions of this book are the local functions of complex geometry. The sheaves of Part III were first studied for them, and algebraic geometry took over the language.

The method is useful for other questions too. The same estimate gives the best constant in an extension theorem, and this constant proves a conjecture on plane domains from 1972. It also shows that the worst points of a singular weight are the common zeros of holomorphic functions. An exercise derives from the extension theorem a fact on integrals of log-concave functions.

There is also a warning for the theory of differential equations. The sphere in $\mathbb{C}^2$ carries a linear equation of order one with smooth coefficients. For some smooth right sides it has no solution near a given point. Chapter 11 proves this for the sphere without one point, in coordinates that move this point to infinity.

When you finish the book, you can:

- write a holomorphic function on a polydisc as an integral over a torus, and read its power series from the integral;
- extend a function over a compact hole, and say why it has no isolated singularity;
- prove that the ball and the product of two discs are not the same domain up to a holomorphic change of variables;
- decide if a domain has a function that stops at its boundary, by hulls, by a logarithmic picture or by second derivatives;
- solve $\bar\partial u = f$ with a weight, and choose the weight for the purpose;
- solve the Levi problem in one page from this theorem;
- compute the Weierstrass polynomial of a function near a zero, and factor it;
- describe the zeros of several functions near a point as a branched cover of a polydisc, and prove Chow's theorem;
- prove that near each point finitely many relations generate all relations between holomorphic functions;
- use Theorems A and B of Cartan to extend, to divide and to glue on a Stein manifold;
- compute a Bergman kernel, and say how it grows at the boundary;
- extend a function from a hyperplane with the best constant, and derive the conjecture of Suita and the theorem of Siu.

## Who this book is for

The book is for graduate students, and for adults who learn on their own. You know complex analysis in one variable, Hilbert spaces, and differential forms. You have not yet seen a function of two complex variables that behaves in a new way.

You need these parts of earlier books.

- From N5 Complex Analysis: Section 1.6 on the derivatives $\frac{\partial}{\partial z}$ and $\frac{\partial}{\partial \bar z}$, Section 3.5 on Green's formula, and Chapter 4 on Cauchy's formula and its consequences. Also Sections 5.1 and 5.3 on Laurent series and singularities, and Chapter 7 on the argument principle. From later chapters you need Sections 8.1 to 8.6 on harmonic functions, 9.5 on the lemma of Schwarz and 10.2 on Montel's theorem. Single proofs or examples use Sections 10.4 on Riemann's mapping theorem, 11.1 on infinite products, 12.2 on continuation along paths and 12.5 on the beta integral.
- From N7 Functional Analysis: Sections 2.3 to 2.5 on projections, the theorem of Riesz and orthonormal bases, and 4.6 on separation of convex sets. Also Sections 5.5 on closed operators, 7.2, 7.3 and 7.5 on weak limits, and 12.3 to 12.7 on Fréchet spaces and distributions.
- From G4 Smooth Manifolds: Sections 2.3 on derivations, 3.4 on submanifolds, and 4.1 to 4.4 on cutoff functions, partitions of unity and Sard's theorem. Also Sections 8.4, 8.6 and 9.5 on differential forms and Stokes's theorem, and 10.2 on the homotopy formula. For forms on $\mathbb{R}^n$ see N2, Sections 16.3 to 16.5.
- From A7 Commutative Algebra: Sections 1.7 and 7.4 on dimension, 2.8 and 8.7 on local rings, 4.3 on minimal primes and 5.2 to 5.4 on integral extensions. Also Sections 9.6 on the dimension theorem, and 11.2, 11.3 and 11.6 on regular local rings.
- From A10 Homological Algebra: Sections 1.3 on the five lemma, 2.7 on filtered colimits, and 5.2 and 5.6 on Tor and the Koszul complex. Also Sections 4.4 to 4.8 on derived limits and the cohomology of sheaves, and 10.7 on open covers. The definitions of sheaves and stalks are in F6, Sections 12.3 to 12.7.

Only Chapters 7 to 10 and Sections 12.7 and 12.8 need A7 and A10. If you want the milestone, Bergman kernels or the extension theorem of Chapter 12, you can start without them.

The closure of this book also holds N2, N3 and N6, and some books on algebra and topology below A7, A10 and G4. The integrals are those of Lebesgue, and N6 has the theorems on limits and on the order of integration. Take the test @sec:n15-are-you-ready first. It takes about 75 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a question that the chapter answers, for two variables where possible.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. They have the definitions, the theorems with full proofs, and worked examples with numbers. A new phenomenon comes first for $n = 2$ in the coordinates $(z, w)$, often with a picture in the plane of $(\lvert z \rvert, \lvert w \rvert)$. A long proof starts with its plan in words. A box with the name "Pitfall" names an error that is easy to make.
5. Programs. They compute the numbers of the examples, such as the coefficients of a Weierstrass polynomial or the values of a kernel. They are written in the language Go, in the folder `examples/N15` of the source of the book, with tests that check the numbers of the text.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has Cauchy's formula in one variable, integrals over a torus, adjoints of closed operators, and the preparation theorem for formal power series. We found no pseudoconvex domain in it, no theorem of Hartogs and no Bergman kernel. So most theorems of this book still wait for a proof in Mathlib. Each chapter has one exercise in Lean. A box with the name "In Lean" gives a statement as Lean reads it, and you can skip it. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, many of them from the original papers. Every exercise has a solution or a hint at the end of its chapter.

The book states some theorems without proof, because their proofs need tools that it does not have. Four sections are mostly about such theorems, at the ends of Chapters 6, 8, 9 and 10. Two examples are Grauert's theorem on proper maps and Remmert's theorem on images of analytic sets. The text marks each of them with the word "stated" and names its source. No result with a full proof rests on a stated theorem.

When the text says that a question is open, it gives a date. A preprint that no referee has read is named with its date, and no proof of the book uses it.

## How to read

A formula with $n$ variables and forms of type $(p, q)$ can hide a simple fact. Ask three questions.

1. What does the statement say for $n = 1$, and what is new for $n = 2$? For one variable the equation $\bar\partial u = f$ has a solution for each smooth $f$. For two variables $f$ has two parts, and they must fit together.
2. Which domain is it about? Test each theorem on one domain for which the answer is yes and on one for which it is no.
3. What is the weight, and where is it large? The integral of $\lvert u \rvert^2 e^{-\varphi}$ is finite, so $u$ must be small where $\varphi$ tends to $-\infty$. Almost every construction of the book is a choice of $\varphi$.

Some domains come back in many chapters. Keep them in mind.

- The unit ball $\lvert z \rvert^2 + \lvert w \rvert^2 < 1$, whose boundary bends everywhere.
- The bidisc $\lvert z \rvert < 1$, $\lvert w \rvert < 1$. Its boundary contains discs, and no holomorphic change of variables maps it onto the ball.
- The Hartogs figure, the part of the bidisc with $\lvert z \rvert < \frac12$ or $\lvert w \rvert > \frac12$. Each holomorphic function on it extends to the bidisc.
- The Hartogs triangle $\lvert z \rvert < \lvert w \rvert < 1$. Some function stops at its boundary, but each function that is holomorphic near its closure extends to the bidisc.
- A shell between two balls, and the space $\mathbb{C}^2$ without the origin. Their holes close themselves.
- The ellipsoid $\lvert z \rvert^2 + \lvert w \rvert^4 < 1$, whose boundary passes Levi's test but is flat in one direction at some points.
- A tube, which is the set of all $z \in \mathbb{C}^n$ whose real part lies in a given domain of $\mathbb{R}^n$.

## Notation

The number of complex variables is $n$. A point is $z = (z_1, \ldots, z_n)$, and $z'$ is the point $(z_1, \ldots, z_{n-1})$. For $n = 2$ the coordinates are $z$ and $w$. The norm $\lvert z \rvert$ is the Euclidean one, and $\langle z, w \rangle = \sum z_j \bar w_j$. The letters $\Omega$ and $D$ stand for an open set of $\mathbb{C}^n$ and of $\mathbb{C}$. A domain is an open set that is connected and not empty.

The unit disc is $\Delta$, the unit polydisc is $\Delta^n$, and the unit ball is $B_n$. The polydisc $P(a, r)$ has the center $a$ and the radii $r = (r_1, \ldots, r_n)$. Its torus $\mathbb{T}(a, r)$ is the set of all $z$ with $\lvert z_j - a_j \rvert = r_j$ for each $j$. This torus has the real dimension $n$, and the boundary of the polydisc has the dimension $2n - 1$.

We write $\partial_j$ and $\bar\partial_j$ for the derivatives in $z_j$ and in $\bar z_j$. For a real function $\varphi$ the number $\varphi_{j \bar k}$ is $\partial_j \bar\partial_k \varphi$. A weight is a real function $\varphi$ or $\psi$, and the density is always $e^{-\varphi}$. Other books write $e^{-2\varphi}$, and then some constants change by a factor 2. A defining function $\rho$ of a boundary is negative on the inside.

The ring of holomorphic functions on $\Omega$ is $\mathcal{O}(\Omega)$. The ring of germs at the origin is $\mathcal{O}_n$, and the sheaf on a space $X$ is $\mathcal{O}_X$. The Bergman kernel of $\Omega$ is $K_\Omega(z, w)$, always with its arguments. The letter $K$ with nothing after it is a compact set. The logarithm $\log$ is the natural one, and "smooth" means that all derivatives exist. A reference such as "N5, Section 4.3" points to a section of N5.

## The four parts

Part I, Chapters 1 to 3, is on extension. Chapter 1 carries Cauchy's formula to $n$ variables and shows what stays the same. Its last section proves that the ball and the bidisc are different. In Chapter 2 holes close themselves, and the reason is an equation with compact support. Chapter 3 describes the domains with a function that stops at the boundary, by hulls of compact sets.

Part II, Chapters 4 to 6, is on the $\bar\partial$-equation. Chapter 4 replaces hulls by real functions with a property like convexity, and it finds Levi's test at the boundary. Chapter 5 proves the bound of Hörmander for all these domains. Chapter 6 uses this bound. It solves the Levi problem, approximates functions on compact sets, and builds functions with given poles or given zeros.

Part III, Chapters 7 to 10, looks at one point first and then at the whole space. Chapter 7 replaces a function near a zero by a polynomial in one variable. Chapter 8 uses this to describe the common zeros of several functions. Chapter 9 proves the theorem of Oka on relations. In Chapter 10 these local facts and the $\bar\partial$-equation give Theorems A and B of Cartan on Stein manifolds.

Part IV, Chapters 11 and 12, goes back to integrals. In Chapter 11 the space of all holomorphic functions with a finite integral of $\lvert f \rvert^2$ has a kernel, and the kernel knows the boundary. The chapter also studies functions that live on the boundary only. Chapter 12 extends a function from a hyperplane with the best constant. From this one theorem it derives facts on plane domains, on singular weights and on kernels that depend on a parameter.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that the definitions and proofs of its sections use, and the program of @fig:n15-chapter-graph checks this section by section. Some sections also name a result from outside the path to compare with it. No proof needs it. The first section of each chapter is its opening question, and it is short, so read it as well.

- The milestone: Sections 1.2 to 1.7, 2.4, 2.8, 3.2 to 3.5, 4.2 and 4.4 to 4.7. Then read Sections 5.2, 5.4 to 5.7, 5.9, 6.2 and 6.3.
- Extension without estimates: Sections 1.2 to 1.8, 2.2 to 2.7, 2.9, 4.2 and 4.3.
- The Levi problem and Cousin's problems: Sections 1.2 to 1.7, 2.2, 2.4, 2.8, 2.9, 3.2 to 3.6, 3.8, 4.2 and 4.4 to 4.8. Then read Sections 5.2, 5.4 to 5.7, 5.9 and 6.2 to 6.7.
- Analytic sets and Chow's theorem: Sections 1.2 to 1.6, 2.2, 2.7, 7.2 to 7.8 and 8.2 to 8.8.
- Theorems A and B: Sections 1.2 to 1.7, 2.2 to 2.4, 2.7, 2.8 and 3.2 to 3.5. Go on with Sections 4.2, 4.4 to 4.6, 5.2 and 5.4 to 5.9. Then read Sections 7.2 to 7.8, 8.2, 8.4 to 8.6, 9.2 to 9.6 and 10.2 to 10.8.
- Bergman kernels: Sections 1.2 to 1.7, 2.2 to 2.4, 2.8, 3.2 to 3.5, 4.2 and 4.4 to 4.7. Then read Sections 5.2, 5.4 to 5.7, 5.9 and 11.2 to 11.5.
- Functions on the boundary: Sections 1.2 to 1.7, 2.4, 2.5, 3.2 to 3.5, 4.2, 4.4, 4.5, 4.7 and 11.6 to 11.9.
- The extension theorem, Suita's conjecture and moving kernels: Sections 1.2 to 1.7, 2.2 to 2.4, 2.8 and 3.2 to 3.5. Go on with Sections 4.2 and 4.4 to 4.7. Then read Sections 5.2, 5.4 to 5.7, 5.9, 11.2, 11.3, 12.2 to 12.6 and 12.9.
- Singular weights, with Siu's theorem and multiplier ideals: Sections 1.2 to 1.7, 2.2, 2.4, 2.8, 2.9 and 3.2 to 3.5. Go on with Sections 4.2 and 4.4 to 4.6. Then read Sections 5.2, 5.4 to 5.7, 5.9, 6.6, 7.2 to 7.6, 8.2 and 9.2 to 9.4. The last part is Sections 11.2, 12.2 to 12.5, 12.7 and 12.8.
- A course of one semester: Sections 1.2 to 1.8, 2.2 to 2.6, 2.8, 2.9, 3.2 to 3.6, 3.8 and 4.2 to 4.7. Then read Sections 5.2, 5.4 to 5.7, 5.9, 6.2, 6.3, 6.5, 6.6, 7.2 to 7.5 and 11.2 to 11.4.
