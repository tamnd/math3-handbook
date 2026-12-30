---
title: How to use this book
---

A cart stands at rest at the place $-1$ on a straight rail. Its acceleration is $u(t)$, and you may choose it at each moment with $|u(t)| \le 1$. The cart must come to rest at the place 0. How fast can this be done? Push with $u = 1$ for one second and brake with $u = -1$ for one more second: the speed is $t$ and then $2 - t$, and the cart travels $1$. So two seconds are enough. Why is no control faster? Let the cart stop at the time $T$. The speed $v$ satisfies $v(t) \le t$, since $|u| \le 1$, and $v(t) \le T - t$, since $v(T) = 0$. The distance is $1 = \int_0^T v \, dt \le \int_0^T \min(t, T - t) \, dt = T^2 / 4$, so $T \ge 2$. Now let the cart start at $-1.01$. The plan made for $-1$ stops it at $-0.01$, and it misses the goal. Let $s = x + v |v| / 2$. The law $u = -\operatorname{sign} s$ for $s \ne 0$ and $u = -\operatorname{sign} v$ for $s = 0$ looks at the place $x$ and the speed $v$ at each moment. It brings the cart to rest at 0 from each start, in the least time. Which systems have such laws? How do you find the best control when no trick of this kind works, and what can no control do? This book answers these questions. @fig:c24-chapter-graph shows its twelve chapters in four parts and how they depend on each other.

