---
title: Corrugation
---

A loop has the right mean. How do we make a map whose derivative runs along the loop? We add a small wave to the map, and we let the wave run fast.

## A function with two slopes

::: example ex:hpri-zigzag (Slopes $1$ and $-1$ near a given function)
Let $f \colon [0, 1] \to \mathbb{R}$ be a $C^1$ function with $|f'| < 1$. We look for a piecewise linear function $f_N$ near $f$ whose slope is always $1$ or $-1$. On each interval $[i/N, (i + 1)/N]$ the function $f$ grows by $\sigma/N$ with $|\sigma| < 1$, by the mean value theorem. Let $f_N$ start at $f(i/N)$. It goes up with the slope $1$ on the first part of the interval, of length $(1 + \sigma)/2N$, and down on the rest, of length $(1 - \sigma)/2N$. In total it grows by $\sigma/N$, so $f_N(i/N) = f(i/N)$ for all $i$.

Each $x$ has a point $i/N$ at the distance at most $1/2N$. Both functions change by at most this distance between $x$ and $i/N$. So $|f_N - f| \leq 1/N$. The function $f_N$ is as near to $f$ as we like, but its derivative is not near $f'$ at all. The *mean* of its derivative over a short interval is near $f'$.

Here the derivative jumps between $1$ and $-1$. The set $\{1, -1\}$ is not connected, so a smooth function cannot do this. In $\mathbb{R}^2$ the unit circle is connected, and smooth waves are possible.
:::

## The formula

