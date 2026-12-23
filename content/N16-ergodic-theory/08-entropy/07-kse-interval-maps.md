---
title: Interval maps
---

The doubling map has the slope $2$ and the entropy $\log 2$. In general the entropy is the mean of the logarithm of the slope. The reason: a cell of $\xi_0^{n-1}$ is stretched by $T^n$ to the whole interval, so its length is about $1/\lvert (T^n)' \rvert$. The theorem of Shannon, McMillan and Breiman does the rest.

::: proposition prop:kse-rokhlin (Rokhlin's formula)
Let $T$ be a map of $[0, 1)$, and let $\xi$ be a countable partition of $[0, 1)$ into intervals, up to a null set, with these properties.

1. On the interior of each cell $T$ is continuously differentiable and strictly monotone, and $T$ maps the interior onto $(0, 1)$.
2. The largest length of a cell of $\xi_0^{n-1}$ tends to $0$ as $n \to \infty$.
3. There is a constant $D$ with $\lvert (T^n)'(x) \rvert \le D \, \lvert (T^n)'(y) \rvert$ for all $n$ and all $x, y$ in the interior of the same cell of $\xi_0^{n-1}$. This is [[bounded-distortion|bounded distortion]] (@def:gkm-distortion).
4. $T$ preserves an ergodic probability $\mu$ with a density $\rho$, and $\frac1c \le \rho \le c$ for a constant $c$.
5. $H(\xi) < \infty$, and $\log \lvert T' \rvert$ is integrable.

Then
$$ h_\mu(T) = h_\mu(T, \xi) = \int \log \lvert T' \rvert \, d\mu . $$ {#eq:kse-rokhlin}
:::

::: proof
An open interval is, up to a null set, the union of the cells of $\xi, \xi_0^1, \xi_0^2, \dots$ that it contains, by property 2. So $\xi$ is a generator, and @thm:kse-kolmogorov-sinai gives the first equality.

Let $C$ be the interior of a cell of $\xi_0^{n-1}$. By property 1, $T^n$ maps $C$ one-to-one onto $(0, 1)$, up to finitely many or countably many points. So $\int_C \lvert (T^n)' \rvert \, dm = 1$. By property 3, for each $x \in C$
$$ \frac1D \le m(C) \, \lvert (T^n)'(x) \rvert \le D . $$ {#eq:kse-cell-length}
The measures $\mu(C)$ and $m(C)$ differ by a factor between $\frac1c$ and $c$. By the chain rule $\log \lvert (T^n)' \rvert$ is the sum of $\log \lvert T' \rvert$ along the orbit. So for almost every $x$
$$ \Big\lvert -\log \mu\big( \xi_0^{n-1}(x) \big) - \sum_{j=0}^{n-1} \log \lvert T'(T^j x) \rvert \Big\rvert \le \log(cD) . $$ {#eq:kse-rokhlin-orbit}
Divide by $n$. The first term tends to $h_\mu(T, \xi)$ by @thm:kse-smb, and the second tends to the integral by @thm:bkh-birkhoff.
:::

::: example ex:kse-doubling (Doubling map, tent map and logistic map)
For the doubling map and the tent map the slope is $\pm 2$, and the dyadic intervals are the cells. So both entropies are $\log 2 = 0.6931$. The logistic map $L(x) = 4x(1 - x)$ has the critical point $\frac12$, where $L' = 0$. So the distortion is not bounded. But $L$ with its measure is isomorphic to the tent map with $m$. So its entropy is $\log 2$ as well, by @prop:kse-invariant. The integral of $\log \lvert L' \rvert$ is also $\log 2$, by @ex:bkh-logistic.
:::

::: example ex:kse-gauss (The Gauss map)
Let $G$ be the [[gauss-map-continued-fractions|Gauss map]] with the [[gauss-measure|Gauss measure]] $\mu$, and let $\xi$ be the partition by the first digit $a_1$. The cells of $\xi_0^{n-1}$ are the intervals $I(a_1, \dots, a_n)$. Property 1 is @prop:gkm-cylinder, property 3 with $D = 4$ is @lem:gkm-distortion, and $\mu$ is ergodic (@thm:gkm-ergodic) with a density between $\frac{1}{2 \log 2}$ and $\frac{1}{\log 2}$. The lengths are at most $\frac{1}{q_n^2}$, and this tends to $0$ uniformly. The digit $k$ has the measure $c_k \le \frac{1}{k^2 \log 2}$, and $-t \log t \le 2 \, t^{3/4}$ on $[0, 1]$. So $H(\xi) = \sum_k \phi(c_k)$ is finite. The function $\log \lvert G'(x) \rvert = -2 \log x$ is integrable, and
$$ h_\mu(G) = -2 \int_0^1 \frac{\log x}{(1 + x) \log 2} \, dx = \frac{\pi^2}{6 \log 2} = 2.3731 , $$ {#eq:kse-gauss}
or $3.4237$ bits per digit. The integral is the one of @thm:gkm-levy.
:::

One digit has the entropy $H(\xi) = 3.4325$ bits. So the past digits save only $0.0088$ bits per digit: the digits of a random number are nearly independent.

The entropy explains [[levy-constant|Lévy's constant]] and Lochs's theorem. By @eq:kse-smb the interval of $k$ digits of $x$ has a length of about $e^{-k h}$ with $h = h_\mu(G)$. The interval of $n$ decimals has the length $10^{-n} = e^{-n \log 10}$. The two are about equal when $\frac kn$ is
$$ \frac{\log 10}{h_\mu(G)} = \frac{6 \log 2 \log 10}{\pi^2} = 0.9703 . $$
This is the number of @thm:gkm-lochs, a quotient of two entropies: one decimal has $3.3219$ bits, and one digit of the continued fraction has $3.4237$ bits.

::: check chk:kse-interval-maps
1. Let $T$ map $[0, \frac14)$ and $[\frac14, 1)$ linearly onto $[0, 1)$. Compute the entropy with respect to $m$ in two ways.
2. The $\beta$-map for $\beta = \frac{1 + \sqrt 5}{2}$ does not satisfy property 1. Which cell does not map onto $(0, 1)$?
:::
