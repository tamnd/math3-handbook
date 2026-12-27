---
title: The preparation theorem
---

Let $f$ be regular of order $k$ in $z_n$. For $z' = 0$ it has a zero of order $k$ at $z_n = 0$. We follow this zero when $z'$ moves. For this we need a polydisc in which the zeros cannot escape through the side.

::: definition def:wprp-good (Good polydisc) {lean="none: rests on def:wprp-regular"}
Let $f$ be regular of order $k$ in $z_n$. A polydisc $P = P' \times D$ with $D = D(0, \rho)$ is *good* for $f$ if $f$ is holomorphic near $\bar P$ and

1. $f(0, z_n) \ne 0$ for $0 < |z_n| \le \rho$;
2. $f(z', z_n) \ne 0$ for all $z' \in \bar P'$ and all $z_n$ with $|z_n| = \rho$.
:::

For $n = 1$ the space of the $z'$ is one point, and condition 2 follows from condition 1. The part $\bar P' \times \partial D$ of the boundary carries all integrals of this chapter. @fig:wprp-polydisc shows it.

::: figure fig:wprp-polydisc {fig=n15-wprp-polydisc width=0.9}
A good polydisc in the plane of $|z'|$ and $|z_n|$. The function has no zeros on the thick side $|z_n| = \rho$. The zeros, in the shaded part, can leave the polydisc only through the side where $|z'|$ is largest.
:::

::: lemma lem:wprp-good (Good polydiscs exist) {lean="none: rests on def:wprp-good"}
Let $f_1, \dots, f_m$ be germs that are regular in $z_n$.

1. There is $\rho_0 > 0$ such that for each $\rho \le \rho_0$ there is $\delta > 0$ with this property: each polydisc $P' \times D(0, \rho)$ whose radii in $z'$ are at most $\delta$ is good for all $f_j$. So the good polydiscs form a basis of the neighborhoods of $0$. If $P' \times D$ is good and $Q' \subseteq P'$ is a smaller polydisc, then $Q' \times D$ is good.
2. Let $P' \times D$ be good for $f$, and let $k$ be the order of $f$ in $z_n$. For each $z' \in \bar P'$ the function $f(z', \cdot)$ has exactly $k$ zeros in $D$, counted with their orders.
:::

