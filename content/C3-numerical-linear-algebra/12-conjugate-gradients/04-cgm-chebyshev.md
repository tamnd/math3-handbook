---
title: The Chebyshev min-max problem
---

Let $0 < a < b$ and suppose the eigenvalues of $A$ lie in $[a, b]$. By @eq:cgm-minmax,
$$ \frac{\lVert e_k \rVert_A}{\lVert e_0 \rVert_A} \le E_k(a, b) = \min_{p \in \mathcal{P}_k^0} \max_{a \le x \le b} \lvert p(x) \rvert . $$ {#eq:cgm-ek}
Chapter 9 built a good candidate for this problem, the scaled Chebyshev polynomial of @eq:cit-chebyshev-p. Chapter 9 stated that it is the best and left the proof to @exr:cit-chebyshev-optimal; we prove it here, with uniqueness.

## The milestone

Let $T_k$ be the Chebyshev polynomial of degree $k$ (@def:bap-chebyshev-t), so $T_k(\cos t) = \cos k t$. Put
$$ \kappa = \frac{b}{a} , \qquad \gamma = \frac{b + a}{b - a} = \frac{\kappa + 1}{\kappa - 1} , \qquad s(x) = \frac{b + a - 2x}{b - a} . $$
The map $s$ takes $[a, b]$ onto $[-1, 1]$, reversing the order, and takes 0 to $\gamma > 1$. In this section $b$ is the end of the interval, not the right side. C1 and Chapter 9 write $\sigma$ for what we call $\gamma$. The scaled polynomial is
$$ p^{*}_k(x) = \frac{T_k(s(x))}{T_k(\gamma)} . $$ {#eq:cgm-pstar}
@fig:cgm-chebyshev-scaled draws it for $k = 3$ and $k = 6$.

::: figure fig:cgm-chebyshev-scaled {fig=c3-cgm-chebyshev-scaled width=0.85}
The scaled polynomials $p^{*}_3$ and $p^{*}_6$ for $[a, b] = [1, 10]$. Both pass through $(0, 1)$ and swing between $\pm M$ on $[1, 10]$, with $M = 1/T_k(\gamma) = 0.2750$ for $k = 3$ and $0.0393$ for $k = 6$.
:::

For $x \ge 1$ the polynomial $T_k$ has a closed form.

::: proposition prop:cgm-cosh-form (Chebyshev polynomials outside the interval)
For $\lvert x \rvert \ge 1$,
$$ T_k(x) = \tfrac12 \Bigl( \bigl( x + \sqrt{x^{2} - 1} \bigr)^{k} + \bigl( x - \sqrt{x^{2} - 1} \bigr)^{k} \Bigr) , $$ {#eq:cgm-cosh}
and for $x \ge 1$ this is $\cosh(k \operatorname{arccosh} x)$, as in C1 (@eq:bap-chebyshev-outside).
:::

::: proof
Let $w_{\pm} = x \pm \sqrt{x^{2} - 1}$, the roots of $w^{2} - 2 x w + 1 = 0$. So $w_{\pm}^{k + 1} = 2 x w_{\pm}^{k} - w_{\pm}^{k - 1}$, and the right side of @eq:cgm-cosh satisfies the recurrence $T_{k + 1} = 2 x T_k - T_{k - 1}$. It equals 1 for $k = 0$ and $x$ for $k = 1$, as $T_0$ and $T_1$ do. For $x = \cosh t$ with $t \ge 0$, $w_{\pm} = e^{\pm t}$ and the right side is $\cosh k t$.
:::

::: lean prop:cgm-cosh-form
:::

::: theorem thm:cgm-chebyshev-minmax (The Chebyshev min-max theorem)
Let $0 < a < b$, $\kappa = b/a$ and $\sigma = (\sqrt{\kappa} - 1)/(\sqrt{\kappa} + 1)$. Then
$$ E_k(a, b) = \frac{1}{T_k(\gamma)} = \frac{2}{\sigma^{k} + \sigma^{-k}} , $$ {#eq:cgm-minmax-value}
and $p^{*}_k$ of @eq:cgm-pstar is the only polynomial of $\mathcal{P}_k^0$ at which the minimum is taken.
:::

::: lean thm:cgm-chebyshev-minmax
:::

The proof has four steps. Let $M = 1/T_k(\gamma)$.

::: proof
Step 1: alternation. $p^{*}_k(0) = 1$ and $\lvert T_k \rvert \le 1$ on $[-1, 1]$, so $p^{*}_k \in \mathcal{P}_k^0$ and $\lvert p^{*}_k \rvert \le M$ on $[a, b]$. At the $k + 1$ points
$$ x_j = \tfrac{b + a}{2} - \tfrac{b - a}{2} \cos \tfrac{j \pi}{k} , \qquad j = 0, 1, \dots, k , $$
we have $s(x_j) = \cos(j \pi / k)$, so $p^{*}_k(x_j) = (-1)^j M$. The maximum is taken with alternating signs, from $x_0 = a$ to $x_k = b$.

Step 2: no polynomial does better. Let $p \in \mathcal{P}_k^0$ with $\lvert p \rvert < M$ on $[a, b]$, and $d = p^{*}_k - p$. Then $(-1)^j d(x_j) = M - (-1)^j p(x_j) > 0$, so $d$ changes sign between $x_{j - 1}$ and $x_j$ and has $k$ zeros in $(a, b)$. Also $d(0) = 1 - 1 = 0$, and $0 < a$. So $d$ has $k + 1$ zeros and degree at most $k$, and $d = 0$, which contradicts $d(x_0) > 0$. Hence $E_k(a, b) = M$.

Step 3: the formula. By @prop:cgm-cosh-form, $T_k(\gamma) = \tfrac12 \bigl( (\gamma + \sqrt{\gamma^{2} - 1})^{k} + (\gamma - \sqrt{\gamma^{2} - 1})^{k} \bigr)$.

Step 4: the value at $\gamma$. From $\gamma = (\kappa + 1)/(\kappa - 1)$, $\gamma^{2} - 1 = 4 \kappa / (\kappa - 1)^{2}$, so
$$ \gamma + \sqrt{\gamma^{2} - 1} = \frac{\kappa + 2 \sqrt{\kappa} + 1}{\kappa - 1} = \frac{\sqrt{\kappa} + 1}{\sqrt{\kappa} - 1} = \frac{1}{\sigma} . $$
The two roots $w_{\pm}$ have product 1, so $\gamma - \sqrt{\gamma^{2} - 1} = \sigma$, and $T_k(\gamma) = (\sigma^{-k} + \sigma^{k})/2$.

Uniqueness. Let $p \in \mathcal{P}_k^0$ with $\lvert p \rvert \le M$ on $[a, b]$, and let $P(y) = T_k(\gamma) \, p(x)$ with $y = s(x)$. Then $P$ has degree at most $k$, $\lvert P \rvert \le 1$ on $[-1, 1]$, and $P(\gamma) = T_k(\gamma)$. Interpolate at the points $y_j = \cos(j \pi / k)$ with the Lagrange polynomials $\ell_j$:
$$ P(y) = \sum_{j = 0}^{k} P(y_j) \ell_j(y) , \qquad T_k(y) = \sum_{j = 0}^{k} (-1)^j \ell_j(y) . $$
For $y > 1$ the sign of $\ell_j(y) = \prod_{i \ne j} (y - y_i)/(y_j - y_i)$ is $(-1)^j$, since $y_i > y_j$ for the $j$ indices $i < j$. So $P(y) \le \sum_j \lvert \ell_j(y) \rvert = T_k(y)$, with equality only if $P(y_j) = (-1)^j$ for all $j$. At $y = \gamma$ equality holds, so $P$ and $T_k$ agree at $k + 1$ points, $P = T_k$, and $p = p^{*}_k$.
:::

@fig:cgm-equioscillation shows step 2 for $k = 3$. A rival that is smaller in absolute value at the first $k$ points of alternation must cross $p^{*}_3$ between them. The difference then has no zeros left, and the rival cannot stay small at $b$.

::: figure fig:cgm-equioscillation {fig=c3-cgm-equioscillation width=0.85}
The scaled polynomial $p = p^{*}_3$ for $[1, 10]$ touches $\pm M$ at the points 1, 3.25, 7.75 and 10 with alternating signs. The rival $q = p - x(x - 2)(x - 7)/1000$ also has $q(0) = 1$. It is smaller in size than $M$ at the first three points, crosses $p$ at 2 and 7, and exceeds $M$ in size at 10.
:::

The inequality $P(y) \le T_k(y)$ for $y \ge 1$ is the zeroth derivative case of a theorem in Mathlib on the derivatives of bounded polynomials. @exr:cgm-lean derives it in Lean.

## The bound for CG

::: corollary cor:cgm-kappa-bound (The Chebyshev bound for CG) {lean="none: the bound needs the optimality of CG over polynomials in the A-norm and an orthonormal eigenbasis, and the CG iteration is not modelled in Lean; the value of the Chebyshev problem is thm:cgm-chebyshev-minmax"}
Let $A$ be symmetric positive definite with the extreme eigenvalues $\lambda_1$ and $\lambda_n$, $\kappa = \lambda_n / \lambda_1 > 1$, and $\sigma$ as in @eq:cgm-sigma. Then
$$ \lVert e_k \rVert_A \le \frac{2}{\sigma^{k} + \sigma^{-k}} \lVert e_0 \rVert_A \le 2 \sigma^{k} \lVert e_0 \rVert_A . $$ {#eq:cgm-bound}
:::

::: proof
Apply @eq:cgm-ek with $[a, b] = [\lambda_1, \lambda_n]$ and @thm:cgm-chebyshev-minmax. The second inequality drops $\sigma^{k}$ from the denominator.
:::

This is @thm:itm-cg-chebyshev of C1 with its best constant. By @thm:cgm-chebyshev-minmax no argument that uses only the interval $[\lambda_1, \lambda_n]$ can give a smaller bound. The first form is smaller than $2\sigma^{k}$ by the factor $1 + \sigma^{2k}$, which matters only in the first steps.

## Counting steps

How many steps bring the bound under a tolerance $\varepsilon$?

::: proposition prop:cgm-steps (Steps for a tolerance)
If $k \ge \tfrac12 (\sqrt{\kappa} + 1) \ln(2 / \varepsilon)$, then $2 \sigma^{k} \le \varepsilon$.
:::

::: proof
Write $\sigma = 1 - t$ with $t = 2/(\sqrt{\kappa} + 1)$. Since $\ln(1 - t) \le -t$, we get $\sigma^{k} \le e^{-k t} \le \varepsilon / 2$.
:::

::: lean prop:cgm-steps
:::

For $\kappa = 100$ and $\varepsilon = 10^{-6}$, $\sigma = 9/11$ and the rule asks for 80 steps. The bound $2\sigma^{k}$ itself is below $10^{-6}$ from step 73, since $\ln(11/9) = 0.2007$ exceeds $t = 2/11$. The rule is simple and safe, and its message is that the steps grow like $\sqrt{\kappa}$.

::: algorithm alg:cgm-chebyshev-bound (The Chebyshev bound and the step count)
1. $\sigma \leftarrow (\sqrt{\kappa} - 1)/(\sqrt{\kappa} + 1)$, $\ s \leftarrow \sigma^{k}$
2. bound $\leftarrow 2 s / (1 + s^{2})$
3. steps $\leftarrow \lceil \tfrac12 (\sqrt{\kappa} + 1) \ln(2/\varepsilon) \rceil$
:::

The Go functions `ChebyshevBound` and `Steps` compute these, and `BoundSteps` finds the first $k$ with $2\sigma^{k} \le \varepsilon$. Steepest descent reduces the energy norm by $(\kappa - 1)/(\kappa + 1)$ per step in the worst case (@sec:itm-descent), so its steps grow like $\kappa$. @fig:cgm-rate compares the two.

::: figure fig:cgm-rate {fig=c3-cgm-rate width=0.85}
(a) The rates $\sigma$ of CG and $(\kappa - 1)/(\kappa + 1)$ of steepest descent against $\kappa$. (b) The steps for $10^{-6}$ given by @prop:cgm-steps for CG and by the bound for steepest descent: 80 for CG and 691 for steepest descent at $\kappa = 100$, and 733 and 69078 at $\kappa = 10^{4}$.
:::

## Chebyshev polynomials in N3 {#sec:cgm-link-n3 link=N3}

This section links the min-max problem to the approximation theory of N3. Write $p(x) = 1 - x q(x)$ with $q$ of degree less than $k$. Then $E_k(a, b)$ is the distance in the uniform norm on $[a, b]$ from the constant 1 to the space of the functions $x q(x)$. This space has dimension $k$, and a nonzero function in it has at most $k - 1$ zeros in $[a, b]$, since $a > 0$. N3 proves Chebyshev's equioscillation theorem for polynomials (@thm:sw-equioscillation). The same characterization, with $k + 1$ points, holds for every space of dimension $k$ whose nonzero functions have at most $k - 1$ zeros in the interval, and this space is one. By @prop:sw-chebyshev-minimal, $T_k / 2^{k - 1}$ is the monic polynomial of degree $k$ with the least uniform norm on $[-1, 1]$; here the normalization is at $\gamma$ instead. The geometric rate $\sigma^{k}$ comes from the analyticity of $1/x$ near $[a, b]$.

::: check chk:cgm-chebyshev
1. Find the points of alternation of $p^{*}_2$ for $[a, b] = [1, 9]$, and the value $M$.
2. Why does step 2 of the proof need $0 < a$?
3. Show that $T_k(\gamma) \ge \tfrac12 \sigma^{-k}$.
:::
