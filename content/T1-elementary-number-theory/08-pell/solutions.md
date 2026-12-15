---
title: Solutions
---

## Check yourself

::: answer chk:pell-history
1. $y = 1$ gives $7$ and $y = 2$ gives $25 = 5^2$, so $(5, 2)$ is the least positive solution.
2. $x^2 - 4y^2 = (x - 2y)(x + 2y) = 1$ forces $x - 2y = x + 2y = \pm 1$, so $y = 0$.
3. $|17/12 - \sqrt 2| = 1/(12(17 + 12\sqrt 2)) < 1/(12 \cdot 33) = 1/396$. The true value is about $0.00245$.
:::

::: answer chk:pell-composition
1. $(2 \cdot 2 + 3 \cdot 1 \cdot 1, 2 \cdot 1 + 1 \cdot 2) = (7, 4)$, and $49 - 3 \cdot 16 = 1$.
2. $(3 + 2\sqrt 2)^{-1} = 3 - 2\sqrt 2$, and $(3 + 2\sqrt 2)^3 = (17 + 12\sqrt 2)(3 + 2\sqrt 2) = 99 + 70\sqrt 2$.
3. $(1 + 2, 1 + 1) = (3, 2)$. The norm is $(-1)(-1) = 1$, so it solves $x^2 - 2y^2 = 1$.
:::

::: answer chk:pell-from-cf
1. The period has length 4, and the convergents are $2/1$, $3/1$, $5/2$, $8/3$. So $(x_1, y_1) = (p_3, q_3) = (8, 3)$.
2. The convergents $p_n/q_n$ with $n + 1$ a multiple of 5 solve $\pm 1$: $n = 4, 14, 24, \dots$ give $-1$ and $n = 9, 19, \dots$ give $+1$. The first are $18/5$ and $649/180$.
3. For $x^2 - d y^2 = 2$ the error is $2/(y(x + y\sqrt d))$, and Legendre's criterion needs $x + y\sqrt d > 4y$. Since $x > y\sqrt d$, this holds for $d \geq 5$ but can fail for $d = 2$ (for $d = 3$ the equation has no solution at all): the solution $(2, 1)$ of $x^2 - 2y^2 = 2$ is not a convergent of $\sqrt 2$.
:::

::: answer chk:pell-all
1. With $u_{n+1} = 4u_n - u_{n-1}$: $(2, 1)$, $(7, 4)$, $(26, 15)$, $(97, 56)$.
2. Yes, $9 - 8 = 1$, and $-3 + 2\sqrt 2 = -(3 - 2\sqrt 2) = -\varepsilon^{-1}$.
3. $y_0 = 0$ and $y_{n+1} = 2x_n + 3y_n$, so each $y_n$ is even by induction.
:::

::: answer chk:pell-chakravala
1. The triples are $(4, 1, 3)$, $(7, 2, -3)$, $(18, 5, -1)$, $(137, 38, -3)$, $(256, 71, 3)$, $(649, 180, 1)$, with $m = 2, 4, 4, 2, 4$. That is 5 steps.
2. From $(41, 5, 6)$ we need $6 \mid 41 + 5m$, so $5m \equiv 1$ and $m \equiv 5 \pmod 6$. The candidates $5$ and $11$ give $|m^2 - 67| = 42$ and $54$, so $m = 5$, and $k' = -42/6 = -7$.
3. The class of $m$ is $-a b^{-1}$ modulo $|k|$, which needs $b$ to be invertible modulo $k$. The proof that $k \mid m^2 - d$ also cancels $b^2$.
:::

::: answer chk:pell-general
1. Modulo 7 it says $x^2 \equiv -1$, impossible since $7 \equiv 3 \pmod 4$. Also $\sqrt 7 = [2; \overline{1, 1, 1, 4}]$ has even period.
2. $\sqrt{17} = [4; \overline{8}]$ has period 1, and $(4, 1)$ gives $16 - 17 = -1$.
3. $\varepsilon = 2 + \sqrt 3$ and $|N| = 2$ give $|v| \leq (3 + \sqrt 3)\sqrt 2/(2\sqrt 3) \approx 1.93$, so $|v| \leq 1$.
:::

::: answer chk:pell-cattle
1. $\frac56 \cdot 1602 + 891 = 1335 + 891 = 2226$, $\frac{9}{20} \cdot 1580 + 891 = 711 + 891 = 1602$, and $\frac{13}{42} \cdot 2226 + 891 = 689 + 891 = 1580$.
2. $T = n(n+1)/2$ gives $8T + 1 = (2n + 1)^2$. Conversely, if $8T + 1 = h^2$, then $h$ is odd, $h = 2n + 1$, and $T = n(n+1)/2$.
3. $600 \cdot 7766 + 9 \cdot 7766 = 4659600 + 69894 = 4729494$.
:::

## Exercises

