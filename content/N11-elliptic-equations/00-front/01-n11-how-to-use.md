---
title: How to use this book
---

Three plates of metal are heated at their edges until nothing changes. How does the temperature vary inside?

The first plate is a wall of two layers, each of thickness $1/2$. The second layer conducts heat four times better than the first. The left side has the temperature 1 and the right side the temperature 0. The temperature at the border of the layers is 0.2. Its slope is $-1.6$ in the first layer and $-0.4$ in the second. So the temperature has no derivative at the border, and no function with two derivatives solves the problem.

The second plate is a disc of radius 1, and its edge has the temperature $\cos\theta$ at the angle $\theta$. If the metal is the same everywhere and in all directions, the temperature at the distance $r$ from the center is $r\cos\theta$. Now let the metal conduct heat four times better along the radii than along the circles around the center. Then the temperature is $\sqrt{r}\,\cos\theta$. It is continuous, but its slope along the axis is $1/(2\sqrt{r})$, which is 5 at $r = 1/100$ and has no bound near the center.

The third plate is made of a million small pieces of different metals, in an order that nobody wrote down. We know only that the conductivity lies between 1 and 4 at each point. Can the temperature jump inside the plate? Is there a bound for its change over a short distance that holds for every such plate?

The answer is the theorem of De Giorgi, Nash and Moser, the milestone of this book. The temperature is always continuous inside the plate. Away from the edge, its change over a short distance $d$ is at most a constant times $d^{\gamma}$. The exponent $\gamma > 0$ depends only on the dimension and on the numbers 1 and 4. The second plate shows that $\gamma$ can be no larger than $1/2$ here. @fig:n11-chapter-graph shows the twelve chapters of the book in five parts and how they depend on each other.

