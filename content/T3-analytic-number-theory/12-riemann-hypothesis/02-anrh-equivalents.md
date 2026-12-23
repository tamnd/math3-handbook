---
title: Equivalent forms
---

Add $+1$ for each squarefree $n \le x$ with an even number of prime factors and $-1$ for each one with an odd number. The sum is the [[mertens-function|Mertens function]] $M(x) = \sum_{n \le x} \mu(n)$ of @def:anpt-mertens-function. For $x = 10$ the terms are $1, -1, -1, 0, -1, 1, -1, 0, 0, 1$, and $M(10) = -1$.

| $x$ | $M(x)$ | largest $\lvert M(n) \rvert$ for $n \le x$ | $\sqrt x$ |
| --- | --- | --- | --- |
| $10^2$ | 1 | 4 | 10 |
| $10^3$ | 2 | 12 | 31.6 |
| $10^4$ | $-23$ | 43 | 100 |
| $10^5$ | $-48$ | 132 | 316.2 |
| $10^6$ | 212 | 368 | 1000 |

The largest value 368 occurs at $n = 926265$. In @fig:anrh-mertens the quotient $\frac{M(x)}{\sqrt x}$ stays well between $-1$ and $1$. In this section we show that the Riemann hypothesis is a statement about the size of $M(x)$.

::: figure fig:anrh-mertens {fig=t3-anrh-mertens width=0.95}
The quotient $\frac{M(x)}{\sqrt x}$ for $1 \le x \le 10^6$ on a logarithmic axis. The dashed lines are at $1$ and $-1$.
:::

## The logarithm of zeta under the hypothesis

One direction needs a bound for $\frac1\zeta$ to the right of the critical line. We first bound $\log \zeta(s)$. The tool is a convexity theorem for three circles.

