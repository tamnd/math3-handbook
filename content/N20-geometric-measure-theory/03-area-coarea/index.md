---
title: The area and coarea formulas
---

How large is the area of a curved surface? A length is the limit of the lengths of inscribed polygons. For areas this fails. @fig:arco-lantern shows two polyhedra with all their corners on a cylinder. With many bands of small triangles the area is far too large, although the polyhedron is close to the cylinder.

::: figure fig:arco-lantern {fig=n20-arco-lantern width=0.95}
Two lanterns of Schwarz in the cylinder of radius $1$ and height $1$, each with $10$ corners on every circle. (a) With $10$ bands the area is $6.88$. (b) With $30$ bands it is $10.98$. The area of the cylinder is $2\pi = 6.28$ (all rounded).
:::

The way out is to use the derivative. At almost every point a Lipschitz map is close to a linear map, and a linear map multiplies all areas by one factor, its Jacobian. The integral of the Jacobian is the area of the image, if you count each point of the image as often as it is hit. This is the *area formula*.

If the target has a smaller dimension than the domain, the same factor has another meaning. It compares volume in the domain with the areas of the level sets. This is the *coarea formula*. It contains Fubini's theorem, polar coordinates and the fact that the volume of a tube grows at the rate of the area of its surface.

## Goals

After this chapter you can:

- compute the Jacobian of a linear map from its Gram determinant and from its minors;
- find areas of curves, graphs and surfaces with the area formula, also for maps that hit points more than once;
- show that the surface measures of earlier volumes are Hausdorff measures;
- bound the slices of a set of any dimension with Eilenberg's inequality;
- integrate over level sets with the coarea formula;
- say for which $r$ the volume of a tube has the area of a level set as its derivative;
- find the area of a convex body from its shadows;
- estimate the area of a level set from the values of a function on a grid.

## Prerequisites

PREREQ

The letter $f$ is a Lipschitz map if nothing else is said, and $L$ is a linear map or a Lipschitz constant, as the text says. The norm is Euclidean, and $|M|$ is the operator norm of a matrix. For $A \subset \mathbb{R}^n$ we write $|A|$ for the Lebesgue measure, and for the outer measure if $A$ is not measurable. The measure $\mathcal{H}^s$ has the constant of @def:hcov-hausdorff, so $\mathcal{H}^n(A) = |A|$ in $\mathbb{R}^n$, and $\mathcal{H}^0(A)$ is the number of points of $A$. A set is $\mathcal{H}^s$-measurable if it is measurable for the outer measure $\mathcal{H}^s$. Borel sets and sets of measure $0$ have this property. We use $0 \cdot \infty = 0$.
