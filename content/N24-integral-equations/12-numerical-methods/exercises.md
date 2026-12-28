---
title: Exercises
---

::: exercise exr:nyst-two-nodes {level=1}
Solve the equation of @sec:nyst-opening with the trapezoid rule and one step. The nodes are 0 and 1, and both weights are $\frac12$.

1. Write the system of two equations with exact numbers and solve it.
2. Compare the solution with 1 and $e$, and compute $u_1(\frac12)$ from @eq:nyst-interpolation.
:::

::: exercise exr:nyst-degenerate {level=1}
Let $k(x, y) = \sum_{i=1}^m a_i(x) b_i(y)$ with continuous functions $a_i$ and $b_i$. For a rule with the nodes $x_j$ and the weights $w_j$ let $Q_n f = \sum_j w_j f(x_j)$.

1. Show that $K_n u = \sum_i Q_n(b_i u) \, a_i$. Show that $I - K_n$ is a bijection of $C[a, b]$ if and only if the $m \times m$ matrix $\big( \delta_{ij} - Q_n(b_i a_j) \big)$ is invertible.
2. Suppose that $I - K$ is a bijection and that the rule is exact for all functions $b_i a_j$ and $b_i g$. Show that $u_n = u$.
3. Let $k(x, y) = 1 + xy$ and $g = 1$ on $[0, 1]$. Find $u$. Which rule of Gauss gives the exact solution?
:::

::: exercise exr:nyst-three-charges {level=1}
The charges 2, $-1$ and 3 lie at the points $\frac12$, $\frac i2$ and $-\frac12$.

1. Find $Q$, $a_1$, $a_2$ and $a_3$ of @eq:nyst-multipole-coefficients.
2. Compute the potential $\sum_j q_j \log |4 - z_j|$ directly and by the expansion with $p = 3$. Compare the difference with the bound of @thm:nyst-multipole.
:::

::: exercise exr:nyst-cosines {level=1}
Let $T_N$ be the rule @eq:nyst-equal with $N$ equal steps.

1. Show directly, with a geometric series, that $T_N$ is exact for $\cos kt$ and $\sin kt$ with $0 \le k < N$.
2. What does $T_N$ give for $\cos Nt$ and for $\sin Nt$?
3. Show that no rule with $N$ nodes in $[0, 2\pi)$ is exact for all trigonometric polynomials of degree $N$, whatever its weights are. Look for a polynomial that is 0 at all nodes.
:::

::: exercise exr:nyst-positive {level=2}
Let $k \ge 0$ be continuous on $[a, b]^2$, and let the rule have weights $w_j \ge 0$.

1. Show that $\lVert K_n - K \rVert = \max_x \big( (K_n 1)(x) + (K1)(x) \big)$. Here 1 is the constant function.
2. Compute this number for $k(x, y) = \frac12 e^{xy}$ on $[0, 1]$ and the trapezoid rule with 2 steps, and compare it with the table of @ex:nyst-bound.
3. What is the limit of $\lVert K_n - K \rVert$ for a convergent sequence of rules with positive weights?
:::

::: exercise exr:nyst-weights-four {level=2}
1. Compute the four weights $R_j(0)$ of @eq:nyst-log-weights for $n = 2$.
2. Use them for $f(s) = \cos s$ and compare with @eq:nyst-log-modes.
3. Use them for $f(s) = \cos 2s$ and for $f(s) = \cos 3s$. Which result is exact?
:::

::: exercise exr:nyst-simpson {level=2}
Let $T_n$ and $T_{2n}$ be the operators of Nyström's method for the trapezoid rule with $n$ and $2n$ steps, and let $S_{2n}$ be the operator for Simpson's rule with $2n$ steps. Let $u_n$, $u_{2n}$ and $s_{2n}$ be the three solutions for the same right side.

1. Show that $S_{2n} = \frac13 (4T_{2n} - T_n)$.
2. A student says: "So $s_{2n} = \frac13 (4u_{2n} - u_n)$." Test this with $k(x, y) = xy$ and $g(x) = x$ on $[0, 1]$ and $n = 1$.
3. Both functions have an error of the order $h^4$ if $k$ and $g$ are smooth. Why is this no contradiction to part 2?
:::

