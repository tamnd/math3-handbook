---
title: Notes
---

## History

Victor Katz [@katz1982] tells the early history of the formula. Leonhard Euler changed the two variables of a double integral in 1769, and found the factor that we now write as a determinant [@euler1769]. Joseph-Louis Lagrange computed the attraction of an ellipsoid in 1773 with a triple integral, and changed to spherical coordinates [@lagrange1773]. Carl Gustav Jacob Jacobi studied the determinant of the partial derivatives of $n$ functions of $n$ variables in 1841, and proved its main properties, among them the product rule for composite maps [@jacobi1841].

Jacob Schwartz gave a short proof in 1954 that compares small cubes with their images, and that gets the reverse inequality from the inverse map [@schwartz1954]. The proof in @sec:cvar-theorem follows this plan, with the Radon-Nikodym theorem in place of the direct estimates. Arthur Sard proved in 1942 that the critical values of a map of class $C^k$ from $\mathbb{R}^m$ to $\mathbb{R}^n$ have measure zero when $k \ge \max(m - n + 1, 1)$ [@sard1942]. @thm:cvar-sard is the case $m = n$, where $C^1$ is enough. G4 Manifolds proves [[sard-theorem|Sard's theorem]] for smooth maps between manifolds (@thm:pou-sard), with the [[critical-value-smooth-map|critical values]] of a smooth map. @thm:cvar-sard overlaps with these two concepts. It is the case of $C^1$ maps between open sets of $\mathbb{R}^n$, where a critical point is a point with $\det D\varphi = 0$. George Box and Mervin Muller found the method of @prop:cvar-box-muller in 1958 [@boxmuller1958]. Peter Lax proved the formula in 1999 for maps that equal the identity outside a bounded set and need not be one-to-one, with $\det D\varphi$ in place of $|\det D\varphi|$ [@lax1999]. @exr:cvar-lax1999 tests his formula on the line.

## Where it goes

In Chapter 12, Lebesgue measure and the measure $\sigma$ on the sphere are examples of Radon measures, and rotations keep both of them. Chapter 13 extends @thm:cvar-lipschitz-null to Hausdorff measure: a Lipschitz map with the constant $L$ multiplies $\mathcal{H}^s$ by at most $L^s$ (@prop:haus-lipschitz). G4 Manifolds integrates over a manifold in charts, and the change of variables formula shows that the integral does not depend on the charts. P3 Probability Theory uses @prop:cvar-density for the densities of functions of random vectors, and the Gaussian integral for the normal distribution in $\mathbb{R}^n$.

## Other books

Folland [@folland1999, Section 2.6] proves the change of variables theorem with small cubes and the inverse map. Folland [@folland1999, Section 2.7] defines the surface measure with cones, as in @def:cvar-surface-measure, and proves the polar formula. Spivak [@spivak1965, Chapter 3] proves the formula for Riemann integrals with a partition of unity, and proves Sard's theorem for maps of $\mathbb{R}^n$ into $\mathbb{R}^n$.

In Mathlib [@mathlib2026], @thm:cvar-linear is `MeasureTheory.Measure.addHaar_image_linearMap`. The change of variables formula is `MeasureTheory.integral_image_eq_integral_abs_det_fderiv_smul`, for an injective map with a derivative at each point of a measurable set. Null sets go to null sets by `MeasureTheory.addHaar_image_eq_zero_of_differentiableOn_of_addHaar_eq_zero`, and `MeasureTheory.addHaar_image_eq_zero_of_det_fderivWithin_eq_zero` is @thm:cvar-sard. The polar formula in the plane is `integral_comp_polarCoord_symm`, and `integral_gaussian` is the Gaussian integral on the line. The volume of the ball is `InnerProductSpace.volume_ball` and `EuclideanSpace.volume_ball`. The measure on the sphere is `MeasureTheory.Measure.toSphere`, and `MeasureTheory.integral_fun_norm_addHaar` is @eq:cvar-radial.
