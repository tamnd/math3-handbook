---
title: The classical region for zeta
---

## The angle inequality

In Section 3.3 the line $\sigma = 1$ was cleared with
$$ 3 + 4 \cos\theta + \cos 2\theta = 2 (1 + \cos\theta)^2 \ge 0 . $$ {#eq:anzr-angle}
For $\sigma > 1$ we have $-\operatorname{Re} \frac{\zeta'}{\zeta}(\sigma + it) = \sum_n \Lambda(n) n^{-\sigma} \cos(t \log n)$. So @eq:anzr-angle with $\theta = t \log n$ gives, for all real $t$,
$$ -3 \, \frac{\zeta'}{\zeta}(\sigma) - 4 \operatorname{Re} \frac{\zeta'}{\zeta}(\sigma + it) - \operatorname{Re} \frac{\zeta'}{\zeta}(\sigma + 2it) \ge 0 . $$ {#eq:anzr-three-four-one}

::: figure fig:anzr-trigonometric {fig=t3-anzr-trigonometric width=0.8}
The sum $3 + 4\cos\theta + \cos 2\theta$ (solid) and its parts $3$ (dotted), $4\cos\theta$ (dashed) and $\cos 2\theta$ (dash-dotted). The sum is $0$ only at $\theta = \pi$. A zero of $\zeta$ needs $\cos(\gamma \log p)$ near $-1$ for most primes, and then $\cos(2\gamma \log p)$ is near $1$.
:::

Let $\sigma = 1 + \delta$, and let $\beta + i\gamma$ be a zero. The pole at $1$ gives about $\frac3\delta$ in the first term. The zero gives about $-\frac{4}{\delta + 1 - \beta}$ in the second one. If $1 - \beta$ is much smaller than $\delta$, the sum is about $-\frac1\delta$. This is large and negative, and the rest of the formula must pay for it. The rest is of size $\log|\gamma|$. So $\delta$ cannot be smaller than a constant over $\log|\gamma|$, and neither can $1 - \beta$.

## Two bounds for zeta

To get a number for the constant, we need two estimates with numbers. The first one says that near $1$ the pole gives an upper bound:
$$ - \frac{\zeta'}{\zeta}(\sigma) < \frac{1}{\sigma - 1} \qquad (1 < \sigma \le 2) . $$ {#eq:anzr-pole}
The function $x^{-\sigma}$ is convex. So its integral over $[n, n + 1]$ is at most the mean of its values at the two ends, and the sum over $n \ge 1$ gives $\zeta(\sigma) \ge \frac{1}{\sigma - 1} + \frac12$. The function $x^{-\sigma} \log x$ first rises and then falls, with the largest value $\frac{1}{e\sigma}$. So its sum over $n$ is at most its integral plus this value, and $-\zeta'(\sigma) \le \frac{1}{(\sigma - 1)^2} + \frac{1}{e\sigma}$. Since $\frac{1}{e\sigma} < \frac12 \le \frac{1}{2(\sigma - 1)}$, this is less than $\frac{1}{\sigma - 1} \zeta(\sigma)$.

The second one is a bound for the size of $\zeta(s)$ in the discs of @eq:anzr-center:
$$ |\zeta(s)| \le 2.4 \, |t|^{7/16} \qquad \big( \tfrac{9}{16} \le \sigma \le \tfrac{25}{16} , \ |t| \ge 13 \big) . $$ {#eq:anzr-zeta-size}
Let $t > 0$, and take $K = 0$ and the least integer $N \ge t$ in @eq:anzf-zeta-em. The sum over $n < N$ is at most $1 + \int_1^t x^{-9/16} dx = \frac{16}{7} t^{7/16} - \frac97$. The next two terms are at most $\frac{(t + 1)^{7/16}}{t} + \frac12 t^{-9/16}$, which is less than $\frac97$. By @eq:anzf-em-bound the remainder is at most
$$ \frac{|s| |s + 1|}{12 (\sigma + 1)} N^{-\sigma - 1} \le \frac{(t + 3)^2}{18.75} \, t^{-25/16} \le \frac{(16/13)^2}{18.75} \, t^{7/16} < 0.081 \, t^{7/16} . $$
Together this is less than $2.37 \, t^{7/16}$.

For $\sigma > 1$ we also need $\big| \frac{1}{\zeta(s)} \big| = \big| \sum_n \mu(n) n^{-s} \big| \le \zeta(\sigma)$. At $\sigma = \frac{17}{16}$ this is at most $1 + \frac{1}{\sigma - 1} = 17$.

## The theorem

A **zero-free region** of $\zeta(s)$ is a set of the form $\sigma \ge 1 - \eta(t)$, with a positive function $\eta$, that contains no zero of $\zeta(s)$. The next one is the classical region of de la Vallée Poussin.

::: theorem thm:anzr-zeta (Classical zero-free region)
There is a constant $c > 0$ such that $\zeta(s) \neq 0$ for all $s \neq 1$ with
$$ \sigma \ge 1 - \frac{c}{\log(|t| + 2)} . $$ {#eq:anzr-zeta}
One can take $c = \frac{1}{4100}$.
:::

::: proof
*Low zeros.* The region lies in $\sigma > 0$, and $\zeta$ has no zero with $\sigma \ge 1$. So we need only the nontrivial zeros. They have $|\gamma| > 14$ by @prop:anzf-no-low-zero. So the pole at $1$ never comes near our discs. Since $\zeta(\bar s) = \overline{\zeta(s)}$, let $\rho = \beta + i\gamma$ be a zero with $\gamma > 14$. We may assume $\beta \ge \frac{13}{16}$, since otherwise there is nothing to prove.

*The local formula.* Use @lem:anzr-local with $R = \frac12$ and the center $s_0 = \frac{17}{16} + i\gamma$. In the large disc the heights are between $13$ and $\gamma + \frac12$. By @eq:anzr-zeta-size and $\frac{1}{|\zeta(s_0)|} \le 17$ we can take
$$ M_1 = \log 40.8 + \tfrac{7}{16} \log\big( \gamma + \tfrac12 \big) . $$
The zero $\rho$ is within $\frac14$ of $s_0$. Let $\sigma = 1 + \delta$ with $0 < \delta \le \frac{3}{16}$. Keep the zero $\rho$ in @eq:anzr-one-sided and drop the others. For the center $\frac{17}{16} + 2i\gamma$ drop all zeros:
$$ -\operatorname{Re} \frac{\zeta'}{\zeta}(\sigma + i\gamma) \le 32 M_1 - \frac{1}{\sigma - \beta} , \qquad -\operatorname{Re} \frac{\zeta'}{\zeta}(\sigma + 2i\gamma) \le 32 M_2 , $$
with $M_2 = \log 40.8 + \frac{7}{16} \log(2\gamma + \frac12)$.

*Put them together.* With @eq:anzr-three-four-one at $t = \gamma$ and with @eq:anzr-pole we get
$$ \frac{4}{\delta + 1 - \beta} < \frac3\delta + 32 (4 M_1 + M_2) . $$ {#eq:anzr-main-inequality}
Let $U = \log(\gamma + 2)$. Then $\log(2\gamma + \frac12) \le U + \log 2$, and
$$ 4 M_1 + M_2 \le 5 \log 40.8 + \tfrac{7}{16} \log 2 + \tfrac{35}{16} U < 18.85 + 2.1875 \, U < 9U , $$
because $U > \log 16$ and $6.8125 \cdot \log 16 = 18.88\ldots$ So the last term in @eq:anzr-main-inequality is less than $288 U$.

*Choose $\delta$.* Put $\delta = \frac{u}{288 U}$ with a number $u$ between $0$ and $1$. Then $\frac{4}{\delta + 1 - \beta} < \frac{3 + u}{\delta}$, so
$$ 1 - \beta > \delta \Big( \frac{4}{3 + u} - 1 \Big) = \frac{u (1 - u)}{3 + u} \cdot \frac{1}{288 U} . $$ {#eq:anzr-choice}
The first factor is largest at $u = \sqrt{12} - 3 = 0.4641\ldots$, where it is $(2 - \sqrt3)^2 = 0.07179\ldots$ So $1 - \beta > \frac{1}{4012 \, U} > \frac{1}{4100 \, U}$, and $\delta < \frac{3}{16}$ as we need.
:::

::: example ex:anzr-constant (Where the constant comes from)
Three numbers give $4100$. The factor $32$ is $\frac{16}{R}$. The $9$ is the bound for $\frac{4M_1 + M_2}{U}$, which is $8.905$ at $\gamma = 14$ and falls to $\frac{35}{16}$ as $\gamma \to \infty$. The third is $(2 - \sqrt3)^{-2} = 13.93$. For very large heights the product is $32 \cdot \frac{35}{16} \cdot 13.93 = 975$. So the same proof gives $c = \frac{1}{1000}$ if we leave out a bounded set of heights.
:::

In general, a trigonometric sum $a_0 + a_1 \cos\theta + \dots$ that is never negative leads to the factor $\frac{u (a_1 - a_0 - u)}{a_0 + u}$ in @eq:anzr-choice. Its maximum is found in the program by one line:

```go file=examples/T3/regions/regions.go region=gain
d := math.Sqrt(a1) - math.Sqrt(a0)
return d * d, math.Sqrt(a0) * d
```

The sum of the other coefficients multiplies the error. Which polynomial is best is an old question, and @exr:anzr-polynomials compares two of them. The condition $a_1 > a_0$ is needed (@exr:anzr-coefficients).

## Better constants

The best known methods add more ideas and use computed zeros. Kadiri proved in 2005 that $\zeta(s)$ has no zero with
$$ \sigma \ge 1 - \frac{1}{5.69693 \, \log|t|} , \qquad |t| \ge 2 $$ {#eq:anzr-kadiri}
[@kadiri2005]. We state this without proof. The table compares the widths.

| $t$ | $10^3$ | $10^6$ | $10^{12}$ |
|---|---|---|---|
| $\frac{1}{5.69693 \log t}$ | $0.0254$ | $0.0127$ | $0.00635$ |
| $\frac{1}{4100 \log(t + 2)}$ | $0.0000353$ | $0.0000177$ | $0.00000883$ |

The two constants differ by a factor of $720$, but the shape is the same: when $t$ is squared, the width is halved. For a proof that some $c$ exists, the value does not matter. For a theorem with numbers about primes below $10^{20}$ it does.

::: check chk:anzr-classical
1. Why does the proof use the height $2\gamma$ at all?
2. Put $3$ in place of $4$ in @eq:anzr-main-inequality. What does the inequality say then?
3. Suppose that $|\zeta(s)| \le e^{\sqrt{\log|t|}}$ were known for $\sigma \ge \frac{9}{16}$ and large $|t|$. Which width would the proof give?
:::
