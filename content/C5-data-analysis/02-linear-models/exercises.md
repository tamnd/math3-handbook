---
title: Exercises
---

::: exercise exr:linm-spline-dim {level=1}
A cubic regression spline has 5 interior knots. How many coefficients does it have? Write its truncated power basis. How many coefficients does a linear spline with the same knots have?
:::

::: exercise exr:linm-huber-value {level=1}
Let $c = 1.5$ and let the residuals be $-4$, $-1$, $0.5$ and $3$. Compute $\sum_i \rho_c(r_i)$, the values $\psi_c(r_i)$ and the IRLS weights $w_i = \min(1, c/\lvert r_i \rvert)$.
:::

::: exercise exr:linm-median-compute {level=1 compute=true}
Let $y$ be the fuel economy of the 392 complete cars. Find all minimizers of $\sum_i \lvert y_i - q \rvert$ and the minimum, and compare it with the value at the mean. Then find the minimizer of $\sum_i \rho_{0.1}(y_i - q)$ and check the condition of @thm:linm-quantile-minimizer.
:::

::: exercise exr:linm-centring {level=2}
Prove @thm:linm-centring a second way. Compute the two eigenvalues of $X^{\mathsf T} X$ from its trace and determinant, and write $\kappa_2(X)$ in closed form. Then let $x$ be centred and scale it by $s > 0$. Show that $\kappa_2([\mathbf{1} \ s x]) = 1$ if and only if $s = 1/\sqrt{v}$, and check the numbers of @sec:linm-computing for the weight in pounds and in 1000 pounds.
:::

::: exercise exr:linm-huber-convex {level=2}
Prove @prop:linm-huber-convex: show that $\rho_c' = \psi_c$ is continuous and nondecreasing, deduce that $\rho_c$ and $F$ are convex, and show that a zero of the gradient of $F$ is a minimizer.
:::

::: exercise exr:linm-breakdown-median {level=2}
Prove part 2 of @thm:linm-breakdown. Show that if fewer than $\lceil n/2 \rceil$ of $n$ numbers are replaced, the median stays between the smallest and the largest of the old numbers. Show that $\lceil n/2 \rceil$ replaced numbers can carry it as far as we like. For even $n$ the median is the mean of the two middle values.
:::

::: exercise exr:linm-quantile-lp-write {level=2}
Take the three points $(0, 1)$, $(1, 0)$ and $(2, 4)$ and $\tau = 1/2$. Write the program @eq:linm-quantile-lp in the standard form of @def:lpsx-standard-form, with the matrix, the right side and the cost. Then use @thm:linm-quantile-lp to find the median line from the three lines through two points, and compare its sum of absolute residuals with that of the least squares line.
:::

::: exercise exr:linm-irls-general {level=3}
Let $\rho$ be even and differentiable, with $\rho(0) = 0$, and suppose that $g(u) = \rho(\sqrt u)$ is concave on $[0, \infty)$ and that $w(r) = \rho'(r)/r$ is positive, with a finite limit $w(0)$ at 0. Let $X$ have rank $p$. Show that one step of IRLS (@def:linm-irls) does not raise $\sum_i \rho(y_i - x_i^{\mathsf T} \beta)$. Check that the condition holds for the Huber loss, for $\rho(r) = \sqrt{1 + r^2} - 1$, and for $\rho(r) = \log(1 + r^2)$, and find $w$ for each.
:::

::: exercise exr:linm-quantile-subgradient {level=3}
Let $F_\tau$ be as in @eq:linm-quantile-objective and $r = y - X\beta$. Using the [[subgradient|subgradients]] of C4 Chapter 2, show that $\beta$ minimizes $F_\tau$ if and only if there are numbers $a_i \in [0, 1]$ with $a_i = 1$ when $r_i > 0$ and $a_i = 0$ when $r_i < 0$ such that $X^{\mathsf T} a = (1 - \tau) X^{\mathsf T} \mathbf{1}$. Deduce @eq:linm-quantile-count again when $X$ has a column of ones.
:::

::: exercise exr:linm-quantile-dual {level=3}
Derive the dual @eq:linm-quantile-dual of the standard form of @eq:linm-quantile-lp from @def:lpsx-dual. Show that $a = d + (1 - \tau)\mathbf{1}$ satisfies $0 \le a_i \le 1$ and $X^{\mathsf T} a = (1 - \tau) X^{\mathsf T} \mathbf{1}$. Then let $X = \mathbf{1}$ and let the $y_i$ be distinct, with $y_i$ of rank $R_i$ among them. Find an optimal $a_i(\tau)$ for each $\tau$ and show that $\int_0^1 a_i(\tau)\, d\tau = (R_i - 1/2)/n$.
:::

