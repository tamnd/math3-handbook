---
title: Nyström's method
---

Let $k$ be a continuous function on $[a, b]^2$, real or complex, and let $(Ku)(x) = \int_a^b k(x, y) u(y) \, dy$. Take a rule with different nodes $x_1, \dots, x_n$ in $[a, b]$ and real weights $w_1, \dots, w_n$. In the operator $K$ we replace the integral by the rule. This gives the operator
$$ (K_n u)(x) = \sum_{j=1}^n w_j \, k(x, x_j) \, u(x_j) , \qquad u \in C[a, b] . $$ {#eq:nyst-operator}
The **Nyström method**, or Nyström's method, solves $u_n - K_n u_n = g$ in place of $u - Ku = g$. A parameter $\lambda$ as in Chapter 2 is a part of $k$ here.

The operator $K_n$ needs the values of $u$ at single points. So we work in $C[a, b]$ with the maximum norm. A function in $L^2(a, b)$ has no values at points, and $K_n$ makes no sense there. On $C[a, b]$ the operator is bounded, and
$$ \lVert K_n \rVert = \max_{a \le x \le b} \, \sum_{j=1}^n |w_j| \, |k(x, x_j)| . $$ {#eq:nyst-operator-norm}
Indeed the sum is a bound. For a fixed $x$ a continuous function $u$ with $|u| \le 1$ can take any $n$ values of modulus at most 1 at the nodes, so the bound is reached. The range of $K_n$ is spanned by the $n$ functions $k(\cdot, x_j)$. So $K_n$ has finite rank, and it is compact.

## The system

::: proposition prop:nyst-system (The operator and the matrix) {lean="none: the library has no quadrature rules for integral equations"}
Let $A$ be the $n \times n$ matrix with the entries $a_{ij} = w_j k(x_i, x_j)$, and let $g \in C[a, b]$.

1. If $u_n \in C[a, b]$ solves $u_n - K_n u_n = g$, then the numbers $z_i = u_n(x_i)$ solve
$$ z_i - \sum_{j=1}^n w_j k(x_i, x_j) z_j = g(x_i) , \qquad i = 1, \dots, n . $$ {#eq:nyst-system}
2. If $z_1, \dots, z_n$ solve @eq:nyst-system, then
$$ u_n(x) = g(x) + \sum_{j=1}^n w_j k(x, x_j) z_j $$ {#eq:nyst-interpolation}
solves $u_n - K_n u_n = g$, and $u_n(x_i) = z_i$.
3. The operator $I - K_n$ is a bijection of $C[a, b]$ exactly when the matrix $I - A$ is invertible.
4. In this case $\lVert (I - A)^{-1} \rVert \le \lVert (I - K_n)^{-1} \rVert$ and $\lVert I - A \rVert \le 1 + \lVert K_n \rVert$, where the matrices have the norm that belongs to the maximum norm on $\mathbb{C}^n$.
:::

::: proof
1. Put $x = x_i$ into the equation.

2. The function @eq:nyst-interpolation is continuous. At $x = x_i$ its value is $g(x_i) + \sum_j w_j k(x_i, x_j) z_j = z_i$ by @eq:nyst-system. So we can write $u_n(x_j)$ for $z_j$ in @eq:nyst-interpolation, and this is $u_n = g + K_n u_n$.

3. Parts 1 and 2 give a bijection between the solutions $u_n$ of the equation and the solutions $z$ of the system with the right side $b = (g(x_i))_i$. If $I - A$ is invertible, then the system has exactly one solution for each $b$, so the equation has exactly one for each $g$. Conversely let $I - K_n$ be a bijection and let $b \in \mathbb{C}^n$. The nodes are different, so there is a $g \in C[a, b]$ with $g(x_i) = b_i$. The equation has a solution for this $g$, so the system has one for $b$. A square matrix that is onto is invertible.

4. For $b \in \mathbb{C}^n$ let $g$ be the function with $g(x_i) = b_i$ that is linear between neighboring nodes and constant outside them. Then $\lVert g \rVert = \max_i |b_i|$. The vector $z = (I - A)^{-1} b$ has the entries $u_n(x_i)$ with $u_n = (I - K_n)^{-1} g$. So $\max_i |z_i| \le \lVert u_n \rVert \le \lVert (I - K_n)^{-1} \rVert \max_i |b_i|$. The second bound is @eq:nyst-operator-norm at the points $x = x_i$.
:::

The formula @eq:nyst-interpolation is a part of the method. It gives $u_n$ at all points with the information that $g$ and $k$ contain. A curve through the points $(x_i, z_i)$ would not use this information. @fig:nyst-interpolant shows it for the equation of Section 1 and three nodes.

::: figure fig:nyst-interpolant {fig=n24-nyst-interpolant width=0.62}
The equation of @sec:nyst-opening with the trapezoid rule and 2 steps. The dots are the three numbers $z_j$, and the curve through them is $u_2$ from @eq:nyst-interpolation. The dashed curve is the solution $e^x$. The curve $u_2$ is as smooth as the solution, though it comes from three numbers.
:::

::: algorithm alg:nyst-solve (Nyström's method)
Input: a continuous kernel `k`, a rule `r` with the nodes `r.X` and the weights `r.W`, and a function `g`. Output: the values of $u_n$ at the nodes, and then $u_n(x)$ for each $x$.

The first step fills the matrix $I - A$ of @eq:nyst-system and solves the system by elimination with row exchanges.

```go file=examples/N24/nystrom/nystrom.go region=solve
b := make([]float64, len(r.X))
for i, x := range r.X {
    b[i] = g(x)
}
u := layers.Solve(Matrix(k, r), b)
```

The second step is @eq:nyst-interpolation.

```go file=examples/N24/nystrom/nystrom.go region=at
u := s.G(x)
for j, y := range s.R.X {
    u += s.R.W[j] * s.K(x, y) * s.U[j]
}
return u
```

The first step costs $n^2$ values of the kernel and about $\frac13 n^3$ multiplications. Each point of the second step costs $n$ values of the kernel.
:::

The matrix $I - A$ is also the matrix of @alg:fdet-matrix. So one elimination gives the solution and an approximation of the determinant $D$. The method is the algorithm @alg:fred-nystrom of N7, where it was used without a proof. Part 4 says that the system is as well conditioned as the equation: if $\lVert K_n \rVert$ and $\lVert (I - K_n)^{-1} \rVert$ stay bounded, then so do the condition numbers of the matrices. For the kernel of Section 1 and the trapezoid rule with 1 to 64 steps the condition numbers in the maximum norm are between 5.0 and 6.8.

The planned volume *Randomized Numerical Linear Algebra* uses the name of Nyström for another method. There a large matrix is replaced by one of low rank, made from a few of its columns.

## The operators do not converge in the norm

If $\lVert K_n - K \rVert$ tended to 0, then the Neumann series would give the convergence of the solutions in one line. This does not happen, for no kernel and no sequence of rules.

::: proposition prop:nyst-no-norm (No convergence in the norm) {lean="none: the library has no quadrature rules for integral equations"}
Let $k$ be continuous on $[a, b]^2$, and let $K_n$ belong to a rule with finitely many nodes. Then
$$ \lVert K_n - K \rVert \ge \lVert K \rVert = \max_{a \le x \le b} \int_a^b |k(x, y)| \, dy . $$
:::

::: proof
Let $M = \max |k|$. The function $x \mapsto \int_a^b |k(x, y)| \, dy$ is continuous. Let $x_0$ be a point where it has its largest value $m$. For $\lVert u \rVert \le 1$ we have $|(Ku)(x)| \le m$ for all $x$, so $\lVert K \rVert \le m$.

Let $0 < \delta < 1$. The function $s(y) = \overline{k(x_0, y)} \, / \, (|k(x_0, y)| + \delta)$ is continuous with $|s| \le 1$. Choose a continuous function $\eta$ with $0 \le \eta \le 1$ that is 0 at all nodes and 1 outside some small intervals around the nodes with the total length $\delta$. Let $u = \eta s$. Then $\lVert u \rVert \le 1$. The number $p = |k(x_0, y)|$ satisfies $\frac{p^2}{p + \delta} \ge p - \delta$. So
$$ (Ku)(x_0) = \int_a^b \eta(y) \, \frac{|k(x_0, y)|^2}{|k(x_0, y)| + \delta} \, dy \ge \int_a^b \big( |k(x_0, y)| - \delta \big) \, dy - M \delta = m - (b - a + M) \delta . $$
Here the term $M\delta$ is for the small intervals, where $1 - \eta$ is not 0. Since $\delta$ is arbitrary, $\lVert K \rVert \ge m$. But $u = 0$ at the nodes, so $K_n u = 0$. The same function $u$ gives $\lVert (K_n - K) u \rVert \ge m - (b - a + M) \delta$, and $\lVert K_n - K \rVert \ge m = \lVert K \rVert$.
:::

The function $u$ of the proof is close to 1 in size and has a narrow valley at each node. The rule sees only the bottoms of the valleys. For more nodes the valleys are at other places, and there is always such a function. But the function depends on $n$. For a *fixed* continuous function $u$ the sums converge to the integral, because the valleys of one function cannot follow the nodes. The next section uses only this.

::: check chk:nyst-method
1. Write down @eq:nyst-system for the constant kernel $k = c$ and a rule with $\sum_j w_j = b - a$. Solve it for $g = 1$. For which $c$ does it have no solution?
2. Two nodes of a rule are equal. What goes wrong in the proof of part 3 of @prop:nyst-system? How do you repair the rule?
3. A friend says: "I use splines through the numbers $z_i$, because the solution is smooth." What does @eq:nyst-interpolation give that the splines do not?
:::
