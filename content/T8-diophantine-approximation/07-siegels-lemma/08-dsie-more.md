---
title: More degree and more variables
---

Thue's exponent comes from polynomials of degree $1$ in $y$. The counts in this section show what other polynomials can give. They are not proofs, since they leave out the hard step, the value that is not zero.

## More degree in the second variable

*Siegel.* Allow the degree $s$ in $y$. The polynomial has about $(s + 1)k$ coefficients, and a zero of order $m$ of $P(x, \alpha)$ costs $nm$ of them. So $k$ is near $\frac{nm}{s+1}$. The denominator of a value is $q_1^kq_2^s$. With $q_2$ near $q_1^m$ this is $q_1^{k+sm}$, and the value is about $q_1^{-\tau m}$. So we need
$$ \tau > \frac n{s+1} + s . $$ {#eq:dsie-siegel-count}

*Dyson and Gelfond.* Now ask for a large index and not for a zero of $P(x, \alpha)$. Let $P$ have degrees of at most $d_1$ and $d_2$, with $q_1^{d_1}$ near $q_2^{d_2}$. By @sec:dsie-index an index of at least $t \leq 1$ at $(\alpha, \alpha)$ costs the part $\frac{t^2}2$ of the coefficients for each of the $n$ coordinates. So we can have each $t$ with
$$ n\,\frac{t^2}2 < 1 . $$ {#eq:dsie-dyson-count}
A Taylor term with $\frac i{d_1} + \frac j{d_2} \geq t$ is at most about $q_1^{-\tau i}q_2^{-\tau j} \leq q_1^{-\tau td_1}$. The denominator is $q_1^{d_1}q_2^{d_2}$, near $q_1^{2d_1}$. So we need $\tau t > 2$, and for $t$ near $\sqrt{2/n}$ this is $\tau > \sqrt{2n}$.

::: theorem thm:dsie-dyson (Dyson, Gelfond) {lean="none: Mathlib has no approximation theorem for algebraic numbers beyond Liouville's"}
Let $\alpha$ be a real algebraic number of degree $n \geq 2$ and let $\tau > \sqrt{2n}$. Then only finitely many fractions satisfy $\lvert\alpha - p/q\rvert < q^{-\tau}$.
:::

This is **Dyson's theorem** [@dyson1947; @gelfond1960]. We do not prove it, because Roth's theorem in Chapter 8 contains it.

## More variables

With two variables the count cannot give $2$ for $n \geq 3$: the area $\frac{t^2}2$ allows no larger $t$. So take $m$ variables, $m$ good fractions, and degrees $d_i$ with all $q_i^{d_i}$ of about the same size. Let $V_m(t)$ be the volume of the part of the cube $[0, 1]^m$ with $x_1 + \dots + x_m \leq t$. The two conditions become
$$ n\,V_m(t) < 1, \qquad \tau t > m . $$ {#eq:dsie-many}
Without the factor $n$ we could take $t$ near $\frac m2$ and get $\tau > 2$. Now the volume of a cube in many dimensions lies near its middle. If $x$ is a random point of the cube, then the sum of its coordinates has the mean $\frac m2$ and the variance $\frac m{12}$. By Chebyshev's inequality
$$ V_m\bigl(\tfrac m2 - \eta m\bigr) \leq \frac{m/12}{\eta^2m^2} = \frac1{12\eta^2m} . $$ {#eq:dsie-chebyshev}
For each fixed $\eta > 0$ this goes to $0$. So for large $m$ we can take $t = (\frac12 - \eta)m$ whatever $n$ is, and @eq:dsie-many asks for $\tau > 1/(\frac12 - \eta)$. This is as close to $2$ as we like. @fig:dsie-slice shows the first step from the square to the cube.

::: figure fig:dsie-slice {fig=t8-dsie-slice width=0.9}
The part of the square and of the cube where the mean of the coordinates differs from $\frac12$ by at most $\frac1{20}$. In the square it has the area $0.19$, and in the cube the volume $0.223$. For the dimension $20$ it is $0.56$.
:::

For $n = 3$ the count gives the exponents $2.449$, $2.357$ and $2.296$ for $m = 2$, $3$ and $4$, and still $2.119$ for $m = 20$. The price for many variables is step 3. A polynomial in $m$ variables can vanish to a high order at $(p_1/q_1, \dots, p_m/q_m)$, and the determinant of @sec:dsie-wronskian is not enough to exclude it. Roth's lemma in Chapter 8 does this.

::: check chk:dsie-more
1. Let $n = 9$ and $s = 2$. Which $\tau$ does @eq:dsie-siegel-count allow?
2. Compute $V_2(t)$ for $0 \leq t \leq 1$ and $V_3(t)$ for $0 \leq t \leq 1$.
3. Which $m$ makes the right side of @eq:dsie-chebyshev smaller than $\frac13$ for $\eta = \frac1{20}$?
:::