::: exercise exr:nyst-abs-sine {level=2}
The function $|\sin t|$ has the period $2\pi$ and the integral 4 over a period.

1. Show that $T_N |\sin t| = \frac{4\pi}{N} \cot \frac{\pi}{N}$ for even $N$ and $\frac{2\pi}{N} \cot \frac{\pi}{2N}$ for odd $N$.
2. Find the error for large $N$ up to terms of the order $N^{-4}$, for even and for odd $N$. Why is an odd $N$ as good as $2N$?
3. Why does the error fall only like $N^{-2}$? Describe a rule with the same number of nodes whose error falls faster than each power of $N$.
:::

::: exercise exr:nyst-shift {level=2}
Let $Q, a_1, a_2, \dots$ be the coefficients of a cloud of charges with respect to the center $z_0$, and let $b_1, b_2, \dots$ be the coefficients with respect to 0.

1. Compute $b_1$ and $b_2$ from the definition and compare with @eq:nyst-shift.
2. Show that $a_1$ is the same for all centers if and only if $Q = 0$.
3. Let $Q \ne 0$. For which center is $a_1 = 0$? Find it for the charges of @exr:nyst-three-charges, and compute the potential at $z = 4$ from this center with the term $Q \log$ only.
:::

::: exercise exr:nyst-far-lists {level=2}
Consider the level $l \ge 2$ of the tree of squares, with $2^l$ squares on each side. Let $m = 2^{l-1}$ be the number of parents on each side.

1. Find the number of squares in the far list of a square. The answer depends on the place of the parent and on the place of the square in the parent. When is it 27?
2. Show that all far lists of the level $l$ together have $12 (m - 1)(9m - 5)$ entries.
3. Add the numbers for $l = 2, \dots, L$ and compare with the table of @ex:nyst-fast.
:::

::: exercise exr:nyst-step-collocation {level=2}
Take the method of @ex:nyst-step for $u(t) = 1 + \int_0^t u(s) \, ds$ on $[0, 1]$. Let $h = \frac1m$, let $c_i$ be the value of $u_m$ on the interval number $i$, and let $\rho = \frac{1 + h/2}{1 - h/2}$.

1. Show that $\hat u_m(ih) = \rho^i$ and $c_i = \frac{\rho^{i-1}}{1 - h/2}$.
2. Show that $0 \le \log \rho - h \le \frac{h^3}{9}$ for $h \le 1$. Conclude that the errors of $\hat u_m$ at the ends of the intervals and the errors of $u_m$ at the midpoints are $O(h^2)$.
3. Find the leading terms of both errors at $t = 1$ and near $t = 1$, and compare with the table of @ex:nyst-step.
:::

::: exercise exr:nyst-subtract {level=2}
Let $u_N$ be the sum with $N$ equal steps for the double layer potential of $\varphi$ at a point inside a closed curve. Let $\hat u_N$ be the sum after the subtraction of the constant $\varphi(\zeta_0)$ in @eq:nyst-subtract. Let $e_N$ be the error of the plain sum for the density 1.

1. Show that $\hat u_N = u_N - \varphi(\zeta_0) \, e_N$.
2. Let $\Gamma$ be the unit circle. Show that $e_N = -\operatorname{Re} \frac{z^N}{1 - z^N}$.
3. Let $\varphi(e^{it}) = \cos t$ on the unit circle, let $\zeta_0 = 1$ and $z = x \in (0, 1)$. Compute the errors of $u_N$ and $\hat u_N$. By which factor does the subtraction reduce the error? How does the factor depend on $N$?
:::

::: exercise exr:nyst-richardson {level=3}
Let $k$ and $g$ be as in part 2 of @thm:nyst-rates, and let $u_n$ be the solution with the trapezoid rule and $n$ steps.

1. Show that $r_n = \frac13 (4u_{2n} - u_n)$ satisfies $\lVert r_n - u \rVert \le Ch^4$ with $h = \frac{b - a}{n}$.
2. Show that $\frac13 (u_{2n} - u_n)$ is $u - u_{2n}$ up to $O(h^4)$. So a program can estimate its error without the solution.
3. Let $k$ and $g$ have continuous derivatives up to the order 6. Show that $u_n = u + h^2 v_1 + h^4 v_2 + O(h^6)$ with functions $v_1$ and $v_2$ that do not depend on $n$. Take the formula of Euler and Maclaurin below as given. Which combination of $r_n$ and $r_{2n}$ has an error $O(h^6)$?
4. Test all three parts with a program for the equation of @sec:nyst-opening.

