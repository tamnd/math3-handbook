---
title: Exercises
---

::: exercise exr:rn-norms-practice {level=1}
Let $\mathbf{x} = (1, -2, 0, 2)$ and $\mathbf{y} = (3, 0, -1, 1)$ in $\mathbb{R}^4$.

1. Compute $\lVert \mathbf{x} \rVert$, $\lVert \mathbf{x} \rVert_1$ and $\lVert \mathbf{x} \rVert_\infty$, and the same for $\mathbf{y}$.
2. Compute the distance $d(\mathbf{x}, \mathbf{y})$, and the distances between $\mathbf{x}$ and $\mathbf{y}$ in the 1-norm and in the max norm.
3. Compute $\mathbf{x} \cdot \mathbf{y}$ and the angle between $\mathbf{x}$ and $\mathbf{y}$.
:::

::: exercise exr:rn-cauchy-schwarz-practice {level=1}
1. Check the Cauchy-Schwarz inequality for $\mathbf{x} = (2, 1, -2)$ and $\mathbf{y} = (1, 3, 1)$.
2. Find the largest value of $x + 2y + 2z$ on the sphere $x^2 + y^2 + z^2 = 1$, and the point where it is reached.
3. Show that $(a + b + c)^2 \le 3(a^2 + b^2 + c^2)$ for all real numbers $a$, $b$ and $c$.
:::

::: exercise exr:rn-lines-planes {level=1}
1. Give a parametric equation of the line through $(1, 2, 3)$ and $(2, 0, 4)$. Decide whether it meets the plane $x + y + z = 3$ and the plane $2x + y + z = 3$, and find the points where it does.
2. Find a normal equation of the plane through $(1, 1, 0)$, $(0, 1, 1)$ and $(1, 0, 1)$.
3. Find the distance from the origin to the hyperplane $x_1 - x_2 + 2x_3 - 3x_4 + x_5 = 8$ of $\mathbb{R}^5$, and the foot of the perpendicular.
:::

::: exercise exr:rn-unit-spheres {level=1}
1. Draw the sets $\lVert \mathbf{x} \rVert_1 = 2$, $\lVert \mathbf{x} \rVert = 2$ and $\lVert \mathbf{x} \rVert_\infty = 2$ in the plane, in one picture.
2. Draw the set of the points of the plane whose max-norm distance from $(1, 1)$ is at most $\tfrac12$.
3. Which points of $\mathbb{R}^2$ have $\lVert \mathbf{x} \rVert_\infty = \lVert \mathbf{x} \rVert$?
:::

::: exercise exr:rn-operator-practice {level=1}
For each matrix, compute the bounds @eq:rn-entry-bounds for the operator norm, then compute the norm.

1. $\begin{bmatrix} 0 & 2 \\ -3 & 0 \end{bmatrix}$. Find where it maps $\mathbf{e}_1$ and $\mathbf{e}_2$.
2. $\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$.
3. The $1 \times 3$ matrix $\begin{bmatrix} 1 & 2 & 2 \end{bmatrix}$.
:::

::: exercise exr:rn-reverse-triangle {level=2}
Let $\nu$ be a norm on $\mathbb{R}^n$.

1. Prove the reverse triangle inequality $|\nu(\mathbf{x}) - \nu(\mathbf{y})| \le \nu(\mathbf{x} - \mathbf{y})$ for all $\mathbf{x}$ and $\mathbf{y}$.
2. Deduce that if $\nu(\mathbf{x}_k - \mathbf{a}) \to 0$, then $\nu(\mathbf{x}_k) \to \nu(\mathbf{a})$.
3. For the Euclidean norm, find all $\mathbf{x}$ and $\mathbf{y}$ for which part 1 is an equality.
:::

::: exercise exr:rn-diagonal-norm {level=2}
1. Let $D$ be the diagonal $n \times n$ matrix with the diagonal entries $d_1, \dots, d_n$. Prove that $\lVert D \rVert = \max_i |d_i|$, with no singular values.
2. Prove that $\lVert Q \rVert = 1$ for each orthogonal matrix $Q$, and that $\lVert QA \rVert = \lVert A \rVert$ for each $n \times m$ matrix $A$.
3. Deduce the operator norm of $Q D$ for an orthogonal $Q$ and a diagonal $D$.
:::

::: exercise exr:rn-is-it-a-norm {level=2}
Decide which of these functions on $\mathbb{R}^2$ are norms. Prove the rules for a norm, or show a rule that fails.

1. $\nu(x, y) = 2|x| + 3|y|$.
2. $\nu(x, y) = \sqrt{x^2 + 4y^2}$.
3. $\nu(x, y) = |x - y|$.
4. $\nu(x, y) = \big(\sqrt{|x|} + \sqrt{|y|}\big)^2$.
5. $\nu(x, y) = \max(|x|, |x + y|)$.
:::

::: exercise exr:rn-norm-constants {level=2}
1. Find the best constants $c$ and $C$ with $c \lVert \mathbf{x} \rVert \le \nu(\mathbf{x}) \le C \lVert \mathbf{x} \rVert$ for the norm $\nu(x, y) = \sqrt{x^2 + 4y^2}$ of the plane. Draw the two unit balls.
2. Show that $\lVert \mathbf{x} \rVert_1 \le n \lVert \mathbf{x} \rVert_\infty$ for each $\mathbf{x}$ in $\mathbb{R}^n$, and that the constant $n$ cannot be made smaller.
3. For which $\mathbf{x}$ in $\mathbb{R}^n$ is $\lVert \mathbf{x} \rVert_1 = \sqrt n \, \lVert \mathbf{x} \rVert$?
:::

