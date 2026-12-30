---
title: Exercises
---

::: exercise exr:dimr-mean {level=1}
Let $Y = Z_1^2 + \dots + Z_k^2$ with independent standard normal $Z_i$. Show that $\mathbb{E}[Y] = k$ and $\operatorname{Var}(Y) = 2k$. Use $\mathbb{E}[Z^4] = 3$ from @sec:dimr-achlioptas.
:::

::: exercise exr:dimr-k-hundred {level=1}
Compute $k = \lceil 4 \ln n/D \rceil$ of @thm:dimr-jl for $n = 100$ and $\varepsilon = 0.3$.
:::

::: exercise exr:dimr-one-dim {level=1}
Let $k = 1$, so $f(x) = \langle g, x \rangle$ with a standard normal vector $g$. For a unit vector $x$, compute the probability that $\lVert f(x) \rVert^2$ lies in $[\frac12, \frac32]$. Why does one row keep no distance well?
:::

::: exercise exr:dimr-jaccard {level=1}
Let $A = \{1, \dots, 7\}$ and $B = \{5, \dots, 9\}$. Compute $J(A, B)$. With what probability do three independent MinHash functions all give $h(A) = h(B)$?
:::

::: exercise exr:dimr-bit-three {level=1}
Two words of $16$ bits lie at the distance $3$. With what probability does bit sampling give them the same value? With what probability does $g = (h_1, \dots, h_4)$ with $4$ independent positions do so?
:::

::: exercise exr:dimr-lower-vs-upper {level=2}
Show that $(1 - \varepsilon)e^{\varepsilon} \le (1 + \varepsilon)e^{-\varepsilon}$ for $0 < \varepsilon < 1$. So the bound of @lem:dimr-chi-square for the lower tail is at most the bound for the upper tail.
:::

::: exercise exr:dimr-pairs {level=2}
1. The proof of @thm:dimr-jl uses $\binom{n}{2}$ events, not $n^2$. Why is this enough?
2. For which constant $a$ does $k \ge a \ln n/D$ make the failure probability less than $1/n^2$? Compute $k$ for $n = 1000$ and $\varepsilon = 0.1$, and compare with the table of @sec:dimr-keeps.
:::

::: exercise exr:dimr-sharp {level=2}
Show that the bound $\varepsilon$ in @prop:dimr-inner-product is reached. Find a linear $f : \mathbb{R}^2 \to \mathbb{R}^2$ and orthogonal unit vectors $x, y$ that satisfy the hypothesis with $\langle f(x), f(y) \rangle = \varepsilon$.
:::

::: exercise exr:dimr-angle-estimate {level=2}
Let $B$ be the number of $k$ independent SimHash functions that give $x$ and $y$ different values, and let $\hat\theta = \pi B/k$.

1. Show that $\mathbb{E}[\hat\theta] = \theta$ and $\operatorname{Var}(\hat\theta) = \theta(\pi - \theta)/k$.
2. Let $\theta = \pi/3$ and $k = 64$. Bound $\mathbb{P}(\lvert \hat\theta - \theta \rvert \ge \pi/12)$ by @thm:chebyshev-inequality, and compare with the exact value $0.1850$.
:::

::: exercise exr:dimr-minhash-rho {level=2}
Call two sets near if $J \ge s_1$ and far if $J \le s_2$, where $1 > s_1 > s_2 > 0$.

1. Show that MinHash has $p_1 = s_1$ and $p_2 = s_2$, and that $\rho \le (1 - s_1)/(1 - s_2)$.
2. For $s_1 = 0.8$, $s_2 = 0.4$ and $n = 10^6$, compute $\rho$, $k$ and $L$ of @thm:dimr-lsh.
:::

::: exercise exr:dimr-compute {level=2 compute=true}
Take the $1000$ points of @sec:dimr-opening with the seed $(2026, 7)$. Project them with Gaussian matrices with the numbers $k$ of @sec:dimr-keeps for $n = 10^3$, with the seed $(2026, k)$. Report the smallest and the largest relative change of a squared distance for each $k$, and compare with $\varepsilon$.
:::

::: exercise exr:dimr-fourth-moment {level=2}
Let $Q = r_1 x_1 + \dots + r_d x_d$ with independent random signs $r_j$ and a unit vector $x$. Show that $\mathbb{E}[Q^4] = 3 - 2\sum_j x_j^4$. Compute it for $x = \frac12(1, 1, 1, 1)$.
:::

::: exercise exr:dimr-tables {level=3}
With $k$ fixed, a query of @thm:dimr-lsh needs about $L = p_1^{-k}$ tables to meet a near point, and each table brings on average up to $n p_2^k$ far points. So the work is about $W(k) = p_1^{-k}(1 + n p_2^k)$.

1. Show that $W(k) \ge n^\rho$ for every real $k \ge 0$. Treat $p_2^k \le 1/n$ and $p_2^k \ge 1/n$ apart.
2. Show that $k = \log_{1/p_2} n$ gives $W(k) = 2n^\rho$. What is the space of the tables?
:::

::: exercise exr:dimr-simplex-lower {level=3}
Let $0 < \varepsilon < \frac13$ and $n \ge 2$. Suppose that a linear $f : \mathbb{R}^n \to \mathbb{R}^k$ satisfies @eq:dimr-jl for the $n + 1$ points $0, e_1, \dots, e_n$. Let $v_i = f(e_i)/\lVert f(e_i) \rVert$.