::: exercise exr:linm-bases-same {level=3}
Let $B_{0,k}, \ldots, B_{K+k,k}$ be the B-splines of degree $k$ on a knot sequence with the simple interior knots $\xi_1, \ldots, \xi_K$ and the ends repeated $k + 1$ times. Take as given the identity of Marsden [@marsden1970]: for every real $y$ and every $x$ in $[a, b]$,
$$ (x - y)^k = \sum_{j} \psi_j(y)\, B_{j,k}(x) , \qquad \psi_j(y) = (t_{j+1} - y) \cdots (t_{j+k} - y) . $$
Show that $1, x, \ldots, x^k$ and each $(x - \xi_m)_+^k$ are combinations of the B-splines. For the second, split the sum at the B-splines whose $\psi_j(\xi_m)$ is 0. Deduce that the B-splines are linearly independent.
:::

::: exercise exr:linm-koenker {level=4 source=koenker1978}
Let $\hat\beta(\tau; y, X)$ be any minimizer of $F_\tau$. Show that minimizers can be chosen so that:

1. $\hat\beta(\tau; \lambda y, X) = \lambda \hat\beta(\tau; y, X)$ for $\lambda > 0$;
2. $\hat\beta(\tau; -y, X) = -\hat\beta(1 - \tau; y, X)$;
3. $\hat\beta(\tau; y + X\gamma, X) = \hat\beta(\tau; y, X) + \gamma$ for every $\gamma \in \mathbb{R}^p$;
4. $\hat\beta(\tau; y, XA) = A^{-1} \hat\beta(\tau; y, X)$ for every invertible $p \times p$ matrix $A$.

Then suppose that $y_i = x_i^{\mathsf T} \beta + e_i$ with errors that do not depend on $x_i$. Explain why the population regression quantile lines for different $\tau$ are then parallel, and what the lines of @fig:linm-quantile say about this model for the cars.
:::

::: exercise exr:linm-huber {level=4 source=huber1964}
Let $0 < \varepsilon < 1$ and $c > 0$ satisfy $\varepsilon/(1 - \varepsilon) = 2\varphi(c)/c - 2\Phi(-c)$, where $\varphi$ and $\Phi$ are the standard normal density and distribution function. Let $f_0(x) = (1 - \varepsilon)(2\pi)^{-1/2} e^{-\rho_c(x)}$. Show that $f_0$ is a density and that $f_0 = (1 - \varepsilon)\varphi + \varepsilon h$ for a density $h$. Show that the maximum likelihood estimator of a location $\mu$ for the density $f_0(x - \mu)$ is Huber's estimator with the cut-off $c$. Compute $\varepsilon$ for $c = 1.345$. Huber proved that this $f_0$ is the least favourable member of the contaminated normal family.
:::

::: exercise exr:linm-poly-table {level=2 compute=true}
Compute the RSS and mapped condition number columns of the table of @sec:linm-basis. Then compute the raw condition numbers in double precision. From which degree on do your values disagree with the table, and why?
:::

::: exercise exr:linm-lean {level=2 lean=true}
In Lean with Mathlib, let `K` be a subspace of a real inner product space `E` with an orthogonal projection. State and prove that for every `y` the residual `y - K.starProjection y` lies in `Kᗮ` and is orthogonal to every `w ∈ K`, the fact of @sec:linm-opening. Find the lemma of Mathlib that gives it.
:::

::: lean exr:linm-lean
:::

::: exercise exr:linm-log-log {level=2 compute=true}
Fit $\log y$ by least squares on $\log w$ and $\log \text{hp}$, with $w$ the weight in pounds, and on $\log w$ only. Report the coefficients and $R^2$. By what percentage does the fuel economy change when the weight rises by 1 percent?
:::

::: exercise exr:linm-model-year {level=2 compute=true}
Add the model year to the fit of the fuel economy on the weight in 1000 pounds and the horsepower. Report the coefficients and $R^2$, then drop the horsepower and fit again. How much did the fuel economy at a fixed weight improve per year? Why does this differ from the change in the mean fuel economy from 1970 to 1982?
:::

::: exercise exr:linm-quantile-fuel-use {level=3 compute=true}
Fit the regression quantiles of the fuel use $100/y$ on the weight in 1000 pounds for $\tau = 0.1$, $0.5$ and $0.9$. Report the lines, the number of cars below each, and the gap between the 0.9 and 0.1 lines at 2000 and 5000 pounds. Compare with @fig:linm-quantile and explain the change.
:::

## Talk about it

1. The polynomial of degree 10 has a higher $R^2$ than the cubic spline. Which would you report, and why?
2. A colleague removes the five cars with the largest Cook's distances and refits. When is this honest, and when is it not?
3. Huber's estimator gives up 5 percent of efficiency at the normal model. When is that a good price?
4. A car magazine wants to say which cars are "bad for their weight". Should it use the least squares line, the Huber line or the 0.1 regression quantile?
5. The origin of a car came from its name, since the file does not explain its codes. How much should a reader trust a result that depends on such a step?
