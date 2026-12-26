---
title: Solutions
---

## Check yourself

::: answer chk:anzf-opening
1. The factor is $X(-3) = 2 (2\pi)^{-4} \sin(-\frac{3\pi}{2}) \, \Gamma(4) = \frac{12}{16\pi^4}$, because $\sin(-\frac{3\pi}{2}) = 1$. So $\zeta(-3) = \frac{3}{4\pi^4} \cdot \frac{\pi^4}{90} = \frac{1}{120}$.
2. The conjugate $0.7 - 100i$, and the reflections $0.3 - 100i$ and $0.3 + 100i$.
3. For $s = \frac12 + it$ the point $1 - s = \frac12 - it$ is on the same line, and $\zeta(1 - s) = \overline{\zeta(s)}$. So the equation says only that $|X(s)| = 1$.
:::

::: answer chk:anzf-poisson
1. $\theta(\frac19) = \sqrt9 \, \theta(9) = 3 (1 + 2e^{-9\pi} + \cdots) = 3.0000$, since $e^{-9\pi} < 10^{-12}$.
2. The function $g(x) = f(cx)$ also satisfies the hypotheses, with another constant, and $\hat g(n) = \frac1c \hat f(\frac nc)$. So $\sum_n f(cn) = \frac1c \sum_n \hat f(\frac nc)$.
3. Both sides are $0$. In each sum the terms for $n$ and $-n$ cancel, and the term for $n = 0$ is $0$.
:::

::: answer chk:anzf-euler-maclaurin
1. The value is $1 + \frac{2^{-2}}{2} + \frac{2^{-3}}{2} + \frac{3}{12} \cdot 2^{-4} = 1 + 0.125 + 0.0625 + 0.015625 = 1.203125$. The bound is $|T_2| = \frac{1}{720} \cdot 3 \cdot 4 \cdot 5 \cdot 2^{-6} = 0.0013$. The true value is $1.2020569\ldots$, so the error is $0.0011$.
2. $\gamma = \frac12 + \int_1^\infty \frac{\{x\} - \{x\}^2}{x^3} \, dx$.
3. $m = 4$, since the fourth derivative of $f$ is $0$. Then the formula is exact.
:::

::: answer chk:anzf-stirling
1. By @eq:anzf-gamma-size the size is about $\sqrt{2\pi} \cdot 100^{5/2} \, e^{-50\pi}$. Its logarithm to the base $10$ is $0.399 + 5 - 68.219 = -62.82$. So the size is $1.5 \cdot 10^{-63}$, and $62$ zeros follow the decimal point.
2. The point is on the negative real axis, where $\arg z = \pi$ and $\delta$ would be $0$. The theorem does not include this ray.
3. On all lines with $\sigma > \frac12$, because the exponent $\frac12 - \sigma$ is negative there.
:::

::: answer chk:anzf-growth
1. $\zeta(\frac34 + it) = O_\varepsilon(|t|^{1/8 + \varepsilon})$.
2. At most $5$. The growth hypothesis holds with $c = 1 < \pi$, because $|t| \le e^{|t|}$.
3. There is a pole at $s = 1$ in this strip, so $\zeta$ is not holomorphic there. Also, $\zeta$ is not bounded on the edge $\sigma = -1$.
:::

