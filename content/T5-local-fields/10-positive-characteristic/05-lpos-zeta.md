---
title: A zeta function that is a fraction
---

The zeta function of Riemann is a sum over all positive numbers. We do the same with all monic polynomials.

## The zeta function of the ring of polynomials

For $s \in \mathbb{C}$ with $\operatorname{Re}s > 1$ let $\zeta_A(s) = \sum_a \lvert a \rvert^{-s}$ with the sum over all monic $a \in A$. The absolute value takes only the values $q^n$, so everything is a function of $u = q^{-s}$. There are $q^n$ monic polynomials of degree $n$. Hence with $Z(u) = \sum_a u^{\deg a}$
$$ Z(u) = \sum_{n = 0}^\infty q^nu^n = \frac1{1 - qu} , \qquad \zeta_A(s) = \frac1{1 - q^{1 - s}} . $$ {#eq:lpos-zeta}
The unique factorization gives the product of Euler
$$ Z(u) = \prod_P \frac1{1 - u^{\deg P}} . $$ {#eq:lpos-euler-product}
As series in $u$ both formulas are identities without a question of convergence, because only finitely many $P$ have a given degree. As functions they hold for $\lvert u \rvert < \frac1q$.

So the zeta function has one pole at $u = \frac1q$ and no zeros. This is enough for an exact count of the primes. Let $N_d$ be the number of the monic irreducible polynomials of degree $d$. We take $u\frac d{du}\log$ of both formulas. This gives $\sum_n q^nu^n = \sum_d dN_d\sum_{k \geq 1} u^{dk}$ with $n \geq 1$, that is,
$$ q^n = \sum_{d \mid n} d\,N_d . $$ {#eq:lpos-count}
For $n = 2$ we get $N_2 = \frac{q^2 - q}2$. In general $N_n = \frac{q^n}n$ up to an error of at most $\frac{2q^{n/2}}n$ (@chk:lpos-zeta). For the number of primes up to $x$, compared with $\int_2^x \frac{ds}{\log s}$, the Riemann hypothesis would give an error of at most a constant times $\sqrt x\log x$.

## The L-function of a quadratic extension

Let $q$ be odd and $g \in A$ squarefree of degree $n \geq 1$ with the leading coefficient $c$. The splitting of the places in $F(\sqrt g)$ is contained in one function,
$$ L(u, g) = \sum_{a \text{ monic}} \left(\frac ga\right)u^{\deg a} = \prod_P \frac1{1 - \left(\frac gP\right)u^{\deg P}} . $$ {#eq:lpos-l}

::: proposition prop:lpos-zeta (The L-function is a polynomial) {lean="none: Mathlib has no L-functions of characters of polynomial rings"}
1. $L(u, g)$ is a polynomial in $u$ with whole coefficients and with a degree of at most $n - 1$.
2. If $n$ is even, then $1 - \chi(c)u$ divides $L(u, g)$.
:::

::: proof
Let $g = cg_1$ with a monic polynomial $g_1$, and let $a$ be monic of degree $m$. If $a$ and $g_1$ have no common factor, then by @eq:lpos-constant and @cor:lpos-jacobi
$$ \left(\frac ga\right) = \chi(c)^m\left(\frac{g_1}a\right) = \chi(c)^m(-1)^{\frac{q - 1}2nm}\left(\frac a{g_1}\right) . $$ {#eq:lpos-flip}
If they have a common factor, both sides are $0$. So the coefficient of $u^m$ in $L(u, g)$ is $\pm S_m$ with $S_m = \sum \left(\frac a{g_1}\right)$ over the monic $a$ of degree $m$.

*Part 1.* Let $m \geq n$. Each class modulo $g_1$ contains exactly $q^{m - n}$ monic polynomials of degree $m$. So $S_m$ is $q^{m - n}$ times the sum of $\left(\frac a{g_1}\right)$ over all classes $a$ modulo $g_1$. We show that this sum $T$ is $0$. Let $P$ be a prime factor of $g_1$. By the Chinese remainder theorem there is a $b$ that is not a square modulo $P$ and is $1$ modulo $\frac{g_1}P$. Here we use that $g$ is squarefree. Then $\left(\frac b{g_1}\right) = -1$. The multiplication by $b$ permutes the units modulo $g_1$. So $T = -T$, and $T = 0$.

*Part 2.* Let $n$ be even. The sign in @eq:lpos-flip is then $\chi(c)^m$. So for $\varepsilon = \chi(c)$ we have $L(\varepsilon, g) = \sum_{m < n} S_m$, and this is the sum of $\left(\frac a{g_1}\right)$ over all monic $a$ with $\deg a < n$. Each nonzero class modulo $g_1$ is $c'a$ with exactly one such $a$ and one $c' \in \mathbb{F}_q^\times$, and $\left(\frac{c'}{g_1}\right) = \chi(c')^n = 1$. So $T = (q - 1)L(\varepsilon, g)$. Since $T = 0$, also $L(\varepsilon, g) = 0$.
:::

In part 2 the factor belongs to the place $\infty$. By @prop:lpos-quadratic $\infty$ splits for $\chi(c) = 1$ and is inert for $\chi(c) = -1$. The factor would be canceled by the factor of $\infty$ in the product of Euler.

::: example ex:lpos-l-functions (Two L-functions over $\mathbb{F}_3$)
Let $q = 3$. By part 1 a cubic $g$ has $L(u, g) = 1 + a_1u + a_2u^2$. The coefficient $a_1$ is the sum of $\chi(g(x))$ for $x \in \mathbb{F}_3$, because $\left(\frac g{t - x}\right) = \chi(g(x))$. The coefficient $a_2$ is a sum over nine polynomials. Six are products of two linear ones, and three are irreducible. We use the symbols from @ex:lpos-two-cubics.

- For $g_1 = t^3 - t$ all symbols of linear polynomials are $0$, and the irreducible ones of degree $2$ have the symbol $1$. So $L(u, g_1) = 1 + 3u^2$.
- For $g_2 = t^3 - t + 1$ the linear ones have the symbol $1$, and those of degree $2$ have $-1$. So $a_1 = 3$ and $a_2 = 6 - 3 = 3$, and $L(u, g_2) = 1 + 3u + 3u^2$.

The zeros are $\pm\frac i{\sqrt3}$ in the first case and $\frac{-3 \pm i\sqrt3}6$ in the second case. All four have the absolute value $\frac1{\sqrt3}$.
:::

The coefficient $a_1$ counts points. The equation $y^2 = g(x)$ has $1 + \chi(g(x))$ solutions $y$ for each $x$. So it has $q + a_1$ solutions in $\mathbb{F}_q^2$: three for $g_1$ and six for $g_2$.

That all four zeros lie on one circle is no accident. Weil proved in 1948 that this always happens.

*Stated, not proved here* [@weil1948b]. *Let $g$ be squarefree of degree $n \geq 1$. Each zero $u$ of $L(u, g)$ with $u \neq \pm1$ has $\lvert u \rvert = q^{-1/2}$.*

With $u = q^{-s}$ this says $\operatorname{Re}s = \frac12$. So the Riemann hypothesis is a theorem in the right column. For the left column a preprint of OpenAI, dated December 11, 2026, claims a proof [@openai2026da]. It is not refereed at the time of writing, and this chapter does not use it. In @fig:lpos-zeta there are the zeros for many $g$. The proof of Weil uses the geometry of the curve $y^2 = g(x)$. For polynomials of degree $3$ @exr:lpos-weil-cubic derives the exact radius from a weaker estimate. The book [@rosen2002] has a proof that needs no geometry of surfaces.

::: figure fig:lpos-zeta {fig=t5-lpos-zeta width=0.95}
The zeros of $L(u, g)$ for all monic squarefree $g$ over $\mathbb{F}_3$ of degree $3$ (left) and of degree $5$ (right). There are $18$ and $162$ polynomials, and many have the same L-function. All zeros lie on the circle of radius $3^{-1/2}$. The dotted circle has the radius $1$.
:::

::: check chk:lpos-zeta
1. Find $N_3$ and $N_4$ for $q = 2$, and list the polynomials of degree $3$.
2. Show with @eq:lpos-count that $q^n - 2q^{n/2} \leq nN_n \leq q^n$. In particular $N_n > 0$ for each $n$.
3. Compute $L(u, g)$ for $g = t$ and for $g = c$, a constant that is not a square. In the second case the definition @eq:lpos-l makes sense, but the proposition does not apply.
:::
