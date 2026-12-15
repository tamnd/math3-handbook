---
title: Summary
---

- A constrained extremum is a largest or smallest value of $f$ among the points of a set $S$, often a level set $\{g = c\}$ (@def:constrained-extremum). At such a point the gradient of $f$ need not be zero, but it is orthogonal to the velocity of each curve in $S$ through the point (@prop:lag-curve-velocity).
- If $f$ has a local extremum on $\{g = c\}$ at $\mathbf{a}$ and $\nabla g(\mathbf{a}) \ne \mathbf{0}$, then $\nabla f(\mathbf{a}) = \lambda \nabla g(\mathbf{a})$ for one number $\lambda$, the Lagrange multiplier (@thm:lagrange-one-constraint, @def:lagrange-multiplier). The proof writes the level set as a graph by the implicit function theorem.
- The candidates are the critical points of the Lagrange function $L = f - \lambda (g - c)$, together with the points where $\nabla g = \mathbf{0}$. The rule gives no candidates at the second kind of point, and they can be extreme (@pit:lag-degenerate).
- With $m$ constraints whose gradients are linearly independent at $\mathbf{a}$, $\nabla f(\mathbf{a})$ is a combination of the $m$ gradients (@thm:lagrange-several-constraints). The proof shows that $\nabla f(\mathbf{a})$ is orthogonal to the null space of $D\mathbf{g}(\mathbf{a})$, so it lies in the row space.
- The multiplier is the rate at which the extreme value changes with the level $c$ (@prop:lag-multiplier-rate).
- Multipliers find the largest box in an ellipsoid, the closest point of a curve, and prove the inequality of the means (@prop:lag-am-gm). The extreme values of $\mathbf{x} \cdot A\mathbf{x}$ on the unit sphere are the largest and smallest eigenvalues of a symmetric matrix $A$, taken at eigenvectors (@prop:rayleigh-quotient-extremum).
- On a region $g \le c$, an extreme point is a critical point inside or a point of the edge. A maximum on the edge has $\lambda \ge 0$, and a minimum has $\lambda \le 0$ (@prop:lag-boundary-sign). The conditions of Karush, Kuhn and Tucker extend this to several inequalities (@rem:lag-kkt).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $L$ | the Lagrange function of $f$ and a constraint $g = c$ | @sec:lag-theorem |