::: proof
1. The functions $f_j(0, \cdot)$ are not identically $0$, so their zeros are isolated (@prop:cif-zeros-isolated). Choose $\rho_0$ so small that all $f_j$ are holomorphic near the points $(0, z_n)$ with $|z_n| \le \rho_0$ and have no zeros there except $z_n = 0$. Let $\rho \le \rho_0$. The set where all $f_j$ are holomorphic is an open neighborhood of the compact set $\{0\} \times \bar D(0, \rho)$. The set where no $f_j$ is $0$ is an open neighborhood of $\{0\} \times \partial D(0, \rho)$. An open set that contains $\{0\} \times K$ with $K$ compact contains $\{|z_j| \le \delta \text{ for } j < n\} \times K$ for some $\delta > 0$. The last statement is clear from the definition.
2. The number of zeros is
$$ N(z') = \frac{1}{2\pi i} \oint_{|\zeta| = \rho} \frac{\partial_n f(z', \zeta)}{f(z', \zeta)} \, d\zeta , $$ {#eq:wprp-number}
by @thm:argp-power-sums. The integrand is continuous on the compact set $\bar P' \times \partial D$, so $N$ is continuous on $\bar P'$. It takes only integer values, and $\bar P'$ is connected. So $N(z') = N(0) = k$.
:::

::: definition def:wprp-weierstrass (Weierstrass polynomial) {lean="none: the polynomial version over a local ring is Polynomial.IsDistinguishedAt in Mathlib"}
A **Weierstrass polynomial** of degree $k \ge 0$ in $z_n$ is a polynomial
$$ W = z_n^k + a_1(z') \, z_n^{k - 1} + \dots + a_k(z') $$ {#eq:wprp-polynomial}
with $a_j \in \mathcal{O}_{n - 1}$ and $a_j(0) = 0$ for all $j$. For $k = 0$ it is $W = 1$.
:::

So $W(0, z_n) = z_n^k$, and $W$ is regular of order $k$. A Weierstrass polynomial of degree $k \ge 1$ is $0$ at the origin, and it is no unit.

::: theorem thm:wprp-preparation (Weierstrass preparation theorem) {lean="none: Mathlib has the formal version as PowerSeries.IsWeierstrassFactorization"}
Let $f \in \mathcal{O}_n$ be regular of order $k$ in $z_n$.

1. There are exactly one unit $u \in \mathcal{O}_n$ and exactly one Weierstrass polynomial $W$ in $z_n$ with $f = uW$. The degree of $W$ is $k$.
2. Let $P = P' \times D$ be good for $f$. Then the coefficients $a_j$ of $W$ are holomorphic near $\bar P'$, the unit $u$ is holomorphic and without zeros near $\bar P$, and $f = uW$ holds there. For each $z' \in \bar P'$ the $k$ zeros of $W(z', \cdot)$ lie in $D$, and they are the zeros of $f(z', \cdot)$ in $D$ with the same orders. In particular $P$ is good for $W$.
:::

This is the **Weierstrass preparation theorem**. The proof builds $W$ from the zeros of $f$ over each point $z'$. The power sums of the zeros are integrals, so they are holomorphic in $z'$, and the coefficients are polynomials in the power sums. Then one more integral shows that $f/W$ is holomorphic.

::: proof
*The polynomial.* Let $P$ be good for $f$. The conditions of @def:wprp-good hold on a compact set, so there is an open set $V' \supseteq \bar P'$ such that $f$ is holomorphic near $\bar V' \times \bar D$ and has no zeros on $\bar V' \times \partial D$. We take a slightly larger polydisc for $V'$. Then $V' \times D$ is good for $f$. For $z' \in V'$ let $w_1(z'), \dots, w_k(z')$ be the zeros of $f(z', \cdot)$ in $D$, repeated by their orders. By @lem:wprp-good there are $k$ of them. Their power sums are
$$ s_m(z') = \sum_{i = 1}^{k} w_i(z')^m = \frac{1}{2\pi i} \oint_{|\zeta| = \rho} \zeta^m \, \frac{\partial_n f(z', \zeta)}{f(z', \zeta)} \, d\zeta , $$ {#eq:wprp-power-sums}
by @thm:argp-power-sums. The integrand is continuous in $(z', \zeta)$ and holomorphic in each $z_j$. So $s_m$ is continuous, and by @prop:cif-integral-holomorphic it is holomorphic in each $z_j$. By @thm:hsev-equivalent it is holomorphic on $V'$.

Put $W(z) = \prod_{i = 1}^{k} (z_n - w_i(z')) = z_n^k + a_1(z') \, z_n^{k - 1} + \dots + a_k(z')$. Then $a_m$ is $(-1)^m$ times the elementary symmetric function of the $w_i(z')$, and Newton's formulas (@prop:splf-newton-identities) say
$$ m \, a_m = - \left( s_m + a_1 s_{m - 1} + \dots + a_{m - 1} s_1 \right) , \qquad 1 \le m \le k . $$ {#eq:wprp-newton-formulas}
We can divide by $m$, so by induction each $a_m$ is a polynomial in $s_1, \dots, s_m$, and it is holomorphic on $V'$. For $z' = 0$ all $w_i$ are $0$, so $a_m(0) = 0$.

*The unit.* For fixed $z' \in V'$ the functions $f(z', \cdot)$ and $W(z', \cdot)$ have the same zeros in $D$ with the same orders. So their quotient extends to a holomorphic function of $z_n \in D$ without zeros. Call it $u(z', \cdot)$. By @thm:cif-integral-formula on the circle, where $W$ is not $0$,
$$ u(z', z_n) = \frac{1}{2\pi i} \oint_{|\zeta| = \rho} \frac{f(z', \zeta)}{W(z', \zeta)} \, \frac{d\zeta}{\zeta - z_n} , \qquad |z_n| < \rho . $$ {#eq:wprp-unit}
The right side is continuous in $(z', z_n)$ and holomorphic in each variable, so $u$ is holomorphic on $V' \times D$. Near the points with $|z_n| = \rho$ the quotient $f/W$ is holomorphic without zeros. It agrees with $u$ where both are defined. So $u$ is holomorphic and without zeros near $\bar P$, and $f = uW$. This proves part 2 for this $W$, and the existence in part 1.

*Uniqueness.* Let $f = u_1W_1$ with another unit and another Weierstrass polynomial, of degree $k_1$. Then $f(0, z_n) = u_1(0, z_n) \, z_n^{k_1}$, so $k_1 = k$. Choose a polydisc $P$ that is good for $f$ and so small that $u, W, u_1, W_1$ are holomorphic near $\bar P$, with $f = uW = u_1W_1$, and $u$ and $u_1$ have no zeros there. For $z' \in P'$ the zeros of $W_1(z', \cdot)$ in $D$ are those of $f(z', \cdot)$ with the same orders, and there are $k$ of them. So all zeros of the polynomial $W_1(z', \cdot)$ of degree $k$ lie in $D$. The same holds for $W$. Hence $W_1(z', \cdot)$ and $W(z', \cdot)$ are monic polynomials with the same zeros and the same orders, and they are equal. So $W_1 = W$. Then $W(u - u_1) = 0$ and $\mathcal{O}_n$ is an integral domain, so $u_1 = u$.
:::

If $f(z', z_n)$ is regular of order 1, then $W = z_n - h(z')$, and $f = 0$ is the graph of the holomorphic function $h$. This is the implicit function theorem for one equation, and @exr:wprp-implicit proves it in this way.

::: example ex:wprp-exponential (The polynomial of $e^w - 1 - w + z$)
We compute the coefficients in @eq:wprp-coefficients. The function $2(e^w - 1 - w)/w^2 = 1 + \frac{w}{3} + \cdots$ has the value 1 at $w = 0$. So it has a holomorphic square root near $0$ with the value 1 there, and $s = w \sqrt{2(e^w - 1 - w)/w^2}$ is a holomorphic function of $w$ with derivative 1 at $0$. The equation $e^w - 1 - w + z = 0$ says
$$ \frac{s^2}{2} = -z . $$
The inverse function $w = \omega(s)$ is holomorphic near $s = 0$. If $s$ solves $s^2 = -2z$, then the two zeros are $\omega(s)$ and $\omega(-s)$. We find $\omega$ from $\omega' (e^{\omega} - 1) = s$, term by term:
$$ \omega(s) = s - \frac{s^2}{6} + \frac{s^3}{36} - \frac{s^4}{270} + \frac{s^5}{4320} + \frac{s^6}{17010} + \cdots . $$ {#eq:wprp-omega}
In the sum $\omega(s) + \omega(-s)$ the odd powers cancel. With $s^2 = -2z$ we get
$$ -a_1 = 2\left( -\frac{s^2}{6} - \frac{s^4}{270} + \frac{s^6}{17010} \right) + \cdots = \frac{2}{3} z - \frac{4}{135} z^2 - \frac{8}{8505} z^3 + \cdots . $$
Write $\omega = E + O$ with the even part $E$ and the odd part $O$. Then $a_2 = \omega(s)\omega(-s) = E^2 - O^2$, and this is
$$ -s^2 + \left( \frac{1}{36} - \frac{1}{18} \right) s^4 + \left( \frac{1}{810} - \frac{1}{1296} - \frac{1}{2160} \right) s^6 + \cdots = 2z - \frac{1}{9} z^2 + 0 \cdot z^3 + \cdots . $$
:::

The zeros $\omega(\pm s)$ are power series in $\sqrt{z}$. @sec:wprp-puiseux shows that this happens for each irreducible Weierstrass polynomial in two variables.

::: check chk:wprp-preparation
1. Which Weierstrass polynomial belongs to $f(z, w) = w^3$, and which one to $f(z, w) = (1 + z + w)(w^2 - z)$?
2. Why is the polydisc $\{|z| < 0.28\} \times \{|w| < 1\}$ good for $e^w - 1 - w + z$?
:::
