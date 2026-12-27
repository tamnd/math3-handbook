---
title: Gromov's non-squeezing theorem
---

A cloud of dust in a phase space moves with the flow of a mechanical system. The cloud changes its shape and keeps its volume. In a phase space of four or more dimensions this looks like a weak restriction, because a set of a given volume can become long in one direction and thin in others. @fig:nsqz-needle compares two linear maps of a ball. The first keeps the volume, and it puts the ball into a thin cylinder. The second also keeps the symplectic form, and it does not.

::: figure fig:nsqz-needle {fig=g16-nsqz-needle width=0.95}
The unit ball of $\mathbb{R}^4$, blue, and the cylinder $\{ |z_1| < \frac25 \}$, gray. (a) The plane of $(q_1, q_2)$ before a map. (b) The same plane after the map $(z_1, z_2) \mapsto (\frac25z_1, \frac52z_2)$, which keeps the volume. The image lies in the cylinder. (c) The plane of $(q_1, p_1)$ after the map $q_1 \mapsto \frac25q_1$, $p_1 \mapsto \frac52p_1$, which keeps $\omega_0$. The shadow of the image is long and leaves the disc.
:::

In 1985 Gromov proved that no symplectic map can do what the first map does, linear or not. A ball fits into a cylinder over a disc of the plane $(q_1, p_1)$ only if its radius is at most the radius of the disc. This was a turning point of the subject. Before it nobody knew if symplectic maps have a geometry of their own, or if they are only maps that keep the volume with some more equations.

This chapter has a complete proof, and it is the longest proof of the volume. It does not use holomorphic curves. It looks for a closed orbit of a function in the cylinder, and finds it as a critical point of the action on a space of loops.

Three questions guide us. Which number stays the same under symplectic maps and is finite for a cylinder of infinite volume? How can we prove that a function has a closed orbit, when we know only its maximum and the region where it lives? And what is still possible, if we give up one of the hypotheses? The chapter answers each of them.

## The way through the chapter

@sec:nsqz-opening tries to squeeze a ball by flows and says what a proof must do. @sec:nsqz-theorem states the theorem, with its first consequences and two ways around it. @sec:nsqz-curves gives Gromov's argument in one page. It rests on a theorem on holomorphic spheres that Chapter 9 states without a full proof.

Then the complete proof begins. @sec:nsqz-periodic-orbits replaces the sphere by a closed orbit. @sec:nsqz-loops turns the orbit into a critical point of a function on finite Fourier sums. @sec:nsqz-extension changes the Hamiltonian far away, so that this function gets the shape of a saddle, and collects all constants of the proof in one list. @sec:nsqz-linking finds the critical point by a topological argument, and @sec:nsqz-limit lets the number of Fourier terms go to infinity.

@sec:nsqz-packing states what is known about several balls in one ball, and about a ball that moves through a hole.

If you want only the main line, read the first two sections and then @sec:nsqz-periodic-orbits to @sec:nsqz-limit. @sec:nsqz-curves and @sec:nsqz-packing are not used in the proof.

## Goals

After this chapter you can:

- state the non-squeezing theorem, and say which maps it forbids and which it allows;
- derive it from a theorem on closed orbits, with a function that rises slowly on a ball;
- write the action of a loop in Fourier coefficients, and compute its gradient;
- explain a linking argument, and use the degree of a map to prove that two moving sets meet;
- pass from approximate orbits to an orbit, with bounds that do not depend on the dimension;
- decide for given radii whether the volume bound or the two ball bound forbids a packing.

## Prerequisites

From Chapter 1 we use the linear theorem (@thm:slin-nonsqueezing), from Chapter 2 the symplectomorphism that moves one point to another (@thm:darb-transitive), and from Chapter 3 the rule that a symplectomorphism carries orbits to orbits (@eq:hflw-transport). Only @sec:nsqz-curves uses Chapter 9 (@thm:jhol-spheres-exist, @thm:jhol-monotonicity).

From other volumes we use a smooth step (@lem:pou-step), global solutions and smooth dependence for differential equations (@prop:exu-linear-growth, @cor:dep-ck), the degree of a map of spheres (@thm:cell-degree-properties), the theorem of Arzelà and Ascoli (@thm:asc-arzela-ascoli) and the density of trigonometric sums (@cor:sw-trigonometric).

The signs are those of the volume. We write $z = q + ip$, $\omega_0 = \sum_j dq_j \wedge dp_j$ and $\lambda = \sum_j p_j \, dq_j$. The field of $H$ is $X_H = -i\nabla H$. So the flow of $\pi|z|^2$ is $e^{-2\pi it}z$, and it runs clockwise in each plane $(q_j, p_j)$. Balls and cylinders are open.
