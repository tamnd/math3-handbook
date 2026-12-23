---
title: Solutions
---

## Check yourself

::: answer chk:anex-opening
1. The terms $i, -1, -i, 1$ repeat, and a block of four has the sum 0. For $N = 100$ the sum is 0. For $N = 102$ it is $i - 1$, with the size $\sqrt2$.
2. No. The mean of $|S(\alpha)|^2$ is $N \ge 2$, so $|S(\alpha)|^2 \ge 2$ for some $\alpha$.
:::

::: answer chk:anex-slow
1. The bound is $\min(1000, \frac{1}{0.02}) = 50$.
2. It gives $\cot \frac{\pi\lambda}{2}$, which is about $\frac{2}{\pi\lambda} = \frac{0.64}{\lambda}$ for small $\lambda$. The geometric sum gives $\frac{0.5}{\lambda}$, which is better by the factor $\frac4\pi$.
:::

::: answer chk:anex-weyl
1. The bracket is about $\frac{3}{985}$, so the bound is $985 \cdot \sqrt{\frac{3}{985}} = \sqrt{3 \cdot 985} = 54.4$.
2. For small $q$, up to a small power of $N$, and for $q$ near $N^k$ or larger.
:::

::: answer chk:anex-van-der-corput
1. Here $f'' = \lambda = 0.01$ and $R = 1$. The bound is $3 \cdot 1000 \cdot 0.1 + \frac{6}{0.1} = 360$.
2. The differences have derivatives of the size $h\lambda$ with $h$ up to $H$. We use the bound for all these $h$, and $h\lambda$ need not be small.
:::

::: answer chk:anex-uses
1. For $N$ of the size $t^{2/3}$. There $t^{1/2} N^{-1/2} = t^{1/6}$, and also $N^{1/2} t^{-1/6} = t^{1/6}$.
2. Here $u = 5.5$, so $k = 7$. The lemma saves $N^{2^{-7.5}} = N^{0.0055}$.
:::

::: answer chk:anex-vaughan
1. The first term is 0. The second is $\log 6 - \log 3 = \log 2$, from $d = 1$ and $d = 2$. The third is $-\Lambda(2) \mu(1) = -\log 2$. The fourth is 0, because no $mk = 6$ has $m > 2$ and $k > 2$. The sum is $0 = \Lambda(6)$.
2. The number $M + \frac NM$ is smallest for $M = \sqrt N$.
:::

::: answer chk:anex-primes
1. Nothing new: the bound is $O(N \log^4 N)$, which is worse than the trivial bound.
2. Step 3, because @lem:anex-small-q uses @thm:ansg-siegel-walfisz.
:::

::: answer chk:anex-complete
1. The inverses of 1, 2, 3, 4 are 1, 3, 2, 4. So the sum is $e(\frac25) + 1 + 1 + e(\frac85) = 2 + 2 \cos \frac{4\pi}{5} = 0.382$.
2. The sum of $e(\frac{n^2 + hn}{q})$. Completing the square turns it into a quadratic Gauss sum times a factor of absolute value 1. So its size is $\sqrt q$.
:::

::: answer chk:anex-computing
1. The error is at most $10^{16} \cdot 2^{-64} = 5.4 \cdot 10^{-4}$. This is enough for three digits of the phase. For more digits one needs a product of 128 bits.
2. The four parts must add up to the direct sum, for all choices of $U$ and $V$. Also the parts at each single $n$ must add up to $\Lambda(n)$.
:::

## Exercises

::: solution exr:anex-root-of-unity
The formula in the proof of @lem:anex-geometric gives $|\frac{e(N/q) - 1}{e(1/q) - 1}| = \frac{|\sin(\pi N/q)|}{\sin(\pi/q)}$. It is 0 if and only if $q \mid N$. For even $q$ the largest value is $\frac{1}{\sin(\pi/q)}$, at $N = \frac q2$. So for $q = 2$ the bound of the lemma is reached.
:::

