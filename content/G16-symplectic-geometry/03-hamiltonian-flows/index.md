---
title: Hamiltonian flows and Poisson brackets
---

Take a square sheet with opposite sides glued, which is a flat torus. Push the whole sheet to the right by a third of its width. No area changes, and no point stays where it was. Now let a function flow on the sheet, with Hamilton's equations, for one unit of time. Again no area changes, but the critical points of the function stay fixed. @fig:hflw-torus-maps shows both maps. Could the push also be the flow of a function, if we choose the function well and let it change with the time?

::: figure fig:hflw-torus-maps {fig=g16-hflw-torus-maps width=0.95}
Two maps of the torus that keep the area, drawn on the square with opposite sides glued. The image of the same grid is shown. (a) The translation by $(\frac13, 0)$. The strip $0 \le x \le \frac18$ and its image are shaded, and no point is fixed. (b) The map after the time $1$ in the flow of $H = \varepsilon(\cos 2\pi x + \cos 2\pi y)$ with $\varepsilon = 0.025$. The dots are its four fixed points.
:::

The answer is no, and this chapter gives the reason. @sec:hflw-opening compares the two maps. @sec:hflw-fields finds the difference between the fields that keep the form and the fields of functions. It is the first cohomology of the manifold. @sec:hflw-time lets the function depend on the time, and it shows that the maps at the end of such flows form a group. @sec:hflw-flux measures how much area an isotopy pushes across a loop, and it answers the question. @sec:hflw-bracket studies the bracket of functions, and @sec:hflw-levels the orbits on one energy level. @sec:hflw-poisson keeps the bracket and drops the form. @sec:hflw-extension shows how a motion of a small piece extends to a motion of the whole manifold.

## Goals

After this chapter you can:

- decide whether a field that keeps the form comes from a function;
- find the function of a product, an inverse and a conjugate of Hamiltonian flows;
- compute the flux of an isotopy as a swept area, and use it to show that a map is not Hamiltonian;
- compute with brackets, and say what $\{f, g\} = 0$ means for the flows;
- describe the orbits on an energy level without the function that defines it;
- write Euler's equations of a rigid body with a bracket on $\mathbb{R}^3$, and sketch their orbits;
- extend a symplectic motion of a compact set to a Hamiltonian flow with compact support.

## Prerequisites

From @sec:darb-moser we use the flow of a field that depends on time and the derivative of a pullback along it (@lem:darb-time-derivative). From @sec:slin-topology we use that $\operatorname{Sp}(2n)$ is connected (@thm:slin-pi1). From G4 we use the bracket of fields (@def:vff-lie-bracket), Cartan's formula (@thm:dfm-cartan), the theorem of Stokes (@thm:stk-stokes) and the group $H^1(M)$ of closed $1$-forms modulo exact ones (@def:drc-de-rham-group). From C8 we use the [[poisson-bracket|Poisson bracket]] (@def:cano-poisson-bracket) and Euler's equations (@thm:rigb-euler-equations).

The signs do not change. The field of $H$ is given by $\omega(X_H, \cdot) = dH$, so $q' = \partial H/\partial p$ and $p' = -\partial H/\partial q$ on $\mathbb{R}^{2n}$. The bracket is $\{f, g\} = \omega(X_f, X_g) = X_g f$. The bracket of fields is $[X, Y]f = X(Yf) - Y(Xf)$. The torus is $T^m = \mathbb{R}^m/\mathbb{Z}^m$, and $T^{2n}$ has the form that $\omega_0$ gives. The matrix $J_0$ is the multiplication by $i$ on $z = q + ip$, so $X_H = -J_0\nabla H$.