The formula says that for $f \in C^6[a, b]$ the trapezoid rule minus the integral is
$$ \frac{h^2}{12} \big( f'(b) - f'(a) \big) - \frac{h^4}{720} \big( f'''(b) - f'''(a) \big) + O(h^6) . $$
C1 proves it (@thm:qdr-euler-maclaurin).
:::

::: exercise exr:nyst-graded {level=3}
Let $0 < \beta < 1$, and let $u \in C[0, 1]$ have two continuous derivatives on $(0, 1]$ with $|u(t) - u(0)| \le C t^\beta$ and $|u''(t)| \le C t^{\beta - 2}$. Take the mesh $t_i = \big( \frac im \big)^r$ of @eq:nyst-graded with $r \ge 1$.

1. Show that on the first interval $|\Pi_m u - u| \le 2C m^{-r\beta}$.
2. Show that on the interval number $i \ge 2$
$$ |\Pi_m u - u| \le C' m^{-2} \Big( \frac im \Big)^{r\beta - 2} , \qquad C' = \frac C8 \, r^2 \, 2^{r(2 - \beta)} . $$
3. Conclude that $\lVert \Pi_m u - u \rVert = O(m^{-2})$ for $r \ge \frac2\beta$ and $O(m^{-r\beta})$ for $r < \frac2\beta$.
4. Show that $u(t) = e^t \operatorname{erfc} \sqrt t$ satisfies the hypotheses with $\beta = \frac12$. What follows for @ex:nyst-graded?
:::

::: exercise exr:nyst-bounded-inverses {level=3}
Let $K_n$ be collectively compact operators on a Banach space with $K_n u \to Ku$ for each $u$.

1. Suppose that there is a number $C$ such that for infinitely many $n$ the operator $I - K_n$ is a bijection with $\lVert (I - K_n)^{-1} \rVert \le C$. Show that $I - K$ is a bijection.
2. Let 1 be an eigenvalue of $K$. We write $\lVert (I - K_n)^{-1} \rVert = \infty$ if $I - K_n$ is not a bijection. Show that these norms tend to infinity.
3. Let $k(x, y) = \frac{\pi^2}{4} \min(x, y)$ on $[0, 1]$. Show that $\sin \frac{\pi x}{2}$ is an eigenfunction of $K$ with the eigenvalue 1. For the trapezoid rule with $n$ steps of the length $h = \frac1n$ show that the values of this function at the nodes are an eigenvector of the matrix $A$ with the eigenvalue $\mu_n = \big( \frac{y}{\sin y} \big)^2$, $y = \frac{\pi h}{4}$. How fast must the norms grow?
:::

::: exercise exr:nyst-eigenvalue {level=3}
Let $K_n$ be collectively compact operators on a complex Banach space $X$ with $K_n v \to Kv$ for each $v$. Let $\mu \ne 0$ be an eigenvalue of $K$ with $\ker(\mu - K) = \operatorname{span}\{u\}$ and $u \notin (\mu - K)X$. Let $\ell$ be a bounded linear functional with $\ell(u) = 1$. On $X \times \mathbb{C}$ let
$$ \mathcal{A}(v, s) = \big( \mu v - Kv + su , \; \ell(v) \big) , \qquad \mathcal{A}_n(z)(v, s) = \big( zv - K_n v + su , \; \ell(v) \big) . $$

1. Show that $\mathcal{A}$ is a bijection.
2. Show that there are $r > 0$, $n_0$ and $C$ such that $\mathcal{A}_n(z)$ is a bijection and its inverse has a norm of at most $C$, for all $n \ge n_0$ and all $z$ with $|z - \mu| \le r$.
3. Let $\mathcal{A}_n(z)(v_n, s_n) = (0, 1)$. Show that $z$ is an eigenvalue of $K_n$ if and only if $s_n(z) = 0$. Show that $|s_n(z) - (\mu - z)| \le C \, \lVert K_n u - Ku \rVert$.
4. Conclude that for large $n$ the operator $K_n$ has exactly one eigenvalue $\mu_n$ with $|\mu_n - \mu| < r$, and that $|\mu_n - \mu| \le C \lVert K_n u - Ku \rVert$.
5. Compare with the kernel $\min(x, y)$ on $[0, 1]$, its eigenvalue $\frac{4}{\pi^2}$ and the trapezoid rule.
:::

