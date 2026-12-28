---
title: Almost complex structures and J-holomorphic curves
---

The equation $w = z^2$ describes a parabola if $z$ and $w$ are real. For complex $z$ and $w$ it describes a surface in $\mathbb{C}^2$, that is, in a space of four real dimensions. @fig:jhol-parabola shows the real part of $w$ over the disc $|z| \le 1$. Next to it is another surface with the same boundary curve. The second surface has a larger area, and so has each other compact oriented surface with this boundary that is not made of complex tangent planes. In this chapter we find the reason, and it is a symplectic one.

::: figure fig:jhol-parabola {fig=g16-jhol-parabola width=0.95}
The height is the real part of $w$, and the imaginary part of $w$ is not visible. (a) The surface $w = z^2$ over the unit disc, with the area $3\pi$ in $\mathbb{C}^2$. (b) The surface $w = z^2 + \frac45(1 - |z|^2)$. It has the same boundary curve, orange, and a larger area.
:::

A symplectic form measures the area of some surfaces without a metric. Gromov saw in 1985 that this holds for a large family of surfaces in each symplectic manifold, the *holomorphic curves* [@gromov1985]. They need no complex coordinates. They need only a rule that turns each tangent vector by a right angle. Such rules exist on each symplectic manifold, and there are many of them.

Three questions guide the chapter. Why has a holomorphic curve the least area? How small can its area be if it passes through the center of a ball? What can go wrong in a sequence of holomorphic spheres with a bounded area? We answer the first two in full. The answer to the third is a theorem of Gromov, which we state and see at work in one family of conics.

@sec:jhol-opening computes the area of the parabola in three ways. @sec:jhol-compatible constructs the rules $J$ on symplectic manifolds. @sec:jhol-integrable asks when $J$ comes from complex coordinates. @sec:jhol-equation defines holomorphic curves and their energy. @sec:jhol-minimal proves that they have the least area, and that the area in a ball cannot be small. @sec:jhol-spheres finds all spheres of one class in two examples. @sec:jhol-bubbling shows how a sphere splits, and @sec:jhol-moduli explains how one counts the spheres through a point. Chapter 10 uses this count to show that a large ball does not fit into a thin cylinder.

Some facts of this theory need more analysis than we have. We mark each of them with the word *stated*. We name the source of each one that we use.

## Goals

After this chapter you can:

- construct a compatible almost complex structure on a symplectic manifold, and extend one from a neighborhood of a closed set;
- compute a first Chern number on a sphere, and a Nijenhuis tensor;
- decide whether a map is a holomorphic curve, and compute its energy from its class;
- prove that a holomorphic curve has the least area, and bound its area in a ball from below;
- find the bubble in a family of spheres, and say when no bubble can form.

## Prerequisites

From Chapter 1 we use compatible structures on one vector space (@sec:slin-compatible) and the index of a loop of matrices (@def:slin-maslov-loop). From Chapter 2 we use the Fubini-Study form (@prop:darb-fubini-study) and the Kodaira-Thurston manifold (@prop:darb-kodaira-thurston). From G4 we use the theorems of Stokes (@thm:stk-stokes) and Sard (@thm:pou-sard) and the degree of a map (@def:drc-degree).

The signs are those of the volume. On $\mathbb{R}^{2n} = \mathbb{C}^n$ with $z = q + ip$ the form is $\omega_0 = \sum_k dq_k \wedge dp_k$, and $J_0(q, p) = (-p, q)$ is the multiplication by $i$. So $\omega_0(v, J_0w) = \langle v, w\rangle$, and $\omega_0(v, J_0v)$ is positive for $v \ne 0$. The matrix that C8 calls $J$ is $-J_0$.
