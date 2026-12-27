---
title: How to use this book
---

Throw a stone with the speed 1.2 at right angles to the line to a star of mass $M$, from the distance 1, in units with $GM = 1$. The stone does not escape. Its energy is $1.2^2/2 - 1 = -0.28$, so it moves on an ellipse with the star at a focus. The ellipse has the semi-major axis 1.785714 and the eccentricity 0.44, and the stone returns after the time 14.9933. Why an ellipse, and why does the orbit close? N4 can integrate the equations of motion, and the numbers agree with the ellipse to many digits. It cannot say why. This book answers with the geometry of the equations. The laws of motion are equations on manifolds, a symmetry gives a conserved quantity, and enough conserved quantities force the motion onto a torus, where it is regular. @fig:c8-chapter-graph shows the eleven chapters of the book and how they depend on each other.

::: figure fig:c8-chapter-graph {fig=c8-front-chapter-graph width=0.95}
The eleven chapters of this book in four parts, with short titles. The boxes of each part share a color. An arrow from one chapter to another says that the second chapter uses the first. A chapter also uses every chapter from which a path of solid arrows reaches it. Past a dashed arrow, you need only what the named sections use. A dashed arrow says that only some sections are used. Chapter 9 uses Sections 8.1 to 8.3, and Chapter 10 uses Sections 9.1 to 9.4. Chapter 9 also uses Chapters 1 and 3.
:::

## Why read it

Classical mechanics is the oldest part of mathematical physics, and it is still a source of new mathematics. Newton's laws give the motion of points as differential equations. Lagrange wrote these equations in any coordinates that fit the constraints, and Hamilton wrote them with momenta in place of velocities. In the language of G4, Lagrange's equations live on the tangent bundle $TQ$ of the manifold of positions. Hamilton's equations are the flow of a Hamiltonian vector field on the cotangent bundle $T^*Q$. Each step makes more of the structure visible. A symmetry of the system gives a conserved quantity, by Noether's theorem. Conserved quantities with vanishing Poisson brackets cut the phase space into tori, by the Liouville-Arnold theorem, the milestone of this book. On each torus the motion is quasi-periodic. A small change of the system destroys some tori and keeps most of them, as the KAM theorem says. So the same canonical form explains why some motions are regular and others are not.

When you finish the book, you can:

- write Newton's equations for a system of points, prove the laws of conservation of momentum, angular momentum and energy, and solve the Kepler problem with the Runge-Lenz vector;
- set up the configuration space of a constrained system as a manifold $Q$, write its Lagrangian on $TQ$, and derive Lagrange's equations from d'Alembert's principle;
- derive the Euler-Lagrange equation, use Hamilton's principle and Maupertuis's principle, and read free motion as motion along shortest paths of a metric;
- find the normal modes and frequencies of a system near a stable equilibrium, and test parametric resonance with the Floquet trace;
- find the integral that a one-parameter symmetry gives by Noether's theorem, and compute the momentum map of a Lie group action;
- write Euler's equations of a rigid body, draw its polhodes, and prove which stationary rotations are stable;
- pass from a Lagrangian to a Hamiltonian function by the Legendre map, write Hamilton's equations as a Hamiltonian vector field, and prove Liouville's theorem and Poincaré's recurrence theorem;
- compute Poisson brackets, test whether a change of variables is canonical, and explain why symplectic integrators keep the energy error bounded;
- solve the Hamilton-Jacobi equation by separation of variables, and solve the Kepler problem a second time;
- prove the Liouville-Arnold theorem and compute the action-angle variables of the oscillator, the pendulum and the Kepler problem;
- use the averaging principle, explain small divisors, state the KAM theorem, and read the phase portraits of the kicked rotor.

## Who this book is for

The book is for students in the fourth year of university who have finished N4 Ordinary Differential Equations and G4 Manifolds. You need not have studied physics. Chapter 1 starts from Newton's equations, written as a system of N4. It is also for adults who learn on their own. You may study with friends or a class, run the programs together and compare the numbers. C14 Quantum Mechanics and C18 Continuum Mechanics and Fields start from this book, and readers of G16 Symplectic Geometry often read it first.

From N4 you need Chapters 1 to 5 and 9 to 12. These hold the flow of an autonomous system, its orbits and first integrals, smooth dependence on the initial value, and Liouville's formula. They also hold the linear systems in the plane, Floquet theory and Hill's equation. The later chapters hold linearization at an equilibrium, Lyapunov stability, Hamiltonian systems in $\mathbb{R}^{2m}$, conservative systems in the plane, periodic orbits and the Poincaré map.

From G4 you need Chapters 1 to 3, 5 and 7 to 12. These hold manifolds and regular level sets, with $SO(3)$ as an example, and the tangent and cotangent bundles. They also hold vector fields, flows and the Lie bracket, Riemannian metrics and the Lie derivative. Last come differential forms with Cartan's formula, the canonical symplectic form of a cotangent bundle, Stokes's theorem, de Rham cohomology, the Frobenius theorem and Lie groups.

