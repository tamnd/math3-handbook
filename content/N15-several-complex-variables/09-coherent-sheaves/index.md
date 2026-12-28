---
title: Coherent sheaves and Oka's theorem
---

Take the functions $z$ and $w$ on $\mathbb{C}^2$ and ask for all pairs $(a, b)$ of holomorphic functions with $az + bw = 0$. One pair is $(w, -z)$, and each other pair is a multiple of it. This holds near $0$, and it holds with the same pair near each other point. On the left of @fig:ochr-relations the pair is drawn as an arrow at real points.

::: figure fig:ochr-relations {fig=n15-ochr-relations width=1.0 panels=2}
Left: the relation $(w, -z)$ of the functions $z$ and $w$ at real points. Right: a smooth function $\varphi$ on $\mathbb{R}$ that is $0$ for $x \le 0$, and a function $\psi$ with $\psi\varphi = 0$.
:::

On the right the functions are smooth functions on $\mathbb{R}$. A function $\psi$ with $\psi\varphi = 0$ must be $0$ where $\varphi$ is not. There are many such $\psi$ near $0$, and no finite list of them generates the others.

For holomorphic functions at one point, algebra gives a finite list, because the ring $\mathcal{O}_n$ is Noetherian. But a function lives on an open set. Does the list that serves at the point $0$ also serve at each near point? Oka proved that it does. This statement links the points to each other, and the rest of the chapter uses it again and again.

A sheaf for which such finite lists exist, for generators and for relations, is called coherent. We show that kernels, quotients and direct images under finite maps stay coherent. We prove the theorem of Cartan on the functions that vanish on an analytic set. With it we find the singular points of a set by equations, define complex spaces, and count the points of a fiber with their multiplicities.

## Goals

After this chapter you can:

- decide whether a sheaf of modules is of finite type, and whether it is coherent;
- prove the theorem of Oka, and find the relations of given functions near all points of a neighborhood;
- show that a sheaf is coherent from an exact sequence with two coherent members;
- find the support of a coherent sheaf and the points where it is locally free;
- prove that the ideal sheaf of an analytic set is coherent, and describe the singular points by equations;
- compute the direct image under a finite map and the numbers of its fibers;
- write down a free resolution of a module of germs.

## Prerequisites

Chapter 1: @prop:hsev-equations, @thm:hsev-inverse, @thm:hsev-identity.

Chapter 7: @lem:wprp-regular, @lem:wprp-good, @thm:wprp-preparation, @thm:wprp-division, @cor:wprp-polynomial-quotient, @thm:wprp-noetherian, @prop:wprp-free, @thm:wprp-puiseux.

Chapter 8: @def:aset-analytic, @lem:aset-identity, @thm:aset-hypersurface, @ex:aset-umbrella, @thm:aset-parametrization, @thm:aset-nullstellensatz, @thm:aset-dimension, @cor:aset-dimension, @thm:aset-riemann, @def:aset-finite, @thm:aset-finite.

F6: @def:shv-sheaf, @def:shv-stalk, @thm:shv-abelian, @prop:shv-exponential, @def:shv-images. A4: @prop:noeth-pid, @prop:noeth-fg-module, @thm:snf-smith. A6: @thm:jrad-nakayama, @cor:jrad-lift-generators. A7: @thm:acmp-krull-intersection.

A10: @thm:exto-tor-balance and @thm:exto-koszul-regular, for @sec:ochr-syzygies only, and @def:drvf-sheaf-cohomology for @sec:ochr-grauert. G4: @prop:tgt-hadamard, for one example.

In this chapter $n \ge 0$, and $\Omega$ is an open set in $\mathbb{C}^n$. A *complex manifold* of dimension $n$ is a Hausdorff space with charts in open sets of $\mathbb{C}^n$ whose changes are biholomorphic. Holomorphic functions, analytic sets and germs on it are defined by the charts. All our questions are local, so you can read $X$ as an open set in $\mathbb{C}^n$. We write $\mathcal{O}$ or $\mathcal{O}_X$ for the sheaf of the holomorphic functions on $X$. Its stalk $\mathcal{O}_{X, x}$ is isomorphic to $\mathcal{O}_n$, with the maximal ideal $\mathfrak{m}_x$. "Near $x$" means "on some open neighborhood of $x$".

The programs are in `examples/N15/syzygies/`.
