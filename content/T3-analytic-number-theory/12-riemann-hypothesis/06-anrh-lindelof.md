---
title: The Lindelöf hypothesis
---

The Riemann hypothesis is about zeros. The next hypothesis is about size. In 1908 Lindelöf asked how fast $\zeta(\frac12 + it)$ can grow [@lindelof1908]. The convexity bound gives the exponent $\frac14$, and @thm:anex-zeta-half gives $\frac16$.

::: definition def:anrh-lindelof (Lindelöf hypothesis)
The [[lindelof-hypothesis|**Lindelöf hypothesis**]] says: for every $\varepsilon > 0$ we have $\zeta(\tfrac12 + it) = O_\varepsilon(t^\varepsilon)$ for $t \ge 1$.
:::

To compare different lines we define the growth exponent
$$ \mu_\zeta(\sigma) = \inf \{ A \in \mathbb{R} : \zeta(\sigma + it) = O(t^A) \text{ for } t \ge 1 \} . $$ {#eq:anrh-growth-exponent}
The Lindelöf hypothesis says that $\mu_\zeta(\frac12) = 0$.

::: proposition prop:anrh-growth-exponent (The growth exponent)
The function $\mu_\zeta$ is convex, continuous and never negative. It has the values
$$ \mu_\zeta(\sigma) = 0 \quad (\sigma \ge 1) , \qquad \mu_\zeta(\sigma) = \tfrac12 - \sigma \quad (\sigma \le 0) , $$
and $\mu_\zeta(\sigma) = \frac12 - \sigma + \mu_\zeta(1 - \sigma)$ for all $\sigma$.
:::

::: proof
By @cor:anzf-polynomial-growth the exponent is finite. For $\sigma > 1$ both $\zeta$ and $\frac1\zeta$ are bounded, so $\mu_\zeta(\sigma) = 0$. The last formula is the functional equation with @prop:anzf-factor-size.

For the convexity let $\sigma_1 < \sigma_2$, and let $A_j > \mu_\zeta(\sigma_j)$. Let $l$ be the linear function with $l(\sigma_j) = A_j$. In the half-strip $\sigma_1 \le \sigma \le \sigma_2$, $t \ge 1$ consider
$$ g(s) = \zeta(s) \, e^{-l(s) \log(-is)} , \qquad -is = t - i\sigma , $$
with the principal logarithm. The imaginary part of $l(s)$ is $O(t)$, and that of $\log(-is)$ is $O(\frac1t)$. So $\operatorname{Re}\big( l(s) \log(-is) \big) = l(\sigma) \log t + O(1)$, and $|g(s)|$ is $|\zeta(s)| \, t^{-l(\sigma)}$ up to a bounded factor. Hence $g$ is bounded on the boundary, and it has polynomial growth. By @thm:anzf-phragmen-lindelof it is bounded in the half-strip. This means $\mu_\zeta(\sigma) \le l(\sigma)$ between $\sigma_1$ and $\sigma_2$. Let $A_j \to \mu_\zeta(\sigma_j)$.

A finite convex function on $\mathbb{R}$ is continuous, so $\mu_\zeta(1) = 0$. If $\mu_\zeta(\sigma_0) < 0$ for some $\sigma_0 < 1$, then the convexity on $[\sigma_0, 3]$ would give a negative value at 2. The values for $\sigma \le 0$ follow from the last formula.
:::

So the graph of $\mu_\zeta$ lies between the two lines of the hypothesis and any convex upper bound (@fig:anrh-growth). A bound at $\sigma = \frac12$ improves all $\sigma$ between 0 and 1: from $\mu_\zeta(\frac12) \le \frac16$ we get $\mu_\zeta(\sigma) \le \frac{1 - \sigma}{3}$ for $\frac12 \le \sigma \le 1$.

::: figure fig:anrh-growth {fig=t3-anrh-growth width=0.85}
Upper bounds for the growth exponent $\mu_\zeta(\sigma)$. Short dashes: the convexity bound. Long dashes: from the exponent $\frac16$ at $\sigma = \frac12$. Solid: the Lindelöf hypothesis, $\max(0, \frac12 - \sigma)$. The dot at $\sigma = \frac12$ is Bourgain's exponent $\frac{13}{84}$.
:::

::: theorem thm:anrh-lindelof (The Riemann hypothesis implies the Lindelöf hypothesis)
If the Riemann hypothesis is true, then $\mu_\zeta(\sigma) = \max(0, \frac12 - \sigma)$ for all $\sigma$. In particular the Lindelöf hypothesis is true.
:::

::: proof
By @lem:anrh-log-zeta we have $\zeta(\sigma + it) = O_{\varepsilon,\sigma}(t^\varepsilon)$ for each $\sigma > \frac12$. So $\mu_\zeta(\sigma) = 0$ for $\sigma > \frac12$, and $\mu_\zeta(\frac12) = 0$ by the continuity. The formula in @prop:anrh-growth-exponent gives the values for $\sigma < \frac12$.
:::

Is the converse true? Nobody knows. The best exponent that is proved is $\frac{13}{84} = 0.1547\ldots$ [@bourgain2017]. Three facts show where the hypothesis stands.

- *Zeros.* Backlund showed that the Lindelöf hypothesis is equivalent to this statement: for each $\delta > 0$ the number of zeros with $\beta_\rho \ge \frac12 + \delta$ and $T < \gamma_\rho \le T + 1$ is $o(\log T)$ as $T \to \infty$ [@backlund1919]. The Riemann hypothesis says that this number is 0. So the Lindelöf hypothesis allows zeros off the line, but fewer than the trivial bound $O(\log T)$.
- *Mean values.* It is also equivalent to $\int_1^T |\zeta(\frac12 + it)|^{2k} \, dt = O_{k,\varepsilon}(T^{1 + \varepsilon})$ for all $k \ge 1$ [@titchmarsh1986, Chapter 13]. For $k = 1$ this is @thm:anls-zeta-mean-square.
- *Primes.* Ingham proved that $\mu_\zeta(\frac12) \le c$ gives every $\theta > \frac{1 + 4c}{2 + 4c}$ in @eq:anrh-hoheisel [@ingham1937]. The value $c = \frac16$ gives $\frac58$, and $c = 0$ gives $\frac12$.

::: check chk:anrh-lindelof
1. Which bound for $\mu_\zeta(\frac14)$ follows from $\mu_\zeta(\frac12) \le \frac16$?
2. Why does the proof of @thm:anrh-lindelof not apply @lem:anrh-log-zeta at $\sigma = \frac12$ directly?
:::