The closure of this book also holds A1, A2, F1, F3, G1, N1, N2, N3 and the school volumes. From N2 you need Lagrange multipliers, conservative fields, the second derivative test, the center of mass and the moment of inertia. From A1 you need the cross product, the spectral theorem and the Rayleigh quotient. From A2 you need symplectic bases of an alternating form. N10 Dynamical Systems, G3 Curves and Surfaces and C1 Numerical Analysis are not in the closure. Many readers have met them, and Chapters 3, 7, 8 and 11 end with a link section to them. You can skip these link sections. Take the test @sec:c8-are-you-ready first. It takes about 45 minutes. Each answer names the section of N4, G4, N2, A1 or A2 that teaches the skill. @sec:c8-recall lists what the book recalls from earlier volumes.

## How a chapter goes

Each chapter has the same parts.

1. A figure and an opening question about one of the running systems, such as why a book thrown about its middle axis flips. The chapter computes an answer on that system before it states a theorem.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section gives definitions, theorems with full proofs, and worked examples. A long proof starts with its plan in numbered steps, and the proof follows the plan.
5. Programs. Each chapter has a package in the language Go, in the folder `examples/C8` of the source of the book, with tests that check it. Each chapter also has 9 or 10 figures, each drawn by a program.
6. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
7. Notes: the history of the ideas, where they go in later mathematics, and other books.
8. A summary.
9. Eighteen exercises on a ladder of four steps, and twenty in Chapter 10. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from classic papers. One exercise asks you to compute with the program of the chapter, and one asks you to write a proof in Lean. Every exercise has a solution or a hint.

A few theorems are stated without proof, because their proofs need more than this book can hold. Darboux's theorem in Chapter 8 and the KAM theorem in Chapter 11 are among them. Chapter 8 proves the linear and planar cases of Darboux's theorem. The text marks each of these theorems, says where to find its proof, and checks it on a running system.

Lean is a computer program that checks every step of a proof, and F1 teaches how to read it, from Section 1.6 on. A box with the name "In Lean" gives the Lean name of the statement above it and the statement as Lean reads it, and you can skip it. The Lean library Mathlib has the symplectic group of matrices, flows of differential equations, integral curves and Lie brackets on manifolds, Lie groups and Poincaré recurrence for maps that keep a measure. It has no Lagrangian or Hamiltonian mechanics, no Poisson bracket of functions on a symplectic manifold, no Noether theorem and no Liouville-Arnold theorem. So the Lean exercises of this book work with matrices, derivatives and integrals.

## How to read

Proofs are the main content of this book. Read each proof with a pencil. Before you read the proof of a theorem, compute what it says on one of the running systems, by hand or with the program of the chapter. After you read the proof, close the book and write it again in your own words.

The book keeps four rules.

- The same systems run through the book, and each chapter meets them before it meets a theorem. They are the pendulum $H = p^2/2 - \cos q$, the harmonic oscillator, the Kepler orbit above, the double pendulum, the free rigid body and the spherical pendulum. @sec:c8-recall describes each of them. Chapter 4 adds a chain of masses and a linear model of carbon dioxide, and Chapter 11 adds the kicked rotor.
- A computed motion or a picture comes before each abstract step. Each definition is first seen on one of the running systems, and each theorem is followed by a check on one of them.
- Every number that the text prints is computed again by a Go program, so you can compute it again.
- Each chapter has 9 or 10 figures, each drawn by a program in the folder `figs/C8`. Each figure program checks a fact that the figure shows, such as a conserved quantity, a period, an area or a frequency.

You can check some numbers of the book now. The Kepler orbit above comes as close to the star as 1 and goes as far as 2.571429. The pendulum with the amplitude $\pi/2$ has the period 7.416299, against $2\pi = 6.283185$ for the linear oscillator. The double pendulum with equal masses and lengths and $g/l = 1$ has the normal frequencies 0.765367 and 1.847759, the roots of $\nu^2 = 2 \mp \sqrt{2}$. The pendulum on its separatrix has the action $8/\pi = 2.546479$.

Run the program of a chapter after you have done a small case by hand. Then compare your numbers with those of the program. If an energy that should be constant drifts, the step is too large or the equations are wrong.

## Notation

$Q$ is the configuration manifold, of dimension $n$, with local coordinates $q = (q^1, \dots, q^n)$. $TQ$ is its tangent bundle, with velocities $v = q'$, and $T^*Q$ is its cotangent bundle, with momenta $p = (p_1, \dots, p_n)$. $L(q, v, t)$ is a Lagrangian and $H(q, p, t)$ a Hamiltonian function. $E$ is the energy, $T$ the kinetic energy and $U$ the potential energy, which N4 writes $V$. $M$ is the angular momentum vector, $A$ the Runge-Lenz vector and $m$ a mass. The Legendre map is $FL \colon TQ \to T^*Q$.