::: lemma lem:anrh-three-circles (Hadamard's three circles theorem)
Let $0 < r_1 < r_2 < r_3$, and let $f$ be holomorphic on an open set that contains the disc $|z - a| \le r_3$. Let $M_j$ be the maximum of $|f|$ on the circle $|z - a| = r_j$. Then
$$ M_2 \le M_1^{1 - \lambda} M_3^\lambda , \qquad \lambda = \frac{\log(r_2 / r_1)}{\log(r_3 / r_1)} . $$ {#eq:anrh-three-circles}
:::

::: proof
We may suppose that $a = 0$ and that $f$ is not the zero function. Then $M_1, M_3 > 0$ by @thm:cif-identity. Let $p$ and $q > 0$ be integers. The function $z^p f(z)^q$ is holomorphic on the annulus $r_1 \le |z| \le r_3$, and it takes its largest modulus on the boundary (@cor:cif-maximum-boundary). On the circle $|z| = r_j$ the largest modulus is $r_j^p M_j^q$. We take the $q$th root and write $\alpha = \frac pq$:
$$ r_2^\alpha M_2 \le \max( r_1^\alpha M_1 , \, r_3^\alpha M_3 ) . $$
Both sides are continuous in $\alpha$, so this holds for every real $\alpha$. Choose $\alpha$ with $r_1^\alpha M_1 = r_3^\alpha M_3$. Then $\big( \frac{r_3}{r_1} \big)^\alpha = \frac{M_1}{M_3}$, and
$$ M_2 \le M_1 \Big( \frac{r_2}{r_1} \Big)^{-\alpha} = M_1 \Big( \frac{r_3}{r_1} \Big)^{-\alpha \lambda} = M_1 \Big( \frac{M_3}{M_1} \Big)^\lambda . $$
:::

Assume the Riemann hypothesis. Then $\zeta$ has no zero and no pole for $\sigma > \frac12$, $t > 0$. This set is simply connected, so $\log \zeta(s)$ has a holomorphic branch there (@cor:cint-log-simply-connected). We take the branch that is given by @eq:ands-log-zeta for $\sigma > 1$.

::: lemma lem:anrh-log-zeta (The logarithm of zeta under the hypothesis)
Assume the Riemann hypothesis, and let $0 < \delta \le \frac14$. There are constants $C_\delta$ and $t_\delta$ such that for $\sigma \ge \frac12 + 2\delta$ and $t \ge t_\delta$
$$ |\log \zeta(\sigma + it)| \le C_\delta (\log t)^{1 - \delta} . $$ {#eq:anrh-log-zeta}
Hence for each $\varepsilon > 0$ and $\sigma_0 > \frac12$ both $\zeta(s)$ and $\frac{1}{\zeta(s)}$ are $O_{\varepsilon, \sigma_0}(|t|^\varepsilon)$ for $\sigma \ge \sigma_0$ and $|t| \ge 1$.
:::

::: proof
*Step 1: the bound $O(\log t)$.* Let $t \ge 4$. On the disc with the centre $2 + it$ and the radius $R = \frac32 - \frac\delta2$ the function $\log \zeta$ is holomorphic. Its real part $\log |\zeta|$ is at most $A \log t$ there by @cor:anzf-polynomial-growth, with an absolute $A$. At the centre $|\log \zeta(2 + it)| \le \log \zeta(2) < \frac12$. Now use @lem:anzr-borel-caratheodory with $r = \frac32 - \delta$. Since $R - r = \frac\delta2$, there is an absolute constant $C$ with
$$ |\log \zeta(\sigma + it)| \le \frac C\delta \log t \qquad \big( \sigma \ge \tfrac12 + \delta , \ t \ge 4 \big) . $$ {#eq:anrh-log-zeta-first}
For $\sigma > 2$ the left side is less than $\frac12$.

*Step 2: three circles.* For $\sigma \ge 1 + \delta$ we have $|\log \zeta(s)| \le \log \zeta(1 + \delta)$, a constant. Let $\frac12 + 2\delta \le \sigma < 1 + \delta$. Take a real number $\sigma_1 > 2$ and circles around $\sigma_1 + it$ with the radii
$$ r_1 = \sigma_1 - 1 - \delta , \qquad r_2 = \sigma_1 - \sigma , \qquad r_3 = \sigma_1 - \tfrac12 - \delta . $$
On the first circle the real parts are at least $1 + \delta$, so $M_1 \le \log \zeta(1 + \delta)$. On the third one they are at least $\frac12 + \delta$. If $t \ge 4 + \sigma_1$, the heights are between $4$ and $2t$, and $M_3 \le \frac C\delta \log 2t$ by @eq:anrh-log-zeta-first. The point $\sigma + it$ lies on the second circle.

*Step 3: the centre goes to the right.* For $\sigma_1 \to \infty$ the exponent $\lambda$ of @lem:anrh-three-circles satisfies
$$ \lambda = \frac{\log\big( 1 + \frac{1 + \delta - \sigma}{r_1} \big)}{\log\big( 1 + \frac{1}{2 r_1} \big)} \to 2 (1 + \delta - \sigma) \le 1 - 2\delta . $$
The exponent decreases in $\sigma$. So we can fix $\sigma_1$, depending only on $\delta$, such that $\lambda \le 1 - \delta$ for all $\sigma$ in our range. With $M_1$ bounded this gives $M_2 \le C_\delta (\log t)^{1 - \delta}$.

*Step 4: zeta and its inverse.* Take $\delta \le \frac12 (\sigma_0 - \frac12)$. Since $(\log t)^{1 - \delta} \le \frac{\varepsilon}{C_\delta} \log t$ for large $t$, both $\log |\zeta|$ and $-\log |\zeta|$ are at most $\varepsilon \log t$. In a bounded range $1 \le t \le t'$ both functions are continuous for $\sigma_0 \le \sigma \le 2$ and bounded for $\sigma \ge 2$. For $t < 0$ use $\zeta(\bar s) = \overline{\zeta(s)}$.
:::

The power of $\log t$ must be below 1. The bound of Step 1 gives only some fixed power of $t$ for $\frac1\zeta$.

## The Möbius function

::: theorem thm:anrh-mobius (Littlewood)
The Riemann hypothesis holds if and only if for every $\varepsilon > 0$
$$ M(x) = O_\varepsilon( x^{1/2 + \varepsilon} ) \qquad (x \ge 1) . $$ {#eq:anrh-mobius}
:::

::: proof
*From the bound to the hypothesis.* Suppose that @eq:anrh-mobius holds, and let $\sigma > \frac12$. By @thm:ands-partial-summation
$$ \sum_{n \le x} \frac{\mu(n)}{n^s} = \frac{M(x)}{x^s} + s \int_1^x \frac{M(u)}{u^{s + 1}} \, du . $$
With $\varepsilon < \sigma - \frac12$ the first term tends to $0$ and the integral converges. So $F(s) = \sum \mu(n) n^{-s}$ converges for $\sigma > \frac12$, and it is holomorphic there (@thm:ands-convergence). For $\sigma > 1$ we have $F(s) \zeta(s) = 1$ by @eq:ands-mu-lambda. By @thm:cif-identity this holds for all $s \neq 1$ with $\sigma > \frac12$. So $\zeta$ has no zero with $\sigma > \frac12$. By the symmetry $\rho \mapsto 1 - \rho$ (@prop:anzf-zeros) it has no zero with $0 < \sigma < \frac12$ either.

*From the hypothesis to the bound.* Let $0 < \varepsilon \le \frac14$. We may suppose that $x > 2$ is half an odd integer, because $M(x)$ depends only on $\lfloor x \rfloor$. Take $b = 1 + \frac{1}{\log x}$ and $T = x$ in Perron's formula @eq:anxf-perron-clean for the numbers $\mu(n)$. The first error term is at most $\frac{x^b}{x} \zeta(b) = O(\log x)$. The second one is at most $\sum \frac{1}{|x - n|} = O(\log x)$ with a sum over $\frac x2 < n < 2x$. So
$$ M(x) = \frac{1}{2\pi i} \int_{b - ix}^{b + ix} \frac{x^s}{s \, \zeta(s)} \, ds + O(\log x) . $$
Under the hypothesis $\frac{1}{s \, \zeta(s)}$ is holomorphic for $\sigma > \frac12$. At $s = 1$ it has a removable singularity, since $\frac1\zeta$ has a zero there. Move the path to $\sigma = \frac12 + \varepsilon$. By @lem:anrh-log-zeta we have $\frac{1}{\zeta(s)} = O_\varepsilon(|t|^\varepsilon)$ for $|t| \ge 1$, and $\frac1\zeta$ is bounded for $|t| \le 1$, $\frac12 + \varepsilon \le \sigma \le 3$. The horizontal sides give $O_\varepsilon(x^b \cdot x^{\varepsilon - 1}) = O_\varepsilon(x^\varepsilon)$. The new vertical side gives
$$ O_\varepsilon\Big( x^{1/2 + \varepsilon} \Big( 1 + \int_1^x t^{\varepsilon - 1} \, dt \Big) \Big) = O_\varepsilon( x^{1/2 + 2\varepsilon} ) . $$
This is @eq:anrh-mobius with $2\varepsilon$ in place of $\varepsilon$.
:::

No table of $M(x)$ can decide the question. A zero with $\beta_\rho = 0.6$ and a large height would add a wave of the size $x^{0.6}$ with a small factor, and we would see it only for huge $x$.

## Primes and the least common multiple

::: corollary cor:anrh-equivalents (Four equivalent statements)
The following statements are equivalent.

1. The Riemann hypothesis.
2. $\psi(x) = x + O(\sqrt x \log^2 x)$ for $x \ge 2$.
3. $\pi(x) = \operatorname{li}(x) + O(\sqrt x \log x)$ for $x \ge 2$.
4. $\log \operatorname{lcm}(1, 2, \dots, n) = n + O(\sqrt n \log^2 n)$ for integers $n \ge 2$.

In parts 2, 3 and 4 one may replace the error term by $O_\varepsilon(x^{1/2 + \varepsilon})$ for every $\varepsilon > 0$, with $n$ for $x$ in part 4.
:::

::: proof
@thm:anxf-rh-error says that 1, 2 and the weak form of 2 are equivalent, and that they imply 3. Now suppose that $\pi(x) = \operatorname{li}(x) + E(x)$ with $E(x) = O_\varepsilon(x^{1/2 + \varepsilon})$ for every $\varepsilon > 0$. Partial summation and integration by parts give
$$ \theta(x) = \pi(x) \log x - \int_2^x \frac{\pi(u)}{u} \, du , \qquad x - 2 = \operatorname{li}(x) \log x - \int_2^x \frac{\operatorname{li}(u)}{u} \, du . $$
We subtract. Then $\theta(x) - x + 2 = E(x) \log x - \int_2^x \frac{E(u)}{u} \, du = O_\varepsilon(x^{1/2 + 2\varepsilon})$. By @eq:anpt-psi-theta $\psi(x) - \theta(x) = O(\sqrt x)$. This is the weak form of 2. Part 4 is a form of part 2, by the formula $\psi(n) = \log \operatorname{lcm}(1, \dots, n)$ of @exr:cheb-lcm. We leave it to @exr:anrh-lcm.
:::

## Two inequalities for the sum of divisors

Let $\sigma(n)$ be the sum of the divisors of $n$, and let $H_n = \sum_{k \le n} \frac1k$. In 1984 Robin proved that the Riemann hypothesis holds if and only if
$$ \sigma(n) < e^\gamma \, n \log\log n \qquad \text{for all } n > 5040 $$ {#eq:anrh-robin}
[@robin1984]. We state this without proof. The inequality is strict, and the range matters. Up to $10^6$ it fails for 26 numbers $n \ge 3$. The first ones are 3, 4, 5, 6, 8, 9 and 10, and the last ones are 2520 and 5040.

::: example ex:anrh-robin (The last exception)
We have $5040 = 2^4 \cdot 3^2 \cdot 5 \cdot 7$, so $\sigma(5040) = 31 \cdot 13 \cdot 6 \cdot 8 = 19344$. The right side of @eq:anrh-robin is 19237.1, a little less. The quotient of the two sides is 1.00556. For $n = 10080$ it is 0.98582, and the inequality holds.
:::

Lagarias found a form without exceptions in 2002. The Riemann hypothesis holds if and only if
$$ \sigma(n) \le H_n + e^{H_n} \log H_n \qquad \text{for all } n \ge 1 , $$ {#eq:anrh-lagarias}
and then equality holds only for $n = 1$ [@lagarias2002]. Our program finds no exception up to $10^6$. A single counterexample to one of these inequalities would disprove the Riemann hypothesis.

## A conjecture that was too strong

Mertens conjectured that $|M(x)| < \sqrt x$ for all $x > 1$. By @thm:anrh-mobius this would imply the Riemann hypothesis. But it is false. In 1985 Odlyzko and te Riele proved that
$$ \limsup_{x \to \infty} \frac{M(x)}{\sqrt x} > 1.06 , \qquad \liminf_{x \to \infty} \frac{M(x)}{\sqrt x} < -1.009 $$ {#eq:anrh-mertens-false}
[@odlyzkoteriele1985]. Their proof gives no explicit $x$ with $|M(x)| \ge \sqrt x$. For $1000 \le n \le 10^6$ the largest quotient $\frac{|M(n)|}{\sqrt n}$ is only 0.4722. So a table is weak evidence for a statement about all $x$.

::: check chk:anrh-equivalents
1. Why does $M(x) = O(\sqrt x)$ imply that all zeros on the line are simple? Look at $\frac{1}{s \, \zeta(s)} = \int_1^\infty M(x) x^{-s - 1} dx$ near a zero.
2. In the proof of @thm:anrh-mobius, which step fails if we use only the bound of Step 1 of @lem:anrh-log-zeta?
3. Compute $\sigma(12)$, and test @eq:anrh-robin and @eq:anrh-lagarias for $n = 12$.
:::
