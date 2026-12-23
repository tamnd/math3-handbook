---
title: The second derivative test
---

The test of N1 says that $f'(c) = 0$ and $f''(c) > 0$ give a strict local minimum (@thm:second-derivative-test). In several variables the Hessian matrix takes the place of $f''(c)$, and its kind from @sec:ext-quadratic takes the place of the sign.

::: theorem thm:second-derivative-test-rn (The second derivative test in $\mathbb{R}^n$) {lean="none: the proof needs Taylor's formula of order two in R^n, which this library has not stated yet"}
Let $U \subseteq \mathbb{R}^n$ be open, let $f \colon U \to \mathbb{R}$ be of class $C^2$, and let $\mathbf{a} \in U$ be a critical point of $f$. Put $H = H_f(\mathbf{a})$.

1. If $H$ is positive definite, then $f$ has a strict local minimum at $\mathbf{a}$.
2. If $H$ is negative definite, then $f$ has a strict local maximum at $\mathbf{a}$.
3. If $H$ is indefinite, then $f$ has no local extremum at $\mathbf{a}$. There are directions $\mathbf{u}$ and $\mathbf{v}$ with $f(\mathbf{a} + t\mathbf{u}) > f(\mathbf{a})$ and $f(\mathbf{a} + t\mathbf{v}) < f(\mathbf{a})$ for all small $t \ne 0$.
:::

::: proof
1. By Taylor's formula with the Peano remainder (@eq:hder-taylor-peano) and $\nabla f(\mathbf{a}) = \mathbf{0}$,
$$ f(\mathbf{a} + \mathbf{h}) - f(\mathbf{a}) = \tfrac12 \, \mathbf{h}^{\mathsf T} H \mathbf{h} + r(\mathbf{h}), \qquad \frac{r(\mathbf{h})}{\lVert \mathbf{h} \rVert^2} \to 0 \text{ as } \mathbf{h} \to \mathbf{0} . $$
Take $m > 0$ from @lem:ext-definite-bound, so that $\mathbf{h}^{\mathsf T} H \mathbf{h} \ge m \lVert \mathbf{h} \rVert^2$. Choose $\delta > 0$ with $B(\mathbf{a}, \delta) \subseteq U$ and $|r(\mathbf{h})| \le \tfrac{m}{4} \lVert \mathbf{h} \rVert^2$ for $\lVert \mathbf{h} \rVert < \delta$. Then for $0 < \lVert \mathbf{h} \rVert < \delta$,
$$ f(\mathbf{a} + \mathbf{h}) - f(\mathbf{a}) \ge \tfrac{m}{2} \lVert \mathbf{h} \rVert^2 - \tfrac{m}{4} \lVert \mathbf{h} \rVert^2 = \tfrac{m}{4} \lVert \mathbf{h} \rVert^2 > 0 . $$
So $f$ has a strict local minimum at $\mathbf{a}$.
2. Apply part 1 to $-f$, whose Hessian matrix $-H$ is positive definite.
3. Since $H$ is indefinite, there are vectors $\mathbf{u}$ and $\mathbf{v}$ with $\mathbf{u}^{\mathsf T} H \mathbf{u} > 0$ and $\mathbf{v}^{\mathsf T} H \mathbf{v} < 0$. Put $\varphi(t) = f(\mathbf{a} + t\mathbf{u})$ for small $|t|$. By the chain rule, $\varphi'(0) = \nabla f(\mathbf{a}) \cdot \mathbf{u} = 0$, and by @eq:hder-second-along-segment, $\varphi''(0) = \mathbf{u}^{\mathsf T} H \mathbf{u} > 0$. The test of N1 (@thm:second-derivative-test) gives a strict local minimum of $\varphi$ at 0, so $f(\mathbf{a} + t\mathbf{u}) > f(\mathbf{a})$ for small $t \ne 0$. In the same way, $f(\mathbf{a} + t\mathbf{v}) < f(\mathbf{a})$ for small $t \ne 0$. So each ball around $\mathbf{a}$ holds larger and smaller values than $f(\mathbf{a})$.
:::

@exr:ext-second-test-full gives a second proof, with the Lagrange form of the remainder.

The theorem says nothing when $H$ is semidefinite and not definite. Then some eigenvalue is 0, and the terms of order three and higher decide. @sec:ext-saddle shows what can happen.

## Two variables

In two variables, @prop:ext-two-by-two-forms turns the theorem into a test with one number, the determinant of the Hessian matrix.

