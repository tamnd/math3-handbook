---
title: Are you ready?
---

This test checks the skills that this book uses from A2 Advanced Linear Algebra, G4 Manifolds, G5 Algebraic Topology and C8 Classical Mechanics. It has 16 questions. Do them with a pencil. Most people need about 60 minutes. The answers are at the back of the book, in @sec:g16-answers, and each answer names the section that teaches the skill.

If you get 13 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1 and 13 are needed for Chapter 1. Questions 2 to 5, 7, 10, 12 and 15 are needed for Chapter 2, and Question 11 for Chapter 3. Questions 6 and 9 are needed for Chapters 5 and 6, and Question 8 for Chapter 8. Question 14 is needed for Chapters 10 and 11, and Question 16 for Chapters 4 and 12.

## Alternating forms

1. Let $\omega$ be the alternating form on $\mathbb{R}^4$ with $\omega(e_1, e_2) = 1$, $\omega(e_1, e_3) = 1$, $\omega(e_3, e_4) = 2$ and the value 0 on the other pairs $e_i, e_j$ with $i < j$. Find a basis $a_1, b_1, a_2, b_2$ with $\omega(a_i, b_i) = 1$ and the value 0 on all other pairs. Why has $\mathbb{R}^3$ no alternating form that is nondegenerate?

## Manifolds, flows and forms

2. Find the flow of the field $x^2 \frac{\partial}{\partial x}$ on $\mathbb{R}$. Is the field complete? Name a condition on a manifold under which each field on it is complete.
3. Let $\omega = dq \wedge dp$ on $\mathbb{R}^2$, and let $F(r, \theta) = (r \cos\theta, r \sin\theta)$. Compute $F^* \omega$. Find a $1$-form $\lambda$ with $\omega = -d\lambda$.
4. Let $Z = \frac12 \left( q \frac{\partial}{\partial q} + p \frac{\partial}{\partial p} \right)$ and $\omega = dq \wedge dp$. Compute $i_Z \omega$ and the Lie derivative $\mathcal{L}_Z \omega$. What does the flow of $Z$ do to areas?
5. Is the $1$-form $\frac{q \, dp - p \, dq}{q^2 + p^2}$ on $\mathbb{R}^2 \setminus \{0\}$ closed? Is it exact? Why is an area form on a closed surface never exact?
6. Let $f \colon \mathbb{R}^4 \to \mathbb{R}$ be the function $f(q_1, p_1, q_2, p_2) = q_1^2 + p_1^2 + 2 q_2^2 + 2 p_2^2$. Which numbers are regular values? For which $c$ is $f^{-1}(c)$ a compact manifold with at least one point, and what is its dimension? The map $S^3 \to \mathbb{C}P^1$ sends $(z_1, z_2)$ to the line through this point. What are its fibers?
7. The $2$-form $q \, dq \wedge dp$ on $\mathbb{R}^2$ is closed. Find a primitive that is 0 at each point of the line $p = 0$. Which theorem gives a primitive of each closed $2$-form on a ball?
8. Let $\theta = dz - p \, dq$ on $\mathbb{R}^3$. Compute $\theta \wedge d\theta$. Find two fields that span the planes $\ker \theta$, and compute their Lie bracket. Is there a surface that is tangent to these planes at each of its points?
9. What is the Lie algebra of the group $U(n)$? The group $U(n)$ acts on the Hermitian $n \times n$ matrices by $A \mapsto U A U^{-1}$. For $n = 2$ find the orbit and the stabilizer of the matrix with the diagonal $(1, 0)$.

## Mechanics

10. Let $H(q, p) = \pi (q^2 + p^2)$. Write Hamilton's equations and solve them. What is the period? Does the motion run clockwise, with $q$ to the right and $p$ up?
11. The Poisson bracket is $\{f, g\} = \sum \left( \frac{\partial f}{\partial q_i} \frac{\partial g}{\partial p_i} - \frac{\partial f}{\partial p_i} \frac{\partial g}{\partial q_i} \right)$. Compute $\{L_1, L_2\}$ for $L_1 = q_2 p_3 - q_3 p_2$ and $L_2 = q_3 p_1 - q_1 p_3$. What does $\{f, H\} = 0$ say about $f$ on the solutions for $H$?
12. Which of these maps keep $dq \wedge dp$? The maps are $(2q, \frac{p}{2})$, $(p, -q)$, $(2q, 2p)$, and $\left( q^2, \frac{p}{2q} \right)$ on the set $q > 0$.

## Topology

13. The loop $t \mapsto (2t, 0)$ for $0 \le t \le 1$ on the torus $T^2 = \mathbb{R}^2 / \mathbb{Z}^2$ starts at the class of $(0, 0)$. Lift it to $\mathbb{R}^2$ with the start $(0, 0)$. Is the loop contractible? What are the elements of the fundamental group of $T^2$?
14. What is the degree of the map $z \mapsto z^3$ of the circle to itself? What is the degree of the antipodal map of $S^2$? A continuous map $S^2 \to S^2$ misses a point. What is its degree?
15. Let $a$ and $b$ in $H^2(S^2 \times S^2; \mathbb{R})$ be the classes that come from the two factors. Compute $(xa + yb)^2$ for real $x$ and $y$. Is there a class $c$ in $H^2(S^4; \mathbb{R})$ with $c^2 \ne 0$?
16. What is the Euler characteristic of a closed orientable surface of genus $g$? Show that each continuous map $S^2 \to S^2$ that is homotopic to the identity has a fixed point. Why does the proof fail for $T^2$, and which map shows that the statement fails too?
