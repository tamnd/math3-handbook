---
title: Hearing a system
---

Let $s_0, s_1, s_2, \dots$ be a sequence of the numbers $1$ and $-1$. Its correlation at the distance $n \ge 0$ is
$$ \gamma(n) = \lim_{N \to \infty} \frac1N \sum_{k=0}^{N-1} s_{k+n} s_k , $$ {#eq:kpm-correlation}
if the limit exists. It is the share of the places $k$ with $s_{k+n} = s_k$ minus the share of the other places, and $\gamma(0) = 1$. The limits for the three sequences are as follows.

| $n$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| rotation | $1$ | $-0.5279$ | $0.0557$ | $0.4164$ | $-0.8885$ | $0.6393$ | $-0.1672$ | $-0.3050$ | $0.7771$ |
| coin | $1$ | $0$ | $0$ | $0$ | $0$ | $0$ | $0$ | $0$ | $0$ |
| parity | $1$ | $-\frac13$ | $-\frac13$ | $\frac13$ | $-\frac13$ | $0$ | $\frac13$ | $0$ | $-\frac13$ |

*The rotation.* Let $f = 1$ on $[0, \frac12)$ and $f = -1$ on $[\frac12, 1)$, so $s_k = f(k\alpha)$. The points $k\alpha$ are equidistributed (@thm:erg-weyl), so $\gamma(n) = \int_0^1 f(x + n\alpha) f(x) \, dx$. The points $x$ and $x + n\alpha$ lie in different halves of the circle for a set of $x$ of measure $2\delta$, where $\delta$ is the distance of $n\alpha$ to the nearest integer. So $\gamma(n) = 1 - 4\delta$. It is large for $n = 8$, because $8\alpha = 4.944$ is close to $5$.

*The coin.* The terms $s_{k+n}$ and $s_k$ are independent for $n \ge 1$, and @thm:bkh-birkhoff for a Bernoulli shift gives $\gamma(n) = 0$ with probability $1$.

*The parity.* This is the [[thue-morse-sequence|Thue-Morse sequence]], which begins with $1, -1, -1, 1, -1, 1, 1, -1$. The number $2k$ has as many ones in base $2$ as $k$, and $2k + 1$ has one more. So $s_{2k} = s_k$ and $s_{2k+1} = -s_k$. @sec:kpm-morse finds from this a rule that gives all $\gamma(n)$ as fractions.

## Three measures

The function $f$ of the rotation has the Fourier series $\sum c_j e_j$ with $c_j = \frac{2}{\pi i j}$ for odd $j$ and $c_j = 0$ for even $j$. The series of $x \mapsto f(x + n\alpha)$ has the coefficients $c_j e^{2\pi i n j\alpha}$. By Parseval's identity
$$ \gamma(n) = \sum_{j \text{ odd}} \frac{4}{\pi^2 j^2} \, e^{2\pi i n j\alpha} = \int e^{2\pi i n x} \, d\sigma(x) , \qquad \sigma = \sum_{j \text{ odd}} \frac{4}{\pi^2 j^2} \, \delta_{j\alpha} . $$ {#eq:kpm-rotation-measure}
So $\sigma$ consists of point masses. The heaviest have the mass $\frac{4}{\pi^2} = 0.4053$, at $\alpha$ and $-\alpha$.

For the coin the measure is Lebesgue measure, because $\int e^{2\pi i n x} \, dx = 0$ for $n \ne 0$. For the parity sequence there is a measure too, without point masses and without a density. In the words of acoustics, the first sequence is a chord, the second is white noise, and the third is neither.

## The question of the chapter

The three sequences come from systems. For $f \in L^2(\mu)$ the numbers $\langle U^n f, f \rangle = \int f(T^n x) \overline{f(x)} \, d\mu(x)$ are the correlations of $f$. In an ergodic system @thm:bkh-birkhoff finds them along almost every orbit. @sec:kpm-herglotz shows that they are always the Fourier coefficients of one measure $\sigma_f$. What does $\sigma_f$ say about the system? And if two systems have the same operator $U$, are they the same system? We start with the second question.

::: check chk:kpm-opening
1. Find $\gamma(n)$ for $1, -1, 1, -1, \dots$ and a measure with these Fourier coefficients.
2. Write the terms $s_8, \dots, s_{15}$ of the parity sequence.
3. A sequence has $\gamma(1) = 1$. Must it be constant?
:::
