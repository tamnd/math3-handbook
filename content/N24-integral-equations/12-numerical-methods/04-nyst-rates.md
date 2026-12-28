---
title: How fast the error falls
---

By @thm:nyst-anselone the error of $u_n$ is at most a constant times the error of the rule for the functions $y \mapsto k(x, y) u(y)$. The kernel $k$ is given, but $u$ is unknown. So we have to show that $u$ is as smooth as the data. This is simple, because $u = g + Ku$, and the variable $x$ stands only in $g$ and in the kernel.

We use one remark several times. The error of a rule is a linear function of $f$. If $f$ is complex, we multiply it by a complex $\omega$ with $|\omega| = 1$ so that the error becomes real. Then the error is the one of the real part. So the bounds $\frac{(b-a) h^2}{12} \max |f''|$ of @thm:trapezoidal-error and $\frac{(b-a) h^4}{180} \max |f^{(4)}|$ of @thm:simpson-error hold for complex functions too, and so does the bound of @prop:num-trapezoid-expansion.

For the rules of Gauss we need two facts. Let $P_n$ be the Legendre polynomial of degree $n$ on $[a, b]$. The nodes are its zeros, and the weights are the integrals of the $n$ polynomials $\ell_j$ of degree $n - 1$ with $\ell_j(x_i) = \delta_{ij}$. A polynomial $f$ of degree less than $2n$ is $f = q P_n + r$ with $q$ and $r$ of degree less than $n$. The integral of $q P_n$ is 0, so the rule is exact for $f$. The choice $f = \ell_j^2$ shows that $w_j = \int_a^b \ell_j^2 > 0$. C1 treats these rules in full (@def:qdr-gauss).

## The solution

As in @sec:hske-analytic, $E_\rho$ with $\rho > 1$ is the open region inside the ellipse with the foci $\pm 1$ whose half axes have the sum $\rho$. For an interval $[a, b]$ we carry it over by the linear map that sends $-1$ to $a$ and 1 to $b$, and we write $E$ for the image.

::: theorem thm:nyst-rates (Rates of convergence) {lean="none: the library has no quadrature rules for integral equations"}
Let $k$ be continuous on $[a, b]^2$, and suppose that $u - Ku = 0$ has only the solution $u = 0$ in $C[a, b]$. Let $g \in C[a, b]$, let $u = g + Ku$, and let $u_n$ be the solution of Nyström's method. The bounds hold for all $n \ge n_0$ with numbers $n_0$ and $C$ that do not depend on $n$.

