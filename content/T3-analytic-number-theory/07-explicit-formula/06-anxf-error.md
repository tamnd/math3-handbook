---
title: The prime number theorem with an error term
---

A wave $\frac{x^\rho}{\rho}$ has the size $\frac{x^{\beta_\rho}}{|\rho|}$. So the error $\psi(x) - x$ is small if all $\beta_\rho$ are far from $1$. Before the theorem we look at some sizes.

| $x$ | $\lvert \psi(x) - x \rvert$ | $x e^{-\sqrt{\log x}}$ | $\sqrt x \log^2 x$ |
| --- | --- | --- | --- |
| $10^3$ | $3.3$ | $72.2$ | $1509$ |
| $10^4$ | $13.4$ | $480.8$ | $8483$ |
| $10^5$ | $51.6$ | $3360.5$ | $41915$ |
| $10^6$ | $413.4$ | $24308.7$ | $190868$ |

The function in the third column is smaller than $\frac{x}{\log^A x}$ for each $A$ and large $x$, but larger than $x^{0.99}$ for all $x$ from some point on. We will prove an error of this shape. The last column belongs to the Riemann hypothesis. For $x \le 10^6$ it is the largest one, and it wins only from about $2.3 \cdot 10^9$ on (@fig:anxf-error). The true error is far below both.

::: figure fig:anxf-error {fig=t3-anxf-error width=0.85}
The largest value of $|\psi(y) - y|$ for $10 \le y \le x$ (steps), $x e^{-\sqrt{\log x}}$ (dashed) and $\sqrt x \log^2 x$ (dotted) on logarithmic axes. The two bounds have the constant $1$ here, which we do not prove.
:::

## From a region to an error

The next proposition is a machine: a region without zeros goes in, and an error term comes out.