For the use in the next section we allow parameters. Let $U \subseteq \mathbb{R}^d \times \mathbb{R}^m$ be open, with points $q = (p, x)$, and let $f \colon U \to \mathbb{R}^n$ be smooth. We write $\partial_i$ for the derivative in the direction of $x_i$. Fix a direction $j \in \{1, \dots, m\}$. For each $q \in U$ let $\gamma_q$ be a loop in $\mathbb{R}^n$ that depends smoothly on $(q, s)$ and has the mean
$$ \overline{\gamma_q} = \partial_j f(q) . $$ {#eq:hpri-mean}
Let $\chi \colon U \to [0, 1]$ be smooth. For a natural number $N$ put
$$ f_N(q) = f(q) + \frac{\chi(q)}{N} \, \Gamma(q, N x_j) , \qquad \Gamma(q, u) = \int_0^u \bigl( \gamma_q(s) - \partial_j f(q) \bigr) \, ds . $$ {#eq:hpri-corrugation}
This is the formula of Theillière [@theilliere2022]. We say that $f_N$ comes from $f$ by *corrugation* in the direction $j$.

::: proposition prop:hpri-corrugation (Corrugation) {lean="none: Mathlib has the derivatives and the integrals that the proof uses, but no corrugation; the Lean project on the sphere eversion has it outside of Mathlib"}
Let $K \subset U$ be compact. Put $c_0 = \max |\chi(q) \Gamma(q, u)|$ and $c_i = \max |\partial_i (\chi \Gamma)(q, u)|$ for $1 \leq i \leq m$, where the maxima are over $q \in K$ and $u \in [0, 1]$. Then for all $q \in K$ and all $N \geq 1$

1. $|f_N(q) - f(q)| \leq c_0 / N$;
2. $|\partial_i f_N(q) - \partial_i f(q)| \leq c_i / N$ for each $i \neq j$;
3. $\bigl| \partial_j f_N(q) - \bigl( (1 - \chi(q)) \, \partial_j f(q) + \chi(q) \, \gamma_q(N x_j) \bigr) \bigr| \leq c_j / N$.
:::

::: proof
The integrand in @eq:hpri-corrugation has period $1$ in $s$ and mean $0$ by @eq:hpri-mean. So $\Gamma(q, u + 1) = \Gamma(q, u)$ for all $q \in U$, and the same is true for the derivatives $\partial_i \Gamma$. So the maxima over $[0, 1]$ are bounds for all $u \in \mathbb{R}$. This gives the first claim. The derivative of $\frac{1}{N} (\chi\Gamma)(q, N x_j)$ in a direction $i \neq j$ is $\frac{1}{N} \partial_i(\chi\Gamma)(q, N x_j)$. This gives the second one. In the direction $j$ the chain rule gives one more term, in which the factor $N$ cancels:
$$ \partial_j f_N = \partial_j f + \frac{1}{N} \partial_j(\chi\Gamma)(q, N x_j) + \chi(q) \bigl( \gamma_q(N x_j) - \partial_j f(q) \bigr) . $$
This is the third claim.
:::

So where $\chi = 1$, the derivative in the direction $j$ runs along the loop $\gamma_q$, up to an error of order $1/N$. The other derivatives and the map itself change as little as we like. Where $\chi = 0$, nothing changes. Where $\chi$ is between $0$ and $1$, the derivative is near a point on the segment between $\partial_jf(q)$ and a point of the loop. This point can lie outside the set $\Omega$ of allowed derivatives. We must deal with this in the next section.

In place of $f_N$ the older form of the method takes the value of $f$ at $x_j = 0$ plus $\int_0^{x_j} \gamma_{(\dots, s, \dots)}(Ns) \, ds$. Then the errors do not cancel over a period, and they add up. In @eq:hpri-corrugation the bounded function $\Gamma$ is divided by $N$, and no integral over a long interval is needed.

## A long curve in a thin tube

::: example ex:hpri-long-curve (Three times as long)
Let $c \colon S^1 \to \mathbb{R}^2$ be a regular closed curve with the unit tangent vector $T(s)$ and the unit normal vector $n(s)$, and let $\ell > |c'(s)|$ for all $s$. We look for a curve near $c$ with the constant speed $\ell$. The derivative must stay in the circle of radius $\ell$. We use the loops
$$ \gamma_s(u) = \ell \Bigl( \cos\bigl( \alpha(s) \cos 2\pi u \bigr) T(s) + \sin\bigl( \alpha(s) \cos 2\pi u \bigr) n(s) \Bigr) , $$ {#eq:hpri-bessel-loop}
which swing back and forth on an arc of the circle. The component of the mean along $n$ is $0$, since the shift of $u$ by $1/2$ changes the sign of the sine. So $\overline{\gamma_s} = \ell J(\alpha(s)) \, T(s)$ with
$$ J(\alpha) = \int_0^1 \cos(\alpha \cos 2\pi u) \, du . $$
This is the Bessel function $J_0$. We have $J(0) = 1$, and $J'(\alpha) < 0$ for $0 < \alpha < \pi$, since $y \sin(\alpha y) > 0$ for $0 < |y| \leq 1$. The first zero of $J$ is $\alpha \approx 2.4048$. So there is a smooth $\alpha(s)$ with $J(\alpha(s)) = |c'(s)|/\ell$, and @eq:hpri-mean holds.

For the unit circle $c(s) = e^{2\pi i s}$ take $\ell = 6\pi$. Then $J(\alpha) = 1/3$ and $\alpha \approx 1.8114$. The corrugated curve $c_N$ has nearly the length $6\pi \approx 18.850$, three times the length of the circle. A program computes the length and the largest distance to the circle:

| $N$ | length of $c_N$ | largest $\lvert c_N - c \rvert$ |
| --- | --- | --- |
| $10$ | 18.870 | 0.370 |
| $30$ | 18.852 | 0.123 |
| $100$ | 18.850 | 0.037 |

The distance is about $3.7/N$. By @prop:hpri-corrugation the error of the length is at most of order $1/N$, and here it is even smaller. @fig:hpri-corrugation shows the curves.
:::

::: figure fig:hpri-corrugation {fig=g9-hpri-corrugation width=1.0}
Three curves with nearly the same length near the unit circle, which is dashed. (a) $N = 10$. (b) $N = 30$. (c) $N = 100$. The waves get smaller, but their slopes do not.
:::

The curves $c_N$ converge to the circle, and their lengths do not converge to the length of the circle. So the length of a curve does not depend continuously on the curve in the distance of points. It depends on the derivative.

::: pitfall pit:hpri-c0 (Near in distance is not near in derivative)
In @prop:hpri-corrugation the maps $f_N$ converge to $f$ uniformly. The derivative in the direction $j$ does not converge, unless the loops are constant. A statement such as "$f_N$ is near $f$" must say in which topology. In this chapter it means the distance of the values.
:::

::: check chk:hpri-corrugation
1. Let $f = 0$ on $\mathbb{R}$, $\chi = 1$ and $\gamma(s) = \cos 2\pi s$. Compute $f_N$ and $c_0$.
2. Let $n = 1$ and suppose that all loops $\gamma_q$ take their values in $(0, \infty)$. What does @eq:hpri-mean say about $f$?
3. The function $f_N$ of @ex:hpri-zigzag comes from discontinuous loops. Which loops, and what is $\Gamma(q, u)$ for $0 \leq u \leq 1$?
:::
