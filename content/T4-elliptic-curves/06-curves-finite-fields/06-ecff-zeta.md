---
title: The zeta function and points over extensions
---

A curve over $\mathbb{F}_q$ is also a curve over every extension $\mathbb{F}_{q^n}$. The counts $N_n = \#E(\mathbb{F}_{q^n})$ form a sequence, and this section shows that the single number $a$ determines all of it.

## Points over extensions

Let $E$ be an elliptic curve over $\mathbb{F}_q$ with trace $a$. By Hasse's bound the polynomial $T^2 - aT + q$ has discriminant $a^2 - 4q \le 0$. So its roots are complex conjugates $\alpha$ and $\bar{\alpha}$, equal when $a^2 = 4q$, with
$$ \alpha + \bar{\alpha} = a , \qquad \alpha\bar{\alpha} = q , \qquad |\alpha| = \sqrt{q} . $$

::: theorem thm:ecff-extension-count (Points over extensions)
Let $E$ be an elliptic curve over $\mathbb{F}_q$ with trace $a$, and let $\alpha$, $\bar{\alpha}$ be the roots of $T^2 - aT + q$. Then for every $n \ge 1$,
$$ \#E(\mathbb{F}_{q^n}) = q^n + 1 - \alpha^n - \bar{\alpha}^n . $$ {#eq:ecff-extension-count}
:::

::: proof
By @prop:ecff-frobenius-hom (c), $E(\mathbb{F}_{q^n})$ is the kernel of $\varphi^n - 1$. The power $\varphi^n$ is $(x, y) \mapsto (x^{q^n}, y^{q^n})$, the Frobenius endomorphism of $E$ as a curve over $\mathbb{F}_{q^n}$. By @prop:ecff-degree (b) over $\mathbb{F}_{q^n}$, with $r = -1$ and $s = 1$, the endomorphism $\varphi^n - 1$ is separable. So $\#E(\mathbb{F}_{q^n}) = \deg(\varphi^n - 1)$.

The polynomial $T^2 - aT + q$ is monic with integer coefficients, so division in $\mathbb{Z}[T]$ gives
$$ T^n - 1 = (T^2 - aT + q)\,g(T) + vT + u $$
with $g \in \mathbb{Z}[T]$ and $u, v \in \mathbb{Z}$. Substitute $\varphi$. Powers of $\varphi$ commute, and $\varphi^2 - a\varphi + q = 0$ by @eq:ecff-char-poly, so $\varphi^n - 1 = u + v\varphi$. Substitute $\alpha$ and $\bar{\alpha}$ instead: $\alpha^n - 1 = u + v\alpha$ and $\bar{\alpha}^n - 1 = u + v\bar{\alpha}$. By @lem:ecff-char-poly,
$$ \deg(\varphi^n - 1) = u^2 + auv + qv^2 = (u + v\alpha)(u + v\bar{\alpha}) = (\alpha^n - 1)(\bar{\alpha}^n - 1) , $$
since $(u + v\alpha)(u + v\bar{\alpha}) = u^2 + uv(\alpha + \bar{\alpha}) + v^2\alpha\bar{\alpha}$. Expanding, with $\alpha^n\bar{\alpha}^n = q^n$, gives @eq:ecff-extension-count.
:::

The sums $t_n = \alpha^n + \bar{\alpha}^n$ are integers. They start with $t_0 = 2$ and $t_1 = a$, and satisfy $t_n = a t_{n-1} - q t_{n-2}$, since $\alpha^2 = a\alpha - q$. So $t_2 = a^2 - 2q$ and $t_3 = a^3 - 3qa$.

For $y^2 = x^3 + x + 1$ over $\mathbb{F}_5$ we have $a = -3$ and $\alpha = (-3 + i\sqrt{11})/2$. Then $t_2 = 9 - 10 = -1$ and $t_3 = -27 + 45 = 18$. So $\#E(\mathbb{F}_{25}) = 26 + 1 = 27$, as counted in @sec:ecff-frobenius, and $\#E(\mathbb{F}_{125}) = 126 - 18 = 108$. A direct count over $\mathbb{F}_{125}$ gives 108 as well. For $y^2 = x^3 - x$ over $\mathbb{F}_7$ the trace is 0, so $\alpha = i\sqrt{7}$, $t_2 = -14$, and $\#E(\mathbb{F}_{49}) = 50 + 14 = 64$.

## The zeta function

Let $\mathbb{Q}[[T]]$ be the ring of formal power series with rational coefficients. For a series $f$ with constant term 0 put $\exp(f) = \sum_{k \ge 0} f^k/k!$. Each coefficient of $\exp(f)$ is a finite sum, and $\exp(f + g) = \exp(f)\exp(g)$.

::: definition def:ecff-zeta (The zeta function of a curve)
Let $E$ be an elliptic curve over $\mathbb{F}_q$ and $N_n = \#E(\mathbb{F}_{q^n})$. The **zeta function of a curve** $E$ over $\mathbb{F}_q$ is the series
$$ Z(E/\mathbb{F}_q, T) = \exp\Big( \sum_{n \ge 1} \frac{N_n}{n} T^n \Big) \in \mathbb{Q}[[T]] . $$
:::

