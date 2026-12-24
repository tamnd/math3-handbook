---
title: Summary
---

- A point of $\mathbb{R}^n$ is a list $(x_1, \dots, x_n)$ of real numbers. We add points and multiply them by numbers coordinate by coordinate, as vectors, and each point is $x_1 \mathbf{e}_1 + \dots + x_n \mathbf{e}_n$.
- The Euclidean norm $\lVert \mathbf{x} \rVert = \sqrt{x_1^2 + \dots + x_n^2}$ is the length of a vector. The Cauchy-Schwarz inequality $|\mathbf{x} \cdot \mathbf{y}| \le \lVert \mathbf{x} \rVert \lVert \mathbf{y} \rVert$ gives the triangle inequality (@prop:rn-cauchy-schwarz-sums).
- The distance $d(\mathbf{x}, \mathbf{y}) = \lVert \mathbf{x} - \mathbf{y} \rVert$ is positive for two different points, symmetric, and obeys the triangle inequality (@prop:rn-distance-rules). Each coordinate difference is at most the distance.
- A norm is a function with the three rules of the length. The max norm $\lVert \mathbf{x} \rVert_\infty$ and the 1-norm $\lVert \mathbf{x} \rVert_1$ are norms, and $\lVert \mathbf{x} \rVert_\infty \le \lVert \mathbf{x} \rVert \le \lVert \mathbf{x} \rVert_1 \le n \lVert \mathbf{x} \rVert_\infty$ (@prop:rn-norm-inequalities).
- Each two norms on $\mathbb{R}^n$ are equivalent (@thm:norms-equivalent). So limits, open sets and continuity in the next chapter do not depend on the norm. On spaces of functions this is false.
- The operator norm $\lVert T \rVert$ is the largest stretch $\lVert T\mathbf{x} \rVert / \lVert \mathbf{x} \rVert$ of a linear map. It is at most the Frobenius norm and equals the largest singular value. It obeys $\lVert ST \rVert \le \lVert S \rVert \lVert T \rVert$ (@prop:rn-operator-norm-rules).
- Each linear map $T$ of $\mathbb{R}^n$ satisfies $\lVert T\mathbf{x} - T\mathbf{y} \rVert \le \lVert T \rVert \lVert \mathbf{x} - \mathbf{y} \rVert$, so it is continuous (@prop:linear-maps-continuous).
- A hyperplane $\mathbf{a} \cdot \mathbf{x} = b$ with $\mathbf{a} \ne \mathbf{0}$ has dimension $n - 1$ and the normal vector $\mathbf{a}$. The distance from a point $\mathbf{q}$ to it is $|\mathbf{a} \cdot \mathbf{q} - b| / \lVert \mathbf{a} \rVert$ (@prop:rn-distance-hyperplane).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathbb{R}^n$ | the space of the lists of $n$ real numbers | @sec:rn-points |
| $\mathbf{e}_i$ | the $i$-th standard basis vector of $\mathbb{R}^n$ | @sec:rn-points |
| $\lVert \mathbf{x} \rVert$ | the Euclidean norm of a vector, its length | @sec:rn-norm |
| $d(\mathbf{x}, \mathbf{y})$ | the Euclidean distance between two points of $\mathbb{R}^n$, the norm of their difference | @sec:rn-norm |
| $\lVert \mathbf{x} \rVert_\infty$ | the max norm of a vector, the largest absolute value of a coordinate | @sec:rn-other-norms |
| $\lVert \mathbf{x} \rVert_1$ | the 1-norm of a vector, the sum of the absolute values of the coordinates | @sec:rn-other-norms |
| $\lVert T \rVert$ | the operator norm of a linear map, its largest stretch | @sec:rn-linear-maps |
