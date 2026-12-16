---
title: Notes
---

## History

The oldest result of the chapter is the area of a cap. In On the Sphere and Cylinder, Book I, Archimedes proves that the surface of a sphere is four times its greatest circle (Proposition 33). He also proves that the surface of a segment of a sphere is a circle whose radius is the line from the vertex of the segment to its base circle (Propositions 42 and 43) [@heath1897]. On the unit sphere this line has the length $\sqrt{2h}$, so the cap has the area $2\pi h$ of @ex:ffm-cap.

Maps of the Earth came next. Gerardus Mercator published his chart for navigators in 1569, and Edward Wright computed its spacing in 1599 by adding the secants of the latitudes (@exr:ffm-mercator-1569). In 1772 Lambert asked in general for maps that keep angles and for maps that keep areas [@lambert1772]. He found the conformal conic projection, with Mercator's and the stereographic projection as its limits. He also found the equal-area projection onto the cylinder and the azimuthal equal-area projection of @exr:ffm-lambert.

Gauss answered the prize question of the Copenhagen society in 1822 with a general solution [@gauss1825]. A map is similar to its image in the smallest parts exactly when the coefficients $E$, $F$, $G$ of the two surfaces are proportional. With the imaginary unit he reduces the problem to an arbitrary analytic function, which is the method of isothermal coordinates (@exr:ffm-gauss1825). In his paper of 1827 Gauss writes $a^2 + b^2 + c^2 = E$, together with $F$ and $G$, in Article 10, and notes that $A^2 + B^2 + C^2 = EG - F^2$ there, which is @eq:ffm-gram [@gauss1827]. In Article 12 he writes the line element as $\sqrt{E\,dp^2 + 2F\,dp\,dq + G\,dq^2}$. He observes that a surface developed upon another surface has $E = E'$, $F = F'$, $G = G'$, which is our @thm:ffm-isometry-criterion.

The indicatrix of @sec:ffm-maps is named after Nicolas Auguste Tissot, who used it in the second half of the nineteenth century to compare map projections.

## Where it goes

Chapter 5 adds a second quadratic form on $T_{\mathbf{p}}S$, the second fundamental form, which measures how the surface bends in space. Chapter 6 combines the two into the Gauss curvature and the mean curvature. Chapter 7 proves that the Gauss curvature depends only on $E$, $F$, $G$ and their derivatives, so local isometries keep it. This is why the sphere is not locally isometric to the plane and no map of the Earth keeps all lengths. Chapter 8 finds the geodesics, the curves of @def:ffm-length that are locally the shortest. Chapter 11 proves @thm:ffm-isothermal-existence for minimal surfaces and shows that the family of @prop:ffm-helicoid-catenoid consists of minimal surfaces. The volume on manifolds starts from a first fundamental form on each tangent space, a Riemannian metric, with no surrounding space.

## Other books

[@docarmo2016, Sections 2-5 and 4-2] defines the first fundamental form and the area, then isometries and conformal maps, with the criterion in coefficients. [@pressley2010, Chapter 6] treats lengths of curves, isometries, conformal maps and equiareal maps, and proves Archimedes's theorem with a map of the sphere onto the cylinder. Mathlib has isometries of metric spaces and conformal linear maps, and the change of variables theorem for integrals, but no first fundamental form of a surface in $\mathbb{R}^3$ [@mathlib2026].