::: solution exr:anex-distance-period
The numbers $an$ run through all classes modulo $q$, so the sum is $\sum_{r \bmod q} \lVert \frac rq \rVert$. For odd $q$ put $m = \frac{q - 1}{2}$. The sum is $2 \sum_{r \le m} \frac rq = \frac{m(m + 1)}{q} = \frac{q^2 - 1}{4q}$. For even $q$ the class $\frac q2$ gives $\frac12$, and the others give $\frac{1}{q} (\frac q2 - 1) \frac q2 = \frac q4 - \frac12$.
:::

::: solution exr:anex-real
The substitution $x \to -x$ sends $\bar x$ to $-\bar x$. It permutes the terms and turns the sum into its complex conjugate. The substitution $x \to \bar x$ exchanges $a$ and $b$.
:::

::: solution exr:anex-near-half
Here $\lVert f'(x) \rVert \ge \frac14$. By @thm:anex-kusmin-landau the bound is $\cot \frac\pi8 = 1 + \sqrt2$. For $f' = \frac12$ the terms change their sign at each step, and the sum has the size 0 or 1.
:::

::: solution exr:anex-weyl-two
As in the proof of @lem:anex-differencing, $|S|^2 = \sum_{|h| < N} S_h$, and $S_h$ is a sum of $e(2hn\alpha)$ up to a constant factor. So $|S|^2 \le N + 2 \sum_{h < N} \min(N, \frac{1}{2 \lVert 2h\alpha \rVert})$. The numbers $m = 2h$ are different and at most $2N$. By @lem:anex-sum-minima (a) with $M = 2N$
$$ |S|^2 \le N + 2 \Big( \frac{2N}{q} + 1 \Big) (3N + q \log 8q) = \frac{12 N^2}{q} + 7N + (4N + 2q) \log 8q . $$
Since $\log 8q > 2$, we have $7N \le 4N \log 8q$, and the claim follows.
:::

::: solution exr:anex-squares-rate
1. As in the last solution, $|S_k|^2 \le N + 2 \sum_{h < N} \min(N, \frac{1}{2 \lVert 2hk\alpha \rVert})$. Add over $k \le H$ and put $m = 2hk \le 2HN$. Each $m$ comes from at most $\tau(m) = O_\varepsilon((HN)^\varepsilon)$ pairs $(h, k)$. By @lem:anex-sum-minima (a) the sum over $m$ is at most $(\frac{2HN}{q} + 1)(3N + q \log 8q)$. This is $O_\varepsilon(q^\varepsilon (\frac{HN^2}{q} + HN + q))$.
2. The convergents of $\sqrt2$ have the denominators $1, 2, 5, 12, \dots$, and each is less than three times the one before it. So there is one with $N \le q \le 3N$. By part 1 and the Cauchy-Schwarz inequality $\sum_{k \le H} |S_k| = O_\varepsilon((HN)^\varepsilon H \sqrt N)$ for every $H \ge 1$.

For $0 \le c < d \le 1$ the indicator function of $c \le \{x\} < d$ is $d - c + b(x - d) - b(x - c)$. Check the three parts of $[0, 1)$. Apply @eq:anex-sawtooth-sum with $K = N$ to the numbers $n^2 \sqrt2 - d$ and $n^2 \sqrt2 - c$. The shift does not change $|S_k|$. So the error is at most $2 + 2 \sum_k \min(\frac1k, \frac{N}{k^2}) |S_k|$. The block $H < k \le 2H$ gives $O_\varepsilon((HN)^\varepsilon \sqrt N \min(1, \frac NH))$. Add over $H = 1, 2, 4, \dots$ This is $O_\varepsilon(N^{1/2 + 3\varepsilon})$.
:::

::: solution exr:anex-heilbronn
The bound will not depend on $\alpha$, and a rational $\alpha$ is a limit of irrational numbers. So let $\alpha$ be irrational. Let $\varepsilon < \frac12$, let $N$ be large, $K = \lfloor N^{1/2 - \varepsilon} \rfloor$ and $Q = \lfloor N^{3/2} \rfloor$. By @prop:cfr-dirichlet there is a reduced fraction $\frac aq$ with $q \le Q$ and $|\alpha - \frac aq| < \frac{1}{qQ}$.