::: proposition prop:anxf-region-to-error (From a zero-free region to an error term)
1. Let $x \ge 2$, $2 \le T \le x$ and $\eta \ge 0$. If all nontrivial zeros with $|\gamma_\rho| \le T$ have $\beta_\rho \le 1 - \eta$, then with an absolute constant
$$ \psi(x) = x + O\Big( \Big( x^{1 - \eta} + \frac xT \Big) \log^2 x \Big) . $$ {#eq:anxf-region-to-error}
2. Let $c > 0$ and $\alpha > 0$ be such that every nontrivial zero satisfies $\beta_\rho \le 1 - \frac{c}{(\log |\gamma_\rho|)^\alpha}$. Then for each positive $c' < c^{1/(1 + \alpha)}$ and all $x \ge 2$
$$ \psi(x) = x + O\big( x \exp( - c' (\log x)^{1/(1 + \alpha)} ) \big) , $$ {#eq:anxf-region-power}
with a constant that depends only on $c$, $c'$ and $\alpha$.
:::

::: proof
*Part 1.* We estimate the sum in @eq:anxf-short. Each term is at most $\frac{x^{1 - \eta}}{|\gamma_\rho|}$. By @lem:anxf-unit-interval there are $O(\log n)$ zeros with $n \le |\gamma_\rho| < n + 1$, and by @prop:anzf-no-low-zero there are none with $|\gamma_\rho| \le 14$. So
$$ \sum_{|\gamma_\rho| \le T} \frac{1}{|\gamma_\rho|} = O\Big( \sum_{2 \le n \le T} \frac{\log n}{n} \Big) = O(\log^2 T) . $$ {#eq:anxf-inverse-heights}

*Part 2.* For a bound $T$ on the heights part 1 holds with $\eta = \frac{c}{(\log T)^\alpha}$. A larger $T$ makes $\frac xT$ smaller, but $x^{-\eta}$ becomes larger. The best choice makes them equal: $\log T = \eta \log x = \frac{c \log x}{(\log T)^\alpha}$, that is $\log T = (c \log x)^{1/(1 + \alpha)}$. For $x \ge x_0$, where $x_0$ depends on $c$ and $\alpha$, this gives $2 \le T \le x$ and
$$ \psi(x) = x + O\big( x \log^2 x \, \exp( - (c \log x)^{1/(1 + \alpha)} ) \big) . $$
Since $c' < c^{1/(1 + \alpha)}$, the factor $\log^2 x$ goes into the exponential. For $2 \le x \le x_0$ both sides are bounded, and a larger constant is enough.
:::

::: theorem thm:anxf-prime-number-error (Prime number theorem with an error term)
There is a constant $c > 0$ such that for $x \ge 2$
$$ \psi(x) = x + O\big( x e^{-c \sqrt{\log x}} \big) , \qquad \pi(x) = \operatorname{li}(x) + O\big( x e^{-c \sqrt{\log x}} \big) , \qquad M(x) = O\big( x e^{-c \sqrt{\log x}} \big) , $$ {#eq:anxf-prime-number-error}
where $M(x) = \sum_{n \le x} \mu(n)$. The constant $c$ and the constants in the error terms can be computed.
:::

::: proof
*The function $\psi$.* By @thm:anzr-zeta there is a computable $c_0 > 0$ with $\beta_\rho \le 1 - \frac{c_0}{\log(|\gamma_\rho| + 2)}$. All zeros have $|\gamma_\rho| > 14$, so $\log(|\gamma_\rho| + 2) \le 2 \log|\gamma_\rho|$. Part 2 of @prop:anxf-region-to-error with $\alpha = 1$ and $\frac{c_0}{2}$ gives the claim for each $c < \sqrt{c_0/2}$. We choose such a $c$ with $c \le \frac12$.

*The function $\pi$.* We apply @prop:anpt-transfer with $E(x) = x e^{-c \sqrt{\log x}}$. The function $\sqrt t \, e^{-c \sqrt{\log t}}$ increases for $\log t \ge c^2$, so for all $t \ge 2$. Hence $\frac{E(t)}{t} \le \sqrt{\frac xt} \, e^{-c \sqrt{\log x}}$ for $2 \le t \le x$, and
$$ \int_2^x \frac{E(t)}{t \log^2 t} \, dt \le \frac{\sqrt x \, e^{-c \sqrt{\log x}}}{\log^2 2} \int_2^x \frac{dt}{\sqrt t} = O\big( x e^{-c \sqrt{\log x}} \big) . $$
The term $\frac{E(x) + \sqrt x}{\log x}$ is also $O(E(x))$.

*The function $M$.* The Dirichlet series of $\mu(n)$ is $\frac{1}{\zeta(s)}$. Its poles are the zeros of $\zeta(s)$, but we do not know the residues, since $\zeta'(\rho)$ can be small. So we do not cross the zeros. We use Perron's formula and move the integral only to the left edge of the zero-free region, where @prop:anzr-bounds bounds $\frac{1}{\zeta(s)}$. There is no pole at $s = 1$, so there is no main term. The details are @exr:anxf-mobius-error.
:::

With $c_0 = \frac{1}{4100}$ from Chapter 6 the constant $c$ is about $0.011$. For $x = 10^6$ the factor $e^{-c \sqrt{\log x}}$ is then $0.96$, which says nothing. The theorem is about the shape of the error for $x \to \infty$. In the end the error is smaller than $\frac{x}{\log^A x}$ for every $A$. The proof in Chapter 3 gives no error term at all.

The larger region of Vinogradov and Korobov, which Chapter 6 states without proof, has the width $\frac{c}{(\log t)^{2/3} (\log\log t)^{1/3}}$. So part 2 of the proposition applies for each $\alpha > \frac23$, and it gives the exponent $\frac{1}{1 + \alpha}$. This is each number below $\frac35$. The known result is $x \exp\big( -c (\log x)^{3/5} (\log\log x)^{-1/5} \big)$.

::: check chk:anxf-error
1. Which error term does part 2 of @prop:anxf-region-to-error give for $\alpha = \frac12$?
2. Suppose that all zeros have $\beta_\rho \le 0.9$. Which $T$ do you choose in part 1, and which error do you get?
3. Why is $T = x$ a bad choice if we know only the classical zero-free region?
:::