::: exercise exr:rn-distance-sets {level=2}
1. Let $\mathbf{p}$ and $\mathbf{q}$ be two different points of $\mathbb{R}^n$. Prove that the points $\mathbf{x}$ with $d(\mathbf{x}, \mathbf{p}) = d(\mathbf{x}, \mathbf{q})$ form a hyperplane, and give its normal vector and a point of it.
2. Find the distance between the two parallel hyperplanes $\mathbf{a} \cdot \mathbf{x} = b_1$ and $\mathbf{a} \cdot \mathbf{x} = b_2$, that is, the smallest distance between a point of the first and a point of the second.
:::

::: exercise exr:rn-operator-compute {level=2 compute=true}
Write a program that estimates the operator norm of $A = \begin{bmatrix} 2 & 1 \\ 1 & 3 \end{bmatrix}$. Compute $\lVert A\mathbf{u}_k \rVert$ for the unit vectors $\mathbf{u}_k = (\cos(\pi k/m), \sin(\pi k/m))$ with $k = 0, 1, \dots, m - 1$, and take the largest value.

1. Print the estimate for $m = 4, 16, 64, 256$, and compare it with the exact value from the eigenvalues of $A$.
2. Why are the angles from 0 to $\pi$ enough, and not from 0 to $2\pi$?
3. Show that the error of the estimate falls like $1/m^2$, not like $1/m$. Write $\lVert A\mathbf{u} \rVert^2$ as a function of the angle and look at it near its maximum.
:::

::: exercise exr:rn-max-row-sum {level=3}
A norm $\nu$ on $\mathbb{R}^n$ and a norm $\mu$ on $\mathbb{R}^m$ give an operator norm $\lVert A \rVert_{\nu, \mu} = \sup \{ \mu(A\mathbf{x}) : \nu(\mathbf{x}) \le 1 \}$ of an $m \times n$ matrix.

1. Prove that the operator norm for the max norm on both sides is the largest row sum: $\lVert A \rVert_{\infty, \infty} = \max_i \sum_j |a_{ij}|$.
2. Prove that the operator norm for the 1-norm on both sides is the largest column sum: $\lVert A \rVert_{1, 1} = \max_j \sum_i |a_{ij}|$.
3. Compute both for the shear $S$ of @ex:rn-shear-norm and compare with $\lVert S \rVert$.
:::

::: exercise exr:rn-two-by-two {level=3}
Let $A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$, put $s = a^2 + b^2 + c^2 + d^2$, and let $\Delta = ad - bc$.

1. Prove that
$$ \lVert A \rVert^2 = \frac{s + \sqrt{s^2 - 4\Delta^2}}{2} . $$
Use the eigenvalues of $A^{\mathsf T} A$ and its trace and determinant.
2. Check the formula on the shear $S$ of @ex:rn-shear-norm.
3. Deduce that $\lVert A \rVert = \lVert A \rVert_F / \sqrt 2$ exactly when $A$ is a multiple of an orthogonal matrix.
:::

::: exercise exr:rn-norms-compact {level=3}
Give a second proof of the lower bound in @thm:norms-equivalent. Use that a continuous function on a closed and bounded set of $\mathbb{R}^n$ has a minimum (@thm:extreme-value-rn in Chapter 2) on the unit sphere $\{\mathbf{x} : \lVert \mathbf{x} \rVert = 1\}$. Show first that each norm $\nu$ is continuous: $|\nu(\mathbf{x}) - \nu(\mathbf{y})| \le C \lVert \mathbf{x} - \mathbf{y} \rVert$.
:::

::: exercise exr:rn-equality-triangle {level=3}
1. Prove that $\lVert \mathbf{x} + \mathbf{y} \rVert = \lVert \mathbf{x} \rVert + \lVert \mathbf{y} \rVert$ for the Euclidean norm only when one vector is a nonnegative multiple of the other.
2. Show that this fails for the max norm and for the 1-norm: give vectors $\mathbf{x}$ and $\mathbf{y}$ of the plane that are not multiples of each other, with equality in the triangle inequality.
3. Deduce that no invertible $2 \times 2$ matrix $B$ gives $\lVert B\mathbf{x} \rVert = \lVert \mathbf{x} \rVert_\infty$ for all $\mathbf{x}$ in $\mathbb{R}^2$. So the max norm is not the Euclidean norm in other coordinates, although the two are equivalent.
:::

::: exercise exr:rn-triangle-lean {level=2 lean=true}
In Mathlib, the space $\mathbb{R}^3$ of the book is `EuclideanSpace ℝ (Fin 3)`, and the norm $\lVert \mathbf{x} \rVert$ is written `‖x‖`. Prove the triangle inequality $\lVert \mathbf{x} + \mathbf{y} \rVert \le \lVert \mathbf{x} \rVert + \lVert \mathbf{y} \rVert$ for $\mathbf{x}$ and $\mathbf{y}$ in this space. Then prove the reverse triangle inequality of @exr:rn-reverse-triangle there.
:::

::: lean exr:rn-triangle-lean
:::

::: exercise exr:rn-minkowski {level=4 source=minkowski1896}
Let $K$ be a subset of $\mathbb{R}^n$. Prove that $K$ is the unit ball $\{\nu \le 1\}$ of a norm $\nu$ if and only if $K$ has these five properties:

1. $K$ is bounded;
2. $K$ contains a ball $\lVert \mathbf{x} \rVert \le r$ with $r > 0$;
3. $K$ is symmetric: $-\mathbf{x} \in K$ for each $\mathbf{x} \in K$;
4. $K$ is convex: it contains the segment between each two of its points;
5. $K$ contains each point $\mathbf{x}$ with $t\mathbf{x} \in K$ for all $0 < t < 1$.

For the converse, put $\nu(\mathbf{x}) = \inf \{ t > 0 : \mathbf{x} / t \in K \}$, the gauge of $K$.
:::