*Case $q \le N$.* Take $n = q$. Then $\lVert q^2\alpha \rVert \le q^2 |\alpha - \frac aq| < \frac qQ \le 2 N^{-1/2}$.

*Case $q > N$.* Suppose that $\lVert n^2\alpha \rVert \ge \frac1K$ for all $n \le N$. The function $\max(0, 1 - K \lVert x \rVert)$ has the mean $\frac1K$, and for $k \neq 0$ its Fourier coefficients lie between 0 and $\min(\frac1K, \frac{K}{k^2})$. It is 0 at all $n^2\alpha$. Add over $n$:
$$ \frac NK \le 2 \sum_{k \ge 1} \min\Big( \frac1K, \frac{K}{k^2} \Big) |S_k| . $$
By @exr:anex-squares-rate with $N < q \le N^{3/2}$ we have $\sum_{k \le H} |S_k| = O_\eta((HN)^\eta (H \sqrt N + \sqrt H \, N^{3/4}))$ for each $\eta > 0$. Cut the sum over $k$ into blocks. The right side is $O_\eta(N^{3\eta} (\sqrt N + K^{-1/2} N^{3/4})) = O_\eta(N^{1/2 + \varepsilon/2 + 3\eta})$. But $\frac NK \ge N^{1/2 + \varepsilon}$. For $\eta = \frac{\varepsilon}{12}$ and large $N$ this is impossible.
:::

::: solution exr:anex-difference-theorem
Let $k \neq 0$ be an integer and $z_n = e(k x_n)$ for $n \le N$. By @lem:anex-van-der-corput, divided by $N^2$,
$$ \Big|\frac1N \sum_{n \le N} e(k x_n) \Big|^2 \le \frac{N + H - 1}{HN} \Big( 1 + 2 \sum_{h = 1}^{H - 1} \Big|\frac1N \sum_{n \le N - h} e(k(x_{n + h} - x_n)) \Big| \Big) . $$
For fixed $H$ and $N \to \infty$ the inner means tend to 0 by @lem:anex-weyl-criterion. So the upper limit of the left side is at most $\frac1H$, for every $H$. Hence it is 0, and the same lemma gives the claim.
:::

::: solution exr:anex-zeta-block
Use @thm:anex-second-derivative with $f(u) = \frac{t}{2\pi} \log u$, $R = 4$ and $\lambda = \frac{t}{8\pi N^2}$. The two terms are $12 N \sqrt\lambda = \frac{12}{\sqrt{8\pi}} \sqrt t \le 2.4 \sqrt t$ and $\frac{6}{\sqrt\lambda} = 6 \sqrt{8\pi} \, \frac{N}{\sqrt t} \le 30.1 \frac{N}{\sqrt t}$. This is better than $N$ if $N$ is larger than a constant times $\sqrt t$ and $t$ is large. For $N \ge \frac t\pi$ @ex:anex-log-phase gives $\frac{8N}{t}$, which is much smaller.
:::

::: solution exr:anex-mobius-sum
Let $q \le N$, since the bound is trivial for $q > N$. Put $\ell = \log 8N$. In @eq:anex-vaughan-mobius the first two terms give $O(N^{1/3})$.

The third sum has the coefficients $a_r = \sum_{md = r} \mu(m) \mu(d)$ with $m \le U$ and $d \le V$. So $|a_r| \le \tau(r)$ and $r \le N^{2/3}$. For $r \le D = N^{1/3}$ use @lem:anex-geometric and the Cauchy-Schwarz inequality:
$$ \sum_{r \le D} \tau(r) \min\Big( \frac Nr, \frac{1}{2 \lVert r\alpha \rVert} \Big) \le \Big( N \sum_{r \le D} \frac{\tau(r)^2}{r} \Big)^{1/2} \Big( \sum_{r \le D} \min\Big( \frac Nr, \frac{1}{2 \lVert r\alpha \rVert} \Big) \Big)^{1/2} . $$
Since $\tau(r)^2 \le \tau_4(r)$, the first sum is at most $(1 + \log D)^4$. By @lem:anex-sum-minima (b) the product is $O((\frac{N}{\sqrt q} + N^{2/3} + \sqrt{Nq}) \ell^{5/2})$.