The same definition works for any curve over $\mathbb{F}_q$. The projective line has $q^n + 1$ points over $\mathbb{F}_{q^n}$, and the next proof shows that its zeta function is $1/((1 - T)(1 - qT))$.

::: theorem thm:ecff-zeta-rational (The zeta function is rational)
Let $E$ be an elliptic curve over $\mathbb{F}_q$ with trace $a$. Then
$$ Z(E/\mathbb{F}_q, T) = \frac{1 - aT + qT^2}{(1 - T)(1 - qT)} . $$ {#eq:ecff-zeta-rational}
It satisfies $Z(E/\mathbb{F}_q, 1/(qT)) = Z(E/\mathbb{F}_q, T)$ as rational functions.
:::

::: proof
Work in $\mathbb{C}[[T]]$. For a complex number $c$ put $L_c = \sum_{n \ge 1} c^n T^n/n$ and $g = \exp(L_c)$. The derivative of $\exp(f)$ is $f'\exp(f)$, so $g' = g \sum_{n \ge 1} c^n T^{n-1} = cg/(1 - cT)$. Then $h = (1 - cT)g$ has $h' = -cg + (1 - cT)g' = 0$ and constant term 1, so $h = 1$ and $\exp(L_c) = 1/(1 - cT)$.

By @thm:ecff-extension-count, $\sum_n N_n T^n/n = L_q + L_1 - L_\alpha - L_{\bar{\alpha}}$. Since $\exp$ turns sums into products,
$$ Z(E/\mathbb{F}_q, T) = \frac{(1 - \alpha T)(1 - \bar{\alpha}T)}{(1 - T)(1 - qT)} , $$
and $(1 - \alpha T)(1 - \bar{\alpha}T) = 1 - aT + qT^2$. For the last claim, multiply the numerator and the denominator of $Z(E/\mathbb{F}_q, 1/(qT))$ by $qT^2$. The numerator becomes $qT^2 - aT + 1$, and the denominator becomes $(qT - 1)(T - 1)$.
:::

So the whole sequence $N_1, N_2, \dots$ is encoded by $N_1$. For $y^2 = x^3 - x$ over $\mathbb{F}_7$ the zeta function is $(1 + 7T^2)/((1 - T)(1 - 7T))$.

## The Riemann hypothesis for E

Put $s$ complex and $T = q^{-s}$, so that $\zeta_E(s) = Z(E/\mathbb{F}_q, q^{-s})$ is a function of $s$. It plays the role of the [[riemann-zeta-function|Riemann zeta function]]. The functional equation of @thm:ecff-zeta-rational relates $s$ and $1 - s$, since $1/(q \cdot q^{-s}) = q^{-(1 - s)}$.

The zeros of $\zeta_E$ are the $s$ with $1 - \alpha q^{-s} = 0$ or $1 - \bar{\alpha}q^{-s} = 0$, that is $q^s = \alpha$ or $q^s = \bar{\alpha}$. Since $|q^s| = q^{\operatorname{Re} s}$ and $|\alpha| = |\bar{\alpha}| = \sqrt{q}$, every zero has $\operatorname{Re} s = \tfrac12$. This is the analogue of the [[riemann-hypothesis|Riemann hypothesis]]. It is equivalent to Hasse's bound. If $a^2 > 4q$, the roots of $T^2 - aT + q$ would be real and distinct with product $q$, so one of them would have absolute value larger than $\sqrt{q}$. @fig:ecff-roots shows the roots for the traces that occur over $\mathbb{F}_5$.

::: figure fig:ecff-roots {fig=t4-ecff-roots width=0.7}
The 18 roots $\alpha$, $\bar{\alpha}$ of $T^2 - aT + 5$ for the nine traces $a = -4, \dots, 4$ allowed over $\mathbb{F}_5$, in the complex plane. All lie on the circle of radius $\sqrt{5}$, and the pair for $a$ has real part $a/2$. The pair $(-3 \pm i\sqrt{11})/2$ of $y^2 = x^3 + x + 1$ is marked.
:::

Weil proved the same statements for every smooth projective curve $C$ of genus $g$ over $\mathbb{F}_q$. The zeta function is $P(T)/((1 - T)(1 - qT))$, where $P \in \mathbb{Z}[T]$ has degree $2g$ and its roots have absolute value $1/\sqrt{q}$. For $g = 1$ this is @thm:ecff-zeta-rational with Hasse's bound. In 1949 Weil conjectured the analogous statements for varieties of every dimension [@weil1949]. Bernard Dwork proved the rationality in 1960, and Pierre Deligne proved the analogue of the Riemann hypothesis in 1974.

::: check chk:ecff-zeta
1. Find $\#E(\mathbb{F}_{125})$ for $y^2 = x^3 - x$, which has 8 points over $\mathbb{F}_5$.
2. A curve over $\mathbb{F}_5$ has $\alpha = 2 + i$. How many points does it have over $\mathbb{F}_5$ and over $\mathbb{F}_{25}$?
3. Write $Z(E/\mathbb{F}_5, T)$ for $y^2 = x^3 + x + 1$.
:::
