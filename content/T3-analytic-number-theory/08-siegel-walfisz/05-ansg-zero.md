---
title: The distance of the zero
---

## From the value to the zero

Siegel's theorem speaks about $L(1, \chi)$, but the explicit formula needs a bound for the zero $\beta$. The mean value theorem connects the two. The function $L(s, \chi)$ has to climb from $0$ at $\beta$ to $L(1, \chi)$ at $1$, and its slope is not large.

::: corollary cor:ansg-zero (Siegel's bound for a real zero)
For every $\varepsilon > 0$ there is a number $C(\varepsilon) > 0$ such that for every $q > 1$ and every real character $\chi \neq \chi_0$ modulo $q$, each real zero $\beta$ of $L(s, \chi)$ satisfies
$$ \beta \le 1 - C(\varepsilon) \, q^{-\varepsilon} . $$ {#eq:ansg-zero}
For $\varepsilon < \frac12$ the constant that this proof gives is not effective.
:::

::: proof
*Reductions.* For $C(\varepsilon) \le 1$ there is nothing to show if $\beta \le 0$. The zeros with $\beta > 0$ of an induced character are those of the primitive character $\chi^*$, and its modulus is at most $q$. So let $\chi$ be primitive. There are finitely many characters with $q < 8$, and for them a small constant is enough. Let $q \ge 8$.

*Far from 1.* If $\beta < 1 - \frac{1}{\log q}$, the claim holds, since $\frac{1}{\log q} \ge \varepsilon q^{-\varepsilon}$. This is again $\log y \le y$, for $y = q^\varepsilon$.

*Near 1.* Let $1 - \frac{1}{\log q} \le \beta < 1$. By the mean value theorem there is a $\xi$ between $\beta$ and $1$ with $L(1, \chi) = (1 - \beta) L'(\xi, \chi)$. So @eq:anzr-derivative-l gives
$$ L(1, \chi) \le 3 \, (1 - \beta) \log^2 q . $$ {#eq:ansg-value-from-zero}
On the left we use @thm:ansg-siegel with $\frac\varepsilon2$, and on the right $\log q \le \frac4\varepsilon q^{\varepsilon/4}$. This gives $1 - \beta \ge \frac{\varepsilon^2}{48} \, C'\big( \frac\varepsilon2 \big) \, q^{-\varepsilon}$, where $C'$ is the constant of Siegel's theorem.
:::

For $\varepsilon > \frac12$ we know more. @prop:anzr-effective gives $1 - \beta \ge \frac{1}{355 \sqrt q \log^3 q}$ for $q \ge 8$, with an effective constant.

## Three bounds for one zero

Let $\beta_1$ be an exceptional zero modulo $q$. The numbers $\frac{1}{1 - \beta_1}$ and $\log x$ have to be compared: the bad term of @thm:ansg-exceptional is a small part of the share only for $\log x$ much larger than $\frac{1}{1 - \beta_1}$. The table shows how large $\frac{1}{1 - \beta_1}$ can be.

| bound | $\frac{1}{1 - \beta_1}$ at most | constant |
|---|---|---|
| Section 6.7 | $355 \sqrt q \log^3 q$ | effective |
| Siegel | $\frac{1}{C(\varepsilon)} q^\varepsilon$, every $\varepsilon > 0$ | not effective for $\varepsilon < \frac12$ |
| no exceptional zero | $\frac1c \log 2q$ | effective, not proved for all $q$ |

For $q = 10^6$ the first row is $9.4 \cdot 10^8$. So we would need $\log x$ of this size, which means numbers $x$ with $4 \cdot 10^8$ digits. The second row would be far smaller, if we could compute it.

## And back

The two forms of Siegel's theorem say the same thing. Suppose that we know $\beta \le 1 - C q^{-\varepsilon}$ for all real zeros modulo $q$. Put $\eta = \min\big( \frac C2 q^{-\varepsilon}, \frac18 \big)$. Then $L(s, \chi)$ has no zero in $[1 - \eta, 1]$, and we can use @eq:ansg-two-below at $s = 1 - \eta$ as in case 1. The left side is negative, so
$$ L(1, \chi) \ge \frac\eta2 \, (256 \, q)^{-6\eta} . $$ {#eq:ansg-back}
Since $\eta \log q$ is bounded, this is at least a constant times $q^{-\varepsilon}$. The exercise @exr:ansg-way-back has the details. It also shows that this step is effective: whoever has a constant for the zeros gets one for the values.

In the first direction we lost a factor $\log^2 q$. In the second one we lose only a constant factor. So if the largest real zero $\beta$ is near $1$, the numbers $1 - \beta$ and $L(1, \chi)$ have the same size up to a factor $\log^2 q$.

::: check chk:ansg-zero
1. Suppose that $L(1, \chi) \ge \frac{1}{10 \log q}$ for some $q \ge 8$. Which bound for the real zeros follows?
2. Why does @eq:ansg-back need that the zeros keep away from $1$ on the whole interval $[1 - \eta, 1]$, and not only at the point $1 - \eta$?
:::
