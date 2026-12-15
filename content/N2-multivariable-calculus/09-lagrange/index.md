---
title: Lagrange multipliers
---

Where on the circle $x^2 + y^2 = 2$ is the product $xy$ largest? The point must lie on the circle, so this is no question about the critical points of Chapter 7: the gradient of $xy$ is zero only at the origin, which is not on the circle. @fig:lag-tangency shows what happens instead. The level curves $xy = c$ are hyperbolas. For small $c$ they cross the circle, and for large $c$ they miss it. The largest value of $c$ that the circle reaches is $c = 1$, and at the points where it is reached, the hyperbola $xy = 1$ touches the circle.

::: figure fig:lag-tangency {fig=n2-lagrange-tangency width=0.5}
The circle $x^2 + y^2 = 2$ and the level curves of $f(x, y) = xy$. The dashed curves $xy = \pm\tfrac12$ cross the circle. The curves $xy = 1$ and $xy = -1$ touch it at $(\pm 1, \pm 1)$, where $f$ has its largest value 1 and its smallest value $-1$ on the circle.
:::

Where two curves touch, they have the same tangent line, so their normal lines agree too. The normal of a level curve is the direction of the gradient, by @prop:chain-gradient-level-set. So at the best point the gradient of $xy$ and the gradient of $x^2 + y^2$ lie on one line: one is a multiple $\lambda$ of the other. Joseph-Louis Lagrange turned this picture into a method. To find the extreme values of $f$ on the set $g = c$, solve the equations $\nabla f = \lambda \nabla g$ and $g = c$ for the point and the number $\lambda$, the multiplier. The method needs no parametrization of the set, and it works in any dimension and with several constraints.

This chapter proves the method from the implicit function theorem of Chapter 8, first for one constraint and then for several. It shows where the method fails: at points where the gradient of the constraint is zero. It then uses the method to find the largest box in an ellipsoid and the closest point of a curve, and to prove the inequality of the means. The eigenvalues of a symmetric matrix appear as the extreme values of a quadratic form on the sphere. The chapter ends with constraints that are inequalities, $g \le c$, and the sign of the multiplier.

## Goals

After this chapter you can:

- find the extreme values of a function on a curve, a surface or a level set, with one or several constraints, by the method of Lagrange;
- prove the theorem of Lagrange from the implicit function theorem, and explain the condition on the gradients of the constraints;
- find the points where the method can fail, and handle them;
- use multipliers to prove inequalities and to find the eigenvalues of a symmetric matrix;
- find extreme values on a region $g \le c$ from the interior and the boundary, with the sign of the multiplier.

## Prerequisites

From this volume you need the gradient (@def:gradient), the chain rule (@thm:chain-rule-rn), the class $C^1$ (@def:class-c1-rn), and critical points and Fermat's rule in $\mathbb{R}^n$ (@def:critical-point, @thm:fermat-rn). You also need the implicit function theorem in two variables and in general (@thm:implicit-function-two-variables, @thm:implicit-function), and the extreme value theorem on compact sets (@thm:extreme-value-rn). From N1 you need Fermat's rule in one variable (@thm:fermat-extremum). From A1 you need the row space and the null space and their orthogonality (@prop:fundamental-orthogonality, @thm:complement), and symmetric matrices and quadratic forms (@def:symmetric-matrix, @def:quadratic-form, @thm:spectral-real).
