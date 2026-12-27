---
title: Equations of the first kind
---

We come to the second question of @sec:hske-opening: to find $f$ from $g = K f$. An equation
$$ \int_I k(x, y) \, f(y) \, dy = g(x) \qquad (x \in J) , $$ {#eq:hske-first-kind}
where the unknown $f$ stands only under the integral, is an **integral equation of the first kind**. In an equation of the second kind the term $u$ outside the integral holds the solution in place. Here it is missing, and this changes everything. The operator $K$ makes functions smoother and damps the direction $e_n$ by the factor $s_n$. To find $f$ we must undo this.

The singular value expansion says exactly when it is possible. As before, $k \in L^2(J \times I)$, and $s_n$, $e_n$, $\tilde e_n$ are as in @eq:hske-schmidt-operator. The null space of an operator is written $N(\cdot)$.

::: theorem thm:hske-picard (Picard's criterion) {lean="none: the library has no Schmidt expansion and no criterion of Picard"}
Let $g \in L^2(J)$.

1. The functions $\tilde e_n$ are a complete orthonormal system of $N(K^*)^\perp$, which is the closure of the range of $K$. The functions $e_n$ are a complete orthonormal system of $N(K)^\perp$.
2. The equation $K f = g$ has a solution $f \in L^2(I)$ if and only if
$$ g \perp N(K^*) \qquad \text{and} \qquad \sum_n \frac{|\langle \tilde e_n, g \rangle|^2}{s_n^2} < \infty . $$ {#eq:hske-picard}
3. If @eq:hske-picard holds, then
$$ f^\dagger = \sum_n \frac{\langle \tilde e_n, g \rangle}{s_n} \, e_n $$ {#eq:hske-picard-series}
is a solution. The set of all solutions is $f^\dagger + N(K)$, and $f^\dagger$ is the only solution in $N(K)^\perp$ and the only one with the least norm.
4. Suppose that $K$ has infinitely many singular values. Then there are $g \perp N(K^*)$ for which $K f = g$ has no solution. There is also no constant $C$ with $\lVert f \rVert \le C \lVert K f \rVert$ for all $f \in N(K)^\perp$.
:::

::: proof
*Part 1.* By @eq:hske-schmidt-operator $\lVert K f \rVert^2 = \sum s_n^2 |\langle e_n, f \rangle|^2$. So $K f = 0$ exactly when $f$ is orthogonal to all $e_n$. This says that $N(K)$ is the orthogonal complement of the closed span of the $e_n$. By @prop:hilb-perp-perp this closed span is $N(K)^\perp$. In the same way $K^* g = \sum s_n \langle \tilde e_n, g \rangle e_n$ shows that the closed span of the $\tilde e_n$ is $N(K^*)^\perp$. Each $\tilde e_n = K e_n / s_n$ is in the range of $K$, and each $K f$ is in the closed span of the $\tilde e_n$. So this span is the closure of the range.

*Parts 2 and 3.* Let $K f = g$. Then $g$ is in the range, so $g \perp N(K^*)$. Also $\langle \tilde e_n, g \rangle = \langle K^* \tilde e_n, f \rangle = s_n \langle e_n, f \rangle$. So $\sum |\langle \tilde e_n, g \rangle|^2 / s_n^2 = \sum |\langle e_n, f \rangle|^2 \le \lVert f \rVert^2$ is finite.

Now let @eq:hske-picard hold. The series for $f^\dagger$ converges in $L^2(I)$ by @lem:hilb-series, and $K f^\dagger = \sum \langle \tilde e_n, g \rangle \tilde e_n = g$, because $g \in N(K^*)^\perp$ and the $\tilde e_n$ are complete there. Any other solution is $f = f^\dagger + z$ with $z \in N(K)$. Since $f^\dagger \in N(K)^\perp$, we have $\lVert f \rVert^2 = \lVert f^\dagger \rVert^2 + \lVert z \rVert^2$. So $f^\dagger$ is the only solution with the least norm, and $f \in N(K)^\perp$ only for $z = 0$.

*Part 4.* Since $s_n \to 0$, there are indices $n_1 < n_2 < \cdots$ with $s_{n_j} \le 2^{-j}$. The function $g = \sum_j s_{n_j} \tilde e_{n_j}$ is in $N(K^*)^\perp$, and the sum in @eq:hske-picard has infinitely many terms equal to 1. So there is no solution. The functions $e_n \in N(K)^\perp$ have the norm 1, and $\lVert K e_n \rVert = s_n \to 0$. So no $C$ exists.
:::

The two conditions in @eq:hske-picard, or in short the second one, are **Picard's criterion**. It asks that the coefficients of $g$ fall faster than the singular values, so that the quotients are square summable. Part 4 says that the solution, where it exists, does not depend continuously on the data: if $g$ has an error $\delta \tilde e_n$, then the solution has the error
$$ \frac{\delta}{s_n} \, e_n . $$ {#eq:hske-amplify}
A problem with this property is called *ill-posed*. The smaller $s_n$ is, the worse this is. So the kernels that were best in the first part of the chapter are now the worst.

::: example ex:hske-differentiation (Differentiation)
The equation $V f = g$, that is $\int_0^x f(y) \, dy = g(x)$ on $[0, 1]$, says that $g(0) = 0$ and $f = g'$. So to solve it is to differentiate. Here $s_n = \frac{1}{\omega_n}$ with $\omega_n = (n - \frac12) \pi$, and $\tilde e_n = \sqrt2 \sin \omega_n x$. The error $\delta \sqrt2 \sin \omega_n x$ in $g$ becomes $\delta \omega_n \sqrt2 \cos \omega_n x$ in $f$. For $\delta = 0.001$ and $n = 100$ its norm is $0.001 \cdot 99.5 \pi = 0.3126$.

@exr:hske-picard-volterra shows that Picard's criterion for $V$ holds exactly when $g$ is absolutely continuous with $g(0) = 0$ and $g' \in L^2[0, 1]$. The singular values of $V$ fall only like $\frac1n$. This equation is only mildly ill-posed.
:::

For the Gaussian kernel the same effect is far stronger.

::: example ex:hske-gaussian-data (The Gaussian kernel with an error of $5 \cdot 10^{-7}$)
Let $G$ be the operator with the kernel $e^{-(x - y)^2}$ on $[0, 1]$, let $f(y) = y$, and let $g = G f$. We compute $g$ with a Gauss rule of 30 nodes, and at each node we add a random error between $-10^{-6}$ and $10^{-6}$. The norm of this error is $\delta = 4.8 \cdot 10^{-7}$. Then we take the first $m$ terms of @eq:hske-picard-series, once for the exact data and once for the data with errors. The numbers $g_m = \langle \tilde e_m, g \rangle$ are the coefficients.

| $m$ | $s_m$ | $\lvert g_m \rvert$, exact | $\lvert g_m \rvert$, with errors | error of $f$ after $m$ terms, exact | error of $f$ after $m$ terms, with errors |
| --- | --- | --- | --- | --- | --- |
| 1 | $0.865$ | $0.432$ | $0.432$ | $0.290$ | $0.290$ |
| 2 | $0.126$ | $0.0364$ | $0.0364$ | $0.0356$ | $0.0356$ |
| 3 | $8.56 \cdot 10^{-3}$ | $2.66 \cdot 10^{-4}$ | $2.66 \cdot 10^{-4}$ | $0.0173$ | $0.0173$ |
| 4 | $3.69 \cdot 10^{-4}$ | $6.37 \cdot 10^{-6}$ | $6.36 \cdot 10^{-6}$ | $0.00115$ | $0.00115$ |
| 5 | $1.17 \cdot 10^{-5}$ | $1.2 \cdot 10^{-8}$ | $1.19 \cdot 10^{-7}$ | $0.00054$ | $0.0092$ |
| 6 | $2.97 \cdot 10^{-7}$ | $1.6 \cdot 10^{-10}$ | $1.39 \cdot 10^{-7}$ | $0.000024$ | $0.47$ |
| 7 | $6.23 \cdot 10^{-9}$ | $1.3 \cdot 10^{-13}$ | $6.5 \cdot 10^{-8}$ | $0.000011$ | $10.5$ |
| 8 | $1.12 \cdot 10^{-10}$ | $1.3 \cdot 10^{-15}$ | $7.2 \cdot 10^{-9}$ | $0.0000004$ | $65.3$ |

The exact coefficients fall faster than $s_m$, as the criterion says. The coefficients of the errors do not fall with $s_m$: most of them are near $10^{-7}$, as @fig:hske-picard shows. From $m = 5$ on, the data contain mostly errors. With four terms the result is good, with five it is still useful, and from the sixth term on it is worthless.
:::

::: figure fig:hske-picard {fig=n24-hske-picard width=0.8}
The singular values $s_n$ of the kernel $e^{-(x-y)^2}$ (line), and the coefficients $|\langle \tilde e_n, g \rangle|$ for the exact data and for the data with errors of @ex:hske-gaussian-data. The scale is logarithmic. The coefficients of the data with errors stop falling near $10^{-7}$ and go above the line of the $s_n$.
:::

::: pitfall pit:hske-residual (A small residual proves nothing)
In @ex:hske-gaussian-data let $f_8$ be the sum of the first 8 terms for the data with errors. Its residual $\lVert G f_8 - g \rVert$ against these data is $3.9 \cdot 10^{-7}$, smaller than the size of the errors. But $\lVert f_8 - f \rVert = 65.3$. For an equation of the first kind a function can fit the data very well and be far from the solution. To test a program, use data from a known $f$ and compare with $f$.
:::

::: check chk:hske-picard
1. Let $K$ have the kernel $xy$ on $[0, 1]^2$. For which $g$ does $K f = g$ have a solution, and what is $f^\dagger$?
2. An operator has $s_n = 2^{-n}$. The data have an error of norm $10^{-3}$. How large can the error of the first 5 terms of @eq:hske-picard-series become through it?
3. Suppose that $K$ has only finitely many singular values. Which statement in part 4 of @thm:hske-picard is then false?
:::
