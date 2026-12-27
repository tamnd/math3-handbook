---
title: Contact manifolds and Gray's theorem
---

A skate glides along its blade and never sideways. Still, a skater can move the skate to the side: forward to the left, forward to the right, and back in the same way. @fig:cntc-skate shows such a move with four arcs. At each moment the velocities that the ice allows form a plane in the space of all positions. The planes turn from point to point, and they turn so much that no surface can follow them. Such a field of planes is a *contact structure*.

::: figure fig:cntc-skate {fig=g16-cntc-skate width=1.0}
(a) The path of a skate on the ice. The first two arcs, blue, go forward, and the last two, orange and dashed, go backward. The bars show the blade. The skate ends at the left of its start and points in the same direction. (b) The angle $\theta$ of the blade during the move.
:::

Contact structures live in odd dimensions, and symplectic forms in even dimensions. The two theories need each other. The level of an energy function in a phase space often carries a contact form, and then the motion on the level is the flow of a vector field that the form determines.

Three questions guide the chapter. Which part of a contact form belongs to the planes, and which part to the flow? Do nearby contact structures look the same? Does the flow always have a closed orbit? The first two questions get a full answer. The third is a conjecture of Weinstein, and we prove it for some examples only.

@sec:cntc-opening computes the move of the skate. @sec:cntc-forms defines contact forms and their Reeb fields, with the geodesic flow as the main example. @sec:cntc-symplectization connects contact forms with symplectic forms in both directions, and finds the closed orbits of an ellipsoid. @sec:cntc-darboux shows that contact forms have no local invariants. @sec:cntc-gray proves the theorem of Gray, that a path of contact structures on a closed manifold comes from an isotopy. @sec:cntc-legendrian studies curves that are tangent to the planes, and @sec:cntc-overtwisted uses them to tell two contact structures apart. @sec:cntc-weinstein states the conjecture.

## Goals

After this chapter you can:

- check that a 1-form is a contact form, and find its Reeb field;
- recognize a hypersurface of contact type, and find closed characteristics on spheres and ellipsoids;
- move a contact structure by the flow of a contact Hamiltonian;
- use Gray's theorem, and say why it speaks of planes and not of forms;
- draw the front of a Legendrian knot, and read its two numbers from cusps and crossings.

## Prerequisites

We use characteristics of hypersurfaces (@prop:hflw-characteristics), the method of Moser (@sec:darb-moser), the theorem of Darboux (@thm:darb-darboux), Weinstein's neighborhoods (@thm:lagr-weinstein) and connection forms (@sec:redu-stages). From G4 we use the theorem of Frobenius (@prop:frb-form-criterion), flows (@thm:vff-flow-box) and the degree of a map (@def:drc-degree).

The signs are those of the volume: $\omega_0 = \sum_i dq_i \wedge dp_i$ and $\omega(X_H, \cdot) = dH$. The form $\lambda = \sum_i p_i \, dq_i$ has $d\lambda = -\omega_0$. The standard contact form is $dz - \sum_i p_i \, dq_i$, so its derivative is $\omega_0$.
