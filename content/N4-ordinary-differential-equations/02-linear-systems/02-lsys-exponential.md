---
title: The exponential solves the system
---

A1 defined the exponential of a square matrix by the series $e^A = \sum_{k \ge 0} A^k/k!$ (@def:matrix-exponential), and proved in @thm:linear-ode that $e^{tA}\mathbf{x}_0$ is the only solution of $\mathbf{x}' = A\mathbf{x}$ with $\mathbf{x}(0) = \mathbf{x}_0$. That proof used the convergence entry by entry and the derivative of power series. This section gives the proof again with norms. The norm makes the estimates short, and the same estimates come back in Chapters 4 and 5.

## Convergence in the operator norm

We give $\mathbb{R}^n$ the Euclidean norm and the $n \times n$ matrices the operator norm $\lVert A \rVert$ of @def:operator-norm. By @prop:rn-operator-norm-rules, $\lVert AB \rVert \le \lVert A \rVert \lVert B \rVert$, so $\lVert A^k \rVert \le \lVert A \rVert^k$ for each $k$. Then
$$ \sum_{k = 0}^{\infty} \Big\lVert \frac{A^k}{k!} \Big\rVert \le \sum_{k = 0}^{\infty} \frac{\lVert A \rVert^k}{k!} = e^{\lVert A \rVert} , $$
so the series of $e^A$ converges absolutely. The space of $n \times n$ matrices has finite dimension, so it is complete in each norm, and by @thm:nsp-absolute-series the series converges, with
$$ \lVert e^A \rVert \le e^{\lVert A \rVert} . $$ {#eq:lsys-exp-bound}
A sequence of matrices converges in the operator norm exactly when it converges entry by entry, so this is the matrix of A1.

::: lemma lem:lsys-exp-commute (The exponential of a sum)
If $AB = BA$, then $e^{A + B} = e^A e^B$.
:::

::: proof
Since $A$ and $B$ commute, the binomial formula holds: $(A + B)^k = \sum_{j = 0}^{k} \binom{k}{j} A^j B^{k - j}$. So
$$ \frac{(A + B)^k}{k!} = \sum_{j = 0}^{k} \frac{A^j}{j!} \cdot \frac{B^{k - j}}{(k - j)!} , $$
and $\sum_k (A + B)^k/k!$ is the Cauchy product of the two series $\sum_j A^j/j!$ and $\sum_m B^m/m!$. Both converge absolutely. The proof of @thm:cauchy-product works without change for absolutely convergent series of matrices, with the norm in place of the absolute value and $\lVert XY \rVert \le \lVert X \rVert \lVert Y \rVert$ in place of $|xy| = |x||y|$. So the Cauchy product converges to the product of the sums, $e^A e^B$.
:::

::: lean lem:lsys-exp-commute
:::

For each $s$ and $t$ the matrices $sA$ and $tA$ commute, so the lemma gives
$$ e^{(s + t)A} = e^{sA} e^{tA}, \qquad e^{tA} e^{-tA} = e^{0} = I . $$ {#eq:lsys-group}
So each $e^{tA}$ is invertible, with the inverse $e^{-tA}$. The family $t \mapsto e^{tA}$ turns sums of times into products of matrices, as $e^{ta}$ does for numbers. @pit:dyn-exp-sum showed that the lemma fails without $AB = BA$.

## The derivative

::: proposition prop:lsys-exp-derivative (The derivative of $e^{tA}$)
For each real $n \times n$ matrix $A$, the function $t \mapsto e^{tA}$ is differentiable on $\mathbb{R}$, and
$$ \frac{d}{dt} e^{tA} = A e^{tA} = e^{tA} A . $$
:::

::: proof
The series of $e^{hA}$ gives
$$ \Big\lVert e^{hA} - I - hA \Big\rVert \le \sum_{k = 2}^{\infty} \frac{|h|^k \lVert A \rVert^k}{k!} \le \frac{(|h| \lVert A \rVert)^2}{2} e^{|h| \lVert A \rVert} , $$
since $1/k! \le 1/(2 \cdot (k - 2)!)$ for $k \ge 2$. Divide by $|h|$: the quotient $(e^{hA} - I)/h$ tends to $A$ as $h \to 0$. By @eq:lsys-group,
$$ \frac{e^{(t + h)A} - e^{tA}}{h} = e^{tA} \, \frac{e^{hA} - I}{h} = \frac{e^{hA} - I}{h} \, e^{tA} , $$
and the right sides tend to $e^{tA}A$ and $Ae^{tA}$. Multiplication by the fixed matrix $e^{tA}$ is continuous, so the limits exist and are equal.
:::

::: lean prop:lsys-exp-derivative
:::

## Existence and uniqueness

::: theorem thm:lsys-exp-solution (The solution of $\mathbf{x}' = A\mathbf{x}$)
Let $A$ be a real $n \times n$ matrix, $t_0 \in \mathbb{R}$ and $\mathbf{x}_0 \in \mathbb{R}^n$. The function
$$ \mathbf{x}(t) = e^{(t - t_0)A} \mathbf{x}_0 $$ {#eq:lsys-exp-solution}
solves $\mathbf{x}' = A\mathbf{x}$ on $\mathbb{R}$ with $\mathbf{x}(t_0) = \mathbf{x}_0$. On each interval $J$ that contains $t_0$, it is the only solution with this initial value.
:::

::: proof
By @prop:lsys-exp-derivative and the chain rule, $\mathbf{x}'(t) = Ae^{(t - t_0)A}\mathbf{x}_0 = A\mathbf{x}(t)$, and $\mathbf{x}(t_0) = I\mathbf{x}_0 = \mathbf{x}_0$.

Let $\mathbf{y}$ be a solution on $J$ with $\mathbf{y}(t_0) = \mathbf{x}_0$, and put $\mathbf{z}(t) = e^{-(t - t_0)A}\mathbf{y}(t)$. The product rule holds for a matrix function times a vector function, with the factors in their order, since each entry is a sum of products of real functions. So
$$ \mathbf{z}'(t) = -Ae^{-(t - t_0)A}\mathbf{y}(t) + e^{-(t - t_0)A}A\mathbf{y}(t) = \mathbf{0} , $$
because $A$ commutes with $e^{-(t - t_0)A}$. Each entry of $\mathbf{z}$ has the derivative $0$ on the interval $J$, so $\mathbf{z}$ is constant, $\mathbf{z}(t) = \mathbf{z}(t_0) = \mathbf{x}_0$. Multiply by $e^{(t - t_0)A}$: $\mathbf{y}(t) = \mathbf{x}(t)$.
:::

::: lean thm:lsys-exp-solution
:::

The proof needs neither the theorem of Picard and Lindelöf nor a Lipschitz constant, and it gives more than that theorem: the solution exists for all $t$. A nonlinear system can lose its solutions in finite time, as $y' = y^2$ does, and Chapter 3 studies when this happens. A linear system can not: by @eq:lsys-exp-bound, $\lVert \mathbf{x}(t) \rVert \le e^{|t - t_0| \lVert A \rVert} \lVert \mathbf{x}_0 \rVert$, so a solution grows at most exponentially.

::: corollary cor:lsys-solution-space (The space of solutions)
The solutions of $\mathbf{x}' = A\mathbf{x}$ on $\mathbb{R}$ form a vector space of dimension $n$. For each $t_0$, the map that sends a solution $\mathbf{x}$ to its value $\mathbf{x}(t_0)$ is an isomorphism onto $\mathbb{R}^n$.
:::

::: proof
The map is linear. By @thm:lsys-exp-solution it is onto, since $e^{(t - t_0)A}\mathbf{x}_0$ has the value $\mathbf{x}_0$, and it is one to one, since a solution with the value $\mathbf{0}$ at $t_0$ is the zero solution.
:::

The columns of $e^{tA}$ are the solutions with the initial values $\mathbf{e}_1, \dots, \mathbf{e}_n$ at $t = 0$. They form a basis of the space of solutions, and $e^{tA}$ is the solution of the matrix equation $X' = AX$ with $X(0) = I$. Any other matrix $X(t)$ whose columns are $n$ independent solutions is $X(t) = e^{tA}X(0)$, by the theorem applied to each column. Chapter 5 calls such a matrix a fundamental matrix, and uses it for systems with variable coefficients.

By @prop:jor-det-exp, $\det e^{tA} = e^{t \operatorname{tr} A}$. The map $\mathbf{x}_0 \mapsto e^{tA}\mathbf{x}_0$ sends the solutions at time $0$ to the solutions at time $t$, and it multiplies all volumes by $e^{t \operatorname{tr} A}$. A system with trace $0$ keeps volumes. Chapter 4 proves the same for nonlinear systems, with the divergence of the field in place of the trace.

::: pitfall pit:lsys-variable-coefficients
For one equation $x' = a(t)x$, the solution is $e^{\int_0^t a} x_0$. For a system with a variable matrix the analogous formula $e^{B(t)}\mathbf{x}_0$ with $B(t) = \int_0^t A(s) \, ds$ is false in general. Take $A(t) = \begin{bmatrix} 1 & t \\ 0 & 0 \end{bmatrix}$ and $\mathbf{x}_0 = (0, 1)$. The system is $x_1' = x_1 + t x_2$, $x_2' = 0$, with the solution $x_2 = 1$ and $x_1 = e^t - 1 - t$. Here $B(t) = \begin{bmatrix} t & t^2/2 \\ 0 & 0 \end{bmatrix}$ satisfies $B^2 = tB$, so $e^{B(t)} = I + \frac{e^t - 1}{t} B(t)$, and its value at $\mathbf{x}_0$ has the first entry $t(e^t - 1)/2$. At $t = 1$ the two first entries are $0.718$ and $0.859$. The formula fails because $A(t)$ and $B(t)$ do not commute. Chapter 5 treats variable coefficients.
:::

::: check chk:lsys-exponential
1. Compute $e^{tA}$ for $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ from the series, and check that $\frac{d}{dt}e^{tA} = Ae^{tA}$.
2. Show that $\lVert e^{tA}\mathbf{x}_0 \rVert \ge e^{-|t| \lVert A \rVert} \lVert \mathbf{x}_0 \rVert$. Can a solution of $\mathbf{x}' = A\mathbf{x}$ that is not zero ever reach $\mathbf{0}$?
3. If $\operatorname{tr} A = 0$, what is $\det e^{tA}$?
:::
