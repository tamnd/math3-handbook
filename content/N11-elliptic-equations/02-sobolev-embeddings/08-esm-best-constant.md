---
title: The best constant
---

## Bubbles are the best functions

The constant $K_{n,p}$ of @thm:esm-sobolev came from the proof. The best constant does not depend on a proof. For $n \ge 3$ and $p = 2$ it is
$$ S_n = \sup_{u} \frac{\lVert u \rVert_{L^{2^*}(\mathbb{R}^n)}}{\lVert \nabla u \rVert_{L^2(\mathbb{R}^n)}} = \frac{1}{\sqrt{\pi n (n - 2)}} \Big( \frac{\Gamma(n)}{\Gamma(n/2)} \Big)^{1/n} , $$ {#eq:esm-best-constant}
where $u$ runs through all test functions that are not $0$. The value was found by Aubin and by Talenti [@aubin1976; @talenti1976]. We state it without a proof. No test function attains it. The inequality with $S_n$ holds for all $u \in L^{2^*}(\mathbb{R}^n)$ with $\nabla u \in L^2(\mathbb{R}^n)$. Among these, apart from $u = 0$, equality holds exactly for the functions
$$ u(x) = a \, \big( 1 + b^2 |x - x_0|^2 \big)^{-(n-2)/2} , \qquad a \ne 0 , \ b > 0 , \ x_0 \in \mathbb{R}^n . $$ {#eq:esm-extremals}
These are the *extremal functions*. Up to constant factors they are the translates and the scaled copies of one bubble. The quotient does not change under scaling. So one extremal function gives a whole family that concentrates at a point, and we see again why the embedding into $L^{2^*}$ is not compact.

::: example ex:esm-extremal (The value in space)
Let $n = 3$ and $u = (1 + r^2)^{-1/2}$ with $r = |x|$. Then $|\nabla u|^2 = r^2 (1 + r^2)^{-3}$, and with $r = \tan t$
$$ \int |\nabla u|^2 \, dx = 4\pi \int_0^\infty \frac{r^4 \, dr}{(1 + r^2)^3} = \frac{3\pi^2}{4} , \qquad \int u^6 \, dx = 4\pi \int_0^\infty \frac{r^2 \, dr}{(1 + r^2)^3} = \frac{\pi^2}{4} . $$
So the quotient is
$$ \Big( \frac{\pi^2}{4} \Big)^{1/6} \Big( \frac{3\pi^2}{4} \Big)^{-1/2} = \frac{2^{2/3}}{\sqrt 3 \, \pi^{2/3}} = 0.42726 . $$
This is @eq:esm-best-constant for $n = 3$. For $n = 4$ and $n = 5$ the formula gives $0.31219$ and $0.25983$.

The function $u$ is not in $L^2(\mathbb{R}^3)$, so it is not in $H^1(\mathbb{R}^3)$. But it is a limit of functions that are. Let $\chi$ be a cutoff function with $\chi = 1$ on $B_1$ and $\chi = 0$ outside $B_2$. The gradient of $u(x) \chi(x/R)$ differs from that of $u$ in $L^2$ by at most the norm of $\nabla u$ on $|x| > R$ plus $\frac CR \big( \int_{R < |x| < 2R} u^2 \, dx \big)^{1/2} \le C R^{-1/2}$. So the quotients of the $u \, \chi(\cdot/R)$ tend to $0.42726$.
:::

@fig:esm-extremal compares the extremal function with others of a similar form.

::: figure fig:esm-extremal {fig=n11-esm-extremal width=0.95}
(a) The functions $u_a(x) = (1 + |x|^2)^{-a}$ in $\mathbb{R}^3$ as functions of $r = |x|$, for $a = 0.3$, $0.5$ and $1.5$. (b) The quotient $\lVert u_a \rVert_{L^6} / \lVert \nabla u_a \rVert_{L^2}$ as a function of $a$. For $a \le \frac14$ both norms are infinite. The maximum $0.42726$ is at $a = \frac12$, and the dashed line marks the best constant.
:::

The extremal functions are never $0$. So on a bounded $U$ the inequality $\lVert u \rVert_{L^{2^*}} \le S_n \lVert \nabla u \rVert_{L^2}$ in $H_0^1(U)$ has the same best constant, since we can scale a test function until it fits into $U$. But no function $u \ne 0$ in $H_0^1(U)$ gives equality: extended by $0$ it would be one of the functions @eq:esm-extremals, and these are never $0$.

## The case of one: volume and surface

For $p = 1$ the inequality is about sets. Take for $u$ the function that is $1$ on a set $E$ and $0$ outside. It jumps, and its gradient sits on $\partial E$. So $\lVert \nabla u \rVert_{L^1}$ should be the area of $\partial E$.

::: proposition prop:esm-isoperimetric (An isoperimetric inequality)
Let $n \ge 2$, and let $E \subset \mathbb{R}^n$ be a Lipschitz domain, for example a bounded open set with a boundary of class $C^1$. Let $S(\partial E)$ be the area of the boundary. Then
$$ |E|^{(n-1)/n} \le \frac{1}{2 \sqrt n} \, S(\partial E) . $$ {#eq:esm-isoperimetric}
:::

::: proof
Let $u_\varepsilon(x) = \int_E \rho_\varepsilon(x - y) \, dy$, a test function on $\mathbb{R}^n$. Its derivative falls on $\rho_\varepsilon(x - y)$, and the derivative in $x$ is minus the derivative in $y$. So the divergence theorem (@thm:esb-divergence) gives
$$ \nabla u_\varepsilon(x) = -\int_E \nabla_y \, \rho_\varepsilon(x - y) \, dy = -\int_{\partial E} \rho_\varepsilon(x - y) \, \nu(y) \, dS(y) . $$
Since $\int \rho_\varepsilon = 1$, Tonelli's theorem gives $\lVert \nabla u_\varepsilon \rVert_{L^1} \le \int_{\partial E} \int_{\mathbb{R}^n} \rho_\varepsilon(x - y) \, dx \, dS(y) = S(\partial E)$. By @thm:esm-sobolev with $p = 1$ we have $\lVert u_\varepsilon \rVert_{L^{n/(n-1)}} \le \frac{1}{2\sqrt n} S(\partial E)$. For $\varepsilon \to 0$ the left side tends to $|E|^{(n-1)/n}$ (@prop:lsp-mollify).
:::

The best constant belongs to the ball. There $|E| = \omega_n r^n$ and $S(\partial E) = n \omega_n r^{n-1}$, so the quotient of the two sides is
$$ \frac{|E|^{(n-1)/n}}{S(\partial E)} = \frac{1}{n \, \omega_n^{1/n}} . $$ {#eq:esm-ball-quotient}
In the plane this is $\frac{1}{2\sqrt\pi} = 0.282$, and @eq:esm-isoperimetric has $\frac{1}{2\sqrt2} = 0.354$. For plane curves @thm:fwrk-isoperimetric proves the best constant with Fourier series. In all dimensions the number in @eq:esm-ball-quotient is the best constant for sets, and also for functions in the inequality of @thm:esm-sobolev with $p = 1$. For functions no $u \ne 0$ in $W^{1,1}(\mathbb{R}^n)$ gives equality: the best function would be $1$ on a ball and $0$ outside, and this jump is not in $W^{1,1}$.

::: check chk:esm-best-constant
Compute $S_4$ from @eq:esm-best-constant. Which function in @eq:esm-extremals with $x_0 = 0$ and $u(0) = 1$ has the value $\frac12$ at $|x| = 1$ for $n = 4$?
:::
