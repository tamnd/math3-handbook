---
title: Bounds in the region
---

A region without zeros is useful only with bounds for $\frac{\zeta'}{\zeta}$ and $\frac1\zeta$ in it. Chapter 7 integrates $\frac{\zeta'}{\zeta}$ along a line in this region. On the line $\sigma = 1$ the sizes are small. The table has the largest values for $2 \le t \le T$ on a grid with the step $0.02$.

| $T$ | $10$ | $100$ | $1000$ |
|---|---|---|---|
| $\lvert \frac{\zeta'}{\zeta}(1 + it) \rvert$ | $0.471$ | $1.626$ | $1.889$ |
| $\lvert \zeta(1 + it) \rvert^{-1}$ | $1.568$ | $3.067$ | $3.205$ |
| $\log(T + 2)$ | $2.485$ | $4.625$ | $6.910$ |

The numbers grow more slowly than $\log T$. We prove the order $\log|t|$, also a little to the left of the line. For this we go down only half of the way to the edge of the region, since $\frac{\zeta'}{\zeta}$ is unbounded near a zero.

::: proposition prop:anzr-bounds (Bounds in the classical region)
Let $0 < c \le \frac1{16}$ be a constant for which @thm:anzr-zeta holds. For $|t| \ge 2$ and $\sigma \ge 1 - \frac{c}{2 \log(|t| + 2)}$,
$$ \frac{\zeta'}{\zeta}(s) = O(\log|t|) , \qquad \frac{1}{\zeta(s)} = O(\log|t|) . $$ {#eq:anzr-bounds}
The constants depend only on $c$.
:::

::: proof
The idea is to compare $s$ with a point $s'$ at the same height and to the right of $\sigma = 1$. There the Euler product gives the bounds. Let $\ell = \log(|t| + 2)$, $\eta = \frac c\ell$ and $s' = 1 + \eta + it$. Since $\ell \ge \log 4$, we have $\eta < \frac{1}{16}$.

*To the right of $s'$.* Let $\sigma \ge 1 + \eta$. By @eq:anzr-pole, $\big| \frac{\zeta'}{\zeta}(s) \big| \le -\frac{\zeta'}{\zeta}(\sigma) \le \frac1\eta$ for $\sigma \le 2$, and for larger $\sigma$ the value at $2$ is a bound. Also $\frac{1}{|\zeta(s)|} \le \zeta(\sigma) \le 1 + \frac1\eta$. Both are $O(\ell)$.

*The near zeros.* Now let $1 - \frac\eta2 \le \sigma \le 1 + \eta$. Use @lem:anzr-local with the choice @eq:anzr-center. The disc keeps away from the pole, because its heights are at least $\frac32$ in absolute value. By @cor:anzf-polynomial-growth, $M = O(\ell)$. Let $\rho$ be a zero with $|\rho - s_0| \le \frac14$. Its height is at most $|t| + \frac14$ in absolute value, and $\log(|t| + \frac94) < \frac{\ell}{0.9}$. So $\beta \le 1 - 0.9 \eta$ by @thm:anzr-zeta. This gives $\sigma - \beta \ge 0.4 \eta$, while $|s' - s| \le 1.5 \eta$. Hence $|s' - \rho| \le |s - \rho| + 1.5 \eta \le 5 |s - \rho|$, and
$$ \Big| \frac{1}{s - \rho} - \frac{1}{s' - \rho} \Big| = \frac{|s' - s|}{|s - \rho| |s' - \rho|} \le \frac{7.5 \, \eta}{|s' - \rho|^2} \le 7.5 \operatorname{Re} \frac{1}{s' - \rho} , $$ {#eq:anzr-compare}
because the real part of $s' - \rho$ is at least $\eta$.

*The logarithmic derivative.* The local formula at $s'$ bounds the sum of the terms on the right: $\sum_\rho \operatorname{Re} \frac{1}{s' - \rho} \le \big| \frac{\zeta'}{\zeta}(s') \big| + 32M = O(\ell)$. Subtract the local formulas at $s$ and $s'$ and use @eq:anzr-compare:
$$ \Big| \frac{\zeta'}{\zeta}(s) \Big| \le \Big| \frac{\zeta'}{\zeta}(s') \Big| + 7.5 \sum_\rho \operatorname{Re} \frac{1}{s' - \rho} + 64 M = O(\ell) . $$

*The reciprocal.* The segment from $s$ to $s'$ lies in the region, and its length is at most $1.5 \eta$. So
$$ \log \frac{1}{|\zeta(s)|} = \log \frac{1}{|\zeta(s')|} + \int_\sigma^{1 + \eta} \operatorname{Re} \frac{\zeta'}{\zeta}(x + it) \, dx \le \log \Big( 1 + \frac1\eta \Big) + 1.5 \, \eta \cdot O(\ell) . $$
The last term is $O(1)$, and $\frac{1}{|\zeta(s)|} = O(\ell)$. Finally $\ell \le 2 \log|t|$ for $|t| \ge 2$.
:::

The pole at $1$ is the reason for the condition $|t| \ge 2$. For $|t| \le 2$ the functions $\frac{\zeta'}{\zeta}(s) + \frac{1}{s - 1}$ and $\frac{1}{\zeta(s)}$ are bounded in the same region: they are continuous on the compact part with $\sigma \le 3$, and the bounds to the right of it are easy. In the same way one bounds $\log \zeta(s)$, and there the order is $\log\log|t|$ (@exr:anzr-log-zeta).

::: check chk:anzr-bounds
1. Where does the proof fail if we go to the edge $\sigma = 1 - \eta$ of the region?
2. Why is the integral over $[\sigma, 1 + \eta]$ bounded, although $\frac{\zeta'}{\zeta}$ can be as large as $\log|t|$?
:::
