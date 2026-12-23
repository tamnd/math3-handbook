---
title: The leading digits of the powers with square exponents
---

A number $y > 0$ has the leading digit $d$ exactly if $d \cdot 10^k \le y < (d + 1) \cdot 10^k$ for an integer $k$, that is, if the fractional part of $\log_{10} y$ lies in $[\log_{10} d, \log_{10}(d + 1))$. For $y = 2^{n^2}$ the logarithm is $n^2 \alpha$ with $\alpha = \log_{10} 2$. So the question is how often the points $n^2 \alpha \bmod 1$ visit an interval.

Exact arithmetic with integers gives the counts for $n = 1, \dots, 1000$. The last row is the prediction of [[benford-law|Benford's law]] (@def:erg-benford).

| Digit | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| count | $303$ | $162$ | $117$ | $107$ | $81$ | $81$ | $60$ | $43$ | $46$ |
| law | $301.0$ | $176.1$ | $124.9$ | $96.9$ | $79.2$ | $66.9$ | $58.0$ | $51.2$ | $45.8$ |

For $2^n$ the points $n\alpha$ are an orbit of the rotation $R_\alpha$, and @prop:erg-benford answers the question. The points $n^2 \alpha$ are no orbit of a rotation. But $(n + 1)^2 = n^2 + 2n + 1$, so we get the next square from $n^2$ and $n$. This suggests a map of the torus $\mathbb{T}^2$.

::: example ex:uqe-squares (Squares as an orbit)
Let $F(x, y) = (x + \alpha, y + 2x + \alpha)$ on $\mathbb{T}^2$. Then $F^n(0, 0) = (n\alpha, n^2 \alpha)$ modulo $1$. This holds for $n = 0$, and $F(n\alpha, n^2\alpha)$ has the coordinates $(n + 1)\alpha$ and $n^2 \alpha + 2n\alpha + \alpha = (n + 1)^2 \alpha$. The map $F$ is a [[skew-product|skew product]] of a rotation with rotations, so it keeps Lebesgue measure $m$ on the torus (@prop:mps-skew).
:::

Let $g(x, y) = 1$ if $\log_{10} d \le y < \log_{10}(d + 1)$ and $g(x, y) = 0$ if not. Up to the first term, the share of the digit $d$ is the average $A_N g$ along the orbit of $(0, 0)$. If $F$ is ergodic for $m$, then @thm:bkh-birkhoff gives the limit $\int g \, dm = \log_{10}(1 + \frac1d)$ at almost every point. It does not say that $(0, 0)$ is one of these points.

For the doubling map this gap is real. It is ergodic for $m$, but the point $0$ follows a measure of its own, the [[dirac-measure|Dirac measure]] $\delta_0$. The skew product $F$ is different, because it keeps no other probability measure than $m$.

Recall from N10 that $T$ is [[uniquely-ergodic|uniquely ergodic]] if it has exactly one invariant integral, and that the averages of each continuous function then converge uniformly (@thm:erg-unique-uniform). @sec:uqe-skew proves that $F$ is of this kind, and @sec:uqe-weyl proves the law for the leading digits.

::: check chk:uqe-opening
1. Find a map of the torus $\mathbb{T}^2$ and a point whose orbit has the second coordinates $\frac{n(n+1)}{2} \alpha \bmod 1$.
2. The numbers $10^{n^2}$ all begin with $1$. Where does the argument above need a property of the number $2$?
3. Let $T$ be the rotation $R_{1/2}$ of the circle. Name two different probability measures that it keeps.
:::
