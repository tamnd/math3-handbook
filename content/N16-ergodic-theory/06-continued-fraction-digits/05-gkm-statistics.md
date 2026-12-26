---
title: The digits of almost every number
---

Now the ergodic theorem gives one law after the other. We write $c_k = \mu(I(k))$ for the measure of the points with the first digit $k$. By @eq:gkm-gauss-measure
$$ c_k = \log_2 \frac{1 + \frac1k}{1 + \frac{1}{k+1}} = \log_2 \Big( 1 + \frac{1}{k(k + 2)} \Big) . $$ {#eq:gkm-law}

::: corollary cor:gkm-frequencies (Frequencies of digits and words)
For almost every $x$, and for all words $w$ of all lengths $r \ge 1$ at the same time, the share of the places $j \le n$ with $(a_j, \dots, a_{j+r-1}) = w$ tends to $\mu(I(w))$ as $n \to \infty$. In particular the digit $k$ has the frequency $c_k$.
:::

::: proof
The digits from place $j$ on begin with $w$ exactly if $G^{j-1}x \in I(w)$. So the share is an average of the bounded function $1_{I(w)}$ along the orbit. It converges outside a null set $Z_w$ by @cor:bkh-time-space and @thm:gkm-ergodic. There are only countably many words, so the union of the $Z_w$ is a null set.
:::

::: example ex:gkm-shares (Pi and the law)
The law and the shares among the first $1000$ digits of $\pi$ are:

| $k$ | $1$ | $2$ | $3$ | $4$ | $5$ | $\ge 10$ |
| --- | --- | --- | --- | --- | --- | --- |
| $c_k$ | 0.4150 | 0.1699 | 0.0931 | 0.0589 | 0.0406 | 0.1375 |
| $\pi$ | 0.413 | 0.178 | 0.082 | 0.065 | 0.040 | 0.140 |

The pair $(1, 1)$ has the frequency $\mu(I(1, 1)) = \log_2 \frac{10}{9} = 0.1520$ (@exr:gkm-pair), and $c_1^2 = 0.1723$. So neighboring digits are not independent.
:::

## Means of the digits

::: theorem thm:gkm-khinchin (Khinchin's constant)
For almost every $x$ the geometric mean of the first $n$ digits converges, and
$$ (a_1 a_2 \cdots a_n)^{1/n} \to K_0 = \prod_{k=1}^\infty \Big( 1 + \frac{1}{k(k+2)} \Big)^{\log_2 k} = 2.685452\dots $$ {#eq:gkm-khinchin}
The number $K_0$ is **Khinchin's constant**.
:::

::: proof
The logarithm of the left side is the average of $f(x) = \log a_1(x)$ along the orbit of $x$. We have $f \ge 0$, and $\int f \, d\mu = \sum_k c_k \log k \le \frac{1}{\log 2} \sum_k \frac{\log k}{k^2} < \infty$. So $f$ is integrable, and the averages tend to $\int f \, d\mu = \log K_0$ for almost every $x$.
:::

The arithmetic mean is different. Here $f = a_1$, and $\sum_k k \, c_k = \infty$, since $k^2 c_k \to \frac{1}{\log 2}$. So @thm:bkh-birkhoff does not apply to $a_1$, but it applies to $\min(a_1, K)$ for each $K$. This shows that the arithmetic mean tends to $\infty$ for almost every $x$ (@exr:gkm-arithmetic). For the first $1000$ digits of $\pi$ the geometric mean is $2.663$ and the arithmetic mean is $28.1$. The digit $a_{431} = 20776$ gives $20.8$ of the $28.1$.

## The growth of the denominators

The number $\log q_n$ is not a sum of one function along the orbit. But $\frac{1}{q_n(x)}$ is close to the product $x \cdot Gx \cdots G^{n-1}x$.

::: lemma lem:gkm-levy-sum (The denominator as a product)
For each $x \in X$ and each $n \ge 1$ we have $\Big\lvert \log q_n(x) + \sum_{j=0}^{n-1} \log G^j x \Big\rvert \le 2$.
:::

::: proof
By part 3 of @prop:gkm-convergents $\frac{p_k(z)}{q_k(z)} = \frac{q_{k-1}(Gz)}{q_k(z)}$ for $z \in X$ and $k \ge 1$. Use this for $z = G^j x$ and $k = n - j$. The product telescopes, and with $q_0 = 1$
$$ \prod_{j=0}^{n-1} \frac{p_{n-j}(G^j x)}{q_{n-j}(G^j x)} = \prod_{j=0}^{n-1} \frac{q_{n-j-1}(G^{j+1} x)}{q_{n-j}(G^j x)} = \frac{1}{q_n(x)} . $$
Now replace each factor $\frac{p_k(z)}{q_k(z)}$ by $z$. By @eq:gkm-error and the bounds of @prop:gkm-convergents
$$ \Big\lvert \frac{z \, q_k(z)}{p_k(z)} - 1 \Big\rvert < \frac{q_k}{p_k} \cdot \frac{1}{q_k q_{k+1}} \le \frac{1}{F_k F_{k+2}} \le \frac12 . $$
For $\lvert u - 1 \rvert \le \frac12$ we have $\lvert \log u \rvert \le 2 \lvert u - 1 \rvert$. So the logarithms of the factor and of $z$ differ by at most $\frac{2}{F_k F_{k+2}}$. Since $F_{k+2} - F_k = F_{k+1}$, this is $\frac{2}{F_k F_{k+1}} - \frac{2}{F_{k+1} F_{k+2}}$, and the sum over $k \ge 1$ is $2$.
:::

::: theorem thm:gkm-levy (Lévy's constant)
For almost every $x$
$$ \frac1n \log q_n(x) \to \frac{\pi^2}{12 \log 2} = 1.186569\dots \qquad \text{and} \qquad \frac1n \log m(I_n(x)) \to -\frac{\pi^2}{6 \log 2} . $$ {#eq:gkm-levy}
The first limit is **Lévy's constant**.
:::

::: proof
By @lem:gkm-levy-sum the first limit is the limit of the averages of $f(x) = -\log x \ge 0$ along the orbit. Its integral is $\frac{1}{\log 2} \int_0^1 \frac{-\log x}{1 + x} dx$. Integrate by parts on $[\varepsilon, 1]$ (@thm:integration-by-parts) and let $\varepsilon \to 0$. The boundary term $\log \varepsilon \log(1 + \varepsilon)$ tends to $0$, so
$$ \int_0^1 \frac{-\log x}{1 + x} \, dx = \int_0^1 \frac{\log(1 + x)}{x} \, dx = \int_0^1 \sum_{k \ge 1} \frac{(-1)^{k+1} x^{k-1}}{k} \, dx = \sum_{k \ge 1} \frac{(-1)^{k+1}}{k^2} . $$
In the last step the partial sum up to $k$ of the alternating series has an error of at most $\frac{x^k}{k+1}$, with an integral that tends to $0$. The terms with an even $k$ of $\sum \frac{1}{k^2} = \frac{\pi^2}{6}$ (@prop:hilb-basel) have the sum $\frac14 \cdot \frac{\pi^2}{6}$. So the last series is $\frac{\pi^2}{6} - 2 \cdot \frac{\pi^2}{24} = \frac{\pi^2}{12}$. Now $f$ is integrable, and @thm:bkh-birkhoff gives the first limit. The second one follows from @eq:gkm-length.
:::

For $\pi$ and $n = 1000$ the quotient is $1.1778$ (@fig:gkm-levy).

::: figure fig:gkm-levy {fig=n16-gkm-levy width=0.85}
The quotient $\frac1n \log q_n$ for $\pi$ (thick), for $e$ (dashed) and for ten random numbers (thin). The horizontal line is Lévy's constant.
:::

## What a decimal digit is worth

Suppose that you know $n$ decimals of $x$. They put $x$ into an interval $J_n(x) = \big[ \frac{j}{10^n}, \frac{j+1}{10^n} \big)$. Let $d_n(x)$ be the number of digits of the continued fraction that they fix: the largest $d$ with $J_n(x) \cap X \subseteq I_d(x)$.

::: theorem thm:gkm-lochs (Lochs's theorem)
For almost every $x$
$$ \frac{d_n(x)}{n} \to \frac{6 \log 2 \log 10}{\pi^2} = 0.970270\dots $$ {#eq:gkm-lochs}
:::

::: proof
Let $\eta = \frac{\pi^2}{6 \log 2}$ and let $x \in X$ satisfy @eq:gkm-levy. For each $d$ the point $x$ is inside $I_d(x)$, and $J_n(x)$ shrinks to $x$. So $d_n(x) \to \infty$.

*Upper bound.* With $d = d_n(x)$ we have $10^{-n} = m(J_n(x)) \le m(I_d(x))$. So $\frac{n \log 10}{d} \ge -\frac1d \log m(I_d(x)) \to \eta$, and $\limsup \frac{d_n}{n} \le \frac{\log 10}{\eta}$.

*Lower bound.* Even a short interval $J_n(x)$ can cross an end of $I_d(x)$. This is rare. Fix $0 < \delta < 1$ and put $r = r_n = \lfloor (1 - \delta) \frac{n \log 10}{\eta} \rfloor$. By @eq:gkm-levy almost every $x$ satisfies, for all large $n$,
$$ m(I_r(x)) \ge e^{-(1 + \delta) \eta r} \ge 10^{-(1 - \delta^2) n} . $$ {#eq:gkm-lochs-long}
Let $E_n$ be the set of the $x \in X$ with @eq:gkm-lochs-long and $d_n(x) < r$. Up to rational points it is a countable union of intervals, since $d_n$ and $I_r$ are constant on the intersections of an interval $J_n$ with an interval of rank $r$. For such an $x$ the interval $J_n(x)$ is not inside $I_r(x)$ up to rational points, so it contains an end of $I_r(x)$. So $x$ is within $10^{-n}$ of an end. In one interval $I$ of rank $r$ these points have at most the measure $2 \cdot 10^{-n} \le 2 \cdot 10^{-\delta^2 n} m(I)$. Add this over the intervals: $m(E_n) \le 2 \cdot 10^{-\delta^2 n}$. The sum over $n$ is finite. By @prop:mct-borel-cantelli almost every $x$ is in only finitely many $E_n$, and so $d_n(x) \ge r_n$ for all large $n$. This gives $\liminf \frac{d_n}{n} \ge (1 - \delta) \frac{\log 10}{\eta}$ for almost every $x$. Take $\delta = \frac12, \frac13, \frac14, \dots$
:::

For $\pi$ the first $1000$ decimals fix $968$ digits (@fig:gkm-lochs).

::: figure fig:gkm-lochs {fig=n16-gkm-lochs width=0.75}
The difference $d_n - 0.9703 \, n$ for $\pi$ against the number $n$ of known decimals. The curve falls at large digits, since many decimals are needed to fix them. The thick black part is the fall at $a_{431} = 20776$.
:::

::: check chk:gkm-statistics
1. Which share of the digits of almost every $x$ is at most $2$?
2. About how many decimals of a random $x$ do you need for $1000$ digits of the continued fraction?
:::
