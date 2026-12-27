---
title: Symplectic manifolds, Darboux's theorem and Moser's method
---

Push each point of the unit sphere away from the axis, at its own height, to the cylinder that touches the sphere along the equator. Cut the cylinder and unroll it. The result is a map of the earth that is badly wrong near the poles, and yet no country has a wrong area. @fig:darb-cylinder shows two regions of the sphere and their images. A flat map can keep all areas, and no flat map can keep all distances. So an area form has no local shape, and a metric has one. Does a symplectic form in dimension $4$, which is a finer object than a volume, have a local shape?

::: figure fig:darb-cylinder {fig=g16-darb-cylinder width=0.95}
The projection of the unit sphere to the cylinder, unrolled. A point with the longitude $\theta$ and the height $h$ goes to the point $(\theta, h)$. The two shaded regions of the sphere have the same area $\frac{\pi}{6}$, and so have their images.
:::

The answer is no, and one method proves it. @sec:darb-opening makes the question exact. @sec:darb-examples collects the examples, with the projective spaces as the main one. @sec:darb-topology shows that the form of a closed manifold leaves a mark in the cohomology. @sec:darb-moser turns a path of forms into a flow. This is Moser's method. @sec:darb-darboux uses it at a point, and @sec:darb-volume uses it for volume forms on a whole manifold. @sec:darb-tubular uses it along a submanifold, also when a compact group acts. @sec:darb-transitive moves any point to any other point.

## Goals

After this chapter you can:

- give examples of symplectic manifolds, and compute with the form $\omega_{\mathrm{FS}}$ of the projective space;
- show that a closed manifold has no symplectic form, when its cohomology says so;
- check the Kodaira-Thurston manifold: its form, its group and its first Betti number;
- write down the equation of Moser, solve it, and say where compactness is used;
- prove Darboux's theorem, and find Darboux coordinates by hand in the plane;
- decide when two volume forms are related by a diffeomorphism;
- describe a symplectic form near a compact submanifold, with a symmetry group if there is one;
- move finitely many points to finitely many other points by Hamiltonian flows.

## Prerequisites

From G4 we use smooth manifolds and the chart lemma (@thm:smf-chart-lemma), and flows (@thm:vff-fundamental-flows). We also use the formula of Cartan (@thm:dfm-cartan) and the theorem of Stokes (@thm:stk-stokes). The cohomology of forms comes from the same volume, with the homotopy formula (@lem:drc-homotopy-formula) and the top degree (@thm:drc-top-cohomology). A [[symplectic-form|symplectic form]] is a closed $2$-form that is nondegenerate at each point (@def:dfm-symplectic-form). From C8 we use canonical coordinates (@def:cano-canonical-coordinates) and canonical transformations (@def:cano-canonical-transformation). From @sec:slin-subspaces we use the symplectic complement of a subspace.

The signs are those of G4 and C8. On $\mathbb{R}^{2n}$ we have $\omega_0 = \sum_i dq_i \wedge dp_i$, and the field of a function $H$ is given by $\omega(X_H, \cdot) = dH$. We write $z = q + ip$, and $J_0$ is the multiplication by $i$, so that $\omega_0(v, w) = \langle J_0v, w \rangle$. A manifold has no boundary, unless the text says otherwise. A closed manifold is compact, has no boundary and is not empty. A symplectic manifold $(M, \omega)$ of dimension $2n$ has the orientation in which $\omega^n$ is positive. An isotopy of $M$ is a smooth map $\psi \colon [0, 1] \times M \to M$, $(t, x) \mapsto \psi_t(x)$, such that each $\psi_t$ is a diffeomorphism and $\psi_0$ is the identity.
