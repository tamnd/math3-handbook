---
title: Fenchel duality
---

Many problems are a sum of two convex functions, one for the data and one for the structure of the answer. Least squares with a penalty is an example. W. Fenchel gave a dual for such sums in his lectures of 1951, with conjugates in place of a Lagrange function [@fenchel1953]. It is a special case of Lagrange duality, and the proof is one substitution.

## The theorem

::: theorem thm:ldual-fenchel (Fenchel duality) {lean="none: the equality of the two values needs a separation argument that Mathlib does not have in this form"}
Let $f \colon \mathbb{R}^n \to \mathbb{R}$ and $g \colon \mathbb{R}^m \to \mathbb{R}$ be convex, and let $A$ be an $m \times n$ matrix. Put
$$ p^* = \inf_x \big( f(x) + g(Ax) \big) , \qquad d^* = \sup_y \big( -f^*(A^{\mathsf T} y) - g^*(-y) \big) . $$ {#eq:ldual-fenchel}
Then $d^* \le p^*$. If $p^*$ is finite, then $d^* = p^*$ and the supremum is attained.
:::

::: proof
*Weak duality.* By the Fenchel-Young inequality @eq:cvxf-fenchel-young for $f$ and for $g$,
$$ f(x) + f^*(A^{\mathsf T} y) \ge \langle A^{\mathsf T} y, x \rangle = \langle y, Ax \rangle , \qquad g(Ax) + g^*(-y) \ge -\langle y, Ax \rangle . $$
Add the two inequalities. Then $f(x) + g(Ax) \ge -f^*(A^{\mathsf T} y) - g^*(-y)$ for all $x$ and $y$.

*Strong duality.* Give the inner point $Ax$ a name of its own: minimize $f(x) + g(z)$ over $(x, z)$ subject to $Ax - z = 0$. This problem has the value $p^*$. Its objective is convex and real-valued, and its only constraints are equations whose rows $(A, -I)$ are independent. There are no inequalities, and the point $(0, 0)$ is feasible, so @thm:ldual-strong-duality applies. Its Lagrange function is $f(x) + g(z) + \langle \nu, Ax - z \rangle$, and the infimum splits into two parts:
$$ \inf_x \big( f(x) + \langle A^{\mathsf T} \nu, x \rangle \big) = -f^*(-A^{\mathsf T} \nu) , \qquad \inf_z \big( g(z) - \langle \nu, z \rangle \big) = -g^*(\nu) . $$
So $q(\nu) = -f^*(-A^{\mathsf T} \nu) - g^*(\nu)$, which is the function in @eq:ldual-fenchel with $y = -\nu$. The theorem gives $d^* = p^*$ and a dual optimal $\nu^*$.
:::

The pairing of the two problems @eq:ldual-fenchel is **Fenchel duality**. The inequality $d^* \le p^*$ always holds, and equality needs a condition. For $f$ and $g$ with values $+\infty$ the condition is a point $x$ in the relative interior of $\operatorname{dom} f$ with $Ax$ in the relative interior of $\operatorname{dom} g$ [@rockafellar1970, Section 31]. So constraints can be put into $f$ and $g$ as indicator functions (@def:cvxf-indicator).

The cases of equality in the two inequalities of the weak duality proof give the optimality conditions. A pair $(x^*, y^*)$ has $f(x^*) + g(Ax^*) = -f^*(A^{\mathsf T} y^*) - g^*(-y^*)$ exactly when both Fenchel-Young inequalities are equalities, that is, by @prop:cvxf-fenchel-young-equality,
$$ A^{\mathsf T} y^* \in \partial f(x^*) , \qquad -y^* \in \partial g(A x^*) . $$ {#eq:ldual-fenchel-kkt}
These are the KKT conditions of the problem with the variable $z$.

@fig:ldual-fenchel shows the theorem for $n = m = 1$ and $A = 1$. The primal value is the least vertical distance from the graph of $-g$ up to the graph of $f$. For a slope $y$, the number $-f^*(y)$ is the largest intercept of a line of slope $y$ below $f$, and $g^*(-y)$ is the least intercept of a line of slope $y$ above $-g$. So the dual value at $y$ is the vertical distance between two parallel lines that separate the graphs. The dual asks for the strip with the greatest vertical width.

::: figure fig:ldual-fenchel {fig=c4-ldual-fenchel width=0.75}
The graphs of $f(x) = x^2$ and of $-g(x) = -\frac12 (x - 3)^2$. The least vertical distance between them is $3$, at $x = 1$. The two dashed lines $t = 2x - 1$ and $t = 2x - 4$ of slope $y^* = 2$ touch the graphs at $x = 1$ and lie between them. Their vertical distance is also $3$.
:::

## Three duals

*Norm approximation.* Minimize $\lVert Ax - b \rVert$ over $x$, for any norm. Take $f = 0$ and $g(z) = \lVert z - b \rVert$. The conjugate of $f = 0$ is $0$ at $0$ and $+\infty$ elsewhere, and $g^*(w) = \langle b, w \rangle$ when $\lVert w \rVert_* \le 1$, and $+\infty$ otherwise. So the dual is
$$ \text{maximize } \langle b, y \rangle \quad \text{subject to} \quad A^{\mathsf T} y = 0 , \quad \lVert y \rVert_* \le 1 . $$
For the Euclidean norm the conditions @eq:ldual-fenchel-kkt give $y^* = (b - A x^*) / \lVert b - A x^* \rVert$ when the residual is not zero, and $A^{\mathsf T} y^* = 0$ is the normal equation $A^{\mathsf T} (b - A x^*) = 0$ of least squares.

*The lasso.* Minimize $\frac12 \lVert Ax - b \rVert^2 + \tau \lVert x \rVert_1$ with $\tau > 0$. The 1-norm term drives many entries of $x$ to $0$, which is why statistics uses it. Take $f(x) = \tau \lVert x \rVert_1$ and $g(z) = \frac12 \lVert z - b \rVert^2$. Then $f^*$ is the indicator of $\{ w : \lVert w \rVert_\infty \le \tau \}$, and $g^*(-y) = \frac12 \lVert y \rVert^2 - \langle b, y \rangle$. The dual is
$$ \text{maximize } \langle b, y \rangle - \tfrac12 \lVert y \rVert^2 \quad \text{subject to} \quad \lVert A^{\mathsf T} y \rVert_\infty \le \tau . $$ {#eq:ldual-lasso-dual}
The objective is $\frac12 \lVert b \rVert^2 - \frac12 \lVert y - b \rVert^2$, so $y^*$ is the projection of $b$ onto a polyhedron. The second condition of @eq:ldual-fenchel-kkt gives $y^* = b - A x^*$, the residual. The first says that $\lvert (A^{\mathsf T} y^*)_i \rvert \le \tau$, with equality where $x^*_i \ne 0$. In particular $x^* = 0$ is the solution exactly when $y^* = b$ is dual feasible, that is, when $\lVert A^{\mathsf T} b \rVert_\infty \le \tau$. This gives the smallest $\tau$ for which the lasso returns the zero vector. The proximal methods of Chapter 10 solve the primal, and the dual gap tells them when to stop.

*Smooth duals.* If $f$ is $\mu$-strongly convex, its conjugate is differentiable and $\frac1\mu$-smooth, as stated in @sec:cvxf-conjugate. Then the dual function $-f^*(A^{\mathsf T} y) - g^*(-y)$ has a smooth part, and the minimizer $x(y) = \nabla f^*(A^{\mathsf T} y)$ of $f(x) - \langle A^{\mathsf T} y, x \rangle$ is given by a formula. For $f(x) = \frac12 \lVert x \rVert^2$ this is $x(y) = A^{\mathsf T} y$. Gradient methods on the dual, in Chapter 10, use this.

::: check chk:ldual-fenchel
Write the Fenchel dual of "minimize $\frac12 x^2 + \lvert x - 1 \rvert$ over $x \in \mathbb{R}$", with $A = 1$. Solve both problems and compare the values.
:::
