---
title: Several functions at once
---

Let $\Phi$ be a column of $N$ functions, and let $G(t)$ be an invertible $N \times N$ matrix. Then $\Phi^+ = G\Phi^-$ is a system in which each function on one side is a combination of all functions on the other side. The solution of @sec:rhpr-homogeneous used a logarithm of $G$ and the rule $e^{A + B} = e^A e^B$. For matrices this rule is false if $AB \ne BA$. So there is no formula with one integral. In this section $\Gamma$ is the unit circle.

## The factorization

For $N = 1$ the canonical solution gives $G = X^+ \, t^\kappa \, \frac{1}{t^\kappa X^-}$. The first factor extends to the inside without zeros. The last one extends to the outside without zeros, also at $\infty$. This form has a counterpart for matrices.

::: theorem thm:rhpr-birkhoff (Birkhoff factorization) {lean="none: the book states the theorem without a proof, and Mathlib has no factorization of matrix functions"}
Let $0 < \alpha < 1$, and let $G$ be an $N \times N$ matrix with entries in $C^\alpha(\Gamma)$ and $\det G(t) \ne 0$ for all $t$. Then there are integers $\kappa_1 \ge \kappa_2 \ge \dots \ge \kappa_N$ and matrices $X^+$ and $X^-$ with
$$ G(t) = X^+(t) \begin{pmatrix} t^{\kappa_1} & & \\ & \ddots & \\ & & t^{\kappa_N} \end{pmatrix} X^-(t) \qquad (|t| = 1) . $$ {#eq:rhpr-birkhoff}
The entries of $X^+$ extend to Hölder continuous functions for $|z| \le 1$ that are holomorphic for $|z| < 1$, and $\det X^+(z) \ne 0$ for $|z| \le 1$. The entries of $X^-$ extend to Hölder continuous functions for $|z| \ge 1$ that are holomorphic for $|z| > 1$ and at $\infty$, and $\det X^-(z) \ne 0$ for $|z| \ge 1$ and at $\infty$.
:::

We use this theorem without a proof. Josip Plemelj [@plemelj1908a] and George Birkhoff [@birkhoff1913b] found factorizations of this kind in their work on differential equations. The form for Hölder continuous matrices is in [@muskhelishvili1977].

A form @eq:rhpr-birkhoff is a **Birkhoff factorization** of $G$, and the integers $\kappa_1, \ldots, \kappa_N$ are the **partial indices** of $G$. Note the order of the factors. With $\Phi^+ = G\Phi^-$ the factor from the inside must stand on the left. Some books have the factors in the other order, and there the partial indices can be different numbers.

The factors are not unique. For $G = I$ each constant invertible matrix $X^+$ with $X^- = (X^+)^{-1}$ is possible. But the partial indices are unique, because they count solutions.

::: proposition prop:rhpr-partial-indices (The partial indices count solutions) {lean="none: rests on thm:rhpr-homogeneous"}
Let $G$ have the form @eq:rhpr-birkhoff, and let $m \in \mathbb{Z}$. The solutions of $\Phi^+ = G\Phi^-$ with $|\Phi(z)| \le M|z|^m$ for large $|z|$ form a space of the dimension
$$ d(m) = \sum_{j=1}^N \max(\kappa_j + m + 1, \, 0) . $$ {#eq:rhpr-count}
So the partial indices are determined by $G$, up to their order. If $\Phi(\infty) = 0$ is required ($m = -1$), only 0 is a solution if and only if all $\kappa_j \le 0$.
:::

::: proof
Let $u(z) = X^+(z)^{-1} \Phi(z)$ inside and $u(z) = X^-(z) \Phi(z)$ outside. This is a one to one map on the columns of functions that are holomorphic off the circle and continuous up to it from both sides. The matrices $X^-(z)$ and $X^-(z)^{-1}$ are bounded near $\infty$. So $u$ and $\Phi$ have the same bound $M|z|^m$ with different $M$. The equation $\Phi^+ = G\Phi^-$ becomes
$$ u_j^+ = t^{\kappa_j} \, u_j^- \qquad (j = 1, \ldots, N) . $$ {#eq:rhpr-uncoupled}
These are $N$ separate problems. By @thm:rhpr-homogeneous $u_j = X_j P_j$ with a polynomial $P_j$, where $X_j = 1$ inside and $X_j = z^{-\kappa_j}$ outside. The bound says $\deg P_j \le \kappa_j + m$. This gives $\max(\kappa_j + m + 1, 0)$ constants.

The difference $d(m) - d(m - 1)$ is the number of all $j$ with $\kappa_j \ge -m$. So the function $d$ determines how many $\kappa_j$ are equal to a given integer.
:::

The sum of the partial indices is the index of a function: $\kappa_1 + \dots + \kappa_N = \operatorname{wind} \det G$ (@exr:rhpr-determinant). For $N = 1$ there is nothing else. For $N \ge 2$ the sum does not determine the single numbers, and this makes matrices more difficult. By @prop:rhpr-index the sum does not change under small changes of $G$. The single partial indices can change.

## An example with numbers

::: example ex:rhpr-partial-indices (Partial indices jump)
Let $\varepsilon \in \mathbb{C}$ and
$$ G(t) = \begin{pmatrix} t & 0 \\ \varepsilon & \frac1t \end{pmatrix} . $$ {#eq:rhpr-triangular}
Then $\det G = 1$, so the sum of the partial indices is 0 for each $\varepsilon$.

*The case $\varepsilon = 0$.* Here $G$ is a diagonal matrix, and @eq:rhpr-birkhoff holds with $X^+ = X^- = I$. The partial indices are 1 and $-1$.

*The case $\varepsilon \ne 0$.* Now
$$ G(t) = \underbrace{\begin{pmatrix} t & 1 \\ \varepsilon & 0 \end{pmatrix}}_{X^+(t)} \; \underbrace{\begin{pmatrix} 1 & \frac{1}{\varepsilon t} \\ 0 & -\frac1\varepsilon \end{pmatrix}}_{X^-(t)} . $$ {#eq:rhpr-triangular-factors}
The product is $G$: its entries are $t \cdot 1$, $\frac{t}{\varepsilon t} - \frac1\varepsilon = 0$, $\varepsilon$ and $\frac1t$. The first factor is a polynomial in $t$ with the determinant $-\varepsilon$, and the second one is a polynomial in $\frac1t$ with the determinant $-\frac1\varepsilon$. So both partial indices are 0.

*The solutions.* For $\varepsilon = 0$ the solutions that are bounded at $\infty$ are $\big( c_0 + c_1 z, \, 0 \big)$ inside and $\big( c_1 + \frac{c_0}{z}, \, 0 \big)$ outside. For $c_1 = 0$ they tend to 0 at $\infty$. For $\varepsilon \ne 0$ the constant columns $u = (u_1, u_2)$ give the solutions
$$ \Phi(z) = \begin{pmatrix} u_1 z + u_2 \\ \varepsilon u_1 \end{pmatrix} \quad \text{inside} , \qquad \Phi(z) = \begin{pmatrix} u_1 + \frac{u_2}{z} \\ -\varepsilon u_2 \end{pmatrix} \quad \text{outside} . $$ {#eq:rhpr-triangular-solutions}
In both cases there are two constants. But for $\varepsilon \ne 0$ only $u = 0$ gives $\Phi(\infty) = 0$. A program that solves the linear equations for the Fourier coefficients (function `Count` of `examples/N24/rhp`) finds these dimensions $d(m)$:

| $m$ | $-3$ | $-2$ | $-1$ | 0 | 1 | 2 |
| --- | --- | --- | --- | --- | --- | --- |
| $\varepsilon = 0$ | 0 | 0 | 1 | 2 | 4 | 6 |
| $\varepsilon = 0.1$ and $\varepsilon = 1$ | 0 | 0 | 0 | 2 | 4 | 6 |

They agree with @eq:rhpr-count for $\kappa_j = 1, -1$ and for $\kappa_j = 0, 0$.
:::

The jump is shown in @fig:rhpr-partial. Its right side shows the price for a small $\varepsilon \ne 0$: one factor is large.

::: figure fig:rhpr-partial {fig=n24-rhpr-partial width=0.95}
Left: the partial indices of the matrix @eq:rhpr-triangular against $\varepsilon$. They are 1 and $-1$ for $\varepsilon = 0$ and 0 for all other values. Right: the largest absolute value of an entry of the factor $X^-$ in @eq:rhpr-triangular-factors on the circle. It is $\frac{1}{|\varepsilon|}$ for $|\varepsilon| \le 1$.
:::

The example has a consequence for equations and programs. Consider the problem $\Phi^+ = G\Phi^- + g$ with $\Phi(\infty) = 0$. In the variables of the proof it is $u_j^+ = t^{\kappa_j} u_j^- + (X^+)^{-1}g$ in the component $j$. By @thm:rhpr-nonhomogeneous it has exactly one solution for each Hölder continuous $g$ if and only if all $\kappa_j$ are 0. For $\varepsilon = 0$ the index of $\det G$ is 0, but the homogeneous problem has a solution, and there is one condition on $g$. For one function the index 0 is enough for exactly one solution. For several functions it is not. And for a small $\varepsilon \ne 0$ the solution exists, but by @eq:rhpr-triangular-factors it can be of the size $\frac{1}{|\varepsilon|}$. A computer that does not know $\varepsilon$ exactly cannot decide between the two cases.

## Orthogonal polynomials

Let $w > 0$ be a Hölder continuous weight on $\mathbb{R}$ that decreases faster than each power of $\frac{1}{|x|}$, for example $e^{-x^2}$, and let $n \ge 1$. Look for a $2 \times 2$ matrix $Y(z)$, holomorphic off $\mathbb{R}$ and continuous up to $\mathbb{R}$ from both sides, with
$$ Y^+(x) = Y^-(x) \begin{pmatrix} 1 & w(x) \\ 0 & 1 \end{pmatrix} , \qquad Y(z) \begin{pmatrix} z^{-n} & 0 \\ 0 & z^n \end{pmatrix} \to I \quad (z \to \infty) . $$ {#eq:rhpr-fik}
Here the plus side is the upper half-plane. The matrix of the jump stands on the right, so the rows of $Y$ are separate problems. Athanassios Fokas, Alexander Its and Alexander Kitaev found that this problem has exactly one solution. The entry $Y_{11}$ is the polynomial $\pi_n(x) = x^n + \dots$ that is orthogonal to all polynomials of smaller degree with the weight $w$ [@fokas1992].

We state this without a full proof, but we can see where the orthogonality comes from. The first row says that $Y_{11}$ has no jump. It is an entire function with $Y_{11} \sim z^n$, so it is a polynomial $\pi_n$. Then $Y_{12}^+ - Y_{12}^- = \pi_n w$, so
$$ Y_{12}(z) = \frac{1}{2\pi i} \int_{-\infty}^\infty \frac{\pi_n(x) \, w(x)}{x - z} \, dx . $$
We need $z^n Y_{12}(z) \to 0$. As in @eq:rhpr-moment-series this says that $\int \pi_n(x) \, x^m \, w(x) \, dx = 0$ for $m = 0, \ldots, n - 1$. Here the series need not converge, but the first $n$ terms with an error term are enough, because all moments of $w$ exist. So the conditions of @sec:rhpr-nonhomogeneous are here the orthogonality. The problem @eq:rhpr-fik contains the number $n$ only at $\infty$, and this is why it is used to study $\pi_n$ for large $n$.

::: check chk:rhpr-matrix
1. Find the partial indices of the diagonal matrix with the entries $\frac{2t - 1}{t + 3}$ and $\frac{1}{t^2}$.
2. How many solutions with $\Phi(\infty) = 0$ has the homogeneous problem if the partial indices are 2, 0 and $-3$? How many conditions must $g$ satisfy?
3. Let $G$ have the partial indices $\kappa_1, \ldots, \kappa_N$. What are the partial indices of $t^k G(t)$?
:::