1. Show that $\lvert \langle v_i, v_j \rangle \rvert \le \delta = 2\varepsilon/(1 - \varepsilon) < 1$ for $i \ne j$.
2. Let $A$ be a symmetric positive semidefinite $n \times n$ matrix with $a_{ii} = 1$ and $\lvert a_{ij} \rvert \le \eta$ for $i \ne j$. Show that $\operatorname{rank} A \ge n/(1 + (n - 1)\eta^2)$. Use $(\operatorname{tr} A)^2 \le \operatorname{rank} A \cdot \operatorname{tr}(A^2)$.
3. The matrix with the entries $\langle v_i, v_j \rangle^t$ is the Gram matrix of the tensors $v_i^{\otimes t}$, which lie in a space of dimension $\binom{k + t - 1}{t}$. With $t = \lceil \ln n/(2 \ln(1/\delta)) \rceil$, show that $\binom{k + t - 1}{t} > n/2$.
4. Let $\varepsilon = 1/10$ and $n = 10^6$. Which bound on $k$ does part 2 give for $A = (\langle v_i, v_j \rangle)$, and which does part 3 give?
5. Use $\binom{m}{t} \le (em/t)^t$ to show that for each fixed $\varepsilon \le 1/6$ there is $c > 0$ with $k \ge c \ln n$ for all large $n$.
:::

::: exercise exr:dimr-sparse {level=3}
Let $d = mk$. Draw a map $\pi : \{1, \dots, d\} \to \{1, \dots, k\}$ uniformly among the maps that take each value exactly $m$ times, and independent random signs $\sigma_1, \dots, \sigma_d$. Let $R$ have the entry $\sigma_j$ at the place $(\pi(j), j)$ and zeros elsewhere, and let $f(x) = Rx$.

1. Show that $\mathbb{E}\lVert f(x) \rVert^2 = \lVert x \rVert^2$.
2. Let $x = (e_1 + e_2)/\sqrt 2$. Show that $\lVert f(x) \rVert^2$ is $0$ or $2$ with probability $(m - 1)/(d - 1)$. Compute it for $d = 10^4$ and $k = 100$.
3. Call a unit vector spread out if $\lvert x_j \rvert = 1/\sqrt d$ for all $j$. Show that for such $x$, $\lVert f(x) \rVert^2$ has the law of $(Q_1^2 + \dots + Q_k^2)/k$ in @sec:dimr-achlioptas, for a unit vector of $\mathbb{R}^m$. Conclude that $\mathbb{P}(\lVert f(x) \rVert^2 \ge 1 + \varepsilon) \le ((1 + \varepsilon)e^{-\varepsilon})^{k/2}$.
:::

::: exercise exr:dimr-achlioptas-lower {level=4}
Prove the lower tail of @thm:dimr-achlioptas in these steps, which follow Achlioptas [@achlioptas2003, Section 5].

1. Show that $e^{-y} \le 1 - y + y^2/2$ for $y \ge 0$. With @exr:dimr-fourth-moment, deduce that $\mathbb{E}[e^{-tQ^2}] \le 1 - t + 3t^2/2$ for $t > 0$.
2. Show that $\mathbb{P}(Q_1^2 + \dots + Q_k^2 \le (1 - \varepsilon)k) \le \bigl((1 - t + 3t^2/2) e^{t(1 - \varepsilon)}\bigr)^k$.
3. Show that $\ln(1 + u) \le u - u^2/2 + u^3/3$ for $-1 < u \le 0$.
4. Let $0 < s < \frac14$, $t = s$, $\varepsilon = 2s/(1 - 2s)$ and $u = -s + 3s^2/2$; then $t = \varepsilon/(2(1 + \varepsilon))$. Show that
$$ (1 - 2s)^3
    \Bigl( \frac{\varepsilon^3}{6} - \frac{\varepsilon^2}{4} - t(1 -
    \varepsilon) - u + \frac{u^2}{2} - \frac{u^3}{3} \Bigr) = G(s) , $$
where $G(s) = s^3\bigl(\frac16 + \frac{21}{8}s - \frac32 s^2 - \frac{235}{24}s^3 + \frac{147}{4}s^4 - \frac{63}{2}s^5 + 9s^6\bigr)$. A computer algebra system may help.
5. Show that $G(s) > 0$ on $(0, \frac14)$, and conclude the lower tail. Why does the step fail without the term $u^3/3$?
:::

::: exercise exr:dimr-lean {level=2 lean=true}
Prove in Lean that $D = \varepsilon^2/2 - \varepsilon^3/3$ is positive for every real $\varepsilon$ with $0 < \varepsilon < 1$. Only this inequality is formalized, not the lemma that uses it.

```lean
import Mathlib

theorem dimr_D_pos (ε : ℝ) (h0 : 0 < ε) (h1 : ε < 1) :
    0 < ε ^ 2 / 2 - ε ^ 3 / 3 := by
  sorry
```
:::

## Talk about it

- A friend says that a map from $10^4$ to $300$ dimensions must lose information. In what sense is this true, and why does it not contradict @sec:dimr-opening?
- @thm:dimr-lsh beats a full search only for large $n$. For bit sampling with $c = 2$, when is $kL$ larger than $n$?
- *Teach it.* Explain @prop:dimr-minhash at a blackboard in ten minutes. Start with two small sets, and show why the first element of the union is uniform.
- Project: store the sets of words of a few hundred short texts with MinHash tables, and find near copies. Record $k$, $L$, the seeds and the share of near pairs found.
