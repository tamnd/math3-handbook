---
title: Linear systems and the Lyapunov equation
---

Take $\mathbf{x}' = A\mathbf{x}$ with
$$ A = \begin{pmatrix} 0 & 1 \\ -2 & -3 \end{pmatrix} , $$
whose eigenvalues are $-1$ and $-2$. Every solution tends to $\mathbf{0}$, so a Lyapunov function should exist. The first try is $V = \lVert \mathbf{x} \rVert^2$, with $\dot V = 2 \mathbf{x} \cdot A\mathbf{x} = -2 x_1 x_2 - 6 x_2^2$. At $\mathbf{x} = (1, -0.2)$ this is $0.16 > 0$: the solution through this point moves away from $\mathbf{0}$ for a moment. So the Euclidean norm is not a Lyapunov function, and we need a quadratic form that fits $A$. This section shows that such a form exists exactly when all eigenvalues of $A$ have negative real parts, and how to compute it.

## The Lyapunov equation

Let $P$ be a real [[symmetric-matrix|symmetric matrix]] and $V(\mathbf{x}) = \mathbf{x}^{\mathsf T} P \mathbf{x}$. Along the solutions of $\mathbf{x}' = A\mathbf{x}$,
$$ \dot V(\mathbf{x}) = (A\mathbf{x})^{\mathsf T} P \mathbf{x} + \mathbf{x}^{\mathsf T} P A \mathbf{x} = \mathbf{x}^{\mathsf T} \big( A^{\mathsf T} P + P A \big) \mathbf{x} . $$
So $V$ is a strict Lyapunov function at $\mathbf{0}$ on $\mathbb{R}^n$ when $P$ is [[positive-definite|positive definite]] and $A^{\mathsf T} P + PA$ is negative definite. This leads us to prescribe the right side. For a symmetric $n \times n$ matrix $Q$, the linear equation
$$ A^{\mathsf T} P + P A = -Q $$ {#eq:lyap-equation}
in the unknown matrix $P$ is the **Lyapunov equation** of $A$ and $Q$. If $P$ solves it, so does $P^{\mathsf T}$, since $Q$ is symmetric.

::: example ex:lyap-equation-2x2 (Solving the equation by hand)
For the matrix $A$ above and $Q = I$, write $P = \begin{pmatrix} a & b \\ b & c \end{pmatrix}$. Then
$$ A^{\mathsf T} P = \begin{pmatrix} -2b & -2c \\ a - 3b & b - 3c \end{pmatrix} , $$
and $PA$ is its transpose. The three entries of @eq:lyap-equation on and above the diagonal are
$$ -4b = -1 , \qquad a - 3b - 2c = 0 , \qquad 2b - 6c = -1 . $$
So $b = \frac14$, $c = \frac14$ and $a = \frac54$. The leading minors $\frac54$ and $\frac54 \cdot \frac14 - \frac1{16} = \frac14$ are positive, so $P$ is positive definite by @thm:positive-definite-tests. The left panel of @fig:lyap-quadratic shows the ellipses $\mathbf{x}^{\mathsf T} P \mathbf{x} = c$, which the orbits cross inward.
:::

::: theorem thm:lyap-equation (The Lyapunov equation)
Let $A$ be a real $n \times n$ matrix. The following are equivalent.

1. Every eigenvalue of $A$ has a negative real part.
2. For every symmetric positive definite $Q$, the equation @eq:lyap-equation has exactly one solution $P$, and $P$ is symmetric and positive definite.
3. For some symmetric positive definite $Q$, the equation @eq:lyap-equation has a symmetric positive definite solution $P$.

When they hold, the solution is
$$ P = \int_0^\infty e^{tA^{\mathsf T}} Q \, e^{tA} \, dt . $$ {#eq:lyap-integral}
:::

::: proof
Plan: under 1 the integral converges and solves the equation; conversely, an eigenvector turns the equation into a sign condition on its eigenvalue.

From 1 to 2. Choose $\alpha > 0$ such that every eigenvalue of $A$ has real part less than $-\alpha$. The matrix $B = A + \alpha I$ has the eigenvalues $\lambda + \alpha$, all with negative real parts, so $e^{tB} \to 0$ as $t \to \infty$ by @cor:jor-stability. A continuous function on $[0, \infty)$ that tends to $0$ is bounded, so $\lVert e^{tB} \rVert \le M$ for all $t \ge 0$. Since $A$ and $\alpha I$ commute, $e^{tA} = e^{-\alpha t} e^{tB}$ by @lem:lsys-exp-commute, and $\lVert e^{tA} \rVert \le M e^{-\alpha t}$. The same bound holds for $e^{tA^{\mathsf T}} = (e^{tA})^{\mathsf T}$. So the integrand of @eq:lyap-integral is bounded by $M^2 \lVert Q \rVert e^{-2\alpha t}$, and the integral converges.

The matrix $P$ is symmetric, since the integrand is. For $\mathbf{x} \ne \mathbf{0}$,
$$ \mathbf{x}^{\mathsf T} P \mathbf{x} = \int_0^\infty (e^{tA}\mathbf{x})^{\mathsf T} Q (e^{tA}\mathbf{x}) \, dt > 0 , $$
since the integrand is continuous, never negative, and positive at $t = 0$. So $P$ is positive definite. By @prop:lsys-exp-derivative and the product rule,
$$ \frac{d}{dt} \Big( e^{tA^{\mathsf T}} Q e^{tA} \Big) = A^{\mathsf T} \big( e^{tA^{\mathsf T}} Q e^{tA} \big) + \big( e^{tA^{\mathsf T}} Q e^{tA} \big) A . $$
Integrate from $0$ to $T$ and let $T \to \infty$. The left side gives $e^{TA^{\mathsf T}} Q e^{TA} - Q \to -Q$, and the right side gives $A^{\mathsf T} P + PA$. So $P$ solves @eq:lyap-equation.

For uniqueness, let $X$ solve $A^{\mathsf T} X + XA = 0$. Then $\frac{d}{dt} \big( e^{tA^{\mathsf T}} X e^{tA} \big) = e^{tA^{\mathsf T}} (A^{\mathsf T} X + XA) e^{tA} = 0$, so $e^{tA^{\mathsf T}} X e^{tA} = X$ for all $t$. The left side tends to $0$, so $X = 0$. The difference of two solutions of @eq:lyap-equation is such an $X$.

From 2 to 3. Take $Q = I$.

From 3 to 1. Let $\lambda \in \mathbb{C}$ be an eigenvalue of $A$ with an eigenvector $\mathbf{v} \in \mathbb{C}^n$, and write $\mathbf{v}^* = \overline{\mathbf{v}}^{\mathsf T}$. Since $A$ is real, $\mathbf{v}^* A^{\mathsf T} = (A\mathbf{v})^* = \overline{\lambda} \mathbf{v}^*$. Multiply @eq:lyap-equation by $\mathbf{v}^*$ on the left and by $\mathbf{v}$ on the right:
$$ (\overline{\lambda} + \lambda) \, \mathbf{v}^* P \mathbf{v} = -\mathbf{v}^* Q \mathbf{v} . $$
With $\mathbf{v} = \mathbf{a} + i\mathbf{b}$ for real $\mathbf{a}$, $\mathbf{b}$, a symmetric real $P$ gives $\mathbf{v}^* P \mathbf{v} = \mathbf{a}^{\mathsf T} P \mathbf{a} + \mathbf{b}^{\mathsf T} P \mathbf{b}$, which is positive since $\mathbf{v} \ne \mathbf{0}$. The same holds for $Q$. So $2 \operatorname{Re} \lambda = -\mathbf{v}^* Q \mathbf{v} / \mathbf{v}^* P \mathbf{v} < 0$.
:::

The step from 3 to 1 says more: one positive definite $P$ with $A^{\mathsf T} P + PA$ negative definite certifies that all eigenvalues lie in the left half plane, without computing them. For a matrix with an eigenvalue of positive real part the equation can still have a solution, but it is not positive definite. For the saddle $A = \operatorname{diag}(2, -1)$ and $Q = I$, the solution is $P = \operatorname{diag}(-\frac14, \frac12)$. For a center the solution is not unique: when $A$ has the eigenvalues $\pm i\omega$, the left side of @eq:lyap-equation vanishes for some $P \ne 0$ (@exr:lyap-sylvester).

## Linearization again

The theorem of Chapter 9 on attracting equilibria says that $\mathbf{p}$ is asymptotically stable when every eigenvalue of $D\mathbf{f}(\mathbf{p})$ has a negative real part. The Lyapunov equation gives a second proof, with an explicit Lyapunov function. We write $\lVert P \rVert$ for the [[operator-norm|operator norm]].

::: corollary cor:lyap-linearization (A quadratic Lyapunov function from the linearization)
Let $\mathbf{f}$ be of class $C^1$ on the open set $W \subseteq \mathbb{R}^n$, let $\mathbf{p} \in W$ be an equilibrium, and suppose that every eigenvalue of $A = D\mathbf{f}(\mathbf{p})$ has a negative real part. Let $P$ solve $A^{\mathsf T} P + PA = -I$. Then $V(\mathbf{x}) = (\mathbf{x} - \mathbf{p})^{\mathsf T} P (\mathbf{x} - \mathbf{p})$ is a strict Lyapunov function for $\mathbf{f}$ on some ball $B_\rho$ about $\mathbf{p}$, and $\mathbf{p}$ is asymptotically stable.
:::

::: proof
By @thm:lyap-equation, $P$ is symmetric and positive definite, so $V$ satisfies condition 1 of @def:lyap-function on all of $\mathbb{R}^n$. Write $\mathbf{y} = \mathbf{x} - \mathbf{p}$ and $\mathbf{f}(\mathbf{x}) = A\mathbf{y} + \mathbf{g}(\mathbf{x})$. Since $\mathbf{f}(\mathbf{p}) = \mathbf{0}$,
$$ \mathbf{g}(\mathbf{x}) = \int_0^1 \big( D\mathbf{f}(\mathbf{p} + s\mathbf{y}) - A \big) \mathbf{y} \, ds , $$
so $\lVert \mathbf{g}(\mathbf{x}) \rVert \le \omega(r) \lVert \mathbf{y} \rVert$ for $\lVert \mathbf{y} \rVert \le r$ and each $r > 0$ with $\overline{B}_r \subseteq W$, where $\omega(r)$ is the largest value of $\lVert D\mathbf{f}(\mathbf{z}) - A \rVert$ on $\overline{B}_r$. As $D\mathbf{f}$ is continuous, $\omega(r) \to 0$ as $r \to 0$. Now $\nabla V(\mathbf{x}) = 2P\mathbf{y}$, and
$$ \dot V(\mathbf{x}) = 2 \mathbf{y}^{\mathsf T} P A \mathbf{y} + 2 \mathbf{y}^{\mathsf T} P \mathbf{g}(\mathbf{x}) = -\lVert \mathbf{y} \rVert^2 + 2 \mathbf{y}^{\mathsf T} P \mathbf{g}(\mathbf{x}) \le \big( -1 + 2 \lVert P \rVert \omega(r) \big) \lVert \mathbf{y} \rVert^2 , $$
where $2 \mathbf{y}^{\mathsf T} P A \mathbf{y} = \mathbf{y}^{\mathsf T} (A^{\mathsf T} P + PA) \mathbf{y}$. Choose $\rho > 0$ with $\overline{B}_\rho \subseteq W$ and $\omega(\rho) < 1 / (4 \lVert P \rVert)$. Then $\dot V \le -\frac12 \lVert \mathbf{y} \rVert^2 < 0$ on $B_\rho$ minus $\mathbf{p}$, and @thm:lyap-asymptotic applies.
:::

::: lean cor:lyap-linearization
:::

The corollary gives more than the theorem of Chapter 9: it gives the decay rate (@exr:lyap-exponential), and with @prop:lyap-sublevel it gives a region in the basin.

::: example ex:lyap-pendulum-quadratic (The damped pendulum)
For $x_1' = x_2$, $x_2' = -\sin x_1 - \frac12 x_2$ the linearization at $\mathbf{0}$ is $A = \begin{pmatrix} 0 & 1 \\ -1 & -\frac12 \end{pmatrix}$, with the eigenvalues $(-1 \pm i\sqrt{15})/4$. The method of @ex:lyap-equation-2x2 gives
$$ P = \begin{pmatrix} 9/4 & 1/2 \\ 1/2 & 2 \end{pmatrix} . $$
The derivative of $V = \mathbf{x}^{\mathsf T} P \mathbf{x}$ along the nonlinear field is $2 \mathbf{x}^{\mathsf T} P \mathbf{f}(\mathbf{x})$. A program finds that it is negative on the ellipses $V = c$ for $0 < c < c_1 \approx 9.28$, and that it vanishes at a point of the ellipse $V = c_1$. By @prop:lyap-sublevel, with $U = \{ V < c_1 \}$, each closed ellipse $V \le c$ with $c < c_1$ lies in the basin of $\mathbf{0}$. The right panel of @fig:lyap-quadratic shows it. The program samples $2000$ levels and $720$ angles, so this is a computation and not a proof. @exr:lyap-pendulum-level asks for a proof for a smaller $c$.
:::

::: figure fig:lyap-quadratic {fig=n4-lyap-quadratic width=1.0}
Quadratic Lyapunov functions from @eq:lyap-equation with $Q = I$. Left: $A = \begin{pmatrix} 0 & 1 \\ -2 & -3 \end{pmatrix}$ and the ellipses $\mathbf{x}^{\mathsf T} P \mathbf{x} = c$ for $c = 0.25$, $0.5$, $1$ and $1.5$, crossed inward by the orbits of $\mathbf{x}' = A\mathbf{x}$. Right: the damped pendulum of @ex:lyap-pendulum-quadratic. Its $\dot V$ is negative on the ellipses with $c < c_1 \approx 9.28$ and vanishes at the marked point of the ellipse $c = c_1$ (accent).
:::

## Solving the equation by a program

The equation @eq:lyap-equation is linear in the $n^2$ entries of $P$. Its entry $(i, j)$ reads
$$ \sum_{k=1}^n \big( a_{ki} \, p_{kj} + p_{ik} \, a_{kj} \big) = -q_{ij} . $$
For $n = 2$ or $n = 3$ this is a system of $4$ or $9$ equations, which [[gaussian-elimination|Gaussian elimination]] solves.

::: algorithm alg:lyap-solve (The Lyapunov equation as a linear system)
1. input: a real $n \times n$ matrix $A$ and a symmetric $n \times n$ matrix $Q$
2. number the unknown $p_{kj}$ as $kn + j$, for $k, j = 0$ to $n - 1$
3. for each pair $(i, j)$, write the equation of entry $(i, j)$ as row $in + j$ of an $n^2 \times (n^2 + 1)$ matrix. For each $k$ add $a_{ki}$ in column $kn + j$ and $a_{kj}$ in column $in + k$, and put $-q_{ij}$ in the last column
4. solve by Gaussian elimination with [[partial-pivoting|partial pivoting]]; if a pivot is smaller than $10^{-12}$ times the largest coefficient, report that the equation has no unique solution
5. return $P$ with the entries $(p_{ij} + p_{ji})/2$
6. test whether $P$ is positive definite by the [[cholesky-factorization|Cholesky factorization]] (@thm:cholesky): it exists with positive pivots exactly when $P$ is positive definite
:::

The Go package `lyapunov` has steps 2 to 5 as `Solve` and step 6 as `PosDef`. Steps 2 and 3 are these lines.

```go file=examples/N4/lyapunov/lyapunov.go region=lyap-solve
m := n * n
M := make([][]float64, m)
for i := 0; i < n; i++ {
    for j := 0; j < n; j++ {
        // equation (i, j): sum_k A[k][i] P[k][j] + P[i][k] A[k][j] = -Q[i][j]
        row := make([]float64, m+1)
        for k := 0; k < n; k++ {
            row[k*n+j] += A[k][i]
            row[i*n+k] += A[k][j]
        }
        row[m] = -Q[i][j]
        M[i*n+j] = row
    }
}
```

The tests check `Solve` against @ex:lyap-equation-2x2 and against the pendulum of @ex:lyap-pendulum-quadratic. They also use the matrix $\begin{pmatrix} -1 & 2 & 0 \\ 0 & -1 & 2 \\ 0 & 0 & -1 \end{pmatrix}$, where the solution is $P = \begin{pmatrix} \frac12 & \frac12 & \frac12 \\ \frac12 & \frac32 & 2 \\ \frac12 & 2 & \frac92 \end{pmatrix}$ and the residual is below $10^{-12}$. For the saddle $\operatorname{diag}(2, -1)$ they check that $P$ is not positive definite, and for the center with the eigenvalues $\pm i$ that the method reports a singular system. The method takes of the order of $n^6$ operations, which is fine for small $n$. For large $n$ there are methods of order $n^3$ that first bring $A$ to triangular form.

::: check chk:lyap-linear
1. Solve $A^{\mathsf T} P + PA = -I$ for $A = \operatorname{diag}(-1, -3)$.
2. For which real $a$ does $A = \begin{pmatrix} a & 1 \\ 0 & -1 \end{pmatrix}$ give a positive definite solution of $A^{\mathsf T} P + PA = -I$?
3. Why is the solution of @eq:lyap-equation symmetric when it is unique?
:::
