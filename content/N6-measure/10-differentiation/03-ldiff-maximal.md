---
title: The maximal function
---

The proof of the differentiation theorem must control all the averages at once, for all small radii. So we take the largest of them.

::: definition def:ldiff-maximal (Hardy-Littlewood maximal function)
Let $f \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$. The **Hardy-Littlewood maximal function** of $f$ is
$$ Mf(x) = \sup_{r > 0} A_r |f|(x) = \sup_{r > 0} \frac{1}{m(B(x, r))} \int_{B(x, r)} |f| \, dm , $$ {#eq:ldiff-maximal}
with values in $[0, \infty]$.
:::

By @prop:ldiff-continuous-averages each $A_r |f|$ is continuous, so $\{ Mf > \alpha \} = \bigcup_{r > 0} \{ A_r |f| > \alpha \}$ is open for each $\alpha$. So $Mf$ is lower semicontinuous, and in particular Borel measurable. From the definition, $M(f + g) \le Mf + Mg$ and $M(tf) = |t| \, Mf$, and $Mf \le L$ when $|f| \le L$ almost everywhere. @fig:ldiff-maximal draws $Mf$ for a Gaussian.

::: figure fig:ldiff-maximal {fig=n6-ldiff-maximal width=0.95}
The function $f(x) = e^{-x^2}$ (ink) and its maximal function $Mf$ (accent), computed with radii on a fine grid. $Mf(0) = 1$, and $Mf \ge f$. For large $|x|$ the best ball holds almost all the mass $\int f = \sqrt{\pi}$, and $Mf(x)$ behaves like $\frac{\sqrt{\pi}}{2 |x|}$ (dashed), but the ratio tends to $1$ slowly. At $x = 6$, $Mf(x) \approx 0.118$ and $\frac{\sqrt{\pi}}{12} \approx 0.148$.
:::

::: proposition prop:ldiff-maximal-not-integrable (The maximal function is not integrable)
Let $f \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$ be nonzero on a set of positive measure. Then there are $\kappa > 0$ and $R > 0$ with $Mf(x) \ge \kappa \, |x|^{-n}$ for $|x| \ge R$, and $Mf$ is not integrable on $\mathbb{R}^n$.
:::

::: proof
By monotone convergence $\int_{B(0, k)} |f| \to \int |f| > 0$, so $\beta = \int_{B(0, R)} |f| > 0$ for some $R$. If $|x| \ge R$, then $B(0, R) \subseteq B(x, 2|x|)$, so $Mf(x) \ge \beta / m(B(x, 2|x|)) = \kappa \, |x|^{-n}$ with $\kappa = \beta / (2^n m(B(0, 1)))$. On the shell $D_k = \{ 2^k R \le |x| < 2^{k+1} R \}$, of measure $(2^n - 1) \, 2^{kn} R^n \, m(B(0, 1))$, we have $|x|^{-n} > 2^{-(k+1)n} R^{-n}$. So $\int_{D_k} Mf \ge \kappa (1 - 2^{-n}) \, m(B(0, 1))$, the same positive number for every $k \ge 0$, and the shells are disjoint.
:::

So $Mf$ is not in $L^1$, even for $f \in L^1$. It is close, though. Markov's inequality gives $m\{ |f| > \alpha \} \le \frac{1}{\alpha} \lVert f \rVert_1$ (@prop:lint-markov), and $Mf$ satisfies the same bound up to a constant.

::: theorem thm:ldiff-maximal-inequality (Hardy-Littlewood maximal inequality)
For $f \in L^1(\mathbb{R}^n)$ and $\alpha > 0$,
$$ m\{ Mf > \alpha \} \le \frac{3^n}{\alpha} \lVert f \rVert_1 . $$ {#eq:ldiff-weak-type}
:::

::: proof
Let $E = \{ Mf > \alpha \}$, an open set, and let $K \subseteq E$ be compact. For each $x \in K$ there is a radius $r_x$ with $A_{r_x} |f|(x) > \alpha$, that is,
$$ m(B(x, r_x)) < \frac{1}{\alpha} \int_{B(x, r_x)} |f| \, dm . $$
The open balls $B(x, r_x)$ cover $K$, so finitely many of them cover $K$. Part 1 of @thm:ldiff-vitali-lemma gives disjoint balls $B_1, \dots, B_j$ among these with
$$ m(K) \le 3^n \sum_{l=1}^{j} m(B_l) \le \frac{3^n}{\alpha} \sum_{l=1}^{j} \int_{B_l} |f| \, dm \le \frac{3^n}{\alpha} \lVert f \rVert_1 . $$
By @thm:omeas-regularity, which holds on $\mathbb{R}^n$ by @sec:omeas-rn, there is for each $\varepsilon > 0$ a closed $F \subseteq E$ with $m(E \setminus F) < \varepsilon$. The compact sets $F \cap \{ |x| \le k \}$ have measures increasing to $m(F)$, so $m(E) \le \frac{3^n}{\alpha} \lVert f \rVert_1 + \varepsilon$ for every $\varepsilon$.
:::

A bound $m\{ |Tf| > \alpha \} \le \frac{C}{\alpha} \lVert f \rVert_1$ for all $f$ and $\alpha > 0$ is a **weak type inequality** for the map $T$. The identity satisfies it with $C = 1$, by Markov's inequality. @fig:ldiff-weak-type checks @eq:ldiff-weak-type for one function.

::: figure fig:ldiff-weak-type {fig=n6-ldiff-weak-type width=0.95}
The function $f$ with two bumps $\max(0, 1 - 4|x|)$ and $\max(0, 1 - 2|x - 2|)$, with $\lVert f \rVert_1 = 0.75$ (ink), and $Mf$ (accent). For $\alpha = 0.3$ the set $\{ Mf > \alpha \}$ is the two thick segments on the axis, of total length about $1.45$. The bound of @eq:ldiff-weak-type is $3 \cdot 0.75 / 0.3 = 7.5$.
:::

For $p > 1$ the weak bounds for all $\alpha$ add up to a bound in $L^p$.

::: proposition prop:ldiff-maximal-lp (Maximal inequality in $L^p$)
Let $1 < p \le \infty$ and $f \in L^p(\mathbb{R}^n)$. Then $\lVert Mf \rVert_p \le C_p \lVert f \rVert_p$, with $C_\infty = 1$ and $C_p = 2 \big( \frac{3^n p}{p - 1} \big)^{1/p}$ for $p < \infty$.
:::

::: proof
The case $p = \infty$ is $Mf \le \lVert f \rVert_\infty$. Let $p < \infty$ and $\alpha > 0$. Split $f = f_1 + f_2$ with $f_1 = f \mathbf{1}_{\{ |f| > \alpha/2 \}}$. Then $|f_2| \le \alpha/2$, so $Mf \le Mf_1 + \frac{\alpha}{2}$, and $\{ Mf > \alpha \} \subseteq \{ Mf_1 > \alpha/2 \}$. Also $f_1 \in L^1$, since $|f_1| \le |f|^p (2/\alpha)^{p-1}$. By @thm:ldiff-maximal-inequality,
$$ m\{ Mf > \alpha \} \le \frac{2 \cdot 3^n}{\alpha} \int_{\{ |f| > \alpha/2 \}} |f| \, dm . $$
As in the proof of @prop:fub-layer-cake, Tonelli's theorem gives $\int (Mf)^p = p \int_0^\infty \alpha^{p-1} m\{ Mf > \alpha \} \, d\alpha$. With the bound and Tonelli again,
$$ \int (Mf)^p \, dm \le 2 \cdot 3^n p \int |f(x)| \int_0^{2|f(x)|} \alpha^{p-2} \, d\alpha \, dx = \frac{2^p \, 3^n p}{p - 1} \int |f|^p \, dm . $$
The inner integral is finite because $p > 1$.
:::

The proof fails for $p = 1$ only in the last step, where $\int_0 \alpha^{-1} \, d\alpha = \infty$, and @prop:ldiff-maximal-not-integrable shows that no bound in $L^1$ holds.

The same ideas work for sequences. For $a_1, \dots, a_N$, put $a_j = 0$ for the other integers $j$, and let $Ma(i)$ be the largest average of $|a_j|$ over the windows $i - k \le j \le i + k$ with $k \ge 0$. The greedy choice of @alg:ldiff-vitali works for windows of integers, and gives $\#\{ i : 1 \le i \le N, \ Ma(i) > \alpha \} \le \frac{3}{\alpha} \sum_j |a_j|$.

::: algorithm alg:ldiff-maximal (Discrete maximal function)
1. given numbers $a_1, \dots, a_N$
2. set $S_0 = 0$ and $S_j = S_{j-1} + |a_j|$ for $j = 1, \dots, N$
3. for each $i$, let $Ma(i)$ be the largest value of $(S_{\min(i+k, N)} - S_{\max(i-k, 1) - 1}) / (2k + 1)$ for $k = 0, \dots, N$
4. return $Ma$
:::

```go file=examples/N6/maximal/maximal.go region=maximal
for i := range n {
    for k := 0; k <= n; k++ {
        lo, hi := max(i-k, 0), min(i+k+1, n)
        avg := (s[hi] - s[lo]) / float64(2*k+1)
        m[i] = max(m[i], avg)
    }
}
```

The prefix sums give each window sum in one step, so the algorithm takes $O(N^2)$ steps, against $O(N^3)$ for adding each window again. Windows with $k > N$ only add zeros, so they lower the average.

::: check chk:ldiff-maximal
1. Let $f = \mathbf{1}_{[0, 1]}$ on $\mathbb{R}$. Show that $Mf(3) \ge \frac16$ with the ball $B(3, 3)$.
2. Why is $Mf(x) \ge |f(x)|$ at each point where $f$ is continuous?
3. Find $Ma$ for the sequence $a = (0, 3, 0)$.
:::
