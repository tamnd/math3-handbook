---
title: Milestone check
---

This check tests the milestone of the book: Stokes's theorem for a compact oriented manifold with boundary, $\int_M d\omega = \int_{\partial M} \omega$, and its first use, the de Rham groups. The check also tests the tools that lead to the theorem. It has 15 questions in five groups, one for each part of the book and one for the milestone. Most people need about two hours with a pencil. The answers are in @sec:g4-milestone-answers, and each answer names the sections to read again.

## Manifolds and maps

1. Write $[x : y : z]$ for the points of $\mathbb{R}P^2$. Give three charts that cover $\mathbb{R}P^2$, with their domains. Find the transition map from the chart on $\{x \ne 0\}$ to the chart on $\{y \ne 0\}$, its domain and its Jacobian determinant. Why is the atlas smooth? Does the determinant keep one sign on the overlap?
2. Show that $SO(3)$ is a compact embedded submanifold of the space $M(3, \mathbb{R}) = \mathbb{R}^9$ of real $3 \times 3$ matrices. Find its dimension, its tangent space at $I$ and its tangent space at a rotation $A$. Why is $SO(3)$ open and closed in $O(3)$?
3. Use a partition of unity to show that each smooth manifold has a Riemannian metric. The same method, applied to local vector fields with no zero, fails on $S^2$. Find the step that fails, and say which theorem shows that no repair is possible.

## Fields and tensors

4. On $\mathbb{R}^2$ let $X = -y \, \partial_x + x \, \partial_y$ and $Y = \partial_x$. Find the flows of $X$ and $Y$, and compute $[X, Y]$. Do the two flows commute? Test your answer at the origin, with the flow of $Y$ for the time $1$ and the flow of $X$ for the time $\pi/2$, in both orders.
5. Show that the tangent bundle of $S^3$ is trivial. Which theorem says that $TS^2$ is not trivial? Show that the sum of $TS^2$ and a trivial line bundle is trivial, and explain why this does not contradict the theorem.
6. Let $X$ be the field of Question 4 and $Z = x \, \partial_x - y \, \partial_y$. Compute the Lie derivatives along $X$ and along $Z$ of the $1$-form $dx$, of the area form $dx \wedge dy$ and of the metric $g = dx^2 + dy^2$. Which of the two fields preserve the area? Which are Killing fields?

## Forms and integration

7. On $\mathbb{R}^2 \setminus \{0\}$ let $\omega = (x \, dy - y \, dx)/(x^2 + y^2)$. Show that $d\omega = 0$. Find the pullback of $\omega$ by the polar coordinates, and by the map $F(x, y) = (x^2 - y^2, 2xy)$. Find $\int_C \omega$ over the unit circle $C$, run counterclockwise, and conclude that $\omega$ is not exact.
8. Which of these manifolds are orientable: $\mathbb{R}P^2$, $\mathbb{R}P^3$, the open Möbius band, $T^2$ and $SO(3)$? Prove your answer for $\mathbb{R}P^2$ and $\mathbb{R}P^3$ with the antipodal map of the sphere.
9. Find $H^k(\mathbb{R}^3 \setminus \{0\})$ for each $k$. Show that $\mathbb{R}^2 \setminus \{0\}$ and $\mathbb{R}^3 \setminus \{0\}$ are not homotopy equivalent. Show that the $2$-form $(x \, dy \wedge dz + y \, dz \wedge dx + z \, dx \wedge dy)/(x^2 + y^2 + z^2)^{3/2}$ on $\mathbb{R}^3 \setminus \{0\}$ is closed and not exact.

## Integrability and symmetry

10. For a real number $a$, let $D_a = \ker(dz - a y \, dx - x \, dy)$, a field of planes on $\mathbb{R}^3$. Find a frame of $D_a$ and the bracket of its two fields. For which $a$ is $D_a$ integrable? Check your answer with $\theta \wedge d\theta$, and find the leaves when $D_a$ is integrable.
11. Let $\mathbf{n} = (1, 1, 1)/\sqrt{3}$ and $K = \hat{\mathbf{n}}$. Compute $\exp(\frac{2\pi}{3} K)$ with Rodrigues' formula, and describe the rotation that you get. Find all $B \in \mathfrak{so}(3)$ with the same exponential.
12. Let $\rho \colon S^3 \to SO(3)$, $\rho(q)(v) = q v \bar{q}$, be the double cover. Find the two unit quaternions that $\rho$ maps to the rotation of Question 11. The loop $t \mapsto \exp(tK)$, $0 \le t \le 2\pi$, is closed in $SO(3)$. Lift it to $S^3$ from $1$, and find the end point. What are the Betti numbers of $SO(3)$?

## The milestone

13. Let $\eta = z \, dx \wedge dy$ on $\mathbb{R}^3$. Find $\int_{S^2} \eta$, with the outward orientation, from the two hemispheres as graphs, and again with Stokes's theorem on the closed unit ball. Then let $T$ be the torus $\psi(u, v) = ((2 + \cos v)\cos u, (2 + \cos v)\sin u, \sin v)$ with the outward orientation. Find $\int_T \eta$ from $\psi$, and again with Stokes's theorem on the solid torus. Is the restriction of $\eta$ to $T$ exact?
14. Let $U$ and $V$ be the torus $T^2$ without the circle $\theta = 0$ and without the circle $\theta = \pi$, in the angles $(\theta, \varphi)$. Find the de Rham groups of $U$, $V$ and $U \cap V$. Write the Mayer-Vietoris sequence of this cover, find the rank of each map, and compute $H^0(T^2)$, $H^1(T^2)$ and $H^2(T^2)$. Conclude that $T^2$ and $S^2$ are not diffeomorphic, and not even homotopy equivalent.
15. Let $F \colon S^2 \to S^2$ be the map $F(z) = z^3 - 3z$ in the stereographic chart, with $F(\infty) = \infty$. Find the critical points of $F$, including the point $\infty$, and the critical values. Compute $\deg F$ from the preimages of $0$, and check it with the preimages of $1$. Is $F$ smoothly homotopic to the identity, to the antipodal map or to a constant map?

## Where to start

If you get 12 or more right, with Questions 13 to 15 among them, you have reached the milestone, and you are ready for the volumes of @sec:g4-where-next. If you missed a question, read the sections that its answer names, and do the question again. If you missed two or more questions of one group, read again the chapters of that part, with their exercises at level 2.
