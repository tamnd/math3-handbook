---
title: Splittings and convergence
---

Suppose we have a guess $x$ for the solution of $Ax = b$, and a matrix $M$ that is close to $A$ but easy to invert, such as the diagonal of $A$. The residual $r = b - Ax$ measures how far the guess is from solving the system. The error $e = x^{*} - x$ solves $Ae = r$. Instead we solve $M d = r$ and take $x + d$ as the next guess. If $M = A$, this gives the answer in one step. If $M$ is only close to $A$, we repeat.

## Splittings

::: definition def:itm-splitting (Splitting)
A **splitting** of a square matrix $A$ is a way to write $A = M - N$ with $M$ invertible. The iteration of the splitting is
$$ M x_{k + 1} = N x_k + b , \qquad \text{that is,} \qquad x_{k + 1} = x_k + M^{-1}(b - A x_k) , $$ {#eq:itm-splitting}
and $G = M^{-1} N = I - M^{-1} A$ is its [iteration matrix]{.idx}.
:::

::: lean def:itm-splitting
:::

The two forms in @eq:itm-splitting agree because $N = M - A$. If $Ax^{*} = b$, then $M x^{*} = N x^{*} + b$, so the solution is a fixed point. Subtract the two equations to get the error $e_k = x^{*} - x_k$:
$$ e_{k + 1} = G e_k , \qquad e_k = G^{k} e_0 . $$ {#eq:itm-error}
Every step multiplies the error by the same matrix. Two demands pull in opposite directions. A system with the matrix $M$ must be cheap to solve, so $M$ should be diagonal or triangular. And $G = I - M^{-1}A$ must be small, so $M$ should be close to $A$.

Example: the simplest choice is $M = \tau^{-1} I$ for a number $\tau > 0$. Then @eq:itm-splitting is [Richardson iteration]{.idx}, $x_{k + 1} = x_k + \tau (b - A x_k)$, which Richardson used in 1910 for stresses in a dam [@richardson1911]. Its iteration matrix is $G = I - \tau A$.

Non-example: $A = M - N$ with $M = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$ is not a splitting, whatever $N$ is, because this $M$ is singular, and @eq:itm-splitting does not define $x_{k + 1}$.

## When the iteration converges

::: theorem thm:itm-splitting-converges (Convergence of a splitting) {lean="none: Mathlib has Gelfand's formula in a Banach algebra, but not its form for the eigenvalues of a matrix and the bound with rho plus epsilon"}
Let $A = M - N$ be a splitting of an invertible matrix and $G = M^{-1} N$. The iteration @eq:itm-splitting converges to $x^{*} = A^{-1} b$ for every $b$ and every start $x_0$ if and only if $\rho(G) < 1$. In this case, for every $\varepsilon > 0$ there is a constant $C$ with
$$ \lVert e_k \rVert \le C (\rho(G) + \varepsilon)^{k} \lVert e_0 \rVert \qquad \text{for all } k . $$
:::

::: proof
Suppose $\rho(G) < 1$, and let $\varepsilon > 0$ with $\rho(G) + \varepsilon < 1$. By Gelfand's formula (@thm:man-gelfand), $\lVert G^{k} \rVert^{1/k} \to \rho(G)$, so $\lVert G^{k} \rVert \le (\rho(G) + \varepsilon)^{k}$ for all $k$ larger than some $k_0$. Let $C$ be the largest of 1 and the numbers $\lVert G^{k} \rVert / (\rho(G) + \varepsilon)^{k}$ for $k \le k_0$. Then @eq:itm-error gives the bound, and $e_k \to 0$.

Conversely, suppose $\rho(G) \ge 1$. Let $\lambda$ be an eigenvalue with $\lvert \lambda \rvert \ge 1$ and $v = a + \mathrm{i} c$ an eigenvector, with $a, c$ real. Then $G^{k} v = \lambda^{k} v$ does not tend to 0. Since $G^{k} v = G^{k} a + \mathrm{i}\, G^{k} c$ and $G$ is real, $G^{k} a$ or $G^{k} c$ does not tend to 0. Take $x_0 = x^{*} - a$ or $x_0 = x^{*} - c$ to get a real start for which $e_k$ does not tend to 0.
:::

The number $\rho(G)$ is the [asymptotic rate]{.idx} of the iteration: in the long run each step multiplies the error by about $\rho(G)$. Each step gains about $-\log_{10} \rho(G)$ decimal digits, and $d$ digits need about
$$ k \approx \frac{d \ln 10}{-\ln \rho(G)} $$ {#eq:itm-steps}
steps. If $\rho(G) = 1 - \delta$ with small $\delta$, then $-\ln \rho(G) \approx \delta$, and the count is about $2.3 d / \delta$. The gap $\delta = 1 - \rho(G)$ is what we measure in the next sections.

::: example ex:itm-richardson (The best Richardson step)
Let $A$ be symmetric positive definite with eigenvalues $\lambda_1 \le \dots \le \lambda_n$. The eigenvalues of $G = I - \tau A$ are $1 - \tau\lambda_i$, so
$$ \rho(G) = \max(\lvert 1 - \tau\lambda_1 \rvert, \lvert 1 - \tau\lambda_n \rvert) . $$
As $\tau$ grows from 0, the first term falls and the second rises. The iteration converges for $0 < \tau < 2/\lambda_n$, and $\rho$ is least when $1 - \tau\lambda_1 = \tau\lambda_n - 1$, that is, $\tau = 2/(\lambda_1 + \lambda_n)$. Then
$$ \rho(G) = \frac{\lambda_n - \lambda_1}{\lambda_n + \lambda_1} = \frac{\kappa - 1}{\kappa + 1} , \qquad \kappa = \frac{\lambda_n}{\lambda_1} . $$
So $1 - \rho \approx 2/\kappa$. For the model problem with $m = 64$, where $\kappa \approx 1{,}712$, ten digits take about $2.3 \cdot 10 \cdot 1{,}712 / 2 \approx 20{,}000$ steps.
:::

For a simple iteration the gap $1 - \rho$ is of the order $1/\kappa$, and for the model problem $\kappa \approx 0.4/h^{2}$. Halving $h$ multiplies the number of unknowns by 4 and the number of steps by 4.

::: pitfall pit:itm-transient
The spectral radius describes the long run only. A matrix with $\rho(G) < 1$ can make the error grow for many steps before it shrinks. For
$$ G = \begin{pmatrix} 0.5 & 10 \\ 0 & 0.5 \end{pmatrix} , \qquad G^{k} = \begin{pmatrix} 0.5^{k} & 20 k \, 0.5^{k} \\ 0 & 0.5^{k} \end{pmatrix} , $$
$\rho(G) = 0.5$, but $\lVert G \rVert_\infty = 10.5$, and $\lVert G^{k} \rVert_\infty$ stays above 1 for $k \le 7$. The start $e_0 = (0, 1)$ gives $e_1 = (10, 0.5)$, an error ten times larger. This happens when $G$ is far from normal. When $G$ is symmetric, or similar to a symmetric matrix by a well-conditioned change of basis, $\lVert G^{k} \rVert_2$ is close to $\rho(G)^{k}$ for all $k$.
:::

::: check chk:itm-splitting
1. What are $M$, $N$ and $G$ for Richardson iteration?
2. An iteration has $\rho(G) = 0.9$. About how many steps gain six digits?
3. Find a $2 \times 2$ matrix $G$ with $\rho(G) = 0$ and $G \ne 0$. How many steps does its iteration need?
:::
