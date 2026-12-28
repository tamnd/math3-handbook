---
title: Symplectic capacities and the Hofer metric
---

Chapter 10 proved that a ball fits into a cylinder only if its radius is at most the radius of the cylinder. This chapter turns that theorem into a way to measure. A symplectic capacity gives a size to each subset of $\mathbb{R}^{2n}$, and symplectic maps cannot make this size larger. With such sizes we can prove things about maps that are not smooth, and about orbits that we cannot compute.

@fig:hofr-limit shows the first application. The maps $(q, p) \mapsto (q + \frac1k\sin kp, p)$ keep the area, and they converge uniformly to the identity. Their derivatives do not converge. So a uniform limit carries no information about derivatives, and we cannot see from a formula whether a uniform limit of symplectic maps is symplectic.

::: figure fig:hofr-limit {fig=g16-hofr-limit width=0.95}
The shear $\varphi_k(q, p) = (q + \frac1k\sin kp, p)$ for $k = 12$. (a) The images of eleven vertical lines. Each image stays at a distance of at most $\frac1{12}$ from its line. (b) The entry $\cos kp$ of the derivative of $\varphi_k$, for $k = 4$, dashed, and for $k = 12$, solid. It takes the values $1$ and $-1$ for every $k$.
:::

Three questions guide us. Which sizes do all symplectic maps keep, and how different can two of them be? Is the uniform limit of symplectic diffeomorphisms symplectic, if it is a diffeomorphism? And how much energy does a Hamiltonian flow need to move a set off itself? The chapter answers each of them, and then shows two places where the answers are not complete.

## The way through the chapter

@sec:hofr-opening says what a size for symplectic maps must do, and why the volume is not enough. @sec:hofr-capacities defines capacities, finds the smallest and the largest one, and computes all of them on ellipsoids. @sec:hofr-hofer-zehnder defines the capacity of Hofer and Zehnder by closed orbits, with the theorem of Chapter 10 as the upper bound. @sec:hofr-orbits uses it to find closed orbits on many levels of a function, and proves Weinstein's conjecture for hypersurfaces of contact type in $\mathbb{R}^{2n}$.

@sec:hofr-rigidity proves the theorem of Eliashberg and Gromov: a diffeomorphism that is a uniform limit of symplectic diffeomorphisms is symplectic. @sec:hofr-norm defines the length of a Hamiltonian path and the norm of Hofer. @sec:hofr-energy proves that it moves no ball cheaply, and so it is a norm. This is the longest proof of the chapter.

@sec:hofr-staircase states which ball is the smallest that holds a given ellipsoid of $\mathbb{R}^4$. The answer is an infinite staircase, and the section computes its first steps. @sec:hofr-viterbo states the conjecture of Viterbo on convex bodies and its counterexample.

If you want only the main line, read @sec:hofr-capacities, @sec:hofr-hofer-zehnder, @sec:hofr-rigidity, @sec:hofr-norm and @sec:hofr-energy. The last two sections use no proofs of the others, only the definitions.

## Goals

After this chapter you can:

- define a symplectic capacity, and compute every capacity of an ellipsoid and of a polydisc;
- prove that the Gromov width and the cylindrical capacity are the smallest and the largest capacity;
- show that a function with compact support has a fast closed orbit if its maximum is larger than the capacity of its support;
- find closed orbits on a dense set of levels near a compact regular level;
- prove that a diffeomorphism which is a uniform limit of symplectic maps is symplectic;
- compute bounds for the Hofer norm and for the energy that moves a set off itself;
- decide for an ellipsoid of $\mathbb{R}^4$ which bound for its smallest ball is known.

## Prerequisites

From Chapter 1 we use the theorem on linear maps that keep the width of ellipsoids (@cor:slin-width-rigidity) and the normal form of Williamson (@thm:slin-williamson). From Chapter 2 we use Darboux charts (@thm:darb-darboux). From Chapter 3 we use flows of Hamiltonians and the rules for their products (@prop:hflw-group-rules). From Chapter 8 we use hypersurfaces of contact type (@prop:cntc-contact-type). From Chapter 10 we use the non-squeezing theorem (@thm:nsqz-gromov) and the theorem on closed orbits (@thm:nsqz-periodic).

From other volumes we use bump functions (@prop:pou-cutoff, @lem:pou-step), the theorem of Weierstrass on polynomials (@thm:weierstrass-approximation) and the metrization theorem of Urysohn (@thm:metz-urysohn).

The signs are those of the volume. We write $z = q + ip$ and $\omega_0 = \sum_j dq_j \wedge dp_j$. The field of a function $H$ is given by $i_{X_H}\omega = dH$, so in $\mathbb{R}^{2n}$ we have $q' = \partial H/\partial p$, $p' = -\partial H/\partial q$ and $X_H = -i\nabla H$. The flow of $\pi|z|^2$ is $e^{-2\pi it}z$. Balls $B^{2n}(r)$ and cylinders $Z(R) = \{ q_1^2 + p_1^2 < R^2 \}$ are open, and the ellipsoid $E(a_1, \dots, a_n)$ is the open set of @eq:slin-ellipsoid.
