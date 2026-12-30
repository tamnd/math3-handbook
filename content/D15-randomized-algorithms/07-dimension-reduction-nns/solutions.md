---
title: Solutions
---

## Check yourself

::: answer chk:dimr-opening

1. By the factor $1.07021^2 = 1.1453$, so by $14.53\%$.
2. No. $G$ is drawn without looking at the points, and the same $G$ maps all of them.
:::

::: answer chk:dimr-jl

1. For $n = 2$ and $k \ge 4 \ln 2/D$, the one pair keeps its squared distance with probability at least $\frac12$.
2. In step 3: $f(x_i) - f(x_j) = f(x_i - x_j)$, so each pair is one vector, and @eq:dimr-length applies to it.
:::

::: answer chk:dimr-achlioptas

1. Then $Q = r_1$ and $Q^2 = 1$, so $\lVert f(x) \rVert^2 = 1$ always.
2. If $a_j$ is odd, the factor $\mathbb{E}[r_j^{a_j}] = \mathbb{E}[r_j] = 0$ makes the product $0$.
:::

::: answer chk:dimr-keeps

1. Polarization needs $\lVert f(x + y) \rVert^2$ and $\lVert f(x - y) \rVert^2$: each bound on the inner product uses one bound for each sign.
2. $4783$ rows.
:::

::: answer chk:dimr-lsh

1. It makes the mean number $\mathbb{E}[F]$ of far points in the buckets of $q$ at most $L$, so that Markov's inequality applies.
2. The answers stay correct, but a query may compute up to $nL$ distances.
:::

::: answer chk:dimr-bit-sampling

1. $1 - 5/16 = 11/16$.
2. For $cr \ge d$ there are no far points, and $p_2 = 1 - cr/d \le 0$ gives no exponent $\rho$.
:::

::: answer chk:dimr-minhash

1. $\lvert \{2\} \rvert/\lvert \{1, 2, 3\} \rvert = 1/3$.
2. $\theta = \pi/2$, so $\frac12$.
:::

::: answer chk:dimr-known

1. $10^{6/2} = 1000$ against $10^{6/4} = 31.6$.
2. No: some set of points needs $\Omega(\varepsilon^{-2} \log n)$ dimensions for every map, linear or not.
:::

## Exercises

::: solution exr:dimr-mean
$\mathbb{E}[Z_i^2] = 1$, so $\mathbb{E}[Y] = k$. $\operatorname{Var}(Z_i^2) = 3 - 1 = 2$, and the $Z_i^2$ are independent, so $\operatorname{Var}(Y) = 2k$.
:::

::: solution exr:dimr-k-hundred
$D = 0.045 - 0.009 = 9/250$, and $4 \ln 100/D = 511.69$. So $k = 512$.
:::

::: solution exr:dimr-one-dim
$f(x)$ is standard normal, so the probability is $2(\Phi(\sqrt{3/2}) - \Phi(\sqrt{1/2})) = 0.2588$. One pair keeps its squared distance within $50\%$ only with this probability, and for many pairs the failures add up.
:::

::: solution exr:dimr-jaccard
$A \cap B = \{5, 6, 7\}$ and $A \cup B = \{1, \dots, 9\}$, so $J = 1/3$. By independence the three hashes all agree with probability $1/27$.
:::

::: solution exr:dimr-bit-three
$1 - 3/16 = 13/16$, and $(13/16)^4 = 28561/65536 = 0.4358$.
:::

::: solution exr:dimr-lower-vs-upper
Let $q(\varepsilon) = \ln(1 + \varepsilon) - \ln(1 - \varepsilon) - 2\varepsilon$, the log of the quotient of the right side by the left side. Then $q(0) = 0$ and $q'(\varepsilon) = 2/(1 - \varepsilon^2) - 2 \ge 0$. So $q \ge 0$, and the quotient is at least $1$.
:::

::: solution exr:dimr-pairs

1. The pairs $(i, j)$ and $(j, i)$ give the same event, and $i = j$ never fails.
2. A pair fails with probability at most $2n^{-a/2}$, so some pair fails with probability less than $n^{2 - a/2}$; $a = 8$ gives less than $n^{-2}$. For $n = 1000$ and $\varepsilon = 0.1$, $k = 11842$, as in the table for $n = 10^6$, since $8 \ln 10^3 = 4 \ln 10^6$.
:::

::: solution exr:dimr-sharp
Let $x = e_1$, $y = e_2$, $a = (x + y)/\sqrt2$, $b = (x - y)/\sqrt2$, and $f(a) = \sqrt{1 + \varepsilon}\,a$, $f(b) = \sqrt{1 - \varepsilon}\,b$. Then $\lVert f(x \pm y) \rVert^2 = 2(1 \pm \varepsilon)$, and polarization gives $\langle f(x), f(y) \rangle = (2(1 + \varepsilon) - 2(1 - \varepsilon))/4 = \varepsilon$.
:::

::: solution exr:dimr-angle-estimate