::: figure fig:c24-chapter-graph {fig=c24-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles, in frames for the four parts. The shortest path to the milestone is in the shaded Chapters 1 and 9. An arrow from one chapter to another says that the second chapter uses the first. A chapter also uses the chapters from which a path of arrows reaches it. The table of reading paths below names the sections, since a chapter often uses only a few sections of an earlier one. Only the arrows that no other path of arrows gives are drawn.
:::

## Why read it

One question runs through this book: what can we make a system do, if we may push it a little at each moment? A broom on a hand, a satellite, a room with a heater, a car at the side of the road and a string on a guitar are such systems. Each of them changes by a law, and the law has a free input. Each chapter asks what the input can reach, what the output tells, and what the best input costs. Each time the text looks for a test that you can compute: a rank, an inequality between matrices, a Riccati equation, a costate, a bracket of vector fields, or the time that a wave needs.

The milestone of the book is the maximum principle of Pontryagin, with a complete proof. It says that an optimal control maximizes, at almost every moment, a function of the state and of a second variable, the costate, which solves its own differential equation. The cart above obeys it: the costate changes its sign once, and the control jumps once from $1$ to $-1$.

When you finish the book, you can:

- write a machine as a control system, linearize it, and say when a solution exists;
- decide controllability and observability by a rank, and compute the cheapest control;
- place the poles of a closed loop, and build an observer;
- prove stability with a Lyapunov function, and build a law from one;
- name a system that no continuous law can stabilize, and say why;
- solve the linear quadratic problem by a Riccati equation, by its Hamiltonian matrix and by an iteration;
- derive the Kalman filter, and combine it with the optimal gain;
- read a Nyquist plot, compute an $H^\infty$ norm, and say which errors of the model a loop survives;
- prove the maximum principle, and use it to find time-optimal controls;
- say in which sense the value function solves its equation, prove that it is the only solution, and compute it on a grid;
- decide with brackets where a car can go;
- say what a hand at the end of a string can do in a given time, and why heat is different.

## Who this book is for

The book is for students in a graduate program who have finished N10 Dynamical Systems, C4 Optimization and P4 Stochastic Processes. It is also for adults who learn on their own. You need no engineering. Each chapter explains the words of engineering that it uses. The planned volume on reinforcement learning starts from this book.

Most of the work rests on the books behind these three. From N4 Ordinary Differential Equations all four parts use the exponential of a matrix in Sections 2.2 and 2.3. They also use forced systems in Section 2.5 and equations of order $n$ in Section 2.6. They need existence, maximal solutions and the flow from Sections 3.2 to 3.4 and 3.6. Grönwall's inequality and the dependence on data come from Sections 4.1, 4.2, 4.4 and 4.5. Sections 5.2 and 5.4 give the principal matrix and the variation of constants. Chapters 2, 4, 5, 6, 8 and 11 use Lyapunov functions, the Lyapunov equation and LaSalle's principle from Sections 10.2 to 10.5. Section 4.7 uses Chetaev's theorem from Section 10.7. Chapter 12 uses the expansion in eigenfunctions of Section 8.6.

From A2 Advanced Linear Algebra, Part I uses the theorem of Cayley and Hamilton in Section 5.4 and companion matrices in Sections 7.2 and 7.5. It also uses the Jordan form and the growth of $e^{A t}$ in Sections 6.4 and 6.7. Section 3.7 and Part II use the Schur form, the spectral theorem, square roots and singular values in Sections 9.1, 9.3, 9.6 and 9.7. Chapters 2 and 6 use Sylvester's equation in Section 11.4. Chapters 2, 6 and 7 use the spectral radius and the theorem of Courant and Fischer in Sections 13.2 and 13.5.

From C4 you need the separation of convex sets, supporting hyperplanes, projection and Carathéodory's theorem in Sections 1.2, 1.4 and 1.5. Sections 2.7, 5.8 and 9.4 of this book use them. Section 9.8 uses the subgradients of Section 2.5 of C4, and Section 6.9 uses the inequality of Polyak and Łojasiewicz from Section 12.2. Chapter 7 uses conditional expectations and Gaussian vectors from P3 Probability Theory, in Sections 7.5, 9.2, 9.3, 9.6 and 9.7 there.

Chapters 1, 9 and 12 and some sections of Parts I and II use the integral of Lebesgue from N6 Measure. You need the dominated convergence theorem in Section 6.4, Fubini's theorem in Section 7.4, and Lusin's theorem in Section 4.6. Sections 8.3, 8.4 and 8.7 of N6 give $L^2$ as a Hilbert space with the projection theorem. Sections 10.4 and 10.6 give Lebesgue points and absolutely continuous functions. From N3 Real Analysis, Chapter 1 uses contractions from Section 8.1. It also uses derivatives in Banach spaces, the mean value inequality and the implicit function theorem from Sections 11.4, 11.5 and 11.7. Sections 5.7 and 9.4 use Brouwer's theorem from Section 8.7, and Chapters 9 to 11 use the theorem of Arzelà and Ascoli from Section 10.3. From N2 Multivariable Calculus you need the inverse and implicit function theorems in Sections 8.3 and 8.5, and the winding number in Section 12.6. The text recalls each of these theorems at the place where it uses it.

N10 and P4 give the wider view. N10 has the flows of nonlinear systems, and its Section 2.1 has adapted norms for linear maps. P4 has the Gaussian processes of its Chapter 9, which Chapter 7 names. The text names a few more ideas of N10 and P4 in remarks.

You do not need all of this at the start. The shortest path to the milestone, Sections 1.2, 1.3 and 9.2 to 9.4, needs N4, N6, Chapters 8 and 11 of N3 and the supporting hyperplanes of C4. Take the test @sec:c24-are-you-ready first. It takes about 60 minutes. Each answer names the section of an earlier book that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure, and a question that the chapter answers.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. The first section of a chapter is a thing that must be controlled, in numbers. Examples are a broom, two pendulums on one cart, a satellite, a walker, a car at the side of the road and a string. The other sections give the definitions, the theorems with full proofs, and examples. Each theorem is first seen on a system with one or two states that you can compute by hand. A long proof starts with its plan.
5. Programs. Each chapter has a small program in the language Go, and the numbers in the examples come from it. The programs are in the folder `examples/C24` of the source of the book, with tests that check the numbers.
6. Lean. Lean is a computer program that checks every step of a proof, and Mathlib is its library. Each chapter has one exercise in Lean, and you can skip it. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary with a table of the symbols.
10. Exercises on a ladder of steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, and many of them come from papers. Every exercise has a solution or a hint at the end of its chapter.

A theorem that the book gives without a proof has the word "stated" with it, and its source. The text says at this place that it is not proved here, and no theorem with a full proof rests on it. When the text says that a question is open, it gives the date of this statement. It treats a claim in a preprint in the same way, with its date.

## How to read

Proofs are the main content of this book. Read each proof with a pencil. Before you read a proof, look for the idea yourself for a few minutes. After you read it, close the book and write the proof again in your own words.

Ask of each theorem three questions. What is the set of the states? What is the set of the control values? Which controls are allowed: measurable, bounded, piecewise constant, or given by a law? The word "controllable" always says from where, to where and in which time. A model is not the machine, and the text says "the model predicts". Chapters 7 and 8 show what a small error of the model can do.

Compute before you read a general theorem. These examples come back in many chapters.

- The double integrator $x'' = u$, the cart of this page. A law $u = -\kappa x$ that uses only the place cannot bring it to rest, since $x'' + \kappa x = 0$ oscillates for $\kappa > 0$, and for $\kappa \le 0$ it has solutions that grow without bound.
- The scalar system $x' = a x + u$ with $a > 0$. With $|u| \le 1$ it can be brought to 0 only from $|x| < 1/a$.
- The broom on a hand near the upright rest, $\theta'' = \lambda^2 \theta - u / \ell$ with $\lambda^2 = g / \ell$ and the acceleration $u$ of the hand.
- The oscillator $x'' + x = u$. With $|u| \le 1$, each start can be brought to rest.
- The scalar filter: a hidden number $X$ with the variance 1 and a measurement $Y = X + V$ with an independent noise $V$ of the variance 1. The best guess of $X$ is $Y / 2$.
- The car $x' = u_1 \cos \theta$, $y' = u_1 \sin \theta$, $\theta' = u_2$. It cannot move sideways, and it can still park.
- The string $y_{tt} = y_{xx}$ on $[0, 1]$ with a hand at one end. The time 2 is enough to stop each motion of it.

Before you read a general theorem, check it on one of them. Run the program of the chapter after you have done a small case by hand.

## Notation

$x \in \mathbb{R}^n$ is the state, $u \in \mathbb{R}^m$ is the control, and $y \in \mathbb{R}^p$ is the output. In Chapter 12, $x$ is a point of an interval, and $y$ is the string or the temperature. $X$ is the open set of the states and $U$ the set of the control values. The derivative in time is $x'$, and the book uses no dot over a letter. A linear system is $x' = A x + B u$, $y = C x + D u$. $T$ is the final time and $h$ the step of sampling.

The sign of the feedback is fixed: $u = K x$, and the closed loop is $x' = (A + B K) x$. A scalar gain $\kappa$ has the other sign, $u = -\kappa x$, so that a positive $\kappa$ pushes back. Where a source writes $u = -K x$ the text says so once. An eigenvalue is stable if its real part is negative, and in discrete time if its modulus is less than 1. The text always says which time it means. A matrix with only stable eigenvalues in continuous time is a Hurwitz matrix.

$W_T$ and $M_T$ are the Gramians of controllability and observability. $Q$, $R$ and $S$ are the weights of a cost, and $P$ solves a Lyapunov or Riccati equation. $L$ is the gain of an observer or a filter. In Chapter 7, $W$, $V$ and $\Sigma$ are the covariances of the disturbance, of the measurement and of the error. In Chapter 9, $p$ is the costate, $p_0$ the multiplier of the cost and $\lambda$ the multiplier of the end condition, and $H = p \cdot f - p_0 \ell$. $v(t, x)$ is the value of the problem that starts at $x$ at the time $t$. $E_T$ is the endpoint map, and $[f, g] = D g \cdot f - D f \cdot g$ is the bracket of two vector fields.

Some letters have a second meaning in some chapters, and each has one meaning in each chapter. $V$ is a Lyapunov function in Chapter 5. $E$ is an energy in Chapters 5 and 12, and $E[\cdot]$ is an expectation in Chapter 7. $S$ is the sensitivity function in Chapter 8, and $P$ is the plant in Section 8.2. $\lambda$ is an eigenvalue outside Chapter 9, and $p$ is also a polynomial in Chapters 1 and 4. $L$ is the length of the interval in Chapter 12.

## The four parts

Part I, Chapters 1 to 4, is about linear systems. Chapter 1 sets up control systems with measurable controls, proves that their solutions exist and depend smoothly on the control, and decides by the test of Routh and Hurwitz when a loop is stable. Chapter 2 decides by the rank of $[B, A B, \dots, A^{n - 1} B]$ which states a control can reach, and finds the cheapest control. Chapter 3 asks what the output tells about the state, and proves that this question is dual to the one of Chapter 2. Chapter 4 places the eigenvalues of a closed loop and builds an observer.

Part II, Chapters 5 to 8, is about stability, cost and noise. Chapter 5 builds laws from Lyapunov functions, and it proves that some systems have no continuous law that holds them. Chapter 6 solves the linear quadratic problem by a Riccati equation. Chapter 7 derives the Kalman filter in discrete time and combines it with the optimal gain. Chapter 8 goes to the frequency domain, proves Nyquist's criterion, and designs loops for the worst error of the model.

Part III, Chapters 9 and 10, is about optimal control. Chapter 9 proves the milestone, finds the controls of least time for linear systems, and asks when an optimal control exists. Chapter 10 solves all problems at once by the value function. It proves that this function is the only viscosity solution of the equation of Hamilton, Jacobi and Bellman, and it computes it on a grid.

Part IV, Chapters 11 and 12, leaves the linear world. Chapter 11 decides with Lie brackets where a car can go, and it proves the theorem of Chow and Rashevskii. Chapter 12 controls a string and a rod from one end. It shows that a wave can be stopped only after some time has passed. Heat can be brought to 0 in any time, however short, but there are states that it cannot reach.

## Reading paths

You can read the book in order. The paths below are shorter. Each of them holds every section that its sections use. The first section of a chapter is a small case, and no other section uses it. The paths leave it out, but read it when you come to a new chapter.

| Path | Sections |
| --- | --- |
| The shortest path to the milestone | 1.2, 1.3 and 9.2 to 9.4 |
| A course of one semester | 1.2 to 1.6, 2.2 to 2.5, 2.8, 3.2 to 3.4, 4.2 to 4.5, 4.7, 5.2, 5.5, 5.6, 6.2 to 6.4, 6.8, 7.2 to 7.5 and 9.2 to 9.6 |
| Linear systems | 1.2 to 1.7, 2.2 to 2.8, 3.2 to 3.8, 4.2 to 4.8 and 6.2 to 6.7 |
| Nonlinear systems | 1.2, 1.3, 1.6, 2.2 to 2.6, 2.8, 4.2 to 4.4, 4.7, 5.2 to 5.8, 11.2 to 11.4, 11.7 and 11.8 |
| Noise | 1.2 to 1.6, 2.2 to 2.5, 2.8, 3.2 to 3.4, 4.2 to 4.5, 6.2, 6.4, 6.8 and 7.2 to 7.8 |
| Loops and wrong models | 1.2, 2.2 to 2.5, 2.8, 3.2 to 3.6, 4.2 to 4.5, 6.2 to 6.5, 6.7 and 8.2 to 8.8 |
| Optimal control | 1.2, 1.3, 2.2, 2.3, 6.2, 9.2 to 9.8 and 10.2 to 10.9 |
| Strings and rods | 1.2, 2.2 to 2.5, 4.2, 4.3 and 12.2 to 12.9 |

The shortest path to the milestone starts from N4, N6 and C4. Section 9.8 also compares the maximum principle with the Riccati equation of Chapter 6, and the arrow from Chapter 6 to Chapter 9 is there for it.
