---
title: Convergence to the extreme eigenvalues
---

The polynomial view of @thm:arn-minimal explains why the largest and the smallest Ritz values converge first. In this section $A$ is symmetric with eigenvalues $\lambda_1 > \lambda_2 \ge \dots \ge \lambda_n$ and orthonormal eigenvectors $u_1, \dots, u_n$. The start vector is a unit vector $v_1 = \sum_i c_i u_i$ with $c_1 \ne 0$, and $\phi_1$ is the angle between $v_1$ and $u_1$, so that
$$ \tan^{2} \phi_1 = \frac{\sum_{i \ge 2} c_i^{2}}{c_1^{2}} . $$
We order the Ritz values of step $k$ as $\theta_1 \ge \theta_2 \ge \dots \ge \theta_k$.

## The bound of Kaniel and Paige

The largest Ritz value is the largest eigenvalue of $T_k$. By the Courant-Fischer theorem (@thm:man-courant-fischer) with one dimension, it is the maximum of the Rayleigh quotient $s^{\mathsf T} T_k s / s^{\mathsf T} s$. With $y = V_k s$ this quotient equals $y^{\mathsf T} A y / y^{\mathsf T} y$, and $y$ runs over $\mathcal{K}_k$. So
$$ \theta_1 = \max_{y \in \mathcal{K}_k, \, y \ne 0} \frac{y^{\mathsf T} A y}{y^{\mathsf T} y} = \max_{\deg p \le k - 1} \frac{v_1^{\mathsf T} p(A) A \, p(A) v_1}{v_1^{\mathsf T} p(A)^{2} v_1} . $$ {#eq:arn-theta-max}
Each polynomial $p$ gives a lower bound for $\theta_1$. The power method uses $p(t) = t^{k - 1}$. A Chebyshev polynomial does much better.

::: theorem thm:arn-kaniel-paige (Kaniel and Paige)
Let $\lambda_2 > \lambda_n$. After $k$ Lanczos steps without breakdown,
$$ 0 \le \lambda_1 - \theta_1 \le (\lambda_1 - \lambda_n) \left( \frac{\tan \phi_1}{T_{k - 1}(1 + 2 \gamma)} \right)^{2} , \qquad \gamma = \frac{\lambda_1 - \lambda_2}{\lambda_2 - \lambda_n} , $$ {#eq:arn-kaniel-paige}
where $T_{k - 1}$ is the Chebyshev polynomial of degree $k - 1$ (@def:bap-chebyshev-t).
:::

::: proof
The Ritz values lie in $[\lambda_n, \lambda_1]$, so $\lambda_1 - \theta_1 \ge 0$. Let $p$ be a polynomial of degree at most $k - 1$ with $p(\lambda_1) \ne 0$, and $y = p(A) v_1$. Then $y^{\mathsf T} y = \sum_i c_i^{2} p(\lambda_i)^{2}$ and $y^{\mathsf T} A y = \sum_i c_i^{2} p(\lambda_i)^{2} \lambda_i$, so
$$ \lambda_1 - \frac{y^{\mathsf T} A y}{y^{\mathsf T} y} = \frac{\sum_{i \ge 2} c_i^{2} p(\lambda_i)^{2} (\lambda_1 - \lambda_i)}{\sum_{i} c_i^{2} p(\lambda_i)^{2}} \le (\lambda_1 - \lambda_n) \frac{\sum_{i \ge 2} c_i^{2} p(\lambda_i)^{2}}{c_1^{2} p(\lambda_1)^{2}} \le (\lambda_1 - \lambda_n) \tan^{2} \phi_1 \max_{i \ge 2} \frac{p(\lambda_i)^{2}}{p(\lambda_1)^{2}} . $$
By @eq:arn-theta-max the left side is at least $\lambda_1 - \theta_1$. Now take
$$ p(t) = T_{k - 1} \Bigl( 1 + 2 \, \frac{t - \lambda_2}{\lambda_2 - \lambda_n} \Bigr) . $$
The map $t \mapsto 1 + 2 (t - \lambda_2)/(\lambda_2 - \lambda_n)$ sends $[\lambda_n, \lambda_2]$ onto $[-1, 1]$, where $\lvert T_{k - 1} \rvert \le 1$. So $\lvert p(\lambda_i) \rvert \le 1$ for $i \ge 2$, and $p(\lambda_1) = T_{k - 1}(1 + 2 \gamma) > 1$.
:::

The bound has a simpler form. By @eq:bap-chebyshev-outside, $T_m(x) \ge \frac{1}{2} \bigl( x + \sqrt{x^{2} - 1} \bigr)^{m}$ for $x \ge 1$. For $x = 1 + 2 \gamma$ we get $x^{2} - 1 = 4 \gamma (1 + \gamma)$ and
$$ x + \sqrt{x^{2} - 1} = 1 + 2 \gamma + 2 \sqrt{\gamma (1 + \gamma)} = \bigl( \sqrt{\gamma} + \sqrt{1 + \gamma} \bigr)^{2} . $$
So
$$ \lambda_1 - \theta_1 \le 4 (\lambda_1 - \lambda_n) \tan^{2} \phi_1 \, \bigl( \sqrt{\gamma} + \sqrt{1 + \gamma} \bigr)^{-4(k - 1)} . $$ {#eq:arn-kp-rate}
The error falls at least by the factor $\rho = (\sqrt{\gamma} + \sqrt{1 + \gamma})^{-4}$ per step, which is close to $1 - 4 \sqrt{\gamma}$ for small $\gamma$. The power method is the choice $p(t) = t^{k - 1}$. If $A$ is positive definite, the computation of the proof gives the bound $(\lambda_1 - \lambda_n) \tan^{2} \phi_1 (\lambda_2 / \lambda_1)^{2(k - 1)}$ for its Rayleigh quotient, as @eq:evc-power-tan does for the angle. Its factor per step is $(\lambda_2 / \lambda_1)^{2}$. For a small gap, $1 - \lambda_2 / \lambda_1$ enters the power method, and its square root enters Lanczos. This is the same gain as that of the conjugate gradient method over steepest descent.

## An example

Let $A = \operatorname{diag}(1, 2, \dots, 100)$ and let $v_1$ have equal entries. Then $\gamma = 1/98$, $\tan^{2} \phi_1 = 99$, the Lanczos factor is $\rho = 0.668$, and the power method has the factor $0.99^{2} = 0.9801$. After 30 products the power method is 1.22 below $\lambda_1 = 100$. @fig:arn-kaniel-paige compares the Lanczos error with the bound @eq:arn-kaniel-paige. At $k = 30$ the error is $6.4 \cdot 10^{-4}$ and the bound 0.33, where $T_{29}(1 + 2/98) = 173.44$. At $k = 40$ the error is $7.2 \cdot 10^{-7}$ and the bound $5.8 \cdot 10^{-3}$.

::: figure fig:arn-kaniel-paige {fig=c3-arn-kaniel-paige width=0.85}
The error $\lambda_1 - \theta_1$ of the largest Ritz value of $k$ Lanczos steps for $A = \operatorname{diag}(1, \dots, 100)$ and $v_1$ with equal entries (dots), against the bound @eq:arn-kaniel-paige with $\gamma = 1/98$ and $\tan^{2} \phi_1 = 99$ (curve), on a log scale. The program checks that the bound holds for $k = 1, \dots, 50$. Between $k = 20$ and $k = 40$ the error falls by the factor 0.57 per step and the bound by 0.67.
:::

The error falls faster than the bound, and its rate improves with $k$. The bound uses one polynomial that is small on all of $[\lambda_n, \lambda_2]$. The Lanczos polynomial does better: as $\theta_2$ approaches $\lambda_2$, it puts a root there, and the rest of the spectrum then starts at $\lambda_3$, with a larger relative gap. Chapter 12 meets the same effect for the conjugate gradient method.

## Why the ends come first

The bound depends on the gap $\lambda_1 - \lambda_2$ relative to the spread $\lambda_2 - \lambda_n$ of the rest. For the matrix of @fig:arn-opening, $\gamma = 3.6 \cdot 10^{-4}$ and $\rho = 0.927$, so the Ritz value needs many steps to separate $\lambda_1$ from $\lambda_2$. It reaches the cluster of eigenvalues near 8 much sooner, and its error 0.0126 after 30 steps is small compared with the width 8 of the spectrum.

For the other Ritz values, Saad [@saad1980] proved a bound of the same form. Let $j < k$ and suppose that $\theta_i > \lambda_j$ for $i < j$. Then
$$ 0 \le \lambda_j - \theta_j \le (\lambda_j - \lambda_n) \left( \frac{\kappa_j \tan \phi_j}{T_{k - j}(1 + 2 \gamma_j)} \right)^{2} , \qquad \gamma_j = \frac{\lambda_j - \lambda_{j + 1}}{\lambda_{j + 1} - \lambda_n} , \qquad \kappa_j = \prod_{i < j} \frac{\theta_i - \lambda_n}{\theta_i - \lambda_j} , $$
where $\phi_j$ is the angle between $v_1$ and $u_j$. The proof takes the polynomial $(t - \theta_1) \cdots (t - \theta_{j - 1})$ times a Chebyshev polynomial of degree $k - j$. The degree of the Chebyshev part drops by one for each eigenvalue above $\lambda_j$, and $\kappa_j \ge 1$. For an eigenvalue in the middle of the spectrum, $j$ is large and there are eigenvalues close on both sides, so the bound says little. A polynomial that is large at one point and small on both sides of it must have a high degree. The smallest eigenvalues are the largest eigenvalues of $-A$, and they converge as fast as the largest ones (@exr:arn-kaniel-paige-vector).

::: check chk:arn-convergence
1. For $A = \operatorname{diag}(1, \dots, 100)$, what are $\gamma$ and the rate $\rho$ of @eq:arn-kp-rate for the smallest eigenvalue?
2. Why is $\theta_1 \ge v_1^{\mathsf T} A v_1$ after every step?
3. If $v_1 \perp u_1$, which eigenvalue does $\theta_1$ approach in exact arithmetic?
:::