1. By @prop:dimr-simhash, $B$ is binomial with $k$ trials and $p = \theta/\pi$. So $\mathbb{E}[\hat\theta] = \pi p = \theta$ and $\operatorname{Var}(\hat\theta) = \pi^2 p(1 - p)/k = \theta(\pi - \theta)/k$.
2. Chebyshev gives $(\pi^2 \cdot \frac29/64)/(\pi/12)^2 = \frac12$. The exact value $0.1850$ is the sum of the binomial terms with $\lvert B/64 - \frac13 \rvert \ge \frac1{12}$; our program computes it.
:::

::: solution exr:dimr-minhash-rho

1. By @prop:dimr-minhash the collision probability is $J$. With $a = 1 - s_1$ and $c = (1 - s_2)/(1 - s_1)$, the proof of @prop:dimr-bit-sampling gives $\rho \le 1/c$.
2. $\rho = \ln 1.25/\ln 2.5 = 0.2435$; $\log_{2.5} 10^6 = 15.08$, so $k = 16$; $10^{6\rho}/0.8 = 36.15$, so $L = 37$.
:::

::: solution exr:dimr-compute
Our program (`TestSolutions` in `examples/D15/dimred`) finds:

| $k$ | Smallest | Largest | $\varepsilon$ |
| --- | --- | --- | --- |
| $332$ | $-0.3326$ | $0.3874$ | $0.5$ |
| $1595$ | $-0.1577$ | $0.1789$ | $0.2$ |
| $5921$ | $-0.0773$ | $0.0852$ | $0.1$ |

All changes lie within $\pm\varepsilon$, as @thm:dimr-jl allows.
:::

::: solution exr:dimr-fourth-moment
In $\mathbb{E}[Q^4] = \sum x_{j_1} x_{j_2} x_{j_3} x_{j_4} \mathbb{E}[r_{j_1} r_{j_2} r_{j_3} r_{j_4}]$ only tuples whose indices pair up count. So $\mathbb{E}[Q^4] = \sum_j x_j^4 + 3\sum_{j \ne l} x_j^2 x_l^2 = 3(\sum_j x_j^2)^2 - 2\sum_j x_j^4$. For $x = \frac12(1, 1, 1, 1)$ this is $3 - \frac12 = \frac52$.
:::

::: solution exr:dimr-tables

1. Let $K = \log_{1/p_2} n$. If $p_2^k \le 1/n$, then $k \ge K$ and $W(k) \ge p_1^{-K} = n^\rho$. If $p_2^k \ge 1/n$, then $k \le K$, and $n(p_2/p_1)^k$ falls in $k$, so $W(k) \ge n (p_2/p_1)^K = n^\rho$.
2. $p_2^K = 1/n$ gives $W(K) = 2n^\rho$. The space is $nL = O(n^{1 + \rho})$ entries.
:::

::: solution exr:dimr-simplex-lower

1. Let $u_i = f(e_i)$. The map $f$ is linear, so $f(0) = 0$. By @eq:dimr-jl for the pairs $0, e_i$ and $e_i, e_j$, $\lVert u_i \rVert^2$ lies in $[1 - \varepsilon, 1 + \varepsilon]$ and $\lVert u_i - u_j \rVert^2$ in $[2(1 - \varepsilon), 2(1 + \varepsilon)]$. So $2\langle u_i, u_j \rangle = \lVert u_i \rVert^2 + \lVert u_j \rVert^2 - \lVert u_i - u_j \rVert^2$ lies in $[-4\varepsilon, 4\varepsilon]$. Since $\lVert u_i \rVert \lVert u_j \rVert \ge 1 - \varepsilon > 0$, $\lvert \langle v_i, v_j \rangle \rvert \le 2\varepsilon/(1 - \varepsilon) = \delta$. Since $\varepsilon < \frac13$, $\delta < 1$. The Gram matrix $(\langle v_i, v_j \rangle)$ of $n$ vectors of $\mathbb{R}^k$ is symmetric and positive semidefinite, its diagonal entries are $1$, and its rank is at most $k$.
2. Let $\lambda_1, \dots, \lambda_r$ be the nonzero eigenvalues. Cauchy-Schwarz gives $n^2 = (\sum \lambda_i)^2 \le r \sum \lambda_i^2 = r \operatorname{tr}(A^2) \le r(n + n(n - 1)\eta^2)$.
3. The matrix $A_t$ with the entries $\langle v_i, v_j \rangle^t$ is symmetric and positive semidefinite, as a Gram matrix, with the diagonal entries $1$ and $\lvert a_{ij} \rvert \le \delta^t$ for $i \ne j$. By the multinomial theorem, $\langle v_i, v_j \rangle^t = \sum_\alpha \binom{t}{\alpha} v_i^\alpha v_j^\alpha$, a sum over the $\binom{k + t - 1}{t}$ exponents $\alpha \in \mathbb{N}^k$ with $\alpha_1 + \dots + \alpha_k = t$. Here $v_i^\alpha$ is the product of the coordinates of $v_i$ with the powers $\alpha_1, \dots, \alpha_k$. Each term is a matrix of rank at most $1$, so $\operatorname{rank} A_t \le \binom{k + t - 1}{t}$. The choice of $t$ gives $2t \ln(1/\delta) \ge \ln n$, so $\delta^{2t} \le 1/n$. Part 2 with $\eta = \delta^t$ gives $\operatorname{rank} A_t \ge n/(1 + (n - 1)/n) > n/2$.
4. Here $\delta = 2/9$. Part 2 gives $k \ge 10^6/(1 + (10^6 - 1) \cdot \frac{4}{81})$, which is $20.2496$ to four places, so $k \ge 21$. In part 3, $t = \lceil 4.59 \rceil = 5$ and $\binom{k + 4}{5} > 500000$; since $\binom{37}{5} = 435897$ and $\binom{38}{5} = 501942$, $k \ge 34$.
5. Since $t - 1 < \ln n/(2\ln(1/\delta))$, $(n/2)^{1/t} > \delta^{-2(t-1)/t} 2^{-1/t}$, which tends to $\delta^{-2}$. With $\delta \le 2/5$, $\delta^{-2}/e \ge 25/(4e) = 2.30$. So for large $n$, $(k + t - 1)/t > 2$, and $k > t \ge \ln n/(2\ln(1/\delta))$.