The terms with $N^{1/3} < r \le N^{2/3}$ are a type II sum with the coefficients $a_r$ and 1. The fourth sum is of type II with $N^{1/3} \le M \le 2N^{2/3}$, and its coefficients are at most 1 and $\tau(k)$. In both cases the product of the sums of squares is $O(N \ell^3)$ for a block. By @lem:anex-type-two a block is $O((\frac{N}{\sqrt q} + N^{5/6} + \sqrt{Nq}) \ell^2)$. There are $O(\ell)$ blocks.
:::

::: solution exr:anex-last-digit
The number $\frac{1}{10} \sum_{j = 0}^9 e(\frac{j(p - 3)}{10})$ is 1 if $p$ has the last digit 3, and 0 if not. So for $h \neq 0$
$$ \sum_{\substack{p \le N \\ p \equiv 3 \bmod 10}} e(hp\alpha) = \frac{1}{10} \sum_{j = 0}^9 e(-\tfrac{3j}{10}) \sum_{p \le N} e\Big( p \Big( h\alpha + \frac{j}{10} \Big) \Big) . $$
Each number $h\alpha + \frac{j}{10}$ is irrational. By the proof of @thm:anex-alpha-p each inner sum is $o(\frac{N}{\log N})$. By @thm:ansg-siegel-walfisz with $q = 10$ there are about $\frac{N}{4 \log N}$ such primes up to $N$. So the means tend to 0, and @lem:anex-weyl-criterion applies.
:::

::: solution exr:anex-small-inverses
For each $n \le N$ there is one class $\bar n$, and we count the $n$ with $\bar n \in \{1, \dots, M\}$ modulo $p$. This indicator function is $\frac1p \sum_{h \bmod p} c_h \, e(\frac{h \bar n}{p})$ with $c_h = \sum_{m \le M} e(-\frac{hm}{p})$. So $c_0 = M$, and $|c_h| \le \frac{p}{2|h|}$ for $1 \le |h| < \frac p2$. The class $h = 0$ gives $\frac{MN}{p}$. By @ex:anex-inverses each other class gives at most $\frac{1}{2|h|} \cdot O(p^{3/4} \log p)$. Add over $h$.

The same proof works for $mn \equiv b \pmod p$ with $p \nmid b$. So for $M = N$ above a constant times $p^{7/8} \log p$, every such class contains a product of two numbers up to $N$.
:::

::: solution exr:anex-zeta-one
Let $L = \log t$, $v = \log L$, and let $t$ be large. By @lem:anzf-approximation with $x = t$ we have $\zeta(1 + it) = \sum_{n \le t} n^{-1 - it} + O(1)$. The terms with $n \le 2 t^{1/v}$ give at most $\frac Lv + O(1)$. The other $n$ lie in $O(L)$ blocks with $N = t^{1/u}$ and $1 \le u \le v$. By partial summation and @lem:anex-dyadic-power such a block is at most $52 N^{-2^{-u - 2}} = 52 \exp(-\frac Lu 2^{-u - 2})$. Here $2^{-u} \ge e^{-0.7 v} = L^{-0.7}$. So the block is at most $52 \exp(-\frac{L^{0.3}}{4v})$, and all blocks together are $O(1)$.
:::