::: solution exr:pell-small
$(3, 2)$, $(2, 1)$, $(9, 4)$, $(5, 2)$, $(8, 3)$. The periods are $\sqrt 2 = [1; \overline 2]$, $\sqrt 3 = [1; \overline{1, 2}]$, $\sqrt 5 = [2; \overline 4]$, $\sqrt 6 = [2; \overline{2, 4}]$ and $\sqrt 7 = [2; \overline{1, 1, 1, 4}]$. For odd $k = 1$ the answer is $p_1/q_1$, which is $3/2$ and $9/4$; for $k = 2$ it is $p_1/q_1$, which is $2/1$ and $5/2$; for $k = 4$ it is $p_3/q_3 = 8/3$.
:::

::: solution exr:pell-next
For $d = 2$, multiply by $3 + 2\sqrt 2$: $(17, 12)$, $(99, 70)$, $(577, 408)$. For $d = 5$, multiply by $9 + 4\sqrt 5$, that is $(x, y) \mapsto (9x + 20y, 4x + 9y)$: $(161, 72)$, $(2889, 1292)$, $(51841, 23184)$.
:::

::: solution exr:pell-identity
Both sides expand to $x^2u^2 + d^2y^2v^2 - d x^2 v^2 - d y^2 u^2$, since the cross terms $2dxyuv$ cancel on the right. Composing $(9, 4)$ with itself gives $(81 + 80, 72) = (161, 72)$. Composing $(2, 1)$ with itself gives $(4 + 5, 4) = (9, 4)$, of norm $(-1)^2 = 1$: the fundamental solution.
:::

::: solution exr:pell-13-29
For $d = 13$ the convergents are $3/1, 4/1, 7/2, 11/3, 18/5$, and $18^2 - 13 \cdot 5^2 = -1$. Squaring, $(18 + 5\sqrt{13})^2 = 649 + 180\sqrt{13}$. For $d = 29$ the convergents are $5/1, 11/2, 16/3, 27/5, 70/13$, and $70^2 - 29 \cdot 13^2 = -1$. Squaring, $(70 + 13\sqrt{29})^2 = 9801 + 1820\sqrt{29}$. In both cases $k = 5$ is odd, so @thm:pell-negative applies.
:::

::: solution exr:pell-near-isosceles
$a^2 + (a + 1)^2 = c^2$ is $2a^2 + 2a + 1 = c^2$. Multiply by 2: $(2a + 1)^2 + 1 = 2c^2$. Conversely each positive solution $(X, c)$ of $X^2 - 2c^2 = -1$ has $X$ odd, so $a = (X - 1)/2$. By @exr:pell-group these solutions are the odd powers of $1 + \sqrt 2$: $(1, 1)$, $(7, 5)$, $(41, 29)$, $(239, 169)$, $(1393, 985)$. Leaving out $a = 0$, the triangles are $(3, 4, 5)$, $(20, 21, 29)$, $(119, 120, 169)$, $(696, 697, 985)$.
:::

::: solution exr:pell-recurrence-3
The fundamental solution is $(2, 1)$, so $2x_1 = 4$ in @prop:pell-recurrence. Since $y_{n+1} = 4y_n - y_{n-1} \equiv y_{n-1} \pmod 2$ and $y_0 = 0$, $y_1 = 1$, we get $y_n \equiv n \pmod 2$.
:::

::: solution exr:pell-no-negative
Every prime factor $p \equiv 3 \pmod 4$ of $d$ rules out $x^2 \equiv -1 \pmod p$, by @thm:qres-supplements. This settles $3$, $6 = 2 \cdot 3$, $7$, $11$, $12$ and $21 = 3 \cdot 7$. For $34 = 2 \cdot 17$ no congruence modulo a prime factor helps, since $x^2 \equiv -1$ is solvable modulo 2 and 17. The period $\sqrt{34} = [5; \overline{1, 4, 1, 10}]$ has even length 4, so @thm:pell-negative gives no solution.
:::

::: solution exr:pell-brahmagupta-two
Compose $(a, b)$ with itself: $(a^2 + d b^2)^2 - d(2ab)^2 = (-2)^2 = 4$. Here $d b^2 = a^2 + 2$, so $a^2 + d b^2 = 2(a^2 + 1)$. Dividing by $2^2$ gives $(a^2 + 1)^2 - d(ab)^2 = 1$. For $a^2 - d b^2 = 2$ the same steps give $(a^2 - 1)^2 - d(ab)^2 = 1$. For $d = 83$: $(82, 9)$, and $6724 - 83 \cdot 81 = 1$. For $d = 67$: $(221^2 + 1, 221 \cdot 27) = (48842, 5967)$, the fundamental solution.
:::

::: solution exr:pell-classes-3
Here $\varepsilon = 2 + \sqrt 3$ and $|v| \leq 1$ by @chk:pell-general. With $v = \pm 1$ we need $x^2 = 1$, and $v = 0$ gives nothing. Of $\pm 1 \pm \sqrt 3$, only $1 + \sqrt 3 \approx 2.73$ lies in the window $[\sqrt 2, \varepsilon\sqrt 2) \approx [1.41, 5.28)$. So there is one class, and the solutions are $\pm(1 + \sqrt 3)\varepsilon^n$. For $N = 6$ the bound is $|v| \leq 3$; only $v = \pm 1$ gives a square $x^2 = 9$, and only $3 + \sqrt 3$ lies in the window. So there is again one class, that of $3 + \sqrt 3$.
:::

