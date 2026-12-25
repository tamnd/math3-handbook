---
title: The end of Gelfond's proof
---

We continue with the data of @sec:dgsc-gelfond. For each $k$ we have a function $R$, an order $r \geq n$ and a point $l_0$. All derivatives of $R$ of order less than $r$ are zero at all points $1, \dots, m$, and $\rho = \lambda^{-r}R^{(r)}(l_0)$ is a nonzero element of $K$. We estimate $\lvert\rho\rvert$ twice.

All constants $C_3, C_4, \dots$ are at least $1$. They may depend on $\alpha$, $\beta$, $\lambda$, $\gamma$ and $K$, and so on $m$, $c$ and $H$. They do not depend on $k$, so they do not depend on $n$, $q$ or $r$. We often use
$$ n \leq r, \qquad q \leq n \leq r, \qquad q^2 = 2mn \leq 2mr . $$ {#eq:dgsc-sizes-of-q}

## The lower bound

::: lemma lem:dgsc-lower (The derivative is not too small) {lean="none: a step of the proof on paper"}
There is a constant $C_4$ with $\lvert\rho\rvert \geq C_4^{-r}r^{-(d-1)r}$.
:::

::: proof
The number $c^{r + 2mq}\rho$ is an algebraic integer, and $r + 2mq \leq (1 + 2m)r$. So $\operatorname{den}(\rho) \leq c^{(1+2m)r}$. The sum @eq:dgsc-derivatives has $q^2$ terms. By @prop:dgsc-auxiliary
$$ \operatorname{house}(\rho) \leq q^2 \cdot C_2^nn^{n/2} \cdot (qH)^r \cdot H^{2mq} \leq 2mr \cdot C_2^rr^{r/2} \cdot (2mr)^{r/2}H^r \cdot H^{2mr} \leq C_3^rr^r . $$
One factor $r^{r/2}$ comes from the coefficients $\eta_{ab}$, and the other one comes from the powers $(a + b\beta)^r$. Liouville's inequality (@lem:dgsc-liouville) gives
$$ \lvert\rho\rvert \geq \operatorname{den}(\rho)^{-d}\operatorname{house}(\rho)^{-(d-1)} \geq c^{-(1+2m)dr}C_3^{-(d-1)r}r^{-(d-1)r} . $$
:::

## The upper bound

::: lemma lem:dgsc-upper (The derivative is small) {lean="none: a step of the proof on paper"}
There is a constant $C_6$ with $\lvert\rho\rvert \leq C_6^rr^{(3-m)r/2}$.
:::

::: proof
The function $R$ has a zero of order at least $r$ at each of $1, \dots, m$. So by @prop:cif-factor there is an entire function $G$ with $R(z) = G(z)\prod_{l=1}^m(z - l)^r$. The function
$$ T(z) = \frac{R(z)}{(z - l_0)^r}\prod_{l \neq l_0}\Bigl(\frac{l_0 - l}{z - l}\Bigr)^r $$
is entire too, because it is $G$ times a constant. The product is $1$ at $z = l_0$. The Taylor series of $R$ at $l_0$ begins with the term of order $r$, so $T(l_0) = R^{(r)}(l_0)/r!$.

Let $t = m(1 + r/q)$. The circle $\lvert z\rvert = t$ contains the points $1, \dots, m$ (@fig:dgsc-circles). By Cauchy's integral formula (@thm:cif-integral-formula)
$$ \frac{R^{(r)}(l_0)}{r!} = \frac{1}{2\pi i}\oint_{\lvert z\rvert = t}\frac{R(z)}{(z - l_0)^{r+1}}\prod_{l \neq l_0}\Bigl(\frac{l_0 - l}{z - l}\Bigr)^r\,dz . $$ {#eq:dgsc-cauchy}

*The denominators.* On the circle $\lvert z - l\rvert \geq t - m = mr/q$ for each $l$, and $\lvert l_0 - l\rvert \leq m$. So each of the $m - 1$ quotients is at most $q/r$ in absolute value.

*The function.* On the circle $\lvert(a + b\beta)\lambda z\rvert \leq q(1 + \lvert\beta\rvert)\lvert\lambda\rvert t$, and $qt = m(q + r) \leq 2mr$. So
$$ \lvert R(z)\rvert \leq q^2 \cdot C_2^nn^{n/2} \cdot e^{2m(1 + \lvert\beta\rvert)\lvert\lambda\rvert r} \leq C_5^rr^{r/2} . $$

*Together.* The length of the circle is $2\pi t$. Hence
$$ \frac{\lvert R^{(r)}(l_0)\rvert}{r!} \leq t \cdot C_5^rr^{r/2} \cdot \Bigl(\frac{q}{mr}\Bigr)^{r+1}\Bigl(\frac qr\Bigr)^{(m-1)r} \leq 2C_5^rr^{r/2}\Bigl(\frac qr\Bigr)^{mr} , $$
because $t \cdot \frac{q}{mr} = \frac{q + r}{r} \leq 2$ and $m \geq 1$. By @eq:dgsc-sizes-of-q, $q/r \leq (2m)^{1/2}r^{-1/2}$. With $r! \leq r^r$ and $\rho = \lambda^{-r}R^{(r)}(l_0)$ we get
$$ \lvert\rho\rvert \leq \lvert\lambda\rvert^{-r} \cdot r^r \cdot 2C_5^rr^{r/2} \cdot (2m)^{mr/2}r^{-mr/2} \leq C_6^rr^{r + r/2 - mr/2} . $$
:::

::: figure fig:dgsc-circles {fig=t8-dgsc-circles width=0.75}
The case $m = 4$, $q = 8$, $r = 8$. The function has zeros of order at least $r$ at $1, 2, 3, 4$. The circle of integration has the radius $m(1 + r/q) = 8$. Its distance from the zeros is at least $mr/q = 4$.
:::

## The contradiction

::: proof (Proof of @thm:dgsc-main)
By @prop:dgsc-logarithms it is enough to show that the numbers $\alpha$, $\beta$, $\gamma$ of this section do not exist. With $m = 2d + 2$ the exponent of the upper bound is $(3 - m)/2 = \frac12 - d$. The two lemmas give in one line
$$ C_4^{-r}r^{-(d-1)r} \leq \lvert\rho\rvert \leq C_6^rr^{-(d-\frac12)r}, \qquad\text{so}\qquad r^{r/2} \leq (C_4C_6)^r . $$ {#eq:dgsc-balance}
Hence $r \leq (C_4C_6)^2$. But $r \geq n = 2mk^2$, and $k$ was arbitrary, while $C_4$ and $C_6$ do not depend on $k$. For large $k$ this is a contradiction.
:::

The powers of $r$ decide, and the constants do not matter (@fig:dgsc-sizes). In the following account each line shows a factor of the form $r^{er}$ and its exponent $e$.

| Source | Exponent $e$ | Bound |
| --- | --- | --- |
| the coefficients $\eta_{ab}$ | $\frac12$ | both |
| the powers $(a + b\beta)^r$ in the house | $\frac12$ | lower |
| the factorial $r!$ | $1$ | upper |
| the $m$ zeros of order $r$ | $-\frac m2$ | upper |

The house has the exponent $\frac12 + \frac12 = 1$, and Liouville's inequality multiplies it by $-(d-1)$. The upper bound has the exponent $\frac12 + 1 - \frac m2$. A contradiction needs $\frac32 - \frac m2 < -(d-1)$, that is $m > 2d + 1$. So $m = 2d + 2$ is the least number of points for which this argument works. For $m = 2d + 1$ the powers of $r$ are equal, and the constants would decide.

::: figure fig:dgsc-sizes {fig=t8-dgsc-sizes width=0.8}
The two bounds of @eq:dgsc-balance for $\frac1r\log_{10}\lvert\rho\rvert$ in the case $d = 2$, with the values $C_4 = C_6 = 10$ as an illustration. The slopes are $-(d-1)$ and $-(d - \frac12)$. To the right of $r = 10^4$ no number $\rho$ satisfies both.
:::

Each hypothesis has its place in the proof. The number $\beta$ must be algebraic, so that $(a + b\beta)^r$ is in a number field. It must be irrational, so that the exponents are distinct (@lem:dgsc-first-order). And $\lambda \neq 0$ lets us divide by $\lambda^r$.

::: check chk:dgsc-proof
1. In which step of the proof is it important that $r$ is the *least* order with a nonzero value?
2. Why do we take a circle with a radius that grows like $r/q$, and not a fixed circle?
3. What are the two exponents in @eq:dgsc-balance for $d = 1$, that is, for rational $\alpha$, $\beta$, $\gamma$? Why is this case empty from the start?
:::
