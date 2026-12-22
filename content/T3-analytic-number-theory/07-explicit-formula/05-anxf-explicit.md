---
title: The explicit formula
---

We now have all parts. The function to integrate is
$$ G(s) = -\frac{\zeta'}{\zeta}(s) \, \frac{x^s}{s} . $$
We look for its poles. At $s = 1$ the function $-\frac{\zeta'}{\zeta}$ has the residue $1$, so $G$ has the residue $x$. At a zero $\rho$ of order $m$ the function $-\frac{\zeta'}{\zeta}$ has the residue $-m$. So $G$ has the residue $-m \frac{x^\rho}{\rho}$, that is $-\frac{x^\rho}{\rho}$ for each of the $m$ copies of $\rho$. At $s = 0$ the residue is $-\frac{\zeta'}{\zeta}(0) = -\log 2\pi$ by @prop:anzf-zeta-prime-zero. The trivial zero $-2k$ gives $\frac{x^{-2k}}{2k}$, and
$$ \sum_{k = 1}^\infty \frac{x^{-2k}}{2k} = -\tfrac12 \log\Big( 1 - \frac{1}{x^2} \Big) \qquad (x > 1) . $$
The sum of all residues is the formula. In @fig:anxf-rectangle the contour moves to the left past the poles.

::: figure fig:anxf-rectangle {fig=t3-anxf-rectangle width=0.72}
The contour of the proof. Perron's integral runs along the right side at $\sigma = b$. The rectangle contains the pole at $1$, the point $0$, the first trivial zeros and the nontrivial zeros below the height $T_1$ (dots). Its left side moves to the left.
:::

::: theorem thm:anxf-explicit (Explicit formula)
1. For $x > 1$
$$ \psi_0(x) = x - \lim_{T \to \infty} \sum_{|\gamma_\rho| \le T} \frac{x^\rho}{\rho} - \log 2\pi - \tfrac12 \log\Big( 1 - \frac{1}{x^2} \Big) . $$ {#eq:anxf-explicit}
2. For $x \ge 2$ and $T \ge 2$, with an absolute constant,
$$ \psi_0(x) = x - \sum_{|\gamma_\rho| \le T} \frac{x^\rho}{\rho} - \log 2\pi - \tfrac12 \log\Big( 1 - \frac{1}{x^2} \Big) + O\Big( \frac{x \log^2 (xT)}{T} + \log x \, \min\Big( 1, \frac{x}{T \langle x \rangle} \Big) \Big) . $$ {#eq:anxf-truncated}

Here $\langle x \rangle$ is the distance from $x$ to the nearest prime power other than $x$, and the sums count each zero with its order.
:::

::: proof
We prove part 2 first. The plan is to take a good height $T_1$ near $T$, to move the integral of Perron's formula to the left, and to go back from $T_1$ to $T$ at the end.

*Step 1: Perron's formula.* Let $T_1 \in [T, T + 1]$ be a good height (@lem:anxf-good-heights), and let $b = 1 + \frac{1}{\log x}$. By @ex:anxf-psi-perron, $\psi_0(x)$ is $\frac{1}{2\pi i}$ times the integral of $G(s)$ from $b - iT_1$ to $b + iT_1$, with the error @eq:anxf-psi-perron. This error with $T_1$ is not larger than with $T$.

*Step 2: the rectangle.* Let $U$ be an odd positive integer. The rectangle with $-U \le \sigma \le b$ and $|t| \le T_1$ has no pole on its boundary. By the residue theorem the integral is the sum of the residues inside plus the integrals over the three other sides.

*Step 3: the left side.* On $\sigma = -U$ part 2 of @lem:anxf-good-heights gives $G(s) = O\big( x^{-U} \, \frac{\log(U + T_1)}{U} \big)$. The length of the side is $2T_1$, so its integral tends to $0$ for $U \to \infty$.

*Step 4: the horizontal sides.* For $-1 \le \sigma \le b$ we have $\frac{\zeta'}{\zeta} = O(\log^2 T)$ and $|s| \ge T$. This part gives
$$ O\Big( \frac{\log^2 T}{T} \int_{-\infty}^b x^\sigma \, d\sigma \Big) = O\Big( \frac{x \log^2 T}{T \log x} \Big) . $$
For $\sigma \le -1$ we have $\frac{\zeta'}{\zeta}(s) \cdot \frac1s = O\big( \frac{\log 2|s|}{|s|} \big) = O\big( \frac{\log 2T}{T} \big)$, and the integral of $x^\sigma$ over this part is at most $\frac{1}{x \log x}$. Both are $O\big( \frac{x \log^2 (xT)}{T} \big)$.

*Step 5: from $T_1$ to $T$.* So far the sum runs over $|\gamma_\rho| \le T_1$. By @lem:anxf-unit-interval there are $O(\log T)$ zeros with $T < |\gamma_\rho| \le T_1$. Each of them has $|\frac{x^\rho}{\rho}| \le \frac xT$. We leave them out at the cost $O\big( \frac{x \log T}{T} \big)$. This proves part 2.

*Part 1.* For $x \ge 2$ let $T \to \infty$ in part 2. For $1 < x < 2$ use the same steps with $b = 2$. The error in Perron's formula tends to $0$ for this fixed $x$ by @eq:anxf-perron-limit. The other errors are $O_x\big( \frac{\log^2 T}{T} \big)$, with constants that depend on $x$, and they also tend to $0$.
:::

The formula @eq:anxf-explicit is **Riemann's explicit formula** for $\psi$. The sum over the zeros converges only as a limit over $|\gamma_\rho| \le T$, since $\sum \frac{1}{|\rho|}$ diverges. For $x \ge 2$ the last logarithm is small. But for $x \to 1$ it tends to infinity, while $\psi_0(x) = 0$. So near $1$ the sum over the zeros is large, although it converges.

For most uses a shorter form is enough. If $2 \le T \le x$, then $\log^2(xT) \le 4 \log^2 x$ and $\log x = O\big( \frac{x \log^2 x}{T} \big)$. So the last three terms and the difference between $\psi$ and $\psi_0$ go into the error:
$$ \psi(x) = x - \sum_{|\gamma_\rho| \le T} \frac{x^\rho}{\rho} + O\Big( \frac{x \log^2 x}{T} \Big) \qquad (2 \le T \le x) . $$ {#eq:anxf-short}

::: example ex:anxf-table (The primes from the zeros)
The table compares $\psi_0(x)$ with the right side of @eq:anxf-explicit, where the sum has $0$, $10$, $50$, $100$ or $300$ pairs of zeros.

| $x$ | $\psi_0(x)$ | $0$ | $10$ | $50$ | $100$ | $300$ |
| --- | --- | --- | --- | --- | --- | --- |
| $20.5$ | $19.2657$ | $18.6633$ | $19.6556$ | $19.2796$ | $19.2207$ | $19.3076$ |
| $50.5$ | $49.4854$ | $48.6623$ | $49.4732$ | $49.6667$ | $49.5254$ | $49.4545$ |
| $97$ | $91.7580$ | $95.1622$ | $91.6581$ | $91.8562$ | $91.4911$ | $91.7902$ |
| $100.5$ | $94.0453$ | $98.6622$ | $95.7762$ | $94.9050$ | $95.0093$ | $93.7825$ |
| $1000.5$ | $996.6809$ | $998.6621$ | $997.7695$ | $994.7328$ | $994.3099$ | $996.7927$ |

The number $97$ is a prime, and there the formula gives the middle of the jump, $\psi(97) - \frac12 \log 97$. The error does not fall steadily, because the convergence is not absolute. At $100.5$ it is larger than at $97$: the prime $101$ is at the distance $0.5$, and $\frac xT$ is $0.19$ for $300$ pairs ($T = 542$).
:::

## Near a jump

Every partial sum is a continuous function of $x$, and the limit has jumps. So the convergence cannot be uniform near a prime power. In @fig:anxf-gibbs the partial sums overshoot near $x = 23$. The zone becomes narrower like $\frac xT$, but the overshoot does not disappear. The kernel in @fig:anxf-perron-kernel has the same behavior. On an interval $[x_1, x_2]$ with $x_1 \ge 2$ that contains no prime power, the convergence is uniform by @eq:anxf-truncated.

::: figure fig:anxf-gibbs {fig=t3-anxf-gibbs width=0.95}
The right side of @eq:anxf-explicit near the prime $23$ with $30$ pairs (dotted), $100$ pairs (dashed) and $300$ pairs (solid). The thin black line is $\psi(x)$. All curves pass near the middle of the jump, marked by a dot.
:::

## The smooth form

With a smooth weight every question about convergence disappears.

::: theorem thm:anxf-smooth (Smooth explicit formula)
Let $w$ be a weight of class $C^2$ with support in $[A, B]$, where $0 < A < B$, and let $W$ be its Mellin transform @eq:anxf-mellin.

1. The sum $\sum_\rho W(\rho)$ converges absolutely, and
$$ \sum_{n = 1}^\infty \Lambda(n) \, w(n) = W(1) - \sum_\rho W(\rho) - \frac{1}{2\pi i} \int_{-1 - i\infty}^{-1 + i\infty} \frac{\zeta'}{\zeta}(s) \, W(s) \, ds . $$ {#eq:anxf-smooth}
2. If $A > 1$, then the last term, with its sign, is
$$ - \sum_{k = 1}^\infty W(-2k) = - \int_A^B \frac{w(u)}{u (u^2 - 1)} \, du . $$ {#eq:anxf-smooth-trivial}
:::

::: proof
By @prop:anxf-mellin-inversion there is a constant $C_w$ with $|W(s)| \le \frac{C_w}{|s(s + 1)|}$ for $-1 \le \sigma \le 2$. For $0 < \sigma < 1$ this is at most $\frac{C_w}{|s|^2}$. Since $\sum |\rho|^{-2} < \infty$ (@thm:anzf-product), the sum over the zeros converges absolutely.

*Part 1.* By @eq:anxf-smooth-perron with $c = 2$ the left side is $\frac{1}{2\pi i} \int -\frac{\zeta'}{\zeta}(s) W(s) \, ds$ over the line $\sigma = 2$. We move the line to $\sigma = -1$ along horizontal segments at good heights $\pm T_1$. These segments give $O\big( \frac{\log^2 T_1}{T_1^2} \big)$, which tends to $0$. The residues are $W(1)$ at $s = 1$ and $-W(\rho)$ at the zeros. At $s = 0$ there is no pole, because $W$ is entire. On $\sigma = -1$ we have $\frac{\zeta'}{\zeta}(s) = O(\log 2|s|)$ by @lem:anxf-good-heights, so the integral there converges absolutely.

*Part 2.* Now move the line on to $\sigma = -U$ with odd $U$. The residue of $-\frac{\zeta'}{\zeta} W$ at $-2k$ is $-W(-2k)$. By @eq:anxf-mellin the constant $C(-U)$ is at most $A^{-U} \int |w''(u)| \, u \, du$. So for $A > 1$ the integral over $\sigma = -U$ tends to $0$. Finally $\sum_k W(-2k) = \int w(u) \sum_k u^{-2k - 1} \, du$, and the geometric series is $\frac{1}{u (u^2 - 1)}$.
:::

::: example ex:anxf-bump (A smooth count of prime powers)
Let $w(u) = \big( \frac{4 (u - 50)(150 - u)}{100^2} \big)^3$ on $[50, 150]$ and $0$ outside. This weight is of class $C^2$, it is $1$ at $u = 100$, and $W(1) = \int w = \frac{320}{7} = 45.7143$. The trivial zeros give only $-0.0001$.

| pairs of zeros | $0$ | $1$ | $2$ | $3$ | $10$ | $30$ |
| --- | --- | --- | --- | --- | --- | --- |
| right side of @eq:anxf-smooth | $45.7142$ | $46.2573$ | $46.1183$ | $46.0630$ | $46.1066$ | $46.1137$ |

The left side, a sum over the prime powers from $53$ to $149$, is $46.1143$. Three pairs are enough for one digit after the point, and $30$ pairs for three. The weight has paid for this: we no longer see single primes.
:::

::: check chk:anxf-explicit
1. Write down @eq:anxf-explicit at $x = 6$ and at $x = 7$. What is the left side?
2. Two readers use the formula at $x = 100.5$, one with $T = 50$ and one with $T = 5000$. Which one can see that $101$ is larger than $100.5$?
3. Where does the proof of @thm:anxf-smooth use that $w$ has two derivatives?
:::