::: solution exr:anex-piltz
Let $M = \lfloor x^{2/5} \rfloor$ and $y = \frac xM$, so $y$ has the size $x^{3/5}$. Let $T(u) = \sum_{n \le u} \tau(n) = u (\log u + 2\gamma - 1) + O(u^{1/3} \log 2u)$ for $u \ge 1$. Count the pairs $(m, k)$ with $mk \le x$ and the weight $\tau(k)$. Either $m \le M$, or $k \le y$, or both. So
$$ \sum_{n \le x} \tau_3(n) = \sum_{m \le M} T\Big( \frac xm \Big) + \sum_{k \le y} \tau(k) \Big\lfloor \frac xk \Big\rfloor - M \, T(y) . $$
All errors are $O(x^{3/5} \log x)$:

- in the first sum $x^{1/3} \log x \sum_{m \le M} m^{-1/3} = O(x^{1/3} M^{2/3} \log x)$;
- in the second sum at most $T(y)$, if we drop the integer part;
- in the third term $M y^{1/3} \log x$, which has the same size as in the first.

The main parts are sums over $m \le M$ of $\frac1m$ and $\frac{\log m}{m}$. These are $\log M + \gamma + O(\frac1M)$ and $\frac12 \log^2 M + c_1 + O(\frac{\log 2M}{M})$ with a constant $c_1$. By partial summation $\sum_{k \le y} \frac{\tau(k)}{k} = \frac{T(y)}{y} + \int_1^y \frac{T(u)}{u^2} du = \frac12 \log^2 y + 2\gamma \log y + c_2 + O(y^{-2/3} \log 2y)$. The errors, multiplied by $x \log x$, $x$ and $x$, are again $O(x^{3/5} \log x)$.

Let $\ell = \log x$ and $\mu = \log M$, so $\log y = \ell - \mu$. The main parts, divided by $x$, are $(\ell + 2\gamma - 1)(\mu + \gamma) - \frac12 \mu^2$, $\frac12 (\ell - \mu)^2 + 2\gamma (\ell - \mu)$ and $-(\ell - \mu)$, up to constants. All terms with $\mu$ cancel. So $P(\ell) = \frac12 \ell^2 + (3\gamma - 1) \ell + c$.
:::

::: solution exr:anex-kloosterman-powers
1. We have $r \bar r + q \bar q \equiv 1 \pmod{qr}$, since this holds modulo $q$ and modulo $r$. So $e(\frac{u}{qr}) = e(\frac{\bar r u}{q}) \, e(\frac{\bar q u}{r})$ for every integer $u$. Take $u = ax + b\bar x$. By the Chinese remainder theorem the classes $x$ modulo $qr$ with $\gcd(x, qr) = 1$ are the pairs of such classes modulo $q$ and modulo $r$. So the sum is the product.
2. Write $x = u + p^m s$. Here $u$ runs over representatives of the classes modulo $p^m$ with $p \nmid u$, and $s$ runs modulo $p^m$. Then $\bar x \equiv \bar u - \bar u^2 p^m s \pmod{p^{2m}}$, as one sees by multiplication with $x$. The sum over $s$ of $e(\frac{(a - b \bar u^2) s}{p^m})$ is $p^m$ if $a u^2 \equiv b \pmod{p^m}$, and 0 if not. For odd $p$ and $p \nmid ab$ this congruence has at most two solutions $u$. So $|S(a, b; q)| \le 2 p^m$.
:::

::: solution exr:anex-exponent-pairs
1. The exponent is $\frac{33}{100}$, a little below $\frac13$.
2. The difference $f(n + h) - f(n)$ has a derivative of the size $\frac{hD}{N}$. So @eq:anex-difference-step bounds $|S|^2$ by a constant times $\frac{N^2}{H} + N (\frac{HD}{N})^\kappa N^\lambda$. The two terms are equal for $H^{\kappa + 1} = N^{1 + \kappa - \lambda} D^{-\kappa}$. This gives $|S| = O(D^{\frac{\kappa}{2\kappa + 2}} N^{\frac{\kappa + \lambda + 1}{2\kappa + 2}})$.
3. The second process gives $(\frac12, \frac12)$ from $(0, 1)$. This is the first term in @thm:anex-second-derivative. The first process then gives $(\frac16, \frac23)$, the first term in @thm:anex-third-derivative. For $\zeta(\frac12 + it)$ we have $D = \frac tN$, and with the functional equation one needs only $N \le \sqrt t$. The exponent is $\frac{\kappa + \lambda}{2} - \frac14$ if $\lambda \ge \kappa + \frac12$. So $(0, 1)$ gives $\frac14$, and $(\frac16, \frac23)$ gives $\frac16$. More steps give smaller exponents, for example $\frac{27}{164} = 0.1646$ from $(\frac{11}{82}, \frac{57}{82})$.
:::