::: proposition prop:two-by-two-test (The second derivative test in two variables) {lean="none: the proof needs Taylor's formula of order two in R^n, which this library has not stated yet"}
Let $U \subseteq \mathbb{R}^2$ be open, let $f \colon U \to \mathbb{R}$ be of class $C^2$, and let $\mathbf{a} \in U$ be a critical point of $f$. Put
$$ D = f_{xx}(\mathbf{a}) \, f_{yy}(\mathbf{a}) - f_{xy}(\mathbf{a})^2 . $$

1. If $D > 0$ and $f_{xx}(\mathbf{a}) > 0$, then $f$ has a strict local minimum at $\mathbf{a}$.
2. If $D > 0$ and $f_{xx}(\mathbf{a}) < 0$, then $f$ has a strict local maximum at $\mathbf{a}$.
3. If $D < 0$, then $f$ has no local extremum at $\mathbf{a}$.
4. If $D = 0$, the test gives no information.
:::

::: proof
The Hessian matrix is symmetric (@prop:hessian-symmetric), with $a = f_{xx}(\mathbf{a})$, $b = f_{xy}(\mathbf{a})$ and $c = f_{yy}(\mathbf{a})$, so $D$ is its determinant. Parts 1 to 3 follow from @prop:ext-two-by-two-forms and @thm:second-derivative-test-rn. For part 4, the functions $x^4 + y^4$, $-x^4 - y^4$ and $x^4 - y^4$ all have $H_f(\mathbf{0}) = 0$, so $D = 0$. The first has a minimum at the origin, the second a maximum, and the third neither.
:::

When $D > 0$, the entries $f_{xx}$ and $f_{yy}$ have the same sign, since their product is larger than $f_{xy}^2 \ge 0$. So in parts 1 and 2 you may test $f_{yy}$ or the trace in place of $f_{xx}$. @exr:ext-two-by-two-from-general gives a proof with eigenvalues.

::: example ex:ext-classify-four (The four critical points again)
For $f(x, y) = x^3 - 3x + y^3 - 3y$ of @ex:ext-four-critical, the Hessian matrix is
$$ H_f(x, y) = \begin{bmatrix} 6x & 0 \\ 0 & 6y \end{bmatrix}, \qquad D = 36xy . $$
At $(1, 1)$, $D = 36 > 0$ and $f_{xx} = 6 > 0$: a strict local minimum. At $(-1, -1)$, $D = 36 > 0$ and $f_{xx} = -6 < 0$: a strict local maximum. At $(1, -1)$ and $(-1, 1)$, $D = -36 < 0$: no extremum. This agrees with the direct study of @ex:ext-four-critical.
:::

::: example ex:ext-box-test (The box, tested)
For the box of @ex:ext-box, $S_{xx} = 128/x^3$, $S_{yy} = 128/y^3$ and $S_{xy} = 1$. At $(4, 4)$ this gives $S_{xx} = S_{yy} = 2$ and $D = 4 - 1 = 3 > 0$. So $S$ has a strict local minimum at $(4, 4)$.
:::

## Three variables

In more than two variables, use the leading minors or the eigenvalues of the Hessian matrix.

::: example ex:ext-three-variables (A minimum in three variables)
Let $f(x, y, z) = x^2 + 2y^2 + 3z^2 + 2xy + 2yz - 2z$. The critical points solve
$$ 2x + 2y = 0, \qquad 2x + 4y + 2z = 0, \qquad 2y + 6z - 2 = 0 . $$
The first equation gives $x = -y$, and then the second gives $z = -y$. The third becomes $2y - 6y = 2$, so $y = -\tfrac12$. The only critical point is $\mathbf{a} = (\tfrac12, -\tfrac12, \tfrac12)$, with $f(\mathbf{a}) = -\tfrac12$. The Hessian matrix is constant:
$$ H = \begin{bmatrix} 2 & 2 & 0 \\ 2 & 4 & 2 \\ 0 & 2 & 6 \end{bmatrix} , $$
with the leading minors $2$, $8 - 4 = 4$ and $2(24 - 4) - 2(12 - 0) = 16$. All are positive, so $H$ is positive definite, and $f$ has a strict local minimum at $\mathbf{a}$. Since $f$ is a polynomial of degree two, Taylor's formula is exact: $f(\mathbf{a} + \mathbf{h}) = f(\mathbf{a}) + \tfrac12 \mathbf{h}^{\mathsf T} H \mathbf{h}$. So the minimum is global.
:::

::: check chk:ext-second-test
1. Classify the critical point $(0, 0)$ of $x^2 + 4xy + y^2$.
2. Show that $(0, 0)$ is a critical point of $x^4 + y^2$ with $D = 0$. Does $f$ have an extremum there?
:::
