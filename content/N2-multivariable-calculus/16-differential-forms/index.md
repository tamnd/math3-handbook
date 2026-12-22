---
title: A first look at differential forms
---

The gradient theorem, Green's theorem, Stokes's theorem and Gauss's theorem each say that the integral of a derivative over a set equals an integral over the boundary of the set. The derivatives are different: the gradient, the scalar curl, the curl and the divergence. The integrals are different: along curves, over regions, across surfaces and over solids. This chapter writes the four theorems as one theorem,
$$ \int_M d\omega = \int_{\partial M} \omega , $$
in the language of differential forms (@fig:df-stokes-unified).

::: figure fig:df-stokes-unified {fig=n2-stokes-unified width=1.0}
One theorem in four dimensions of the set. From left to right: a curve with its two end points, a plane region with its boundary curve, a surface in space with its edge, and a solid with its boundary surface. Under each picture stands the form $\omega$ that is integrated over the boundary: a function, the 1-form $P \, dx + Q \, dy$, a work form and a flux form. The derivative $d\omega$ is integrated over the set.
:::

A differential form of degree $k$ is the thing that we integrate over a set of dimension $k$. A form of degree 1 is an expression $P \, dx + Q \, dy + R \, dz$, as in the line integrals of Chapter 12. A form of degree 2 measures small parallelograms by signed areas, with the wedge product $dx \wedge dy = -dy \wedge dx$. One operator $d$, the exterior derivative, turns forms of degree $k$ into forms of degree $k + 1$. In space it is the gradient, the curl or the divergence, depending on the degree. The rule $d(d\omega) = 0$ contains both identities $\operatorname{curl} \nabla f = \mathbf{0}$ and $\operatorname{div} \operatorname{curl} \mathbf{F} = 0$ of Chapter 15.

Forms behave well under smooth maps. The pullback of a form by a map substitutes the map into the form, and the change of variables formula of Chapter 11 becomes the statement that integrals are invariant under pullback. With the pullback we define the integral of a form over a smooth image of a cube, and we prove Stokes's theorem for such cubes with one computation. At the end we state the Poincaré lemma, which says that on a star-shaped set each closed form is exact. Its failure on sets with holes leads to the volume G4 Manifolds.

## Goals

After this chapter you can:

- explain why the four theorems of vector calculus have one shape, and name the form and the derivative in each of them;
- compute with 1-forms and $k$-forms, evaluate them on vectors, and integrate a 1-form along a curve;
- compute wedge products and use the rule $\beta \wedge \alpha = (-1)^{kl} \alpha \wedge \beta$;
- compute the exterior derivative, prove $d \circ d = 0$, and translate grad, curl and div into $d$ in $\mathbb{R}^3$;
- compute pullbacks, and write the change of variables formula as the invariance of an integral under pullback;
- integrate a form over a singular cube, compute the boundary of a cube, and prove Stokes's theorem for cubes;
- state the Poincaré lemma, and show with the angle form that a closed form need not be exact.

## Prerequisites

From Chapters 4 to 6 you need the total derivative (@def:total-derivative), the chain rule (@thm:chain-rule-rn) and Schwarz's theorem on mixed partial derivatives (@thm:schwarz). From Chapters 10 and 11 you need Fubini's theorem on boxes (@thm:fubini-box) and the change of variables theorem (@thm:change-of-variables).

From Chapter 12 you need line integrals (@def:line-integral-vector), the gradient theorem (@thm:gradient-theorem), star-shaped sets and the Poincaré lemma for fields (@def:star-shaped, @thm:poincare-lemma). You also need the angle form (@prop:angle-form-not-exact). From Chapter 13 you need Green's theorem (@thm:green-general), and from Chapter 14 the flux integral (@def:flux-integral). From Chapter 15 you need the theorems of Stokes and Gauss (@thm:stokes-surface, @thm:gauss-general) and the rules $\operatorname{curl} \nabla f = \mathbf{0}$ and $\operatorname{div} \operatorname{curl} \mathbf{F} = 0$ (@prop:curl-grad-zero, @prop:div-curl-zero). From A1 you need the determinant as a signed volume (@def:determinant, @thm:det-volume).