::: solution exr:anex-discrepancy
There are 78498 primes, and $78498^{-1/2} = 0.0036$. Sort the numbers $\{p\alpha\}$ to $y_1 \le \dots \le y_n$. The largest difference is $\frac1n + \max_i(\frac in - y_i) - \min_i(\frac in - y_i)$. The functions `PrimePoints` and `Discrepancy` in `examples/T3/exponential/sums.go` give 0.0040, 0.0025 and 0.0030 for the three numbers. So the multiples of the primes are spread about as well as random points.
:::

::: solution exr:anex-lean
In Lean the number `1 / 0` is 0. So we state the second bound as a product, $2 \lVert \alpha \rVert \cdot |S| \le 1$, and it is also true for an integer $\alpha$. The terms $e(n\alpha)$ are the powers of $z = e(\alpha)$. The steps `h1`, `h2` and `h3` are the formula for $|z - 1|$, the bound for the sine and the bound for $|z^N - 1|$.

```lean
import Mathlib

open Finset

/-- The geometric sum with the phase `n * α`. The number `|α - round α|` is `‖α‖`. -/
theorem geometric_sum_bound (α : ℝ) (N : ℕ) :
    ‖∑ n ∈ range N, Complex.exp (Complex.I * (2 * Real.pi * α : ℝ)) ^ n‖ ≤ N ∧
    2 * |α - round α| *
      ‖∑ n ∈ range N, Complex.exp (Complex.I * (2 * Real.pi * α : ℝ)) ^ n‖ ≤ 1 := by
  set z := Complex.exp (Complex.I * (2 * Real.pi * α : ℝ)) with hz
  have hz1 : ‖z‖ = 1 := Complex.norm_exp_I_mul_ofReal _
  constructor
  · calc _ ≤ ∑ n ∈ range N, ‖z ^ n‖ := norm_sum_le _ _
      _ = N := by simp [hz1]
  · -- the distance from `z` to 1
    have h1 : ‖z - 1‖ = 2 * |Real.sin (Real.pi * (α - round α))| := by
      rw [hz, Complex.norm_exp_I_mul_ofReal_sub_one, mul_sub, mul_comm Real.pi (round α : ℝ),
        Real.sin_sub_int_mul_pi, abs_mul, abs_neg_one_zpow, one_mul]
      rw [show 2 * Real.pi * α / 2 = Real.pi * α by ring]
      simp
    have h2 : 2 * |α - round α| ≤ |Real.sin (Real.pi * (α - round α))| := by
      have hr : |Real.pi * (α - round α)| ≤ Real.pi / 2 := by
        rw [abs_mul, abs_of_pos Real.pi_pos]
        nlinarith [abs_sub_round α, Real.pi_pos]
      have := Real.mul_abs_le_abs_sin hr
      rwa [abs_mul, abs_of_pos Real.pi_pos, ← mul_assoc,
        div_mul_cancel₀ _ Real.pi_ne_zero] at this
    have h3 : ‖∑ n ∈ range N, z ^ n‖ * ‖z - 1‖ ≤ 2 := by
      rw [← norm_mul, geom_sum_mul]
      calc ‖z ^ N - 1‖ ≤ ‖z ^ N‖ + ‖(1 : ℂ)‖ := norm_sub_le _ _
        _ = 2 := by simp [hz1]; norm_num
    rw [h1] at h3
    nlinarith [norm_nonneg (∑ n ∈ range N, z ^ n)]
```
:::
