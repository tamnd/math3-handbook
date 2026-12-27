---
title: Hadamard's inequality and the series
---

We return to a continuous kernel $k$ on $[a, b]^2$, and we look for the limit of the determinants of @sec:fdet-opening. If we expand $\det(I - \lambda K_n)$ in powers of $\lambda$, each coefficient becomes an integral. To add up the limits we need a bound for determinants of any size, much better than the $n!$ terms of the determinant suggest.

::: theorem thm:fdet-hadamard-inequality (Hadamard's inequality) {lean="none: the library has only the bound with n factorial terms"}
Let $A = (a_{ij})$ be a complex $n \times n$ matrix. Then
$$ |\det A| \le \prod_{i=1}^n \Big( \sum_{j=1}^n |a_{ij}|^2 \Big)^{1/2} . $$
In particular $|\det A| \le M^n n^{n/2}$ if $|a_{ij}| \le M$ for all $i, j$.
:::

::: proof
If the rows are linearly dependent, then $\det A = 0$. Otherwise the method of Gram and Schmidt (@alg:cip-gram-schmidt) gives orthonormal vectors $q_1, \dots, q_n$ of $\mathbb{C}^n$ such that the row $i$ of $A$ is $\sum_{j \le i} l_{ij} q_j$. In matrices $A = LQ$, where $L = (l_{ij})$ is lower triangular and $Q$ has the rows $q_j$. The matrix $Q$ is unitary, so $|\det Q| = 1$ and $|\det A| = \prod_i |l_{ii}|$. The squared length of the row $i$ of $A$ is $\sum_{j \le i} |l_{ij}|^2 \ge |l_{ii}|^2$.
:::

For real numbers this **inequality of Hadamard** has a picture (@fig:fdet-hadamard). The number $|\det A|$ is the volume of the parallelepiped with the rows of $A$ as edges, and the right side is the volume of a box with edges of the same lengths at right angles.

::: figure fig:fdet-hadamard {fig=n24-fdet-hadamard width=0.82}
Left: the parallelepiped with the edges $u = (2, 0, 0)$, $v = (1, 1.6, 0)$, $w = (0.6, 0.5, 1.3)$. Its volume is the determinant $4.16$. Right: the box with edges of the same lengths at right angles. Its volume is about $5.72$.
:::

## Fredholm's series

For points $x_1, \dots, x_n$ and $y_1, \dots, y_n$ in $[a, b]$ we write
$$ k\binom{x_1, \dots, x_n}{y_1, \dots, y_n} = \det \big( k(x_i, y_j) \big)_{i, j \le n} . $$

::: definition def:fdet-determinant (Fredholm determinant)
Let $k$ be continuous on $[a, b]^2$. The **Fredholm determinant** of $k$ is the function
$$ D(\lambda) = \sum_{n=0}^\infty \frac{(-\lambda)^n}{n!} \, c_n , \qquad c_n = \int_a^b \!\! \cdots \! \int_a^b k\binom{x_1, \dots, x_n}{x_1, \dots, x_n} \, dx_1 \cdots dx_n , \quad c_0 = 1 . $$ {#eq:fdet-series}
If we compare kernels, we write $D_k$ for $D$.
:::

The first terms are
$$ D(\lambda) = 1 - \lambda \int_a^b k(x, x) \, dx + \frac{\lambda^2}{2} \int_a^b \!\! \int_a^b \big( k(x, x) \, k(y, y) - k(x, y) \, k(y, x) \big) \, dx \, dy - \cdots $$
The task @exr:fred-fredholm1903 has this series on $[0, 1]$. Now we prove that it is the limit of the finite determinants. We do this for any rule of integration and also let the kernel vary, since we need both later. Let a *convergent sequence of rules* be nodes $x_{n,i} \in [a, b]$ and real weights $w_{n,i}$, $1 \le i \le N_n$, with $\sum_i |w_{n,i}| \le W$ for all $n$ and
$$ \sum_{i=1}^{N_n} w_{n,i} \, f(x_{n,i}) \to \int_a^b f(x) \, dx \qquad \text{for each continuous } f . $$ {#eq:fdet-rules}
The sums with the step $\frac{b-a}{n}$ are such rules, with $W = b - a$. So are the rules of Gauss: their weights are positive with the sum $b - a$, and they are exact for polynomials of degree less than $2n$.

::: theorem thm:fdet-limit (The series and the matrices) {lean="none: the library has no Fredholm determinants"}
Let $k$ be continuous on $[a, b]^2$ with $|k| \le M$.

1. The series @eq:fdet-series converges for each $\lambda \in \mathbb{C}$, and $D$ is an entire function.
2. Let a convergent sequence of rules be given, and let $k_n$ be continuous kernels with $k_n \to k$ uniformly. Then
$$ \det \big( I - \lambda \, ( k_n(x_{n,i}, x_{n,j}) \, w_{n,j} )_{i, j \le N_n} \big) \to D_k(\lambda) $$
uniformly on each bounded set of numbers $\lambda$.
3. If $k_n \to k$ uniformly, then $D_{k_n} \to D_k$ uniformly on each bounded set.
:::

::: proof
*Part 1.* By @thm:fdet-hadamard-inequality $|c_m| \le (b - a)^m M^m m^{m/2}$. Since $m! \ge (m/e)^m$, the term $m$ of the series is at most $\big( \frac{e (b - a) M |\lambda|}{\sqrt m} \big)^m$. For $m \ge 4 e^2 (b - a)^2 M^2 |\lambda|^2$ this is at most $2^{-m}$. So the series converges uniformly on bounded sets, and $D$ is entire by @thm:cif-weierstrass.

*Part 2.* Let $B$ be a matrix of size $N$. By @prop:eig-charpoly-coefficients the coefficient of $(-\lambda)^m$ in $\det(I - \lambda B)$ is the sum of the principal minors of size $m$ of $B$. For $B = (k_n(x_i, x_j) w_j)$ the minor with the indices $i_1 < \dots < i_m$ is $w_{i_1} \cdots w_{i_m} \, k_n\binom{x_{i_1}, \dots, x_{i_m}}{x_{i_1}, \dots, x_{i_m}}$. This number does not change if we permute the indices, and with two equal indices the determinant is 0. So
$$ \det(I - \lambda B) = \sum_{m \ge 0} \frac{(-\lambda)^m}{m!} \, c_{m,n} , \qquad c_{m,n} = \sum_{i_1, \dots, i_m = 1}^{N_n} w_{i_1} \cdots w_{i_m} \, k_n\binom{x_{i_1}, \dots, x_{i_m}}{x_{i_1}, \dots, x_{i_m}} . $$ {#eq:fdet-minor-sum}
There are no terms for $m > N_n$, since then two indices are equal.

Fix $m$. We show that $c_{m,n} \to c_m$. The function $F_n(t_1, \dots, t_m) = k_n\binom{t_1, \dots, t_m}{t_1, \dots, t_m}$ converges uniformly on $[a, b]^m$ to the function $F$ for the kernel $k$. The sum of the products $|w_{i_1} \cdots w_{i_m}|$ is at most $W^m$, so we may replace $F_n$ by $F$. If $F$ is a product $f_1(t_1) \cdots f_m(t_m)$, the sum is a product of $m$ sums, and @eq:fdet-rules gives the limit $\int F$. By @cor:sw-several-variables each continuous $F$ is a uniform limit of polynomials, and these are sums of such products. Since the weights have the bound $W^m$, the limit is $\int F = c_m$ for each continuous $F$.

Let $M' \ge \max|k_n|$ for all $n$. As in part 1, the term $m$ of @eq:fdet-minor-sum is at most $\big( \frac{eWM'|\lambda|}{\sqrt m} \big)^m$ for all $n$. For $|\lambda| \le R$ choose $m_0$ so that the sum of these bounds over $m > m_0$ is less than $\varepsilon$, also for $D_k$. The finitely many terms $m \le m_0$ converge uniformly for $|\lambda| \le R$. So the difference is less than $3\varepsilon$ for large $n$.

*Part 3.* The integrals $c_m$ for $k_n$ converge to those for $k$, since the integrands converge uniformly. The bound for the sum over $m > m_0$ is as in part 2.
:::

The theorem applies to degenerate kernels and gives the promised link. Let $k(x, y) = \sum_i a_i(x) b_i(y)$ and $A_{ij} = \int b_i a_j$. The matrix $(k(x_r, x_s) w_s)$ is a product $PQ$ with $P = (a_i(x_r))$ and $Q = (b_i(x_s) w_s)$. By @lem:fdet-sylvester $\det(I - \lambda PQ) = \det(I - \lambda QP)$, and the entries of $QP$ are $\sum_s w_s b_i(x_s) a_j(x_s) \to A_{ij}$. So
$$ D(\lambda) = \det(I - \lambda A) \qquad \text{for } k(x, y) = \sum_{i=1}^N a_i(x) \, b_i(y) . $$ {#eq:fdet-degenerate-determinant}

::: example ex:fdet-zero-corner (A continuous kernel with $D = 1$)
Let $k$ be continuous on $[0, 1]^2$ with $k(x, y) = 0$ for $y \ge x$, for example $k(x, y) = \max(x - y, 0)$. For $x_1 \le x_2 \le \dots \le x_n$ the matrix $(k(x_i, x_j))$ has zeros on and above the diagonal, so its determinant is 0. For another order of the points the determinant is the same. So $c_n = 0$ for all $n \ge 1$ and $D(\lambda) = 1$. This is a Volterra equation (@def:volt-equation). By @thm:volt-resolvent it has one solution for each $\lambda$, and this agrees with $D(\lambda) \ne 0$.
:::

::: algorithm alg:fdet-matrix (The determinant of a kernel by a matrix)
Input: a continuous kernel $k$ on $[a, b]^2$, a number $\lambda$, and a rule with nodes $x_i$ and weights $w_i$. Output: an approximation of $D(\lambda)$.

1. Form the matrix with the entries $\delta_{ij} - \lambda \, k(x_i, x_j) \, w_j$.
2. Compute its determinant by elimination with row exchanges: the product of the pivots, with the sign of the exchanges.

This is the body of the function `Det(k, r, lambda)` in the package `examples/N24/fredholm`. The lists `r.X` and `r.W` are the nodes and the weights of the rule, and `k` is the kernel. The function `eliminate` returns the product of the pivots with the sign.

```go file=examples/N24/fredholm/fredholm.go region=matrix
n := len(r.X)
m := make([][]complex128, n)
for i := range m {
    m[i] = make([]complex128, n)
    for j := range m[i] {
        m[i][j] = -lambda * complex(k(r.X[i], r.X[j])*r.W[j], 0)
    }
    m[i][i]++
}
return eliminate(m)
```
:::

::: example ex:fdet-exponential (Four nodes are enough)
Take $k(x, y) = e^{xy}$ on $[0, 1]$ and $\lambda = \frac12$. With the rules of Gauss with 1, 2, 3 and 4 nodes, @alg:fdet-matrix gives $.357987$, $.307424$, $.305825$ and $.305786$. With 5 nodes or more the six digits $.305786$ do not change. For this smooth kernel the error falls fast. Section 12.4 proves how fast, by a method of F. Bornemann [@bornemann2010].
:::

## How fast the determinant grows

An entire function is of order $\rho$ if its maximum $M(r)$ on $|\lambda| = r$ grows roughly like $e^{r^\rho}$ (@def:ent-order). By @thm:ent-hadamard the order limits the number of zeros and the shape of the function. A smoother kernel has smaller coefficients $c_n$, and so a smaller order.

::: proposition prop:fdet-order (The order of the determinant) {lean="none: the library has neither Fredholm determinants nor the order of an entire function"}
Let $k$ be continuous on $[a, b]^2$. Then $D$ has order at most $2$. If there are $L > 0$ and $0 < \alpha \le 1$ with $|k(x, y) - k(x', y)| \le L |x - x'|^\alpha$ for all $x, x', y$, then $D$ has order at most
$$ \frac{2}{1 + 2\alpha} . $$
The same holds if $k$ satisfies the condition in the variable $y$.
:::

::: proof
Put $\alpha = 0$ and $L = 2M$ in the first case, so the inequality for $k$ is true in both cases. Let $n \ge 2$ and $x_1 < \dots < x_n$, with $\delta_i = x_{i+1} - x_i$. In the matrix $(k(x_i, x_j))$ subtract the row $n - 1$ from the row $n$, then the row $n - 2$ from the row $n - 1$, and so on. The determinant does not change. The row $i + 1$ now has entries of size at most $L\delta_i^\alpha$, and the first row has entries of size at most $M$. By @thm:fdet-hadamard-inequality
$$ \Big| k\binom{x_1, \dots, x_n}{x_1, \dots, x_n} \Big| \le M L^{n-1} n^{n/2} \Big( \prod_{i=1}^{n-1} \delta_i \Big)^\alpha \le M L^{n-1} n^{n/2} \Big( \frac{b - a}{n - 1} \Big)^{\alpha(n - 1)} . $$
The last step is the inequality between the geometric and the arithmetic mean, with $\sum \delta_i \le b - a$. The determinant is the same for each order of the points, so the bound holds for all of them. Now $n^{\alpha n} \le (en)^\alpha (n-1)^{\alpha(n-1)}$ and $n! \ge (n/e)^n$. So there is a $C > 0$ with
$$ \frac{|c_n|}{n!} \le \Big( \frac{C}{n^s} \Big)^n , \qquad s = \frac12 + \alpha , \quad n \ge 1 . $$ {#eq:fdet-coefficient-bound}

*From the coefficients to the growth.* Let $|\lambda| \leq r$ and $r \ge 1$. The terms with $n^s \ge 2Cr$ are at most $2^{-n}$ in size, so their sum is at most 1. There are at most $(2Cr)^{1/s}$ other values of $n \ge 1$. For $t > 0$ the function $t \log(Cr) - st \log t$ has its maximum at $\log t = \frac1s \log(Cr) - 1$, and the maximum is $st = \frac se (Cr)^{1/s}$. So
$$ |D(\lambda)| \le 2 + (2Cr)^{1/s} \, \exp\Big( \frac se \, (Cr)^{1/s} \Big) . $$
For each $\varepsilon > 0$ this is less than $\exp(r^{1/s + \varepsilon})$ for large $r$. So the order is at most $\frac1s = \frac{2}{1 + 2\alpha}$. For the condition in $y$ subtract columns.
:::

For a Lipschitz kernel ($\alpha = 1$) the order is at most $\frac23$. The kernel $\min(x, y) - xy$ is Lipschitz, and its determinant $\frac{\sin\sqrt\lambda}{\sqrt\lambda}$ has order $\frac12$. The bound is not exact here, but it is less than 1, and this is what @sec:fdet-traces needs. @fig:fdet-coefficients compares a smooth kernel with one that is not smooth.

::: figure fig:fdet-coefficients {fig=n24-fdet-coefficients width=0.82}
The size of the coefficients $\frac{c_n}{n!}$ on a logarithmic scale. Dots: the kernel $\sum_{j \ge 1} j^{-3/2} \cos 2\pi j(x - y)$, which is continuous but not smooth. Squares: the smooth kernel $e^{xy}$, for $n \le 5$. Dashed: the bound $\frac{n^{n/2}}{n!} M^n$ from Hadamard's inequality, with $M = e$ for the kernel $e^{xy}$.
:::

::: pitfall pit:fdet-diagonal (The diagonal counts)
Two kernels that differ only on the diagonal give the same operator, since the diagonal has measure 0. But the integrals $c_n$ use the values $k(x_i, x_i)$. For a continuous kernel these values are fixed by the others. For a kernel with a jump on the diagonal you have to choose them, and $D$ depends on the choice (@exr:fdet-step). For $\log|x - y|$ there is no choice at all, and the series has no meaning. @sec:fdet-regularized repairs this.
:::

::: check chk:fdet-series
1. Compute $c_0$, $c_1$, $c_2$ for $k(x, y) = x + y$ on $[0, 1]$. Show that $c_n = 0$ for $n \ge 3$, and write $D(\lambda)$.
2. Let $A$ be an $n \times n$ matrix with entries of size at most 1. Compare the bound of @thm:fdet-hadamard-inequality with the bound $n!$ from the formula with permutations for $n = 4$ and $n = 10$.
3. Let $k_h(x, y) = k(x, y) + h$ with a constant $h$. Why does $D_{k_h}(\lambda) \to D_k(\lambda)$ as $h \to 0$?
:::