The method gives Alon's bound $\Omega(\varepsilon^{-2} \log n/\log(1/\varepsilon))$ [@larsen2017]. It cannot give $\varepsilon^{-2} \log n$: Larsen and Nelson note that nearly orthogonal unit vectors exist in $o(\varepsilon^{-2} \log n)$ dimensions when $\varepsilon < 2^{-\omega(\sqrt{\log n})}$, and these embed the simplex.
:::

::: solution exr:dimr-sparse

1. $f(x)_i = \sum_{\pi(j) = i} \sigma_j x_j$. The cross terms have mean $0$, so $\mathbb{E}[f(x)_i^2 \mid \pi] = \sum_{\pi(j) = i} x_j^2$. Sum over $i$.
2. Given $\pi(1)$, $m - 1$ of the other $d - 1$ places share its row. Then $\lVert f(x) \rVert^2 = (\sigma_1 + \sigma_2)^2/2$; otherwise it is $1$. For $m = 100$: $99/9999 = 1/101$.
3. Fix $\pi$. The signs $r_j = \sigma_j \sqrt d\, x_j$ are independent and uniform, and $f(x)_i = d^{-1/2} \sum_{\pi(j) = i} r_j = Q_i/\sqrt k$ with $Q_i = m^{-1/2} \sum_{\pi(j) = i} r_j$. The blocks are disjoint, so the $Q_i$ are independent copies of $Q$ for $\frac{1}{\sqrt m}(1, \dots, 1)$. The bound is @thm:dimr-achlioptas.
:::

::: solution exr:dimr-achlioptas-lower

1. $\varphi(y) = 1 - y + y^2/2 - e^{-y}$ has $\varphi(0) = 0$ and $\varphi'(y) = y - 1 + e^{-y} \ge 0$. Take $y = tQ^2$, $\mathbb{E}[Q^2] = 1$ and $\mathbb{E}[Q^4] \le 3$.
2. Markov's inequality for $e^{-t\sum Q_i^2}$ and independence.
3. $\psi(u) = u - u^2/2 + u^3/3 - \ln(1 + u)$ has $\psi(0) = 0$ and $\psi'(u) = u^3/(1 + u) \le 0$.
4. Both sides are polynomials of degree at most $9$. Our program checks the identity exactly at $20$ points.
5. On $(0, \frac14)$, $\frac32 s^2 + \frac{235}{24}s^3 + \frac{63}{2}s^5 \le (\frac38 + \frac{235}{384} + \frac{63}{512})s < \frac{21}{8}s$, so the bracket of $G$ exceeds $\frac16$. By parts 2 to 4, the bound is at most $e^{-kD/2}$. Without $u^3/3$ the gap gains $u^3/3 = -s^3/3 + O(s^4)$, while $G(s) = s^3/6 + O(s^4)$, so it turns negative for small $s$.
:::

::: solution exr:dimr-lean
Write $\varepsilon^2/2 - \varepsilon^3/3 = \varepsilon^2(3 - 2\varepsilon)/6$; both factors are positive.

```lean
import Mathlib

theorem dimr_D_pos (ε : ℝ) (h0 : 0 < ε) (h1 : ε < 1) :
    0 < ε ^ 2 / 2 - ε ^ 3 / 3 := by
  have h2 : 0 < ε ^ 2 := by positivity
  have h3 : 0 < 3 - 2 * ε := by linarith
  have h4 : ε ^ 2 / 2 - ε ^ 3 / 3 = ε ^ 2 * (3 - 2 * ε) / 6 := by ring
  rw [h4]
  exact div_pos (mul_pos h2 h3) (by norm_num)
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
