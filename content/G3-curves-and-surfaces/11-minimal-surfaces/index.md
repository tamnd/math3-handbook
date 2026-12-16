---
title: "Minimal surfaces"
---

Dip a wire frame in soap solution and lift it out. The film that stays on the frame pulls itself together until no small change can make its area smaller. This chapter studies the surfaces that are critical for area in this sense, the minimal surfaces. The first section shows that they are exactly the surfaces with mean curvature $H = 0$. A film on a frame that is not plane is in @fig:msf-opening, next to sections of the same surface found by a computer program.

::: figure fig:msf-opening {fig=g3-msf-opening width=1.0}
Left: a wire frame over the boundary of a square, with the heights $x^2 - y^2$, and the minimal surface that a soap film makes on it. Right: in colour, the sections of the same surface over the lines $y = 0$ and $x = 0$, computed by relaxation on a grid of $32 \times 32$ squares. In black, the sections $z = x^2$ and $z = -y^2$ of the saddle $z = x^2 - y^2$. The film is flatter than the saddle: it lies below it over $y = 0$ and above it over $x = 0$.
:::

The first examples are classical. The catenoid is the only minimal surface of revolution, the helicoid is the only ruled one besides the plane, and Scherk and Enneper found two more in the nineteenth century. In isothermal coordinates a surface is minimal exactly when its coordinate functions are harmonic. This turns the study of minimal surfaces into complex analysis. The Weierstrass-Enneper formulas build a minimal surface from two functions $f$ and $g$, and we use them with polynomials. They show that the catenoid bends into the helicoid through a family of minimal surfaces with the same metric, and that the Gauss map of a minimal surface is conformal. The last section states the theorems of Douglas and Radó and of Bernstein, and computes minimal graphs by relaxation.

## Goals

After this chapter you can:

- compute the first variation of area, and show that a surface is critical for area exactly when $H = 0$;
- derive the minimal surface equation for graphs, and check that the catenoid, the helicoid, Scherk's surface and Enneper's surface are minimal;
- prove that the catenoid is the only minimal surface of revolution, and find the catenoids through two rings;
- prove that a surface in isothermal coordinates is minimal exactly when its coordinate functions are harmonic, that minimal surfaces have isothermal coordinates, and that there is no compact minimal surface;
- build minimal surfaces from Weierstrass data with the formulas of Weierstrass and Enneper, and compute their metric, normal and curvature;
- prove that $K \le 0$ on a minimal surface and that its Gauss map is conformal where $K \ne 0$, and compute total curvatures;
- solve the minimal surface equation on a grid by relaxation, and estimate the error of the method.

## Prerequisites

You need regular surfaces and local graphs (@def:rsf-regular-surface, @prop:rsf-local-graph), the stereographic projection (@eq:rsf-stereo) and Enneper's surface as a chart (@eq:rsf-enneper). From Chapter 4 you need the first fundamental form and area (@def:ffm-area), isothermal coordinates (@def:ffm-isothermal, @thm:ffm-isothermal-existence) and local isometries (@thm:ffm-isometry-criterion). From Chapter 5 you need the Gauss map, the second fundamental form (@lem:gmap-second-form-coefficients) and the mean curvature, and from Chapter 6 the formulas for $H$ and $K$ in a chart (@thm:gcv-formulas). From N2 you need [[harmonic-function|harmonic functions]] and their maximum principle (@prop:hder-no-interior-max), the [[laplacian|Laplacian]], the Poincaré lemma (@thm:poincare-lemma) and Lagrange multipliers. Complex numbers and polynomials with complex coefficients are enough for @sec:msf-weierstrass. Holomorphic functions appear only in remarks.
