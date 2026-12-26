---
title: The hypergeometric method
---

For some Thue equations an older idea of Thue gives much more than linear forms in logarithms. At a rational point $z$ near $0$ the Padé approximants of $(1-z)^{1/3}$ give fractions near a cube root, and with them an exponent below $3$ with explicit constants. This is the **hypergeometric method**, named after the series of Gauss from which the approximants come.

## Approximants of the cube root

Write $\binom{x}{k} = x(x-1)\cdots(x-k+1)/k!$ for real $x$. For $r \geq 0$ put
$$ X_r(z) = \sum_{k=0}^{r}\binom{r+\frac13}{k}\binom{2r-k}{r}(-z)^k , $$ {#eq:dsun-pade-x}
and let $U_r(z)$ be the sum of the terms of degree at most $r$ in the power series of $(1-z)^{-1/3}X_r(z)$.

::: proposition prop:dsun-pade-root (Padé approximants of the cube root) {lean="none: Mathlib has no approximants of Padé"}
Let $r \geq 0$ and $E_r(z) = X_r(z) - (1-z)^{1/3}U_r(z)$ for $\lvert z\rvert < 1$.

1. The power series of $E_r$ starts with the term $e_rz^{2r+1}$, where $e_r = \frac{1}{(2r+1)!}\prod_{i=0}^{r}(i+\frac13)\prod_{i=1}^{r}(i-\frac13) > 0$.
2. For $0 < z < 1$,
$$ E_r(z) = \frac{(2r+1)!\,e_r}{(r!)^2}\,z^{2r+1}\int_0^1 t^r(1-t)^r(1-zt)^{-r-2/3}\,dt . $$ {#eq:dsun-pade-integral}
3. $X_rU_{r+1} - X_{r+1}U_r = e_r\binom{2r+2}{r+1}z^{2r+1}$.
4. For $0 \leq k \leq r$, the coefficients of $z^k$ in $X_r$ and in $U_r$ become integers when we multiply them by $3^{k+v_3(k!)}$.
:::

The plan of the proof: in (1) a sum of binomial coefficients collapses. In (2) a dimension count shows that the integral and $E_r$ are proportional. (3) follows from (1), and (4) counts prime factors.

::: proof
(1) The coefficient of $z^m$ in $(1-z)^{-1/3}X_r$ is
$$ c_m = (-1)^m\sum_{k=0}^{\min(r,m)}\binom{a}{k}\binom{b}{m-k}p(k), \qquad a = r + \tfrac13,\quad b = -\tfrac13,\quad p(k) = \binom{2r-k}{r} . $$
Here $p$ is a polynomial of degree $r$ that vanishes at $k = r+1, \dots, 2r$. Write $p(k) = \sum_{j\leq r}p_j\,k(k-1)\cdots(k-j+1)$. With $k(k-1)\cdots(k-j+1)\binom{a}{k} = a(a-1)\cdots(a-j+1)\binom{a-j}{k-j}$, the identity of Vandermonde gives
$$ \sum_{k=0}^{m}\binom{a}{k}\binom{b}{m-k}p(k) = \sum_{j\leq r}p_j\,a(a-1)\cdots(a-j+1)\binom{r-j}{m-j} , $$ {#eq:dsun-vandermonde}
since $a + b = r$. For $m > r$ the right side is $0$. For $r < m \leq 2r$ the terms with $k > r$ on the left are $0$, so $c_m = 0$. For $m = 2r+1$ the left side has one more term, at $k = 2r+1$, and $p(2r+1) = (-1)^r$. So $c_{2r+1} = (-1)^r\binom{r+1/3}{2r+1} = e_r$. As $E_r = (1-z)^{1/3}\bigl((1-z)^{-1/3}X_r - U_r\bigr) = (1-z)^{1/3}\sum_{m>2r}c_mz^m$, this is (1).

(2) Let $V$ be the space of pairs $(A, B)$ of polynomials of degree at most $r$ for which the series of $A - (1-z)^{1/3}B$ starts at $z^{2r+1}$ or later. We show that $\dim V \leq 1$. Let $(A, B) \in V$ with $A(0) = 0$. Then $B(0) = 0$, so $A = zA_1$ and $B = zB_1$ with degrees at most $r - 1$, and $G = A_1 - (1-z)^{1/3}B_1$ starts at $z^{2r}$. By the rule of Leibniz $G^{(r)} = -(1-z)^{1/3-r}Q$ with a polynomial $Q$ of degree at most $r - 1$. As $G^{(r)}$ starts at $z^r$, $Q = 0$. So $(1-z)^{1/3}B_1$ is a polynomial. As $(1-z)^{1/3}$ is not a rational function (the degrees in $(1-z)R^3 = P^3$ differ modulo $3$), $B_1 = 0$, and then $A_1 = 0$. So $A(0)$ determines the pair, and $\dim V \leq 1$.

Let $I(z)$ be the integral in @eq:dsun-pade-integral. It is a power series in $z$ for $\lvert z\rvert < 1$, with $I(0) = \int_0^1t^r(1-t)^r\,dt = (r!)^2/(2r+1)!$. The $r$-th derivative of $(1-zt)^{-2/3}$ in $t$ is $\frac23\cdot\frac53\cdots\frac{3r-1}{3}\,z^r(1-zt)^{-r-2/3}$. So $r$ integrations by parts, with no boundary terms, turn $I(z)$ into a constant times $z^{-r}\int_0^1P(t)(1-zt)^{-2/3}\,dt$ with a polynomial $P$ of degree $r$. With $u = 1 - zt$, $\int_0^1t^k(1-zt)^{-2/3}\,dt = z^{-k-1}\bigl(\alpha_k - (1-z)^{1/3}\beta_k(z)\bigr)$ with a number $\alpha_k$ and a polynomial $\beta_k$ of degree $k$. Hence $z^{2r+1}I(z) = A - (1-z)^{1/3}B$ with $(A, B) \in V$. As $(X_r, U_r) \in V$ by (1), the two pairs are proportional, and a comparison of the coefficients of $z^{2r+1}$ gives @eq:dsun-pade-integral.

(3) The left side equals $E_rU_{r+1} - E_{r+1}U_r$. It is a polynomial of degree at most $2r+1$ and, by (1), it starts at $z^{2r+1}$. Its coefficient of $z^{2r+1}$ is $e_rU_{r+1}(0) = e_r\binom{2r+2}{r+1}$.

(4) The number $3^kk!\binom{r+1/3}{k} = \prod_{i=0}^{k-1}(3r+1-3i)$ is a product of $k$ terms of an arithmetic progression with difference $-3$. For a prime $p \neq 3$ each $p^e$ consecutive terms contain a multiple of $p^e$, so the product has at least as many factors $p$ as $k!$. So $3^{k+v_3(k!)}\binom{r+1/3}{k}$ is an integer, and in the same way $3^{j+v_3(j!)}\binom{-1/3}{j}$. This gives the claim, as $v_3(k!) + v_3(j!) \leq v_3((k+j)!)$.
:::

## Baker's bound for the cube root of 2

Take $z = \frac{3}{128}$. Then $4\sqrt[3]{2}\,(1-z)^{1/3} = 5$. Put $N_r = 128^r\,3^{v_3(r!)}$, $a_r = 4N_rX_r(\frac{3}{128})$ and $b_r = 5N_rU_r(\frac{3}{128})$. By part (4) of @prop:dsun-pade-root and $v_3(k!) \leq v_3(r!)$, the numbers $a_r$ and $b_r$ are integers, and
$$ a_r\sqrt[3]{2} - b_r = 4\sqrt[3]{2}\,N_rE_r(\tfrac{3}{128}) . $$ {#eq:dsun-pade-form}
The first pairs are $(4, 5)$, $(1008, 1270)$ and $(382520, 481945)$ (@fig:dsun-pade).

::: figure fig:dsun-pade {fig=t8-dsun-pade width=0.85}
The first approximants of $\sqrt[3]{2}$ on a logarithmic scale. The points give $\log_{10}a_r$ and $\log_{10}\lvert a_r\sqrt[3]{2} - b_r\rvert$ for $r = 0, \dots, 12$, and the lines are the bounds $k_0Q^r$ and $l_0E^r$ of the proof of @thm:dsun-cube-root.
:::

::: theorem thm:dsun-cube-root (Baker's bound for the cube root of 2) {lean="none: rests on Padé approximants, which Mathlib does not have"}
For all integers $p$ and $q$ with $q \geq 1$,
$$ \Bigl\lvert\sqrt[3]{2} - \frac pq\Bigr\rvert > \frac{10^{-5}}{q^{2.95}} . $$
:::

The plan of the proof: we bound $a_r$ and the error of @eq:dsun-pade-form by geometric sequences. For a given $p/q$ we choose $r$ so that the error at $r$ is less than $\frac{1}{2q}$. By part (3), one of $r$ and $r+1$ gives a fraction other than $p/q$. The distance between the two fractions keeps $\sqrt[3]{2}$ away from $p/q$.

::: proof
Let $z = \frac{3}{128}$ and $s = \sqrt{1-z} = 0.98821\ldots$. On $[0, 1]$ the function $t(1-t)/(1-zt)$ has its maximum $(1+s)^{-2}$ at $t = 1/(1+s)$. In @eq:dsun-pade-integral the factor before the integral is $\frac13\prod_{i=1}^{r}(1 - \frac{1}{9i^2}) \leq \frac13$, and the integrand is $\bigl(t(1-t)/(1-zt)\bigr)^r(1-zt)^{-2/3}$. So $0 < E_r(z) \leq \frac13z^{2r+1}(1+s)^{-2r}(1-z)^{-2/3}$. Next, $\binom{2r-k}{r}$ is the coefficient of $w^{r-k}$ in $(1-w)^{-r-1}$, so $X_r(z)$ is the coefficient of $w^r$ in $(1-zw)^{r+1/3}(1-w)^{-r-1}$. On the circle $\lvert w\rvert = \rho = 1/(1+s)$ we have $\lvert 1-zw\rvert/\lvert 1-w\rvert = \lvert z + (1-z)/(1-w)\rvert \leq (1-z\rho)/(1-\rho)$. The estimate of Cauchy gives $\lvert X_r(z)\rvert \leq (1-z\rho)^{r+1/3}(1-\rho)^{-r-1}\rho^{-r} = s^{-2/3}(1+s)^{2r+1}$. With $3^{v_3(r!)} \leq 3^{r/2}$ we get $\lvert a_r\rvert \leq k_0Q^r$ and $\lvert a_r\sqrt[3]{2} - b_r\rvert \leq l_0E^r$, where $k_0 = 4s^{-2/3}(1+s) = 8.016\ldots$, $Q = 877 > 128\sqrt3\,(1+s)^2 = 876.39\ldots$, $l_0 = \frac43\sqrt[3]{2}\,z(1-z)^{-2/3} = \frac{1}{25}$ and $E = 9\sqrt3/(128(1+s)^2) = 0.030808\ldots$.

Put $\kappa = 1 + \log Q/\log(1/E) = 2.9472\ldots$. Let $p/q$ be given, and let $r \geq 0$ be the least integer with $l_0E^r < \frac{1}{2q}$. By part (3), $a_rb_{r+1} - a_{r+1}b_r = 20N_rN_{r+1}e_r\binom{2r+2}{r+1}z^{2r+1} \neq 0$. So $a_jp - b_jq \neq 0$ for $j = r$ or $j = r+1$. For this $j$,
$$ \frac1q \leq \Bigl\lvert a_j\frac pq - b_j\Bigr\rvert \leq \lvert a_j\rvert\Bigl\lvert\sqrt[3]{2} - \frac pq\Bigr\rvert + \lvert a_j\sqrt[3]{2} - b_j\rvert < \lvert a_j\rvert\Bigl\lvert\sqrt[3]{2} - \frac pq\Bigr\rvert + \frac{1}{2q} , $$
so $\lvert\sqrt[3]{2} - p/q\rvert > 1/(2q\lvert a_j\rvert) \geq 1/(2qk_0Q^{r+1})$. If $r \geq 1$, then $l_0E^{r-1} \geq \frac{1}{2q}$ by the choice of $r$, so $Q^{r-1} = E^{-(r-1)(\kappa-1)} \leq (2l_0q)^{\kappa-1}$. If $r = 0$, the same bound holds because $Q(2l_0)^{\kappa-1} = 6.41\ldots \geq 1$. In both cases
$$ \Bigl\lvert\sqrt[3]{2} - \frac pq\Bigr\rvert > \frac{1}{2k_0Q^2(2l_0)^{\kappa-1}q^{\kappa}} = \frac{1.109\ldots\cdot10^{-5}}{q^{\kappa}} \geq \frac{10^{-5}}{q^{2.95}} . $$
:::

The bound is effective. In 1964 Baker had the exponent $2.955$ and the constant $10^{-6}$ [@baker1964]. Bennett later proved $\lvert\sqrt[3]{2} - p/q\rvert \geq 1/(4q^{5/2})$ with the same method and a sharper choice of approximants [@bennett1997].

::: example ex:dsun-cube-two (The equation x³ - 2y³ = 1)
Its integer solutions are $(1, 0)$ and $(-1, -1)$.

Let $(x, y)$ be a solution with $y \neq 0$, and $\alpha = \sqrt[3]{2}$. Then $x - \alpha y = 1/(x^2 + \alpha xy + \alpha^2y^2)$ with a denominator $\geq \frac34\alpha^2y^2$. So $\lvert x/y - \alpha\rvert \leq 4/(3\alpha^2\lvert y\rvert^3) < 0.84\,\lvert y\rvert^{-3}$. With @thm:dsun-cube-root, $10^{-5}\lvert y\rvert^{-2.95} < 0.84\,\lvert y\rvert^{-3}$, so $\lvert y\rvert^{0.05} < 84000$ and $\lvert y\rvert < 84000^{20} < 10^{99}$.

If $\lvert y\rvert \geq 2$, then $0.84\,\lvert y\rvert^{-3} < 1/(2y^2)$, and $x/y$ is in lowest terms. So $x/y = p/q$ with $q = \lvert y\rvert$ is a convergent of $\alpha$ by the criterion of Legendre (@thm:cfr-legendre-criterion), and $p^3 - 2q^3 = \pm1$. The program computes the $181$ convergents with denominators below $10^{99}$ from $\alpha$ with $400$ correct digits. Only $1/1$ gives $\pm1$. For $\lvert y\rvert = 1$ we need $x^3 = 1 \pm 2$, so $(x, y) = (-1, -1)$, and $y = 0$ gives $(1, 0)$.
:::

For the family $ax^n - by^n$ the method gives more.

::: theorem thm:dsun-bennett (Bennett, stated) {lean="none: rests on the hypergeometric method and a large computation, which Mathlib does not have"}
Let $a$, $b$ and $n$ be positive integers with $n \geq 3$. Then $\lvert ax^n - by^n\rvert = 1$ has at most one solution in positive integers $x$ and $y$.
:::

Bennett combines the hypergeometric method with linear forms in logarithms and a large computation [@bennett2001]. For $x^3 - 2y^3 = \pm1$ the one positive solution is $(1, 1)$.

::: check chk:dsun-hypergeometric
1. Compute $X_1$ and $U_1$, and check that $a_1 = 1008$ and $b_1 = 1270$.
2. Why can no bound of the form of @thm:dsun-cube-root hold with an exponent below $2$?
3. Where does the proof of @thm:dsun-cube-root use part (3) of @prop:dsun-pade-root?
:::
