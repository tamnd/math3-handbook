---
title: Summary
---

- The four theorems of this volume, the fundamental theorem of calculus for line integrals, Green's theorem, Stokes's theorem and Gauss's theorem, have one shape: $\int_{\partial M} \omega = \int_M d\omega$ (@eq:df-stokes-general).
- A 1-form on an open set $U$ gives at each point a linear function on vectors, $\omega = a_1 \, dx_1 + \dots + a_n \, dx_n$ (@def:differential-1-form). The differential of a function is the 1-form $df = \sum_i \partial_i f \, dx_i$. A 1-form is integrated along a curve with @eq:df-line-integral, and $\int_{\boldsymbol{\gamma}} df = f(\boldsymbol{\gamma}(b)) - f(\boldsymbol{\gamma}(a))$.
- A $k$-form is a sum $\sum_I a_I \, dx_I$ over increasing lists $I$ (@def:k-form). The value of $dx_I$ on $k$ vectors is a $k \times k$ determinant, a signed volume (@eq:df-dx-list). The wedge product is bilinear and associative, and it changes sign when two 1-forms change places, so $\alpha \wedge \alpha = 0$ for a 1-form $\alpha$ (@prop:df-wedge-rules).
- The exterior derivative is $d(a \, dx_I) = da \wedge dx_I$ (@def:exterior-derivative). In space it gives the gradient, the curl and the divergence (@eq:df-grad-curl-div). It satisfies the product rule @eq:df-d-product and $d(d\omega) = 0$ (@thm:d-squared-zero), which contains $\operatorname{curl} \nabla f = \mathbf{0}$ and $\operatorname{div} \operatorname{curl} \mathbf{F} = 0$.
- A form is closed when $d\omega = 0$ and exact when $\omega = d\eta$ (@def:closed-form, @def:exact-form). Each exact form is closed.
- The pullback $\boldsymbol{\varphi}^{*} \omega$ substitutes $\boldsymbol{\varphi}$ in the coefficients and $d\varphi_i$ for $dy_i$ (@def:pullback-form). It commutes with the wedge product and with $d$ (@thm:pullback-commutes-d). On top degree forms it multiplies by the Jacobian determinant (@eq:df-pullback-det), which gives the change of variables formula in the language of forms (@eq:df-cov-forms).
- A singular $k$-cube is a smooth map $c$ on $[0, 1]^k$, and $\int_c \omega = \int_{[0,1]^k} c^{*} \omega$ (@def:singular-cube, @def:integral-form-cube). The boundary $\partial c$ is the chain of the $2k$ faces with the signs $(-1)^{i + \alpha}$ (@eq:df-cube-boundary).
- Stokes's theorem for chains of cubes: $\int_{\partial c} \omega = \int_c d\omega$ (@thm:stokes-cube). The proof uses only Fubini's theorem, the fundamental theorem of calculus and the pullback.
- The Poincaré lemma: on an open set that is star-shaped, each closed form is exact. The cone operator $K$ gives a form $\eta$ with $d\eta = \omega$ (@thm:poincare-lemma-forms, @eq:df-homotopy-formula). On sets with holes this fails: the angle form $d\theta$ on the punctured plane and the flux form of the inverse square field on punctured space are closed and not exact.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $dx_{i}$ | the 1-form that takes a vector to its $i$-th coordinate, as $dx_i$; for an increasing list $I$, $dx_I$ is the wedge product of the $dx_i$ with $i$ in $I$ | @sec:df-one-forms |
| $\alpha \wedge \beta$ | the wedge product of two differential forms | @sec:df-k-forms |
| $d\omega$ | the exterior derivative of a differential form $\omega$ | @sec:df-exterior-derivative |
| $\boldsymbol{\varphi}^{*} \omega$ | the pullback of a differential form $\omega$ by a smooth map $\boldsymbol{\varphi}$ | @sec:df-pullback |
| $\partial A$ | the boundary of a singular cube $A$, the chain of its faces with the signs $(-1)^{i + \alpha}$ | @sec:df-stokes-cubes |