::: answer chk:anzf-product
1. From $\xi(s) = \xi(1 - s)$ we get $\frac{\xi'}{\xi}(\frac12) = -\frac{\xi'}{\xi}(\frac12)$, and $\xi(\frac12) > 0$. So the value is $0$.
2. At $s = -2m$ the left side has a pole with residue $1$. On the right this pole comes from $-\frac12 \frac{\Gamma'}{\Gamma}(\frac s2 + 1)$. The sum over $\rho$ has no term for it.
3. For $0 < t < \gamma_\rho$ each missing factor $\frac{\gamma_\rho^2 - t^2}{\gamma_\rho^2 + 1/4}$ is between $0$ and $1$. Without these factors the product is too large.
:::

::: answer chk:anzf-mean-square
1. $\zeta(4) = \frac{\pi^4}{90} = 1.0823\ldots$
2. @lem:anzf-approximation needs $|t| \le 2x$, and with $x = T$ this is $|t| \le 2T$.
3. $a_n = \mu(n)$, since $\frac{1}{\zeta(s)} = \sum \mu(n) n^{-s}$ for $\sigma > 1$. The mean is $\sum \mu(n)^2 n^{-4} = \frac{\zeta(4)}{\zeta(8)}$.
:::

::: answer chk:anzf-values
1. This zero is below $14.2$, so its pair adds at least $\frac{1}{1/4 + 14.2^2} = 0.00494$. For all other zeros less than $0.0231 - 0.0049 = 0.0182$ is left. So $\frac{2}{1 + \gamma_\rho^2} < 0.0182$, and $|\gamma_\rho| > 10.4$.
2. We know only a few zeros. If the unknown terms could be negative, a large term of a low zero could be balanced by them.
3. Positive on $(1, \infty)$, negative on $(0, 1)$ by @eq:anzf-negative, and negative on $(-2, 0)$. There is no zero in $(-2, 0]$, and $\zeta(0) = -\frac12$.
:::

::: answer chk:anzf-computing
1. For example $K = 15$ and $N = 1100$, a little more than $\frac{|t|}{2}$. The bound in step 4 then says whether this is enough.
2. No. Two zeros of odd order, or one of even order, give no change of sign between the points of the grid. The function $Z$ also shows nothing about zeros off the critical line.
3. $m = \lfloor \sqrt{1000/2\pi} \rfloor = \lfloor 12.6 \rfloor = 12$.
:::

## Exercises

::: solution exr:anzf-zeta-half
1. Let $T = a_0 - a_1 + a_2 - \cdots$. The series for $\Delta a_j$ is $T - (a_1 - a_2 + a_3 - \cdots) = T - (a_0 - T) = 2T - a_0$. So $T = \frac12 a_0 + \frac12 (\Delta a_0 - \Delta a_1 + \cdots)$.
2. Four uses give
$$ T = \tfrac12 a_0 + \tfrac14 \Delta a_0 + \tfrac18 \Delta^2 a_0 + \tfrac1{16} \Delta^3 a_0 + \tfrac1{16} \big( \Delta^4 a_0 - \Delta^4 a_1 + \cdots \big) . $$
The last bracket is between $0$ and $\Delta^4 a_0$, because its terms decrease to $0$ and have alternating signs. From $a_0, \dots, a_4$, that is $n = 10, \dots, 14$, we find $a_0 = 0.31622777$, $\Delta a_0 = 0.01471642$, $\Delta^2 a_0 = 0.00188021$, $\Delta^3 a_0 = 0.00036904$ and $\Delta^4 a_0 = 0.00009404$. So $T$ is between $0.16205108$ and $0.16205696$. The terms with $n \le 9$ add to $0.76695321$, and the term for $n = 10$ has the sign $-$. So $S = 0.76695321 - T$ is between $0.604896$ and $0.604903$.
3. $\zeta(\frac12) = -\frac{S}{\sqrt2 - 1} = -(1 + \sqrt2) S$. This is between $-1.460365$ and $-1.460347$. So $\zeta(\frac12) = -1.46036$ with an error below $2 \cdot 10^{-5}$. The true value is $-1.4603545\ldots$
:::

::: solution exr:anzf-factor-line
At $s = \frac12 + it$ the two arguments in @eq:anzf-factor-symmetric are $\frac{1 - s}{2} = \frac14 - \frac{it}{2}$ and $\frac s2 = \frac14 + \frac{it}{2}$. They are conjugate, so their gamma values are conjugate and have the same absolute value. The factor $\pi^{s - 1/2} = \pi^{it}$ has the absolute value $1$. So $|X(\frac12 + it)| = 1$.
:::

::: solution exr:anzf-minus-one-line
By @eq:anzf-factor, $|\zeta(-1 + it)| = |X(-1 + it)| \, |\zeta(2 - it)|$. By @prop:anzf-factor-size the first factor divided by $t^{3/2}$ tends to $(2\pi)^{-3/2} = 0.0635$. The start of Section 2.1 shows $\frac{\zeta(4)}{\zeta(2)} \le |\zeta(2 - it)| \le \zeta(2)$. So we can take
$$ c = \frac{1}{(2\pi)^{3/2}} \cdot \frac{\zeta(4)}{\zeta(2)} = 0.0417\ldots , \qquad C = \frac{\zeta(2)}{(2\pi)^{3/2}} = 0.1044\ldots $$
:::

::: solution exr:anzf-negative-odd
The product $s (s + 1) \cdots (s + 2k + 1)$ in @eq:anzf-em-remainder contains the factor $s + 2k - 1$, which is $0$ at $s = 1 - 2k$. The integral converges, since $\sigma = 1 - 2k > -2k - 1$. So $R_k = 0$. With $N = 1$ the first sum is empty. In $T_j$ the product $s (s + 1) \cdots (s + 2j - 2)$ has $2j - 1$ factors, from $-(2k - 1)$ up to $-(2k - 2j + 1)$. So for $1 \le j \le k$
$$ T_j = - \frac{B_{2j}}{(2j)!} \cdot \frac{(2k - 1)!}{(2k - 2j)!} = - \frac{1}{2k} \binom{2k}{2j} B_{2j} . $$
The first two terms are $\frac{1}{s - 1} = -\frac{1}{2k} B_0$ and $\frac12 = -\frac{1}{2k} \binom{2k}{1} B_1$. The other odd Bernoulli numbers are $0$. So
$$ \zeta(1 - 2k) = - \frac{1}{2k} \sum_{i = 0}^{2k} \binom{2k}{i} B_i = - \frac{B_{2k}}{2k} , $$
because the sum is $B_{2k}(1) = B_{2k}$. This is @prop:gz-zeta-bernoulli for even $n = 2k$.
:::

::: solution exr:anzf-trivial-zeros
A zero of $\zeta$ of order $m$ is a simple pole of $\frac{\zeta'}{\zeta}$ with residue $m$, and a pole of $\zeta$ of order $m$ gives the residue $-m$. So we look for the poles on the right side of @eq:anzf-log-derivative.

- The term $-\frac{1}{s - 1}$ has the residue $-1$ at $s = 1$. This is the pole of $\zeta$.
- The sum over $\rho$ converges locally uniformly away from the zeros $\rho$, so its poles are the points $\rho$, which are in the critical strip.
- The function $\frac{\Gamma'}{\Gamma}(z)$ has simple poles at $z = 0, -1, -2, \dots$ with residue $-1$, since $\Gamma$ has simple poles there and no zeros. For $z = \frac s2 + 1 = 1 - m$ we get $s = -2m$ with $m \ge 1$. Near this point $z + m - 1 = \frac{s + 2m}{2}$. So $-\frac12 \frac{\Gamma'}{\Gamma}(\frac s2 + 1)$ behaves like $\frac12 \cdot \frac{2}{s + 2m}$ and has the residue $1$.

So the zeros outside the strip are $-2, -4, -6, \dots$, and each has the order $1$. At $s = 0$ there is no pole, because $\Gamma$ has no pole at $1$.
:::

::: solution exr:anzf-theta-half
1. Use @eq:anzf-theta-shift with $a = \frac12$ and $\frac1t$ in place of $t$. Since $e(\frac n2) = (-1)^n$,
$$ \theta_2\big( \tfrac1t \big) = \sqrt t \sum_{n \in \mathbb{Z}} (-1)^n e^{-\pi n^2 t} . $$
2. $\theta(\frac t4) = \sum_n e^{-\pi (n/2)^2 t}$. The even numbers $n = 2m$ give $\theta(t)$, and the odd numbers $n = 2m + 1$ give $\sum_m e^{-\pi (m + 1/2)^2 t} = \theta_2(t)$.
3. By the first part, $\sqrt t \, \theta_2(t) = \sum_n (-1)^n e^{-\pi n^2/t}$. For $t \to 0$ all terms with $n \neq 0$ tend to $0$, and for $t \le 1$ their sum is at most $2 \sum_{n \ge 1} e^{-\pi n/t}$, which tends to $0$. So the limit is $1$.
:::

::: solution exr:anzf-pl-strip
1. $\exp(\pi i s) = e^{-\pi t} (\cos \pi\sigma + i \sin \pi\sigma)$. The real part of $-i$ times this number is $e^{-\pi t} \sin \pi\sigma$. So $|f(\sigma + it)| = \exp(e^{-\pi t} \sin \pi\sigma)$.
2. On the lines $\sigma = k$ and $\sigma = k + 1$ the sine is $0$, so $|f| = 1$ there for each $k$. For even $k$ the sine is positive between them, and $|f| \to \infty$ as $t \to -\infty$. For odd $k$ it is negative, and $|f| < 1$ inside. So the answer is: exactly the even $k$.
3. The growth hypothesis. On the middle line of such a strip $\log|f| = e^{\pi|t|}$ for $t < 0$. So @eq:anzf-pl-growth needs $c \ge \pi$, and the theorem needs $c < \frac{\pi}{b - a} = \pi$.
:::

::: solution exr:anzf-no-zero-six
By @eq:anzf-b-sum, $\sum_\rho \operatorname{Re} \frac1\rho = -B < 0.0231$, and all terms are positive. Let $\rho = \beta_\rho + i\gamma_\rho$ be a nontrivial zero with $|\gamma_\rho| \le 6$. There are three cases.

- If $\gamma_\rho = 0$, then $\operatorname{Re} \frac1\rho = \frac{1}{\beta_\rho} > 1$. This is too large.
- If $\gamma_\rho \neq 0$ and $\beta_\rho = \frac12$, then $\rho$ and $\bar\rho$ are two zeros. They add $\frac{1}{1/4 + \gamma_\rho^2} \ge \frac{1}{36.25} > 0.027$. This is too large.
- If $\gamma_\rho \neq 0$ and $\beta_\rho \neq \frac12$, then @prop:anzf-zeros gives four different zeros. As in @prop:anzf-no-low-zero they add at least $\frac{2}{1 + \gamma_\rho^2} \ge \frac{2}{37} > 0.054$. This is too large.

So there is no such zero.
:::

::: solution exr:anzf-b-value
At $s = 0$ the left side of @eq:anzf-log-derivative is $\frac{\zeta'(0)}{\zeta(0)} = \log 2\pi$. On the right, $-\frac{1}{s - 1} = 1$, each term of the sum over $\rho$ is $-\frac1\rho + \frac1\rho = 0$, and $\frac{\Gamma'}{\Gamma}(1) = \Gamma'(1) = -\gamma$. So
$$ \log 2\pi = B + 1 + \tfrac12 \log \pi + \tfrac\gamma2 . $$
Since $\log 2\pi - \frac12 \log \pi = \log 2 + \frac12 \log \pi = \frac12 \log 4\pi$, this gives $B = \frac12 \log 4\pi - 1 - \frac\gamma2$.
:::

::: solution exr:anzf-divergent
Suppose that $\sum_\rho \frac{1}{|\rho|} = M < \infty$. Then $b = \sum_\rho \frac1\rho$ converges absolutely, and @eq:anzf-product becomes $\xi(s) = \frac12 e^{(B + b) s} \prod_\rho (1 - \frac s\rho)$. Since $|1 - \frac s\rho| \le 1 + \frac{|s|}{|\rho|} \le e^{|s|/|\rho|}$, the product is at most $e^{M|s|}$ in absolute value. So $\log \xi(\sigma) \le (|B + b| + M) \sigma$ for $\sigma \ge 2$. But $\frac{\log \xi(\sigma)}{\sigma} \to \infty$ by @lem:anzf-xi-order. This contradiction shows that the sum diverges.
:::

::: solution exr:anzf-unbounded
1. The series gives $S \le \zeta(\sigma)$. For the other direction write $\zeta(s)^k = \sum_n d_k(n) n^{-s}$, where $d_k(n) \ge 1$ counts the ways to write $n$ as an ordered product of $k$ factors. This series converges absolutely for $\sigma > 1$. The mean of $|\zeta(\sigma + it)|^{2k}$ is at most $S^{2k}$, so @prop:anzf-mean-dirichlet gives
$$ \sum_{n = 1}^\infty d_k(n)^2 n^{-2\sigma} \le S^{2k} . $$
Fix $N \ge 2$ and choose $L$ with $2^L \ge N$. Then $\big( \sum_{n \le N} n^{-\sigma} \big)^k = \sum_n c_n n^{-\sigma}$, where $c_n \le d_k(n)$ counts the products with all factors at most $N$. If $c_n \neq 0$, then $n$ has only prime factors $p \le N$, each with an exponent at most $kL$, because $p^e \le N$ gives $e \le L$. So at most $(kL + 1)^N$ numbers $c_n$ are not $0$. By the inequality of Cauchy and Schwarz
$$ \Big( \sum_{n \le N} n^{-\sigma} \Big)^{2k} \le (kL + 1)^N \sum_n d_k(n)^2 n^{-2\sigma} \le (kL + 1)^N S^{2k} . $$
Take the root of order $2k$ and let $k \to \infty$. Since $(kL + 1)^{N/2k} \to 1$, we get $\sum_{n \le N} n^{-\sigma} \le S$. Now let $N \to \infty$. So $\zeta(\sigma) \le S$.
2. Suppose that $|\zeta(\frac12 + it)| \le M_1$ for $t \ge 1$. In the half-strip $\frac12 \le \sigma \le 2$, $t \ge 1$ the function $\zeta$ is holomorphic, and it has polynomial growth by @cor:anzf-polynomial-growth. On $\sigma = 2$ it is at most $\zeta(2)$, and it is bounded on the segment at $t = 1$. So @thm:anzf-phragmen-lindelof gives one constant $M$ with $|\zeta(s)| \le M$ in the half-strip. By the first part $\zeta(\sigma) \le M$ for all $\sigma$ in $(1, 2]$. But $\zeta(\sigma) \to \infty$ as $\sigma \to 1^+$. This is a contradiction.
:::

::: solution exr:anzf-three-lines
Let $\eta > 0$, and put $m_1 = M(a) + \eta$ and $m_2 = M(b) + \eta$. These numbers are positive. Let
$$ g(s) = f(s) \, m_1^{-\frac{b - s}{b - a}} \, m_2^{-\frac{s - a}{b - a}} . $$
The two powers are exponential functions of $s$, so $g$ is continuous in the closed strip and holomorphic inside. The absolute value of a power depends only on $\sigma$, so $|g(s)| = |f(s)| \, m_1^{-(b - \sigma)/(b - a)} m_2^{-(\sigma - a)/(b - a)}$. This is bounded in the strip, since $f$ is bounded. For $\sigma = a$ it is $\frac{|f(s)|}{m_1} \le 1$, and for $\sigma = b$ it is $\frac{|f(s)|}{m_2} \le 1$. By @thm:anzf-phragmen-lindelof $|g| \le 1$ in the strip. So $|f(s)|^{b - a} \le m_1^{b - \sigma} m_2^{\sigma - a}$. Let $\eta \to 0$ and take the supremum over $t$.
:::

::: solution exr:anzf-xi-derivative
Let $\sigma \ge 1$. Then $\xi(s) \neq 0$, because all zeros of $\xi$ are in the open strip. By @eq:anzf-xi-log-derivative and @eq:anzf-b-sum,
$$ \operatorname{Re} \frac{\xi'}{\xi}(s) = B + \sum_\rho \operatorname{Re} \frac{1}{s - \rho} + \sum_\rho \operatorname{Re} \frac1\rho = \sum_\rho \frac{\sigma - \beta_\rho}{|s - \rho|^2} . $$
Every term is positive, since $\beta_\rho < 1 \le \sigma$, and there is at least one zero. So $\xi'(s) \neq 0$. For $\sigma \le 0$ use $\xi'(s) = -\xi'(1 - s)$, which follows from $\xi(s) = \xi(1 - s)$. The point $1 - s$ has a real part at least $1$, so $\xi'(s) \neq 0$ again.
:::

::: solution exr:anzf-fourth-moment
For $\sigma > 1$ the series $\zeta(s)^2 = \sum_n \tau(n) n^{-s}$ converges absolutely, where $\tau(n)$ is the number of divisors of $n$. By @prop:anzf-mean-dirichlet with $a_n = \tau(n)$ the mean of $|\zeta(\sigma + it)|^4$ tends to $\sum_n \tau(n)^2 n^{-2\sigma}$. The function $\tau^2$ is multiplicative with $\tau(p^k)^2 = (k + 1)^2$, so by @thm:ands-euler-product the sum is a product over the primes of $\sum_k (k + 1)^2 x^k$ with $x = p^{-2\sigma}$. From $\frac{x}{(1 - x)^2} = \sum_{k \ge 0} (k + 1) x^{k + 1}$ we get, by differentiation,
$$ \sum_{k = 0}^\infty (k + 1)^2 x^k = \frac{1 + x}{(1 - x)^3} = \frac{1 - x^2}{(1 - x)^4} . $$
The product of the factors $(1 - p^{-2\sigma})^{-4}$ is $\zeta(2\sigma)^4$, and the product of the factors $1 - p^{-4\sigma}$ is $\frac{1}{\zeta(4\sigma)}$.
:::

::: hint exr:anzf-riemann-memoir
Look for these statements first: the continuation, the functional equation with two proofs, and the function $\xi$ with its power series. Then look for the number of zeros up to height $T$, the sentence about their real parts, and the product over the zeros. Last come the formula for the number of primes with a sum over the zeros and the comparison of $\pi(x)$ with the logarithmic integral. Sort them into three lists: proved in the memoir, stated with a short reason, and called probable. For the proofs outside the memoir compare the functional equation with N5, Section 12.7, the product with @thm:anzf-product, and the count of zeros and the formula for the primes with Chapter 7. The sentence about the real parts is the Riemann hypothesis, and it has no refereed proof as of December 2026.
:::

::: hint exr:anzf-siegel
1. One is an expansion of $\zeta(s)$ for large $t$, and its first terms are @eq:anzf-riemann-siegel. The other writes $\zeta(s)$ with two integrals over lines in the plane.
2. Show first that $X(\frac12 + it) = e^{-2i\vartheta(t)}$: compare $Z(t) = e^{i\vartheta(t)} \zeta(\frac12 + it)$ with its conjugate, or use @eq:anzf-factor-symmetric. Then multiply the formula by $e^{i\vartheta(t)}$. The two sums become conjugate numbers, and $2 \operatorname{Re} (n^{-1/2} e^{i\vartheta(t) - it \log n})$ is a term of the sum in @eq:anzf-riemann-siegel.
:::

::: solution exr:anzf-compute
For fixed $K$ the bound @eq:anzf-em-bound is $N^{-2K - 3/2}$ times a number that does not depend on $N$. So it decreases in $N$, and a search by halving finds the least $N$ (`LeastN` in the program).

| $K$ | least $N$ | bound | steps $N + K$ |
|---|---|---|---|
| $5$ | $1341$ | $4.98 \cdot 10^{-11}$ | $1346$ |
| $10$ | $484$ | $4.84 \cdot 10^{-11}$ | $494$ |
| $20$ | $279$ | $4.70 \cdot 10^{-11}$ | $299$ |

All three choices give $\zeta(\frac12 + 1000i) = 0.3563343672 + 0.9319978312i$, and $|\zeta(\frac12 + 1000i)| = 0.9977946375$. The choice $K = 20$ needs the least work.
:::

::: solution exr:anzf-lean
The first theorem uses one direction of the equivalence and the values at the trivial zeros, and the second uses the two library theorems by contradiction.

```lean
import Mathlib

theorem zeros_left :
    {s : ℂ | riemannZeta s = 0 ∧ s.re ≤ 0} =
      Set.range (fun n : ℕ => (-2 * (n + 1) : ℂ)) := by
  ext s
  constructor
  · rintro ⟨h0, hs⟩
    obtain ⟨n, hn⟩ := (riemannZeta_eq_zero_iff_of_re_nonpos hs).mp h0
    exact ⟨n, hn.symm⟩
  · rintro ⟨n, rfl⟩
    refine ⟨riemannZeta_neg_two_mul_nat_add_one n, ?_⟩
    have h : (-2 * ((n : ℂ) + 1)).re = -2 * ((n : ℝ) + 1) := by simp
    show (-2 * ((n : ℂ) + 1)).re ≤ 0
    rw [h]
    have : (0 : ℝ) ≤ n := Nat.cast_nonneg n
    linarith

theorem other_zeros {s : ℂ} (h0 : riemannZeta s = 0)
    (h : ∀ n : ℕ, s ≠ -2 * (n + 1)) : 0 < s.re ∧ s.re < 1 := by
  constructor
  · by_contra hs
    obtain ⟨n, hn⟩ := (riemannZeta_eq_zero_iff_of_re_nonpos (not_lt.mp hs)).mp h0
    exact h n hn
  · by_contra hs
    exact riemannZeta_ne_zero_of_one_le_re (not_lt.mp hs) h0
```
:::
