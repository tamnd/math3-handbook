---
title: The uniformization theorem
---

There are many Riemann surfaces, but only three of them are simply connected: the sphere $\mathbb{P}^1$, the plane $\mathbb{C}$ and the disc $\mathbb{D}$ (@fig:unfm-opening). This is the uniformization theorem. This chapter proves it with potentials. A point charge on the surface gives a real harmonic function, and the harmonic function gives a holomorphic map to the disc. When no such charge can exist, a dipole gives a map to the sphere. It follows that each Riemann surface is a quotient of one of the three models, and has a metric of constant curvature.

::: figure fig:unfm-opening {fig=g6-unfm-opening width=1}
The three simply connected Riemann surfaces. (a) The sphere, with positive curvature. (b) The plane, with curvature $0$. (c) The disc with its hyperbolic metric, of negative curvature. The curves are geodesics in the metrics of Section 9.7, dashed at the back of the sphere.
:::

Section 9.1 shows that the three models are different and gives the plan of the proof. Section 9.2 defines subharmonic functions on a surface, and Section 9.3 builds harmonic functions from them. Section 9.4 decides which surfaces have a Green's function, the potential of a point charge. Section 9.5 proves the theorem. Section 9.6 lists the Riemann surfaces that are not covered by the disc, and Section 9.7 studies conformal metrics and proves Picard's theorem. Section 9.8 is a link to the Gauss-Bonnet theorem.

## Goals

After this chapter you can:

- compute with subharmonic functions, and apply the maximum principle on a surface;
- use Perron's method to build harmonic functions, on a surface and on a grid with the Go package `uniformize`;
- decide for simple surfaces whether they have a Green's function;
- explain the proof of the uniformization theorem in both of its cases;
- find the model that covers a given Riemann surface;
- compute the curvature of a conformal metric and distances in the half-plane;
- prove Picard's little theorem with a covering map.

## Prerequisites

From this volume you need the local form of holomorphic maps (@thm:rsurf-local-normal-form), the operator $\star$ (@def:sdf-star), the period map (@thm:sdf-period-map) and differentials with given poles (@thm:hodg-singularities). From N5 you need the Dirichlet problem and Harnack's principle for discs (@thm:harm-dirichlet-disc, @thm:harm-harnack-principle), the Riemann mapping theorem (@thm:rmt-riemann-mapping), the Schwarz-Pick lemma (@thm:conf-schwarz-pick) and Liouville's theorem (@thm:cif-liouville). From G5 you need lifts and simply connected covering spaces (@cor:covr-simply-connected-lift, @thm:covr-universal), and from G4 Stokes's theorem (@thm:stk-stokes). No proof uses Chapters 6 to 8.