The tautological form is $\lambda = \sum p_i \, dq^i$, and the symplectic form is $\omega = -d\lambda = \sum dq^i \wedge dp_i$, as in G4, Section 8.8. The Hamiltonian vector field $X_H$ is fixed by $i_{X_H} \omega = dH$. This gives $q' = \partial H/\partial p$ and $p' = -\partial H/\partial q$, the sign of N4. The matrix $J$ has the blocks $0, I$ in the first row and $-I, 0$ in the second, as $J_m$ in A2. The Poisson bracket is
$$\{f, g\} = \sum_{i=1}^n \left( \frac{\partial f}{\partial q^i} \frac{\partial g}{\partial p_i} - \frac{\partial f}{\partial p_i} \frac{\partial g}{\partial q^i} \right).$$
So $df/dt = \{f, H\}$ along a motion, and $[X_f, X_g] = -X_{\{f, g\}}$ for the fields.

The flow of a field is $\varphi_t$, as in N4; G4 writes $\theta_t$. $R(t)$ is a rotation, $\mathbb{I}$ is the inertia tensor with the principal moments $I_1$, $I_2$, $I_3$, and $\Omega$ is the angular velocity in the body. In Chapters 10 and 11, $I = (I_1, \dots, I_n)$ are action variables, $\varphi$ are angle variables and $\nu(I)$ is the frequency vector. The bare symbol $\omega$ always means the symplectic form, so frequencies are written $\nu$. $S$ is a generating function or the Hamilton-Jacobi function. A reference such as "G4, Theorem 8.8" points to a result of G4.

## The four parts

Part I, Chapters 1 to 3, is Newtonian and Lagrangian mechanics. Chapter 1 writes Newton's equations as a system of N4, proves the laws of conservation, and solves the two-body problem and the Kepler problem, with the Runge-Lenz vector and Kepler's equation. Chapter 2 makes the positions of a constrained system a manifold $Q$, derives Lagrange's equations on $TQ$ from d'Alembert's principle, and treats turning frames and magnetic forces. Chapter 3 derives the Euler-Lagrange equation from the first variation, proves Hamilton's principle, and shows that free motion makes length stationary, as Maupertuis's principle says.

Part II, Chapters 4 to 6, is about oscillations, symmetry and rigid bodies. Chapter 4 finds the normal modes near a stable equilibrium and treats forced oscillations and parametric resonance. Chapter 5 proves Noether's theorem for Lie group actions on $Q$, builds momentum maps, and reduces a system by a cyclic coordinate. Chapter 6 puts a rigid body on $SO(3)$, proves Euler's equations, solves Euler-Poinsot motion, and treats the heavy symmetric top.

Part III, Chapters 7 to 9, is Hamiltonian mechanics. Chapter 7 passes to $T^*Q$ by the Legendre map, writes Hamilton's equations with the canonical form, and proves Liouville's theorem and Poincaré's recurrence theorem. Chapter 8 studies canonical transformations and Poisson brackets, states Darboux's theorem, and builds symplectic integrators. Chapter 9 builds generating functions, solves the Hamilton-Jacobi equation by separation of variables, and treats the Kepler problem and the problem of two fixed centers.

Part IV, Chapters 10 and 11, is about integrable systems and perturbations. Chapter 10 proves the Liouville-Arnold theorem, the milestone of the book, and builds action-angle variables for the oscillator, the pendulum and the Kepler problem. Chapter 11 treats averaging and adiabatic invariants, explains small divisors, states the KAM theorem, and studies the kicked rotor.

## Reading paths

You can read the book in order. The paths below are shorter, and each one leads to a group of later books. The program of @fig:c8-chapter-graph checks that each path holds every chapter that its chapters use.

- The core, for every reader: Chapters 1 to 3.
- The Lagrangian path: the core, then Chapters 4, 5 and 6.
- The Hamiltonian path: Chapters 1 and 2, Sections 3.1 to 3.3, Chapter 7, Sections 8.1 to 8.3 and 9.1 to 9.4, and Chapter 10. Before Section 9.3, read the definition of the action in Section 3.4 and that of the reduced action in Section 3.7.
- The path to the milestone: Chapters 1, 2, 3, 5, 7 and 8, Sections 9.1 to 9.4, and Chapter 10. Section 8.4 uses the momentum map of Chapter 5.
- The path to C14 Quantum Mechanics: the same as the path to the milestone. C14 uses the Hamiltonian function, the Poisson brackets, the momentum map of $SO(3)$ and the action variables.
- The path to C18 Continuum Mechanics and Fields: Chapters 1 to 5 and 7.
- The path to G16 Symplectic Geometry: the path to the milestone, then Chapter 6. The free rigid body of Chapter 6 is a first example of reduction by a symmetry, a subject of G16.
- A course of one semester: Chapters 1 to 5 and 7, with Sections 8.1 to 8.3.
