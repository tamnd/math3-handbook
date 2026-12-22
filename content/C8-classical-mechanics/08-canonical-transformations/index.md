---
title: Canonical transformations and Poisson brackets
---

The oscillator $H = \frac12(q^2 + p^2)$ moves on circles. In the angle $\varphi$ and the variable $I = \frac12(q^2 + p^2)$ of @fig:cano-opening its equations are $\varphi' = 1$ and $I' = 0$. Nothing is left to solve. Which changes of the variables $(q, p)$ may we make, so that Hamilton's equations keep their form for every $H$?

::: figure fig:cano-opening {fig=c8-cano-opening width=0.95}
The oscillator in two systems of canonical coordinates. (a) The plane of $q$ and $p$ without the origin. (b) The cylinder of the angle $\varphi$ and $I > 0$, cut open at $\varphi = \pm\pi$. The circles become the lines $I = \frac12, 1, \dots, \frac52$. The shaded cells have the same area $0.4$ in both pictures, and the arrows show the direction of the motion.
:::

The answer is: exactly the changes that keep the symplectic form $\omega = dq \wedge dp$. The same form gives a product of functions, the Poisson bracket $\{f, g\}$. It tells how $f$ changes along the flow of $g$, and it finds new constants of motion from old ones. At the end we make computer methods whose steps are themselves changes of this kind. They follow a planet for a thousand turns, and the energy does not drift away.

## Goals

After this chapter you can:

- decide with a matrix, with brackets or with forms if a map is canonical;
- compute Poisson brackets, and use Jacobi's identity;
- find a new integral from two known ones, and say when it is not new;
- compute the brackets of the angular momentum and of the Runge-Lenz vector;
- lift a map of $Q$ to $T^*Q$, and find the function that generates a lifted symmetry;
- find canonical coordinates for an area form in the plane, and state Darboux's theorem;
- integrate a separable system by the symplectic Euler method and the Störmer-Verlet method, and say what they keep and what they do not keep.

## Prerequisites

From Chapter 7 you need Hamilton's equations on $T^*Q$ (@thm:hmec-hamilton-equations, @prop:hmec-coordinates). This chapter takes its proofs from G4: the canonical form $\omega$ (@thm:dfm-symplectic-canonical), [[hamiltonian-vector-field|Hamiltonian fields]] and their flows (@def:dfm-hamiltonian-field, @thm:dfm-hamiltonian-flow), pullbacks (@def:dfm-pullback), Cartan's formula (@thm:dfm-cartan) and the [[lie-bracket-vector-fields|bracket]] of fields (@def:vff-lie-bracket). Section 8.4 uses smooth actions of [[lie-group|Lie groups]] (@def:lgp-smooth-action). From A2 you need symplectic bases (@thm:form-symplectic-basis), and from N4 the [[first-integral|first integrals]] (@def:exu-first-integral). From Chapter 1 of this volume you need the Kepler problem and the Runge-Lenz vector (@def:nwtn-runge-lenz).