::: solution exr:pell-prime-negative
If $x_1$ were even, then $y_1$ would be odd and $x_1^2 - p y_1^2 \equiv -1 \pmod 4$; if both were odd, it would be $\equiv 0$. So $x_1$ is odd and $y_1 = 2y$ is even. The factors $(x_1 - 1)/2$ and $(x_1 + 1)/2$ are coprime with product $p y^2$. So one of them is $s^2$ and the other is $p t^2$, with $st = y$. If $x_1 + 1 = 2s^2$ and $x_1 - 1 = 2pt^2$, then $s^2 - pt^2 = 1$ with $0 < t < y_1$, against minimality. So $x_1 - 1 = 2s^2$ and $x_1 + 1 = 2pt^2$, and subtracting gives $s^2 - pt^2 = -1$.
:::

::: solution exr:pell-chakravala-start
Let $r = \lfloor \sqrt d \rfloor$. If $a = r$, then $d - r^2 \leq (r + 1)^2 - d$ gives $2(d - r^2) \leq 2r + 1$, so $|k| = d - r^2 \leq r < \sqrt d$. If $a = r + 1$, then $2((r + 1)^2 - d) < 2r + 1$ gives $|k| \leq r < \sqrt d$. For the second claim, a prime dividing $b'$ and $k' = a'^2 - d b'^2$ divides $a'$, against $\gcd(a', b') = 1$.
:::

::: solution exr:pell-square-triangular
By @ex:pell-triangular, $u_n = m_n^2$ where $X_n + m_n\sqrt 8 = \varepsilon^n$ with $\varepsilon = 3 + \sqrt 8$. So $m_n = (\varepsilon^n - \varepsilon^{-n})/(2\sqrt 8)$ and $u_n = (s_n - 2)/32$ with $s_n = \varepsilon^{2n} + \varepsilon^{-2n}$. Since $\varepsilon^2 + \varepsilon^{-2} = 34$, the same argument as in @prop:pell-recurrence gives $s_{n+1} = 34 s_n - s_{n-1}$. Then
$$
u_{n+1} = \frac{34 s_n - s_{n-1} - 2}{32} = 34 u_n - u_{n-1} + \frac{68 - 2 - 2}{32} = 34 u_n - u_{n-1} + 2 .
$$
Check: $34 \cdot 36 - 1 + 2 = 1225$ and $34 \cdot 1225 - 36 + 2 = 41616$.
:::

::: solution exr:pell-group
For $N(\alpha) = -1$ we have $\alpha' = -1/\alpha$, and as in @lem:pell-sizes, $\alpha > 1$ exactly when $x, y > 0$. By @thm:pell-from-cf the period $k$ is odd, and the least positive solution of $\pm 1$ is $(p_{k-1}, q_{k-1})$, which has norm $-1$; so it is $\eta$. Let $\alpha > 0$ have norm $\pm 1$, and choose $n$ with $\eta^n \leq \alpha < \eta^{n+1}$. Then $\beta = \alpha\eta^{-n}$ has norm $\pm 1$ and $1 \leq \beta < \eta$, so $\beta = 1$. The norm of $\pm\eta^n$ is $(-1)^n$.
:::

::: solution exr:pell-cattle
The three equations for the bulls have a one-dimensional space of rational solutions, spanned by $(2226, 1602, 1580, 891)$, whose entries have no common factor. The four equations for the cows then give $(w, x, y, z) = (m/4657)(7206360, 4893246, 3515820, 5439213)$. Since 4657 is prime and divides none of the four numbers, $4657 \mid m$. The derivation of $h^2 - D t^2 = 1$ is in @sec:pell-cattle. The number of cattle grows with $t$, so the least solution has the least positive $t$, the fundamental solution. The solutions $u^n = X_n + Y_n \sqrt{D_0}$ with $9314 \mid Y_n$ form a subgroup of the group $\{u^n\}$, the solutions of the equation for $D$. So they are the powers of $u^{n_0}$ for the least such $n_0$, and the fundamental solution for $D$ is $u^{n_0}$. Lenstra explains that $n_0$ divides $(4657 + 1)/2 = 2329 = 17 \cdot 137$, and trying the divisors shows $n_0 = 2329$.
:::

::: solution exr:pell-williams
Amthor's route works with the much smaller number $D_0$: a period of 92 terms gives $u$, and $u^{2329}$ takes 11 squarings and 4 multiplications. The full period of $\sqrt D$ has 203254 terms, and the convergents near its end have about 100000 digits each, so running it means hundreds of thousands of steps on huge numbers. An integer with 206545 decimal digits has about $206545 \log_2 10 \approx 686100$ bits, so it needs about 19060 words of 36 bits.
:::

::: solution exr:pell-table
The largest fundamental solution for $d \leq 1000$ is at $d = 661$, with $x_1 = 16421658242965910275055840472270471049$, which has 38 digits. Of the 969 non-squares $d \leq 1000$, 152 have an odd period. The chakravala needs fewer steps (@fig:pell-chakravala), but each step costs a modular inverse; compare the times on your machine.
:::
