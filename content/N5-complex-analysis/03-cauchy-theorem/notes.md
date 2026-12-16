---
title: Notes
---

## History

Augustin-Louis Cauchy defined the integral of a function of a complex variable between two complex limits in a memoir printed in 1825. He showed that the value does not change when the path is moved, as long as the function stays finite and continuous between the two paths [@cauchy1825]. In a note of 1846 he stated the theorem for a closed curve and proved it from the formula of Green's theorem, which he stated without proof [@cauchy1846]. That is the proof of @prop:cint-green, and it needs a continuous derivative.

Édouard Goursat removed this condition. In 1900 he proved the theorem for a function with a complex derivative at each point, with no condition on the derivative, by cutting the region into small squares [@goursat1900]. Alfred Pringsheim showed in the next volume that the subdivision is simpler for triangles [@pringsheim1901], and his form, with nested triangles, is the proof of @thm:cint-goursat in most books.

The general form @thm:cint-general has many proofs. John Dixon gave in 1971 a proof of one page that uses only the integral formula for discs and Liouville's theorem [@dixon1971], and Chapter 4 follows it.

## Where it goes

Chapter 4 uses Cauchy's theorem on discs to prove Cauchy's integral formula, and from it the proof of @thm:cint-general. Chapter 5 expands a function holomorphic on an annulus in a Laurent series. Chapter 6 computes real integrals with the residue theorem, the length estimate and keyhole curves. The argument principle of Chapter 7 is the index of the image curve $f \circ \gamma$ about $0$. Chapter 10 proves the Riemann mapping theorem for simply connected regions.

## Other books

[@ahlfors1979, Chapter 4] proves Goursat's theorem for rectangles and states Cauchy's theorem for cycles with the condition on indices, as in @thm:cint-general. [@steinshakarchi2003, Chapter 2] proves Goursat's theorem for triangles, then Cauchy's theorem on discs and on regions bounded by toy contours, with homotopy and simple connectivity in Chapter 3. [@needham2023, Chapters 7 to 9] explains the integral, the index and the deformation of curves with many figures. [@trefethen2014] analyses the geometric convergence of the trapezoid rule of @alg:cint-trapezoid for periodic integrands. In Mathlib the integral over a circle is `circleIntegral`, and integrals along paths are `curveIntegral`. @prop:cint-circle-powers is `circleIntegral.integral_sub_zpow_of_ne`. Goursat's theorem for rectangles is `Complex.integral_boundary_rect_eq_zero_of_differentiableOn`, and primitives on discs come from `DifferentiableOn.isExactOn_ball` [@mathlib2026].
