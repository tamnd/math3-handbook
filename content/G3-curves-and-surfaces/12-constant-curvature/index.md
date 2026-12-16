---
title: "Surfaces of constant curvature and Hilbert's theorem"
---

The plane, the cylinder and the sphere have constant Gauss curvature, and a small piece of each can slide over the surface without stretching. This chapter asks which other surfaces have constant curvature, and how large they can be. For $K = 1$ there are spindles and bulges besides the sphere. For $K = -1$ there is the pseudosphere, the surface swept by a tractrix, and @fig:ccs-opening shows some of its geodesics. Minding's theorem says that two surfaces with the same constant curvature are locally isometric. So each small piece of the pseudosphere is a piece of one model, the hyperbolic plane, which we write as the upper half-plane with the metric $(du^2 + dv^2)/v^2$.

::: figure fig:ccs-opening {fig=g3-ccs-opening width=1.0}
Left: the pseudosphere, with some of its geodesics. Right: the same geodesics in the half-plane $v > 1$ of the hyperbolic plane, where they are half-circles with centres on the $u$-axis and vertical lines. The map between the two pictures keeps lengths and angles.
:::

The second half of the chapter is global. Liebmann's theorem says that a compact connected surface with constant curvature is a sphere, and a lemma of Hilbert on the extreme values of the principal curvatures gives a short proof. Hilbert's theorem says that no complete surface in space has $K = -1$. So the hyperbolic plane is not a surface in $\mathbb{R}^3$, and the pseudosphere must have an edge. The proof follows the asymptotic curves, which make a net of rhombi whose angle solves the sine-Gordon equation, and it compares two areas. The last section names what came after Hilbert: Efimov's theorem for $K \le -\delta < 0$, and the theorem of Nash and Kuiper, which gives isometric embeddings that are only $C^1$.

## Goals

After this chapter you can:

- find all surfaces of revolution with constant curvature $1$, $0$ or $-1$, and compute the tractrix and the pseudosphere;
- prove Minding's theorem with geodesic polar coordinates, and write explicit local isometries between surfaces with the same constant curvature;
- compute the curvature, the geodesics and the areas of triangles of the hyperbolic half-plane, and map the pseudosphere into it;
- prove Hilbert's lemma, Liebmann's theorem and the theorem that a compact surface with $K > 0$ and constant mean curvature is a sphere;
- prove that the asymptotic curves of a surface with $K = -1$ form a Chebyshev net whose angle solves the sine-Gordon equation, and that each quadrilateral of the net has area less than $2\pi$;
- follow the proof of Hilbert's theorem and say which steps are stated without proof;
- solve the sine-Gordon equation on a grid, build the surface with $K = -1$ from the solution, and check its curvature by computer.

## Prerequisites

You need surfaces of revolution and their Gauss curvature $K = -\varphi''/\varphi$ (@prop:gcv-revolution), the first fundamental form (@def:ffm-first-fundamental-form) and local isometries (@def:ffm-local-isometry, @thm:ffm-isometry-criterion). From Chapter 5 you need principal curvatures (@def:gmap-principal-curvatures), umbilical points (@thm:gmap-umbilical) and asymptotic curves (@def:gmap-asymptotic). From Chapter 7 you need the Christoffel symbols, the Codazzi-Mainardi equations (@thm:egr-codazzi), Brioschi's formula (@thm:egr-brioschi), the formulas for $K$ in orthogonal and in isothermal coordinates (@thm:egr-orthogonal, @thm:egr-isothermal) and abstract surfaces (@def:egr-abstract-metric). From Chapter 8 you need geodesics (@def:geo-geodesic), the exponential map (@def:geo-exponential-map) and geodesic polar coordinates with the equation of @thm:geo-jacobi-polar. Triangles use the local Gauss-Bonnet theorem (@thm:lgb-angle-sum). From N1 you need the [[hyperbolic-cosine|hyperbolic cosine]] and [[hyperbolic-sine|sine]], and from N2 [[surface-of-revolution|surfaces of revolution]], [[mixed-partial-derivative|mixed partial derivatives]] and the [[surface-area|area of a surface]].