::: figure fig:n11-chapter-graph {fig=n11-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles, in frames for the five parts. The shaded Chapters 1, 2, 3, 4 and 9 hold the proof of the milestone, except for one lemma of Chapter 5. An arrow from one chapter to another says that the second chapter uses the first. A chapter also uses chapters from which a path of arrows reaches it, and Chapter 8 uses all of Chapters 1 to 7. A chapter often uses only a few sections of a chapter that it uses, and the reading paths below take this into account. Only the arrows that no other path of arrows gives are drawn.
:::

## Why read it

Elliptic equations describe states of rest: the temperature of a body after a long time, the shape of a loaded plate, the potential of a charge, a soap film. In geometry they give the best metric on a surface, and in probability the chance that a random path leaves a domain through a given door.

The coefficients of such an equation describe the material. For real materials they jump from point to point, and for a nonlinear equation they depend on the solution itself, so nothing is known of them before the equation is solved. This book teaches the method that deals with both cases. First you enlarge the space of functions until a solution must exist. This is a weak solution, and it lies in a Sobolev space. Then you prove that the weak solution is better than it had to be. This second step is called regularity theory, and the largest part of the book is about it.

When you finish the book, you can:

- work with weak derivatives, and approximate, extend and restrict functions of a Sobolev space;
- use the embeddings of Sobolev, Morrey, and Rellich and Kondrachov, and say what fails at the limit exponents;
- turn a boundary value problem into a weak problem, and solve it by the theorem of Lax and Milgram or by the Fredholm alternative;
- prove that weak solutions are smooth when the data are smooth, inside a domain and up to its boundary;
- use the maximum principle for general operators, for comparison, for symmetry and for existence;
- derive the estimates of Schauder and of Calderón and Zygmund, and use them;
- find the principal eigenvalue of an operator that is not symmetric;
- prove the theorem of De Giorgi, Nash and Moser, and the theorem of Krylov and Safonov;
- solve the Dirichlet problem for the minimal surface equation, and say on which domains it fails;
- explain why the theory for one equation fails for systems, and what remains of it.

## Who this book is for

The book is for students in the first year of a graduate program who have finished N9 Partial Differential Equations. It is also for adults who learn on their own. N17 Calculus of Variations, N19 Microlocal Analysis, N20 Geometric Measure Theory, N22 Evolution Equations, C10 Numerical PDE, C18 Continuum Mechanics and Fields and G15 Complex Geometry start from it.

You do not need manifolds, the calculus of variations or singular integrals. You need these parts of earlier books.

- From N9: its path to this book. This is Chapters 1, 3 and 4, Sections 5.1, 5.2 and 5.5, Chapter 7, and Sections 8.1 to 8.3. They give mean values, the maximum principle, Green's functions, Perron's method, the energy space and the eigenvalues of a bounded open set. Section 9.7 of N9 has one more fact that Chapter 1 uses: a Lipschitz function is differentiable almost everywhere.
- From N8: Plancherel's theorem in Section 6.3, the Sobolev spaces on $\mathbb{R}^n$ in Section 8.7, and the multipliers of Section 12.5. N8's path to N9 holds them all.
- From N7: its path to N8, and through it to this book. The theorem of Lax and Milgram, weak convergence, the Fredholm alternative, Schauder's fixed point theorem and the derivative of a distribution are used most.
- From N6: the core, Chapters 1 to 6, and Chapters 7, 8, 10 and 11. They give the $L^p$ spaces, mollifiers, compact sets in $L^p$, the maximal function, Vitali's covering lemma and polar coordinates. Chapter 12 also needs the Hausdorff measure of N6, Section 13.3.
- From N3: the theorem of Arzelà and Ascoli in Section 10.3.
- From N2: the Laplacian, the matrix of second derivatives and the divergence theorem.

The closure of this book also holds A1, A2, F1, F3, G1, N1, N4 and N5, and school volumes. Take the test @sec:n11-are-you-ready first. It takes about 60 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves. Often the problem is a function that shows why the obvious estimate is false.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. An estimate is first seen on a function that you can write down. Then come the definitions, the theorems with full proofs, and more examples. A long proof starts with its plan in words. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Each chapter gives algorithms with programs in the language Go. Examples are linear finite elements, a solver for coefficients that jump, the stopping cubes of Calderón and Zygmund, and Newton's method for a soap film. The programs are in the folder `examples/N11` of the source of the book, with tests that check their numbers against exact values.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has the inequality of Sobolev on $\mathbb{R}^n$, the theorem of Lax and Milgram and the Sobolev spaces $H^s(\mathbb{R}^n)$. It has no Sobolev space on a domain and no theorem on elliptic equations, so most theorems of this book still wait for a formal proof. Each chapter has one exercise in Lean. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, many of them from the original papers. Every exercise has a solution or a hint at the end of its chapter.

A few theorems are stated without proof, because their proofs need other tools or a book of their own. The best constant in Sobolev's inequality and the theorem of Evans and Krylov on convex equations are two of them. The text marks each of them and says where to find its proof. Chapters 7, 8 and 10 end with a part that shows where the chapter meets a book outside the closure. These books are N13 Harmonic Analysis, N12 Spectral Theory and P4 Stochastic Processes. No later section of this book uses these parts.

## How to read

Proofs are the main content of this book, and most of them prove an inequality. Read each proof with a pencil, and ask three questions of each inequality.

First, does it scale? Replace $u(x)$ by $u(rx)$ and see how both sides change. An inequality on the whole space can hold for all $u$ only if both sides change by the same factor. This test takes one minute, it finds the exponents for you, and it finds most errors.

Second, on what does the constant depend? The text writes "$C$ depends only on $n$, $a_0$ and $a_1$", and this list is often the whole point of the theorem. The constant of Chapter 6 depends on how the coefficients vary, and the constant of Chapter 9 does not. That is why Chapter 9 can be used for nonlinear equations and Chapter 6 cannot be used first.

Third, what was assumed about $u$? An estimate for a function that is already smooth is called an a priori estimate. It does not say that a smooth solution exists. The text always says how existence follows from it.

A few functions come back in many chapters. Test each new theorem on them.

- The power $|x|^{-a}$ in the unit ball. Its energy is finite in $\mathbb{R}^3$ exactly for $a < 1/2$.
- The function $\log\log(e/|x|)$ in the unit disc. Its energy is finite, and it has no bound.
- The function $xy\log|x|$, with $|x| = r$ the distance to 0 in the plane. Its Laplacian is $4xy/r^2$, which is bounded, and its second derivative $u_{xy}$ is not.
- The solution $\sqrt{r}\,\cos\theta$ of the second plate, and its relatives with other exponents.
- The field $x/|x|$ on $\mathbb{R}^n$ without 0. In Chapter 12 it solves an elliptic system, and it is not continuous at 0.

## Notation

$U$ is an open set of $\mathbb{R}^n$, $\partial U$ is its boundary, and $\nu$ is the outward unit normal. Each statement says whether $U$ is bounded. $U' \Subset U$ says that the closure of $U'$ is compact and lies in $U$. $B_r(x)$ is the open ball of radius $r$ with center $x$, and $B_r$ is the ball with center 0. $\omega_n$ is the volume of the unit ball, and $dS$ is the measure of area on a surface. The mean of $u$ over $B_r(x)$ is $u_{x,r}$.

$\nabla u$, $\partial_i u$ and $\partial^\alpha u$ are weak derivatives, and $D^2 u$ is the matrix of the second derivatives. $W^{k,p}(U)$ is the Sobolev space of the functions in $L^p(U)$ whose weak derivatives up to the order $k$ are in $L^p(U)$, and $H^k(U) = W^{k,2}(U)$. $W_0^{k,p}(U)$ is the closure of the test functions in it. $H_0^1(U)$ is the energy space $V(U)$ of N9, Section 7.5, and $H^{-1}(U)$ is its dual space. $C^{k,\gamma}(\bar{U})$ is the space of the functions with $k$ derivatives that are Hölder continuous with the exponent $\gamma$. For $p < n$ the Sobolev exponent is $p^* = np/(n - p)$, and $p'$ is the conjugate exponent of $p$.

The signs are those of N9. $\Delta$ is the sum of the second derivatives, and $\Phi$ is the fundamental solution with $-\Delta\Phi = \delta$. The operator of this book is written in one of two forms,
$$ Lu = -\operatorname{div}(A\nabla u) + b \cdot \nabla u + cu \qquad\text{or}\qquad Lu = -\sum_{i,j} a_{ij}\,\partial_{ij}u + b \cdot \nabla u + cu , $$
so $L = -\Delta$ is the model, and its eigenvalues are positive. The first form is called the divergence form, and the second the nondivergence form. The constants of ellipticity are $a_0$ and $a_1$ with $0 < a_0 \le a_1$: at each point $A\xi \cdot \xi \ge a_0|\xi|^2$ and $|A\xi| \le a_1|\xi|$ for all $\xi \in \mathbb{R}^n$. Many books write $\lambda$ and $\Lambda$ for them. Here $\lambda$ is an eigenvalue. The letter $C$ is a constant that can change from line to line.

The Fourier transform is that of N8, with $e^{-2\pi i x \cdot \xi}$ in the integral. A reference such as "N9, Section 7.5" points to a section of N9.

## The five parts

Part I, Chapters 1 and 2, builds the spaces. Chapter 1 defines weak derivatives and the Sobolev spaces on an open set, and gives their functions boundary values. Chapter 2 proves the inequalities of Sobolev, Morrey, Poincaré and Trudinger, and the theorem of Rellich and Kondrachov on compactness. Part II, Chapters 3 and 4, is the theory in $L^2$. Chapter 3 finds weak solutions, and computes them by finite elements. Chapter 4 proves that they have two more derivatives than the data, inside the domain and up to a smooth boundary, and shows what a corner does.

Part III, Chapters 5 to 8, is about equations with good coefficients. Chapter 5 has the maximum principles and the method of moving planes. Chapter 6 proves Schauder's estimates in Hölder spaces, and Chapter 7 the estimates of Calderón and Zygmund in $L^p$. Chapter 8 uses all of this for eigenvalue problems, also for nonlinear ones.

Part IV, Chapters 9 and 10, takes away every condition on the coefficients but their bounds. Chapter 9 proves the milestone for equations in divergence form, and answers a question that Hilbert asked in 1900. Chapter 10 proves the theorem of Krylov and Safonov, which does the same for the nondivergence form. Part V, Chapters 11 and 12, goes on to nonlinear equations and systems. Chapter 11 solves the minimal surface equation over a convex domain by the method of Leray and Schauder. Chapter 12 shows with De Giorgi's example that the milestone is false for systems, and proves that a solution is still regular outside a small set.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that its proofs use, and the program of @fig:n11-chapter-graph checks this section by section.

- The milestone: Sections 1.1 to 1.6, 2.1 to 2.6, 3.1, 3.2 and 4.3. Take two statements with their proofs from later sections: @prop:ewk-dual in Section 3.3 and @lem:emx-volume in Section 5.4. Then read Sections 9.1 to 9.3.
- The path to N17 Calculus of Variations: Chapters 1 to 6, Sections 7.1 to 7.3, 7.7 and 7.8, and Chapters 9, 11 and 12.
- The path to N22 Evolution Equations: Chapters 1 to 5, and Sections 6.1 to 6.7, 7.1 to 7.6 and 8.1 to 8.4.
- The path to C10 Numerical PDE: Chapters 1 to 4, and Sections 5.1 to 5.5, 5.8 and 5.9.
- The path to C18 Continuum Mechanics and Fields is also the path to G15 Complex Geometry. Read Chapters 1 to 6, and Sections 7.1 to 7.3, 7.7, 8.1 to 8.6 and 9.1 to 9.6. Then read Chapter 11 and Sections 12.1 to 12.3.
- A course of one semester: Chapters 1 to 3, and Sections 4.1 to 4.6, 5.1 to 5.5, 6.1 to 6.7 and 9.1 to 9.3. The rest of Chapter 9 can serve as a project.
