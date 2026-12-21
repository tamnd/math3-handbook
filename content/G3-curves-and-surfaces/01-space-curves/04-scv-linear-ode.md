---
title: Linear differential equations
---

The Frenet equations say how the frame changes when $\kappa$ and $\tau$ are known. To build a curve from given $\kappa$ and $\tau$, we must solve them for the frame. They form a linear system of nine equations, one for each coordinate of $\mathbf{T}$, $\mathbf{N}$ and $\mathbf{B}$. N1 proved existence and uniqueness for one equation $y' = f(x, y)$ on a short interval (@thm:picard-lindelof). For a linear system the same method gives more: a solution on the whole interval on which the coefficients are defined. This section proves that.

## Vectors and matrices of functions

A function $X : [a, b] \to \mathbb{R}^n$ is continuous, differentiable or integrable when each coordinate is, and its derivative and integral are taken coordinate by coordinate. Two facts on lengths are needed. First, for a continuous $\mathbf{f}$ on $[a, b]$,
$$ \Big\lVert \int_a^b \mathbf{f}(u)\,du \Big\rVert \le \int_a^b \lVert \mathbf{f}(u) \rVert\,du . $$ {#eq:scv-integral-norm}
To see it, let $\mathbf{w}$ be the integral on the left. Then $\lVert \mathbf{w} \rVert^2 = \int_a^b \mathbf{f}(u) \cdot \mathbf{w}\,du \le \lVert \mathbf{w} \rVert \int_a^b \lVert \mathbf{f}(u) \rVert\,du$ by the Cauchy-Schwarz inequality, and we divide by $\lVert \mathbf{w} \rVert$ if it is not $0$. Second, for a matrix $A = (a_{ij})$ let $\lVert A \rVert = (\sum_{i,j} a_{ij}^2)^{1/2}$. The Cauchy-Schwarz inequality, applied to each row, gives $\lVert A\mathbf{x} \rVert \le \lVert A \rVert\,\lVert \mathbf{x} \rVert$.

## Existence and uniqueness

::: theorem thm:scv-linear-ode (Linear systems)
Let $A : [a, b] \to \mathbb{R}^{n \times n}$ and $\mathbf{c} : [a, b] \to \mathbb{R}^n$ be continuous, let $s_0 \in [a, b]$ and $X_0 \in \mathbb{R}^n$. Then there is exactly one differentiable function $X : [a, b] \to \mathbb{R}^n$ with
$$ X'(s) = A(s)X(s) + \mathbf{c}(s) \quad\text{for all } s \in [a, b] , \qquad X(s_0) = X_0 . $$ {#eq:scv-linear-system}
The solution is of class $C^1$, and if $A$ and $\mathbf{c}$ are of class $C^k$, then $X$ is of class $C^{k+1}$.
:::

::: proof
*Step 1: the integral form.* A continuous $X$ solves @eq:scv-linear-system if and only if
$$ X(s) = X_0 + \int_{s_0}^s \big(A(u)X(u) + \mathbf{c}(u)\big)\,du \quad\text{for all } s \in [a, b] . $$ {#eq:scv-integral-form}
If $X$ solves the system, then $X'$ is continuous and we integrate it by @thm:ftc-second. If $X$ satisfies @eq:scv-integral-form, then the integrand is continuous, so $X$ is differentiable with $X' = AX + \mathbf{c}$ by @thm:ftc-first, and $X(s_0) = X_0$.

*Step 2: the iterates.* Let $X_0(s) = X_0$ for all $s$, and
$$ X_{k+1}(s) = X_0 + \int_{s_0}^s \big(A(u)X_k(u) + \mathbf{c}(u)\big)\,du . $$
Each $X_k$ is continuous on $[a, b]$, by induction. Let $M$ be the largest value of $\lVert A(s) \rVert$ on $[a, b]$ and $C$ the largest value of $\lVert X_1(s) - X_0(s) \rVert$.

*Step 3: the differences shrink.* We show by induction on $k$ that for all $s \in [a, b]$,
$$ \lVert X_{k+1}(s) - X_k(s) \rVert \le C\,\frac{M^k |s - s_0|^k}{k!} . $$ {#eq:scv-picard-bound}
For $k = 0$ this is the definition of $C$. If it holds for $k - 1$, then $X_{k+1}(s) - X_k(s) = \int_{s_0}^s A(u)\big(X_k(u) - X_{k-1}(u)\big)\,du$, and by @eq:scv-integral-norm, for $s \ge s_0$,
$$ \lVert X_{k+1}(s) - X_k(s) \rVert \le \int_{s_0}^s M \cdot C\,\frac{M^{k-1}(u - s_0)^{k-1}}{(k-1)!}\,du = C\,\frac{M^k (s - s_0)^k}{k!} . $$
The case $s < s_0$ is the same with the limits of integration exchanged.

*Step 4: the iterates converge.* By @eq:scv-picard-bound each coordinate of $X_{k+1} - X_k$ has size at most $C(M(b - a))^k/k!$ on $[a, b]$, and these numbers form a convergent series, with the sum $Ce^{M(b - a)}$. By the Weierstrass M-test (@thm:weierstrass-m-test) the sums $X_k = X_0 + \sum_{j<k}(X_{j+1} - X_j)$ converge uniformly on $[a, b]$ to a continuous function $X$.

*Step 5: the limit is a solution.* Since $\lVert A(X_k - X) \rVert \le M \lVert X_k - X \rVert$, the integrands $AX_k + \mathbf{c}$ converge uniformly to $AX + \mathbf{c}$. By @thm:uniform-limit-integral we may pass to the limit under the integral in the definition of $X_{k+1}$, and $X$ satisfies @eq:scv-integral-form. By Step 1 it solves the system.

*Step 6: uniqueness.* Let $Y$ be a second solution and $D$ the largest value of $\lVert X(s) - Y(s) \rVert$. Both satisfy @eq:scv-integral-form, so $X - Y = \int_{s_0}^s A(X - Y)$. The induction of Step 3 gives $\lVert X(s) - Y(s) \rVert \le D M^k|s - s_0|^k/k!$ for every $k$, and the right side tends to $0$. So $X = Y$.

*Step 7: smoothness.* $X' = AX + \mathbf{c}$ is continuous. If $A$ and $\mathbf{c}$ are of class $C^k$ and $X$ is of class $C^j$ with $j \le k$, then $AX + \mathbf{c}$ is of class $C^j$, so $X$ is of class $C^{j+1}$. Starting from $j = 1$ we reach $j = k + 1$.
:::

The same theorem holds for a matrix unknown, as in $F' = K(s)F$ with $F(s) \in \mathbb{R}^{3 \times 3}$. We read $F$ as a vector of nine numbers, and the products $K F$ are linear in it. That is how the next section uses it.

Two features separate the linear case from the general one. The solution exists on the whole interval $[a, b]$, however long, because the bound @eq:scv-picard-bound uses no box around $X_0$. And the constant $M$ bounds $A$, while N1 needed a Lipschitz constant of the right side; for a linear right side these are the same thing.

::: example ex:scv-picard-exponential (Iterates for a constant matrix)
Let $A$ be a constant matrix, $\mathbf{c} = \mathbf{0}$ and $s_0 = 0$. Then $X_1(s) = X_0 + sAX_0$, $X_2(s) = X_0 + sAX_0 + \frac{s^2}{2}A^2X_0$, and by induction
$$ X_k(s) = \Big(I + sA + \frac{s^2A^2}{2!} + \dots + \frac{s^kA^k}{k!}\Big)X_0 . $$
These are the partial sums of the series of the [[matrix-exponential|matrix exponential]] (@def:matrix-exponential), and the solution is $X(s) = e^{sA}X_0$. For $A = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ and $X_0 = (1, 0)$ the solution is $(\cos s, \sin s)$, the unit circle run at unit speed.
:::

## The general theorem

For a right side that is not linear the solution may stop before the end of the interval: the solution $y = 1/(1 - x)$ of $y' = y^2$, $y(0) = 1$, tends to infinity as $x \to 1$. The general theorem is local.

::: theorem thm:scv-picard-lindelof (Picard and Lindelöf for systems)
Let $U \subseteq \mathbb{R}^n$ be open, $J$ an open interval and $\mathbf{f} : J \times U \to \mathbb{R}^n$ continuous, with $\lVert \mathbf{f}(s, \mathbf{x}) - \mathbf{f}(s, \mathbf{y}) \rVert \le L \lVert \mathbf{x} - \mathbf{y} \rVert$ for all $s \in J$ and $\mathbf{x}, \mathbf{y} \in U$. For each $s_0 \in J$ and $X_0 \in U$ there is an interval $[s_0 - h, s_0 + h]$ with $h > 0$ on which $X' = \mathbf{f}(s, X)$, $X(s_0) = X_0$ has exactly one solution. If $\mathbf{f}$ is of class $C^k$ with $k \ge 1$, the solution is a $C^k$ function of $s$, $s_0$ and $X_0$ together.
:::

::: lean thm:scv-picard-lindelof
:::

The first part has the proof of @thm:picard-lindelof, with lengths of vectors in place of absolute values, and the bounds of Step 3 above. The second part, the smooth dependence on the initial values, takes more work; N4 proves it. This book uses the theorem in Chapter 8, where geodesics solve a system that is not linear, and the smooth dependence makes the exponential map smooth. In Mathlib the hypothesis of the theorem is the structure `IsPicardLindelof`.

::: check chk:scv-linear-ode
1. Compute the first three Picard iterates for $y' = 2sy$, $y(0) = 1$, and guess the solution.
2. Why does the system $X' = A(s)X$, $X(s_0) = \mathbf{0}$ have only the solution $X = \mathbf{0}$?
3. Let $X$ and $Y$ solve $X' = A(s)X$. Show that if $X(s_1) = Y(s_1)$ for one $s_1 \in [a, b]$, then $X = Y$ on $[a, b]$.
:::