1. Let $k$ and $g$ have continuous derivatives up to the order 2. For the trapezoid rule with the step $h = \frac{b - a}{n}$ we have $\lVert u_n - u \rVert \le C h^2$.
2. Let $k$ and $g$ have continuous derivatives up to the order 4. For Simpson's rule $\lVert u_n - u \rVert \le C h^4$. For the trapezoid rule
$$ \lVert u_n - u - h^2 v \rVert \le C h^4 , \qquad v - Kv = w , \qquad w(x) = \frac{1}{12} \Big[ \frac{\partial}{\partial y} \big( k(x, y) u(y) \big) \Big]_{y=a}^{y=b} . $$ {#eq:nyst-expansion}
3. Let $\rho > 1$. Suppose that $g$ extends to a bounded holomorphic function on $E$, and $k$ to a continuous function on $E \times [a, b]$ that is holomorphic in the first variable. Suppose also that for each $x \in [a, b]$ the function $k(x, \cdot)$ extends to a holomorphic function on $E$. Let both extensions of $k$ be bounded by $M$. Then $u$ extends to a bounded holomorphic function on $E$, and for the rule of Gauss with $n$ nodes
$$ \lVert u_n - u \rVert \le C \rho^{-2n} . $$
:::

::: proof
*Part 1.* In $u(x) = g(x) + \int_a^b k(x, y) u(y) \, dy$ we can differentiate twice under the integral sign. So $u \in C^2[a, b]$. The second derivatives of the functions $y \mapsto k(x, y) u(y)$ have a bound that does not depend on $x$. So $\lVert K_n u - Ku \rVert \le C h^2$ by @thm:trapezoidal-error, and part 2 of @thm:nyst-anselone gives the claim.

*Part 2.* In the same way $u \in C^4[a, b]$, and @thm:simpson-error gives the claim for Simpson's rule. For the trapezoid rule @prop:num-trapezoid-expansion gives
$$ K_n u - Ku = h^2 w + r_n , \qquad \lVert r_n \rVert \le C h^4 . $$
By @eq:nyst-error-equation $u_n - u = h^2 (I - K_n)^{-1} w + (I - K_n)^{-1} r_n$. The last term is $O(h^4)$, since the inverse operators are bounded. It remains to replace $(I - K_n)^{-1} w$ by $v = (I - K)^{-1} w$. We apply @eq:nyst-error-equation to the equation with the right side $w$:
$$ (I - K_n)^{-1} w - v = (I - K_n)^{-1} (K_n v - Kv) . $$
The function $w$ contains one derivative of $k$ in $y$, so it still has two continuous derivatives in $x$. By part 1 the right side is $O(h^2)$, and the factor $h^2$ makes it $O(h^4)$.

*Part 3.* The function $u(z) = g(z) + \int_a^b k(z, y) u(y) \, dy$ is defined for $z \in E$. It is continuous, and its integral around each triangle in $E$ is 0, as we see by exchanging the integrals. So it is holomorphic by Morera's theorem (@thm:cif-morera), and it is bounded. On $[a, b]$ it is $u$. Hence for each $x \in [a, b]$ the function $F = k(x, \cdot) u$ is holomorphic on $E$, with a bound $B$ that does not depend on $x$.

We carry $F$ over to the interval $[-1, 1]$. The map $z = \frac12 (w + \frac1w)$ sends the ring $\frac1\rho < |w| < \rho$ onto $E_\rho$. So $F(\frac12 (w + \frac1w))$ has a Laurent series $\sum_m c_m w^m$ there (@thm:laur-laurent), with $|c_m| \le B \rho^{-|m|}$. The function does not change when $\frac1w$ takes the place of $w$, so $c_{-m} = c_m$. At $w = e^{i\theta}$ the point is $z = \cos \theta$, and we get $F = c_0 + \sum_{m \ge 1} 2 c_m T_m$ with the Chebyshev polynomials $T_m(\cos \theta) = \cos m\theta$. This is the same expansion as in @sec:hske-analytic. The rule of Gauss is exact for the terms with $m < 2n$. For $m \ge 2n$ we have $|T_m| \le 1$, and since the weights are positive, the rule and the integral are at most $b - a$ in modulus. So the error is at most
$$ \sum_{m \ge 2n} 2 B \rho^{-m} \cdot 2 (b - a) = \frac{4 (b - a) B \rho}{\rho - 1} \, \rho^{-2n} . $$ {#eq:nyst-gauss-error}
This is a bound for $\lVert K_n u - Ku \rVert$, and @thm:nyst-anselone gives the claim.
:::

For the equation of Section 1 a program solves $v - Kv = w$ with $w(x) = \frac{1}{24} (x + 1)(e^{x+1} - 1)$ and gives $v(1) = 1.2660$. So the trapezoid rule should have the error $1.2660 \, h^2$ at $x = 1$, where the error is largest. The table of Section 1 gives $1.421$, $1.302$, $1.275$, $1.268$, $1.267$ and $1.266$ for $n^2 \lVert u_n - u \rVert$ with $n = 2, 4, \dots, 64$. Since the leading term is known, it can be removed. From $u_n$ and $u_{2n}$ one makes $\frac13 (4 u_{2n} - u_n)$, whose error is $O(h^4)$ (@exr:nyst-richardson).

The kernel $e^{xy}$ is entire, so part 3 holds for each $\rho$, and the error of the rules of Gauss falls faster than each geometric sequence. A kernel with poles shows the number $\rho$.

::: example ex:nyst-gauss-rate (A kernel with poles)
Let $k(x, y) = \frac12 \cdot \frac{1}{1 + (x - y)^2}$ on $[-1, 1]$ and $g = 1$. For a real $y$ the poles of $k(\cdot, y)$ are $y \pm i$. As in @ex:hske-pole all $\rho < 1 + \sqrt2$ are allowed. So we expect that the error is divided by about $\rho^2 = (1 + \sqrt2)^2 = 5.83$ for each new node. The table has the largest error at 201 points, where the solution with 40 nodes stands for $u$.

| nodes $n$ | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 16 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| error | $1.3 \cdot 10^{-1}$ | $6.6 \cdot 10^{-3}$ | $1.6 \cdot 10^{-4}$ | $4.8 \cdot 10^{-6}$ | $1.3 \cdot 10^{-7}$ | $3.9 \cdot 10^{-9}$ | $1.1 \cdot 10^{-10}$ | $3.3 \cdot 10^{-12}$ |

From 14 to 16 nodes the error is divided by $34.3$, and $5.83^2 = 34.0$. The trapezoid rule with 32 steps has the error $2.5 \cdot 10^{-3}$.
:::

## The determinant

In @sec:fdet-series the determinant of the matrix $I - \lambda A$ converged to the Fredholm determinant $D(\lambda)$. There we had no rate. The series gives one, because each of its terms is an integral of a smooth function of $m$ variables. F. Bornemann proved such bounds for all rules with positive weights and used them to compute determinants of random matrix theory [@bornemann2010].

::: theorem thm:nyst-determinant (The error of the determinant) {lean="none: the library has no Fredholm determinants"}
Let $k$ be continuous on $[a, b]^2$, and let $D_n(\lambda) = \det \big( I - \lambda \, ( w_j k(x_i, x_j) )_{i,j} \big)$ for a rule with positive weights whose sum is $b - a$. Let $q = |\lambda| (b - a)$.

1. Let $k$ have continuous derivatives up to the order 2, and let $M_2$ be a bound for $|k|$ and all these derivatives. Then for the trapezoid rule
$$ |D_n(\lambda) - D(\lambda)| \le \frac{h^2}{3} \sum_{m=1}^\infty \frac{m^{m/2 + 1}}{m!} \, (q M_2)^m . $$
2. Let $\rho > 1$. Suppose that for all $x, y \in [a, b]$ the functions $k(\cdot, y)$, $k(x, \cdot)$ and $z \mapsto k(z, z)$ extend from $[a, b]$ to holomorphic functions on $E$ that are bounded by $M$. Then for the rule of Gauss with $n$ nodes
$$ |D_n(\lambda) - D(\lambda)| \le \frac{4 \rho}{\rho - 1} \, \rho^{-2n} \sum_{m=1}^\infty \frac{m^{m/2 + 1}}{m!} \, (q M)^m . $$

Both series converge for each $\lambda$.
:::

::: proof
The plan: we compare the two series term by term, and in each term we replace the integrals by sums one variable at a time.

*Step 1: one variable at a time.* Let $F_m(t_1, \dots, t_m) = \det \big( k(t_i, t_j) \big)_{i,j \le m}$. By @eq:fdet-series and @eq:fdet-minor-sum
$$ D(\lambda) = \sum_{m \ge 0} \frac{(-\lambda)^m}{m!} \, c_m , \qquad D_n(\lambda) = \sum_{m \ge 0} \frac{(-\lambda)^m}{m!} \, c_{m,n} , $$
where $c_m$ is the integral of $F_m$, and $c_{m,n}$ is what we get from it if the rule replaces the integral in each variable. We replace the variables one after the other. This writes $c_{m,n} - c_m$ as a sum of $m$ differences. In the difference number $l$ the variables before $t_l$ have sums, the variables after $t_l$ have integrals, and in $t_l$ there is the error of the rule. Sums and integrals of a function with a bound $\varepsilon$ are at most $(b - a) \varepsilon$. So, if $\varepsilon_m$ is a bound for the error of the rule for $F_m$ as a function of one variable, then
$$ |c_{m,n} - c_m| \le m \, (b - a)^{m-1} \varepsilon_m . $$ {#eq:nyst-minor-error}

*Step 2: the trapezoid rule.* The variable $t_l$ stands in the row $l$ and in the column $l$ of the determinant. The entry $k(t_l, t_l)$ lies in both, and we treat it as $k(s, t)$ with $s = t = t_l$. A determinant is linear in each row and in each column. So the second derivative of $F_m$ in $t_l$ is a sum of 4 determinants: two derivatives in the row, two in the column, and twice one in each. All their entries are at most $M_2$. By Hadamard's inequality (@thm:fdet-hadamard-inequality) each of them is at most $M_2^m m^{m/2}$. So $\varepsilon_m \le \frac{(b - a) h^2}{12} \cdot 4 M_2^m m^{m/2}$ by @thm:trapezoidal-error. We put this into @eq:nyst-minor-error and sum over $m$.

*Step 3: the rule of Gauss.* As a function of $t_l$ the determinant $F_m$ is a polynomial in the functions $k(t_l, t_j)$, $k(t_i, t_l)$ and $k(t_l, t_l)$. So it extends to a holomorphic function on $E$, and there it is at most $M^m m^{m/2}$ by Hadamard's inequality. As in @eq:nyst-gauss-error $\varepsilon_m \le \frac{4 (b - a) \rho}{\rho - 1} \rho^{-2n} M^m m^{m/2}$.

*Step 4: the series.* The quotient of the terms number $m + 1$ and $m$ is $\frac{q M}{m + 1} \cdot \frac{(m + 1)^{(m+3)/2}}{m^{(m+2)/2}}$. For large $m$ it is about $qM \sqrt{e / m}$, which tends to 0.
:::

::: example ex:nyst-determinants (Two entire kernels)
The first column is the determinant of @ex:fdet-exponential, for $k(x, y) = e^{xy}$ on $[0, 1]$ and $\lambda = \frac12$. The second one has the *sine kernel* $k(x, y) = \frac{\sin \pi(x - y)}{\pi (x - y)}$ on $[0, 1]$, with $k(x, x) = 1$, and $\lambda = 1$. The rules are those of Gauss.

| nodes $n$ | $D_n(\frac12)$ for $e^{xy}$ | $D_n(1)$ for the sine kernel |
| --- | --- | --- |
| 1 | .3579873 | 0 |
| 2 | .3074237 | .1784087772 |
| 3 | .3058246 | .1698488222 |
| 4 | .3057864193 | .1702271421 |
| 5 | .3057856710 | .1702172441 |
| 6 | .3057856592 | .1702174237 |
| 8 | | .1702174214 |

Both kernels satisfy the hypothesis of part 2 for each $\rho$. For the sine kernel the function $k(z, z) = 1$ is the simplest possible one. So the error falls faster than each geometric sequence. The trapezoid rule with 64 steps gives $.305754$ and $.170254$, with errors of $3.1 \cdot 10^{-5}$ and $3.7 \cdot 10^{-5}$.

The number $.17021742$ has a meaning. Take a large random Hermitian matrix with independent Gaussian entries. Scale it so that its eigenvalues in the middle of the spectrum have the mean distance 1. The number is the limit of the probability that an interval of length 1 in the middle of the spectrum has no eigenvalue [@bornemann2010]. The planned volume P9 *Random Matrices* proves this.
:::

## The lamps

The equation @eq:volt-lamps for the lamps is $u(t) = g(t) + \int_0^t k(t, s) u(s) \, ds$. As an equation on $[0, T]$ it has the kernel $k(t, s)$ for $s \le t$ and 0 for $s > t$. In general this kernel has a jump on the diagonal, and the theorems of this section do not apply. For each $t_i$ @alg:volt-trapezoid uses the trapezoid rule on $[0, t_i]$. For this method a direct proof is short.

::: proposition prop:nyst-volterra (The trapezoid rule for a Volterra equation) {lean="none: the library has no Volterra equations"}
Let $k$ have continuous derivatives up to the order 2 for $0 \le s \le t \le T$, with $|k| \le M$, and let $g \in C^2[0, T]$. Let $u = g + Ku$, let $h = \frac Tm$ with $hM \le 1$, let $u_0 = g(0)$, and for $i = 1, \dots, m$ let
$$ u_i = g(ih) + h \Big( \tfrac12 k(ih, 0) \, u_0 + \sum_{j=1}^{i-1} k(ih, jh) \, u_j + \tfrac12 k(ih, ih) \, u_i \Big) . $$
Then
$$ |u_i - u(ih)| \le 2 \tau e^{2MT} , \qquad \tau = \frac{T h^2}{12} \max_{0 \le s \le t \le T} \Big| \frac{\partial^2}{\partial s^2} \big( k(t, s) u(s) \big) \Big| . $$
:::

::: proof
The solution $u$ exists by @thm:cmap-volterra, whose proof holds for complex functions too. From $u(t) = g(t) + \int_0^t k(t, s) u(s) \, ds$ we get first $u \in C^1$ and then $u \in C^2$. Let $e_i = u_i - u(ih)$. By @thm:trapezoidal-error the exact values satisfy the equation for $u_i$ with an error of at most $\tau$. So $e_0 = 0$, and for $i \ge 1$
$$ |e_i| \le hM \sum_{j=1}^{i-1} |e_j| + \tfrac12 hM |e_i| + \tau . $$
Since $hM \le 1$, we can bring the term with $|e_i|$ to the left side and multiply by 2. This gives $|e_i| \le 2\tau + 2hM \sum_{j=1}^{i-1} |e_j|$. By induction $|e_i| \le 2 \tau (1 + 2hM)^{i-1}$: the right side for $i$ is $2 \tau \big( 1 + 2hM \sum_{j=1}^{i-1} (1 + 2hM)^{j-1} \big)$, and this is the claim for $i$. Now $(1 + 2hM)^{i-1} \le e^{2Mhi} \le e^{2MT}$.
:::

::: example ex:nyst-lamps (The error for the lamps)
For $f(t) = t e^{-t}$ on $[0, 4]$ the solution is $\frac12 (1 - e^{-2t})$. The table has the largest error at the points $ih$.

| $h$ | .1 | .05 | .025 | .0125 | .00625 |
| --- | --- | --- | --- | --- | --- |
| error | $1.45 \cdot 10^{-3}$ | $3.64 \cdot 10^{-4}$ | $9.11 \cdot 10^{-5}$ | $2.28 \cdot 10^{-5}$ | $5.70 \cdot 10^{-6}$ |

It is $.146 \, h^2$, as the proposition says. Here $M = \frac1e$, and the maximum in $\tau$ is 2. So the bound is $.25$ for $h = .1$. The factor $e^{2MT}$ makes it much too large, but the power of $h$ is right.
:::

If the kernel is $(t - s)^{-1/2}$ or the solution has a vertical tangent as in @ex:volt-erfc, then there are no second derivatives, and the error does not fall like $h^2$. @sec:nyst-logarithm comes back to this.

::: check chk:nyst-rates
1. How many steps of the trapezoid rule do you need for an error of $10^{-6}$ in the equation of Section 1? Use $v(1)$.
2. Let $k(x, y) = \frac{1}{x + y + 1}$ on $[0, 1]$. Which singularity of $k(\cdot, y)$ is nearest to the interval? What is the largest $\rho$ in part 3 of @thm:nyst-rates?
3. The sine kernel with one node gives $D_1(1) = 0$. Compute this by hand.
:::