::: exercise exr:nyst-two-discs {level=4}
Two discs with the radius 1 have the centers $c_1 = (-1 - \frac\delta2, 0)$ and $c_2 = (1 + \frac\delta2, 0)$. The gap between them has the width $\delta$, with $0 < \delta \le 1$. Let $\Gamma_1$ and $\Gamma_2$ be their circles, $\Gamma = \Gamma_1 \cup \Gamma_2$, and let $\Omega'$ be the set of points outside both closed discs. We look for the bounded harmonic function $u$ in $\Omega'$ with $u = f$ on $\Gamma$, in the form
$$ u = D\varphi + \int_\Gamma \varphi \, ds + \Big( \int_{\Gamma_1} \varphi \, ds - \int_{\Gamma_2} \varphi \, ds \Big) \log \frac{|x - c_1|}{|x - c_2|} . $$

1. Write down the equation for $\varphi$ on $\Gamma$, and show that it has exactly one solution $\varphi \in C(\Gamma)$ for each $f \in C(\Gamma)$.
2. Use the angle on each circle as the parameter. Find the kernels, and find a strip for the angle in which they are holomorphic. How does its width depend on $\delta$?
3. Suppose that $f$ extends to a holomorphic function in this strip on both circles, with a bound $F$. Let $\Lambda \ge 1$ be a bound for the norm of the inverse operator of the equation. How many nodes on each circle are enough for an error of at most $\varepsilon F$ in $\varphi$?
4. Write a program and test your answer for some values of $\delta$. How large is the error of $u$ at the point $(0, 2)$, which is not close to the gap? What would you change in the method for $\delta = 10^{-6}$?

There is more than one good answer to parts 3 and 4.
:::

::: exercise exr:nyst-fast-ellipse {level=3 compute=true}
We want the sums $\sum_j \frac{m_j}{z_i - z_j}$ with the fast multipole method.

1. In the situation of part 2 of @lem:nyst-translations show that for $|z| \le R$ the derivative of $\sum_j q_j \log(z - z_j) - \sum_{l \le p} b_l z^l$ has at most the absolute value $\frac{2A c^{-p}}{(c - 1)R}$. Conclude that the errors of the method for these sums are at most $\frac{2A c^{-p}}{(c - 1)R}$, where $R$ is the radius of the smallest squares and $A = \sum_j |m_j|$.
2. Solve the Dirichlet problem of @sec:layr-opening on the ellipse with $N = 10000$ nodes. Use GMRES and compute each product with the matrix by the fast method. Find the errors at $(.5, .3)$ and $(1.9, 0)$, the number of steps, and the time for some values of $L$.
3. Which error does the program reach with $p = 20$ and with $p = 30$? Compare with the bound of part 1.
:::

::: exercise exr:nyst-lean-unit {level=2 lean=true}
Let $R$ be a complete normed ring, and let $a, b \in R$ satisfy $\lVert ab - 1 \rVert < 1$ and $\lVert ba - 1 \rVert < 1$. Prove in Lean that $a$ is invertible. Use `isUnit_one_sub_of_norm_lt_one`. Then take $a = I - K_n$ and $b = I + LK_n$ as in the proof of @thm:nyst-anselone, and show that $\lVert ab - I \rVert$ and $\lVert ba - I \rVert$ tend to 0. What does that proof gain when it uses Fredholm's alternative in the place of the product $ab$?
:::

## Talk about it

1. Nyström's operators do not converge in the norm, and the solutions still converge. Which property of the operators replaces the convergence in the norm? Can you find the same idea in another place of analysis, where convergence at each point becomes uniform on a compact set?
2. You get a program for the Dirichlet problem from a colleague, and you do not know the exact solution of your problem. Which tests with known solutions, and which comparisons of two runs, would convince you that the results have ten right digits?
3. The fast multipole method needs a formula for the kernel, and an elimination needs only its values. A matrix from measurements has no formula. What would you look for in the matrix before you decide that it cannot be multiplied fast?
