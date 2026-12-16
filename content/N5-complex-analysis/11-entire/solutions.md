---
title: Solutions
---

## Check yourself

::: answer chk:ent-products
1. The first converges by @thm:ent-product-convergence. The second has $P_N = \prod_{n \le N} \frac{n}{n + 1} = \frac{1}{N + 1} \to 0$ with no factor $0$, so it diverges.
2. On $|z| \le r$, $\sum r/n^2 < \infty$, so @thm:ent-product-holomorphic applies. The zeros are the points $-n^2$, all simple.
3. By @eq:ent-log-derivative, $\frac{F'}{F}(z) = \sum_{n \ge 1} \frac{2z}{z^2 - n^2}$ off the integers.
:::

::: answer chk:ent-sine
1. Since $\sin \pi i = i \sinh \pi$, the product is $\frac{\sinh \pi}{\pi} \approx 3.676$.
2. Replace $z$ by $z/\pi$: $\sin z = z \prod_{n \ge 1} (1 - \frac{z^2}{n^2 \pi^2})$. At $z = 3\pi$ the factor with $n = 3$ is $0$.
3. The relative error is close to $x^2/N = 12.25/N$, so $N \approx 12\,250$.
:::

::: answer chk:ent-weierstrass
1. Here $E_1(w) = (1 - w) e^{w} = 1 - \frac{w^2}{2} - \frac{w^3}{3} - \cdots$ and $E_2(w) = (1 - w) e^{w + w^2/2}$.
2. We need $\frac{2(p + 1)}{3} > 1$, so $p = 1$.
3. Here $m = 0$ and the product is empty, so $f = e^{g}$ for an entire $g$.
:::

::: answer chk:ent-mittag-leffler
1. The sum $\sum_{n \ge 1} \frac{1}{(z - n)^2}$ works. It converges locally uniformly off the poles, by comparison with $\sum 1/n^2$.
2. For $|z| \le r$ and $n \ge 2r$, $|\frac{1}{z - n}| \ge \frac{2}{3n}$, and $\sum \frac{1}{n}$ diverges. The squares are at most $\frac{4}{n^2}$.
3. Write $\tan z = \frac{\sin z}{\cos z}$. The poles are the simple zeros $(k + \frac{1}{2})\pi$, $k \in \mathbb{Z}$, of $\cos z$.
:::

::: answer chk:ent-jensen
1. The left side is $\log |a| + \log \frac{r}{|a|} = \log r$. On the circle $|z - a| = \frac{1}{r} |r^2 - \bar a z|$, and the harmonic function $\log |r^2 - \bar a z|$ has the mean $2 \log r$. So the right side is $\log r$.
2. Since $n$ increases, $n(r) \le \int_r^{er} \frac{n(t)}{t} \, dt \le \log M(er) - \log |f(0)| \le er$ by @eq:ent-jensen-counting.
3. In the choice of $R > r$ with $g$ zero-free on $D(0, R)$, so that $\log |g|$ is harmonic near the closed disc.
:::

::: answer chk:ent-order
1. The orders are $1$, $2$ and $2$. For $\sin(z^2)$, $M(r) \le e^{r^2}$, and at $z = re^{i\pi/4}$ the modulus is $\sinh r^2$.
2. The exponents are $\frac{1}{2}$, $3$ and $0$.
3. As in the proof of @prop:ent-zero-count, $n(r) \log 2 \le \log M(2r) - \log |f(0)| \le 4r^2$.
:::

::: answer chk:ent-hadamard
1. Here $m = 0$ and $p = 1$, and the factors for $\pm a$ multiply to $1 - z^2/a^2$. As for the sine, $g = 0$, so $\cos \pi z = \prod_{k \ge 1} \big( 1 - \frac{4z^2}{(2k - 1)^2} \big)$.
2. Then $f = e^{g}$ with $\deg g \le 1$, which has the order $0$ or $1$ (@exr:ent-noninteger-proof).
3. It is $f(z) = e^{az}$ with $a \ne 0$.
:::

::: answer chk:ent-blaschke
1. Here $B(z) = e^{i\theta} z \frac{z - 1/2}{1 - z/2}$ with $B'(0) = -\frac{1}{2} e^{i\theta} > 0$, so $B(z) = z \frac{1/2 - z}{1 - z/2}$.
2. The map $B$ is uniformly continuous on $|z| \le R$ for some $R > 1$, and $|B| = 1$ on the circle.
3. Yes, since $\sum 2^{-n} = 1 < \infty$: the Blaschke product @eq:ent-blaschke-infinite with these zeros.
:::

## Exercises

::: solution exr:ent-products-converge
1. Write $\frac{n^3 - 1}{n^3 + 1} = \frac{n - 1}{n + 1} \cdot \frac{n^2 + n + 1}{n^2 - n + 1}$. Since $n^2 + n + 1 = (n + 1)^2 - (n + 1) + 1$, the second fractions telescope:
$$ \prod_{n=2}^{N} \frac{n - 1}{n + 1} = \frac{1 \cdot 2}{N(N + 1)} , \qquad \prod_{n=2}^{N} \frac{n^2 + n + 1}{n^2 - n + 1} = \frac{N^2 + N + 1}{3} . $$
The product of the two tends to $\frac{2}{3}$.
2. The moduli $|1 + i/n| = (1 + 1/n^2)^{1/2}$ have a convergent product. The arguments $\arctan(1/n)$ add up to $\infty$, since $\arctan(1/n) \ge \frac{1}{2n}$. So the partial products have moduli between $1$ and $\sqrt{\sinh(\pi)/\pi}$ and turn around $0$ without limit. The product diverges.
3. For $n = 2k$ and $2k + 1$ the product of the two factors is $1 + \frac{1}{\sqrt{2k}} - \frac{1}{\sqrt{2k + 1}} - \frac{1}{\sqrt{2k(2k + 1)}} = 1 - \frac{1}{2k} + O(k^{-3/2})$. These numbers lie in $(0, 1)$ for large $k$, and the sum of $\frac{1}{2k}$ diverges. So the partial products tend to $0$, and the product diverges.
:::

::: solution exr:ent-zeros-order
1. The zeros are $2\pi i k$, $k \in \mathbb{Z}$, all simple, since the derivative $e^{z}$ is not $0$. The order is $1$, and $\lambda = 1$.
2. The function $\sin w$ vanishes at $w = k\pi$. So $\sin(z^2)$ has a zero of order $2$ at $0$, and simple zeros at $\pm \sqrt{k\pi}$ and $\pm i \sqrt{k\pi}$ for $k \ge 1$. The order is $2$ (@sec:ent-order). The sum $\sum_k 4 (k\pi)^{-s/2}$ converges exactly when $s > 2$, so $\lambda = 2$.
3. The function $\cosh \sqrt{z} = \cos(i\sqrt{z})$ vanishes when $i \sqrt{z} = \pm(k - \frac{1}{2})\pi$, that is at $z = -((k - \frac{1}{2})\pi)^2$. The zeros are simple, the order is $\frac{1}{2}$ as for $\cos \sqrt{z}$, and $\lambda = \frac{1}{2}$.
4. The zeros are $2^n$, simple, and $\lambda = 0$. On $|z| = r$, $|1 - z/2^n| \le 1 + r/2^n$. For the $n$ with $2^n \le r$, at most $\log_2 r + 1$ of them, $\log(1 + r/2^n) \le \log 2r$. For the other $n$, $\log(1 + r/2^n) \le r/2^n$, and these add up to at most $2$. So $\log M(r) \le (\log_2 r + 1) \log 2r + 2 \le C (\log r)^2$, and the order is $0$.
:::

::: solution exr:ent-jensen-polynomial
Here $p = (z - 1)(z - 2)$ and $p(0) = 2$. For $r = \frac{3}{2}$, the left side of @eq:ent-jensen is $\log 2 + \log \frac{3}{2} = \log 3$. The right side is the mean of $\log |z - 1|$ plus the mean of $\log |z - 2|$, which is $\log \frac{3}{2} + \log 2 = \log 3$. For $r = 3$ both zeros are inside, and the two sides are $\log 2 + \log 3 + \log \frac{3}{2} = \log 9$ and $\log 3 + \log 3 = \log 9$.

The fact: for $|a| > r$ the function $z - a$ has no zeros in the closed disc, and @eq:ent-jensen gives the mean $\log |a|$. For $0 < |a| < r$ it gives $\log |a| + \log \frac{r}{|a|} = \log r$. For $a = 0$, $\log |z| = \log r$ on the circle.
:::

::: solution exr:ent-dyadic
The product converges on $\mathbb{D}$ since $\sum |z|^{2^n} < \infty$. By induction, $(1 - z) \prod_{n = 0}^{N - 1} (1 + z^{2^n}) = 1 - z^{2^N}$: multiply $1 - z^{2^{N}}$ by $1 + z^{2^{N}}$. As $N \to \infty$, $z^{2^N} \to 0$. Expanding the partial product gives $\sum z^{k}$ over the $k$ that are sums of distinct powers $2^n$ with $n < N$. The formula says that each $k \ge 0$ is such a sum in exactly one way: each integer has one binary expansion.
:::

::: solution exr:ent-cos-product
1. By @eq:ent-sine-product with $2z$, $\sin 2\pi z = 2\pi z \prod_{m \ge 1} (1 - 4z^2/m^2)$. Take the partial product up to $m = 2N$, and split it into even $m = 2k$, which give the factors $1 - z^2/k^2$, and odd $m = 2k - 1$. As $N \to \infty$, the even part tends to $\frac{\sin \pi z}{\pi z}$. So for $z$ not an integer the odd part tends to $\frac{\sin 2\pi z}{2 \sin \pi z} = \cos \pi z$. At the integers both sides are continuous, by @thm:ent-product-holomorphic.
2. The coefficient of $z^2$ on the right is $-4 \sum_k \frac{1}{(2k - 1)^2}$, as for the sine in @sec:ent-sine. On the left it is $-\frac{\pi^2}{2}$. So the sum is $\frac{\pi^2}{8}$.
3. By @eq:ent-log-derivative, $-\pi \tan \pi z = \sum_k \frac{-8z/(2k - 1)^2}{1 - 4z^2/(2k - 1)^2}$. So $\pi \tan \pi z = \sum_{k \ge 1} \frac{8z}{(2k - 1)^2 - 4z^2}$.
:::

::: solution exr:ent-order-sum-product
1. Let $\lambda > \max(\rho_f, \rho_g)$ and $\rho_f, \rho_g < \mu < \lambda$. For large $r$, $M_{fg}(r) \le M_f(r) M_g(r) \le e^{2r^{\mu}} \le e^{r^{\lambda}}$, and $M_{f + g}(r) \le 2e^{r^{\mu}} \le e^{r^{\lambda}}$.
2. Let $\rho_f > \rho_g$. Then $f = (f + g) + (-g)$, and part 1 gives $\rho_f \le \max(\rho_{f+g}, \rho_g)$. Since $\rho_f > \rho_g$, this means $\rho_{f + g} \ge \rho_f$. With part 1, $\rho_{f+g} = \rho_f$.
3. By Cauchy's estimates (@thm:cif-estimates) on the circle of radius $1$ about $z$, $|f'(z)| \le M_f(r + 1)$ for $|z| = r$. Since $e^{(r + 1)^{\mu}} \le e^{r^{\lambda}}$ for $\mu < \lambda$ and large $r$, $f'$ has the order at most $\rho_f$. Conversely $|f(z)| \le |f(0)| + r M_{f'}(r)$, so $f$ has the order at most $\rho_{f'}$.
4. Take $f = e^{z}$ and $g = 1 - e^{z}$. Then $f + g = 1$ has the order $0$.
:::

::: solution exr:ent-blaschke-two
1. Here $B(z) = e^{i\theta} \frac{(z - 1/2)(z + 1/2)}{(1 - z/2)(1 + z/2)} = e^{i\theta} \frac{z^2 - 1/4}{1 - z^2/4}$. At $0$ the value is $-\frac{1}{4} e^{i\theta}$, so $e^{i\theta} = -1$ and $B(z) = \frac{1/4 - z^2}{1 - z^2/4}$.
2. We have $B(z) = \varphi(z^2)$ with $\varphi(w) = \frac{1/4 - w}{1 - w/4} = -\varphi_{1/4}(w)$, an automorphism of the disc.
3. The derivative is $B'(z) = 2z \varphi'(z^2)$, and $\varphi'$ has no zeros. So $B' = 0$ only at $z = 0$. Each $w \ne \frac{1}{4}$ in $\mathbb{D}$ is taken at two points $\pm z$, and $w = \frac{1}{4}$ only at $0$, as a double value. In both cases the count with order is $2$.
:::

::: solution exr:ent-sinh-product
1. As in @chk:ent-sine, $\prod (1 + 1/n^2) = \frac{\sinh \pi}{\pi} \approx 3.676$.
2. With $z = ix$, $\sinh \pi x = \pi x \prod (1 + x^2/n^2)$ for real $x$, with positive factors for $x > 0$. Take logarithms and differentiate term by term, as in @eq:ent-log-derivative: $\pi \coth \pi x = \frac{1}{x} + \sum_n \frac{2x}{n^2 + x^2}$. So
$$ \sum_{n \ge 1} \frac{1}{n^2 + x^2} = \frac{\pi x \coth \pi x - 1}{2x^2} . $$
3. Since $\pi x \coth \pi x = 1 + \frac{\pi^2 x^2}{3} + O(x^4)$, the limit is $\frac{\pi^2}{6} = \sum 1/n^2$. The series converges uniformly in $x$, so the limit can be taken term by term, which gives a third proof of @prop:res-basel.
:::

::: solution exr:ent-gamma-preview
1. The factors are $E_1(-z/n)$. Since $\sum 1/n^2 < \infty$, @thm:ent-weierstrass with $p_n = 1$ applies. Since $\sum 1/n = \infty$, the genus is $1$. The zeros are $0$ and $-n$, all simple.
2. We have $G(z) G(-z) = -z^2 \prod (1 + z/n)(1 - z/n) e^{-z/n} e^{z/n} = -z^2 \prod (1 - z^2/n^2) = -\frac{z \sin \pi z}{\pi}$.
3. The zeros of $G(z - 1)$ are the points with $z - 1 \in \{0, -1, -2, \dots\}$, that is $1, 0, -1, \dots$, all simple. The function $(z - 1) G(z)$ has the same simple zeros. So the quotient has removable singularities and no zeros.
:::

::: solution exr:ent-compute-sine
1. The errors $|P_N(z) - \sin \pi z|$ are:

| $z$ | $N = 10$ | $N = 100$ | $N = 1000$ | $N = 10^4$ |
|---|---|---|---|---|
| $0.5$ | $0.0241$ | $0.00249$ | $2.50 \cdot 10^{-4}$ | $2.50 \cdot 10^{-5}$ |
| $2.5$ | $0.823$ | $0.0642$ | $0.00627$ | $6.25 \cdot 10^{-4}$ |
| $0.5 + i$ | $1.33$ | $0.144$ | $0.0145$ | $0.00145$ |

2. Here $|\sin \pi z|$ is $1$, $1$ and $\cosh \pi = 11.59$. So $N$ times the relative error is $0.25$, $6.25$ and $1.25$ for $N = 10^4$, which are the values of $|z|^2$.
3. With the factor $e^{-z^2/N}$ the errors for $N = 100$, $1000$ and $10^4$ become $1.24 \cdot 10^{-5}$, $1.25 \cdot 10^{-7}$ and $1.25 \cdot 10^{-9}$ at $z = 0.5$, and $7.2 \cdot 10^{-4}$, $7.2 \cdot 10^{-6}$ and $7.2 \cdot 10^{-8}$ at $z = 0.5 + i$. They fall like $N^{-2}$ instead of $N^{-1}$. The reason is $\sum_{n > N} n^{-2} = \frac{1}{N} - \frac{1}{2N^2} + O(N^{-3})$.
:::

::: solution exr:ent-lean-euler
The first statement is the Mathlib theorem. For the second, rewrite $\pi \cdot \frac{1}{2}$ as the real number $\pi/2$ and use $\sin(\pi/2) = 1$. The file was checked with `lake env lean` against the Mathlib of the plan.

```lean
import Mathlib

open Filter Topology

/-- Euler's product for the sine, as Mathlib states it. -/
example (z : ℂ) :
    Tendsto (fun n : ℕ => Real.pi * z * ∏ j ∈ Finset.range n, (1 - z ^ 2 / ((j : ℂ) + 1) ^ 2))
      atTop (𝓝 (Complex.sin (Real.pi * z))) :=
  Complex.tendsto_euler_sin_prod z

/-- At z = 1/2 the partial products tend to sin (π/2) = 1. -/
example :
    Tendsto (fun n : ℕ => Real.pi * (1 / 2 : ℂ) *
        ∏ j ∈ Finset.range n, (1 - (1 / 2 : ℂ) ^ 2 / ((j : ℂ) + 1) ^ 2))
      atTop (𝓝 1) := by
  have h := Complex.tendsto_euler_sin_prod (1 / 2 : ℂ)
  have hs : Complex.sin (Real.pi * (1 / 2 : ℂ)) = 1 := by
    rw [show (Real.pi : ℂ) * (1 / 2 : ℂ) = (Real.pi / 2 : ℝ) by push_cast; ring]
    rw [← Complex.ofReal_sin, Real.sin_pi_div_two]
    simp
  rwa [hs] at h
```
:::

::: solution exr:ent-weierstrass-proof
1. For $|z| \le r$, $\sum_n (r/|a_n|)^{p + 1} = r^{p + 1} \sum_n |a_n|^{-(p + 1)} < \infty$.
2. For each $k$, $(\log(n + 1))^{-k} \ge \frac{1}{n}$ for large $n$, so $\sum (r/\log(n + 1))^{k}$ diverges for $r = 1$. With $p_n = n - 1$, once $\log(n + 1) \ge 2r$ the term is $(r/\log(n + 1))^{n} \le 2^{-n}$.
3. List the point $\sqrt{n}$ exactly $n$ times. Then $\sum$ over the list of $|a|^{-(p + 1)}$ is $\sum_n n \cdot n^{-(p + 1)/2}$, which converges when $\frac{p + 1}{2} - 1 > 1$, that is $p \ge 4$. So $\prod_{n \ge 1} E_4(z/\sqrt{n})^{n}$ is such a function.
:::

::: solution exr:ent-mittag-leffler-proof
1. The points with $\max(|m|, |n|) = k$ lie on the boundary of a square, and there are $8k$ of them, with $k \le |\omega| \le \sqrt{2} k$. So $\sum_{\omega \ne 0} |\omega|^{-s}$ lies between $\sum_k 8k (\sqrt{2} k)^{-s}$ and $\sum_k 8k \cdot k^{-s}$. Both converge exactly when $s > 2$.
2. For $|z| \le r$ and $|\omega| \ge 2r$,
$$ \Big| \frac{1}{(z - \omega)^2} - \frac{1}{\omega^2} \Big| = \frac{|z| \, |2\omega - z|}{|\omega|^2 |z - \omega|^2} \le \frac{r \cdot 3|\omega|}{|\omega|^2 \cdot |\omega|^2/4} = \frac{12 r}{|\omega|^3} . $$
By part 1 with $s = 3$ and the M-test, the series converges uniformly on $|z| \le r$ after finitely many terms, as in the proof of @thm:ent-mittag-leffler. The polynomial $q$ for the pole $\omega$ is the constant $\frac{1}{\omega^2}$, the first Taylor term of $\frac{1}{(z - \omega)^2}$ at $0$. Chapter 13 studies this function.
3. For fixed $z$ and large $|\omega|$, $|z - \omega| \le 2|\omega|$, so $\frac{1}{|z - \omega|^2} \ge \frac{1}{4|\omega|^2}$, and $\sum |\omega|^{-2} = \infty$ by part 1.
:::

::: solution exr:ent-jensen-proof
1. For $r < 1$ the function $1 - z$ has no zeros in $\bar D(0, r)$, so @eq:ent-jensen gives $\int_0^{2\pi} \log |1 - re^{it}| \, dt = 0$. For $\frac{1}{2} \le r \le 1$, $|1 - re^{it}|^2 = (1 - r)^2 + 4r \sin^2 \frac{t}{2} \ge 2 \sin^2 \frac{t}{2}$, and $|1 - re^{it}| \le 2$. So $|\log |1 - re^{it}|| \le \log 2 + |\log(\sqrt{2} |\sin \frac{t}{2}|)|$, an integrable function. By dominated convergence the integral at $r = 1$ is $0$.
2. Let $b_1, \dots, b_k$ be the zeros on the circle, and $f = g \prod_j (z - b_j)$. Apply @eq:ent-jensen to $g$. By part 1, scaled, the mean of $\log |re^{it} - b_j|$ is $\log r = \log |b_j|$. So adding $\sum_j \log |z - b_j|$ adds $k \log r$ to both sides, and the zeros $b_j$ add the terms $\log(r/|b_j|) = 0$.
3. Write $f(z) = c \prod_k (z - a_k)$. The mean of $\log |f|$ is $\log |c| + \sum_k \log \max(r, |a_k|)$, by the fact of @exr:ent-jensen-polynomial, which part 1 extends to $|a_k| = r$. The value $\log |f(0)|$ is $\log |c| + \sum_k \log |a_k|$. The difference is $\sum_{|a_k| < r} \log \frac{r}{|a_k|}$.
:::

::: solution exr:ent-noninteger-proof
1. Let $g(z) = c z^d + \cdots$ with $c \ne 0$, and $d \ge 1$. On $|z| = r$, $|P e^{g}| \le C r^k e^{|c| r^d + C r^{d-1}}$, so the order is at most $d$. Write $c = |c| e^{i\alpha}$ and take $z = re^{-i\alpha/d}$. Then $\operatorname{Re} g(z) \ge |c| r^d - C r^{d - 1}$ and $|P(z)| \ge \delta > 0$ for large $r$. So $M(r) \ge \delta e^{|c| r^d/2}$, and the order is at least $d$. For $d = 0$ the function is a polynomial, of order $0$.
2. Let $f$ have finitely many zeros. In @eq:ent-hadamard the product is finite, and each $E_p(z/a_n)$ is $1 - z/a_n$ times $e$ to a polynomial of degree at most $p$. So $f = P e^{h}$ with a polynomial $P$ and a polynomial $h$. By part 1 the order of $f$ is $\deg h$, an integer. For $w \in \mathbb{C}$, $f - w$ has the same order $\rho$ by @exr:ent-order-sum-product, since a constant has the order $0 < \rho$. So $f - w$ has infinitely many zeros.
3. The equation $\cos w = 2$ holds exactly when $w = \pm i \operatorname{arccosh} 2 + 2\pi k$ with $k \in \mathbb{Z}$, and $\operatorname{arccosh} 2 = \log(2 + \sqrt{3}) \approx 1.317$. Since $\cos \sqrt{z}$ depends only on $z = w^2$, the solutions are $z_k = (2\pi k + 1.317 i)^2$ for $k \in \mathbb{Z}$, one for each $k$. They are infinitely many, as @cor:ent-noninteger-order says.
:::

::: solution exr:ent-hadamard-borel
1. Let first $g(0) = 0$ and $A = A(R)$. The mean of $\operatorname{Re} g$ on $|z| = R$ is $0$, so $A \ge 0$, and $A = 0$ only for $g = 0$. Let $A > 0$. Where $\operatorname{Re} g \le A$, the point $g$ is at least as close to $0$ as to $2A$, so $h = g/(2A - g)$ maps $D(0, R)$ into $\bar{\mathbb{D}}$, with $h(0) = 0$. By the Schwarz lemma (@thm:conf-schwarz-lemma) on $D(0, R)$, $|h(z)| \le r/R$ for $|z| = r$. Then $g = 2Ah/(1 + h)$ gives $|g| \le \frac{2A r/R}{1 - r/R} = \frac{2Ar}{R - r}$. For general $g$, apply this to $g - g(0)$, whose real part is at most $A + |g(0)|$ on $|z| = R$. This gives $|g| \le \frac{2r(A + |g(0)|)}{R - r} + |g(0)|$, which is the bound.
2. In outline: $|E_p(w)| \ge e^{-c|w|^{p+1}}$ for $|w| \le \frac{1}{2}$, and $|E_p(w)| \ge |1 - w| e^{-c|w|^{p}}$ for $|w| \ge \frac{1}{2}$. Split the product into the zeros with $|a_n| \le 2r$ and the others. Outside the discs $D(a_n, |a_n|^{-(\rho + \varepsilon)})$, $|1 - z/a_n| \ge |a_n|^{-1 - \rho - \varepsilon}$. The radii of these discs have a finite sum, so circles $|z| = r$ that avoid them exist for a sequence $r \to \infty$. Collecting the bounds with @prop:ent-zero-count gives $\log |P| \ge -r^{\rho + 2\varepsilon}$ on these circles.
3. The quotient $f/P$ is entire without zeros, so $f/P = e^{g}$. On the circles of part 2, $\operatorname{Re} g = \log |f| - \log |P| \le 2r^{\rho + 2\varepsilon}$. By the maximum principle for the harmonic function $\operatorname{Re} g$, the same bound holds on the disc. Part 1 with $R = 2r$ gives $|g(z)| \le C r^{\rho + 2\varepsilon}$ on $|z| = r$. By Cauchy's estimates, the Taylor coefficient $c_k$ of $g$ has $|c_k| \le C r^{\rho + 2\varepsilon - k} \to 0$ for $k > \rho + 2\varepsilon$. With $\rho + 2\varepsilon < p + 1$ this gives $\deg g \le p$.
:::

::: solution exr:ent-quotient-region
1. If not, there are $\delta > 0$ and infinitely many $n$ with $\operatorname{dist}(b_n, \mathbb{C} \setminus U) \ge \delta$. These $b_n$ lie in the set of points of $\bar U$ at distance at least $\delta$ from $\mathbb{C} \setminus U$. It is compact, since $U$ is bounded, and it lies in $U$. So the poles would have a limit point in $U$, which is impossible.
2. Let $K \subseteq U$ be compact and $\eta = \operatorname{dist}(K, \mathbb{C} \setminus U) > 0$. For large $n$, $|b_n - c_n| \le \eta/2$, and for $z \in K$, $|z - c_n| \ge \eta$. So $w_n = \frac{b_n - c_n}{z - c_n}$ has $|w_n| \le \frac{1}{2}$, and $|1 - E_n(w_n)| \le 2^{-n-1}$ by @prop:ent-elementary-bound. Each factor is holomorphic on $U$, since $c_n \notin U$. By @thm:ent-product-holomorphic the product converges locally uniformly on $U$. The factor $n$ vanishes when $w_n = 1$, that is at $z = b_n$, and the zero is simple.
3. Let $h$ be the product and $g = fh$. As in the proof of @thm:ent-quotient, $g$ has removable singularities at the poles of $f$, so $g$ is holomorphic on $U$ and $f = g/h$.
:::
