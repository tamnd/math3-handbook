---
title: Summary
---

- A conic with the focus $F$, the directrix $d$ and the eccentricity $e$ is the set of the points with $|PF| = e \operatorname{dist}(P, d)$. It is an ellipse, a parabola or a hyperbola as $e < 1$, $e = 1$ or $e > 1$ (@def:cnq-conic-focus, @def:cnq-eccentricity), and the ellipse and the hyperbola have two foci (@thm:cnq-two-foci).
- Dandelin spheres prove that a plane cuts a cone of revolution in a conic (@thm:cnq-dandelin). The tangent of an ellipse makes equal angles with the lines to the foci (@prop:cnq-reflective).
- A conic $q = x^{\mathsf T} A x + 2 b^{\mathsf T} x + c$ has the $3 \times 3$ matrix $\hat A$ (@def:cnq-conic-matrix). An affine map changes $\hat A$ by congruence (@eq:cnq-change), and $q$ is a product of two lines exactly when $\det \hat A = 0$ (@prop:cnq-degenerate-det).
- An isometry moves each conic to one of nine Euclidean normal forms (@thm:cnq-euclidean-normal-form), fixed by $\operatorname{tr} A$, $\det A$ and $\det \hat A$ (@prop:cnq-invariants).
- Up to affine maps a conic has one of nine types, given by the signatures of $A$ and $\hat A$ (@thm:cnq-affine-classification). Each ellipse is the image of a circle (@cor:cnq-ellipse-image-circle).
- A quadric in space has one of seventeen affine types (@thm:cnq-quadric-classification). The hyperboloid of one sheet and the hyperbolic paraboloid carry two rulings by lines (@thm:cnq-rulings).
- A point $P$ of a nondegenerate conic has the tangent line $\hat P^{\mathsf T} \hat A \hat x = 0$ (@prop:cnq-tangent). Five points, no four on a line, lie on exactly one conic (@thm:cnq-five-points), and the conics through four points, no three on a line, form a pencil with three pairs of lines (@prop:cnq-pencil).
- @alg:cnq-classify finds the type of a conic by exact symmetric elimination, and @alg:cnq-five-points finds the conic through five points as the null space of a $5 \times 6$ matrix.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $e$ | the eccentricity of a conic | @sec:cnq-conics |
| $\hat x$ | the point $x$ with the coordinate $1$ added | @sec:cnq-matrices |
| $\hat A$ | the matrix of a conic or a quadric | @sec:cnq-matrices |
| $Z(q)$ | the set of the points of a conic or a quadric $q$ | @sec:cnq-matrices |
| $(n_+, n_-)$ | the signature of a symmetric matrix | @sec:cnq-affine |
| $s q_1 + t q_2$ | a member of the pencil spanned by $q_1$ and $q_2$ | @sec:cnq-five-points |
