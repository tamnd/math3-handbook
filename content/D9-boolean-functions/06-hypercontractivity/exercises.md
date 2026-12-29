---
title: Exercises
---

::: exercise exr:hypc-one-bit {level=1}
Let $f = a + b x$ on one bit. Show that $\mathbb{E}[f^4] = a^4 + 6 a^2 b^2 + b^4$ and that $\mathbb{E}[f^4] \le 2 \, \mathbb{E}[f^2]^2$, with equality exactly when $\lvert a \rvert = \lvert b \rvert$. Compare with the constant $9$ of @lem:hypc-bonami for $k = 1$.
:::

::: exercise exr:hypc-degree-zero {level=1}
Check @lem:hypc-bonami for $k = 0$. Then follow its proof for $n = 1$ and $f = a + b x$. What are $g$, $h$, $G$ and $H$? Which inequalities of the proof are equalities here, and which lose?
:::

::: exercise exr:hypc-largest-rho {level=1}
By @thm:hypc-main, what is the largest $\rho$ with $\lVert T_\rho f \rVert_6 \le \lVert f \rVert_2$ for all $f$? And with $\lVert T_\rho f \rVert_4 \le \lVert f \rVert_{4/3}$? For $\rho = \frac{1}{2}$ and $p = 2$, which $q$ does the theorem allow?
:::

::: exercise exr:hypc-indicator-norm {level=1}
Let $A \subseteq \{-1, 1\}^n$ with $\alpha = \mu(A) > 0$. Show that $\lVert 1_A \rVert_p = \alpha^{1/p}$ for $1 \le p < \infty$, and that this increases with $p$ when $\alpha < 1$, as @prop:lsp-inclusions says.
:::

::: exercise exr:hypc-point-noise {level=1}
Let $a \in \{-1, 1\}^n$ and $f = 2^n 1_{\{a\}}$. Show that $T_\rho f(x) = (1 + \rho)^{n - d} (1 - \rho)^d$, where $d$ is the number of $i$ with $x_i \ne a_i$. Show that $\lVert T_\rho f \rVert_4 \le \lVert f \rVert_2$ holds exactly when $\rho^4 + 6 \rho^2 \le 3$. Find the largest such $\rho \ge 0$, and compare it with $1/\sqrt{3}$.
:::

::: exercise exr:hypc-real-fkn {level=1}
Let $f = (x_1 + x_2)/\sqrt{2}$. Show that $W^1[f] = 1$ and that $\Pr[f(x) \ne s x_i] = 1$ for each $i$ and each sign $s$. Which steps of the proof of @thm:hypc-fkn break down for this $f$?
:::

::: exercise exr:hypc-sixth {level=2}
Show that $\mathbb{E}[f^6] \le 125^k \, \mathbb{E}[f^2]^3$ for every $f$ of degree at most $k$. For $\ell = (x_1 + \dots + x_n)/\sqrt{n}$, show that $\mathbb{E}[\ell^6] = 15 - 30/n + 16/n^2$, and compare with $125$.
:::

::: exercise exr:hypc-two-sets {level=2}
Let $A, B \subseteq \{-1, 1\}^n$ have the measures $\alpha$ and $\beta$, let $0 \le \rho \le 1$, and let $(x, y)$ be a $\rho$-correlated pair. Show that $\Pr[x \in A, \ y \in B] \le (\alpha \beta)^{1/(1 + \rho)}$. For which $\alpha$ and $\beta$ is this bound smaller than the trivial bound $\min(\alpha, \beta)$?
:::

::: exercise exr:hypc-level-one-sharp {level=2}
Let $A \subseteq \{-1, 1\}^n$ with $0 < \alpha = \mu(A) < 1$. Show that $\operatorname{Stab}_\rho[1_A] \ge \alpha^2 + \rho \, W^1[1_A]$ for $0 < \rho \le 1$. With @prop:hypc-small-set and $\rho \to 0$, deduce $W^1[1_A] \le 2 \alpha^2 \ln(1/\alpha)$. Why is this better than @prop:hypc-level-k for $k = 1$?
:::

::: exercise exr:hypc-q-moments {level=2 compute=true}
Let $Q_n = \binom{n}{2}^{-1/2} \sum_{i < j} x_i x_j$ and $S = x_1 + \dots + x_n$. Show that $Q_n = (S^2 - n) / (2 \binom{n}{2}^{1/2})$. Compute $\mathbb{E}[Q_n^4]$ exactly for $n = 3, \dots, 12$ from the law of $S$. Compare with the bound $81$ of @lem:hypc-bonami and with the limit $15$.
:::

::: exercise exr:hypc-nonzero {level=2}
Let $f \ne 0$ have degree at most $k$. Show with @lem:hypc-bonami and the inequality of Cauchy and Schwarz, applied to $f^2$ and $1_{\{f \ne 0\}}$, that $\Pr[f(x) \ne 0] \ge 9^{-k}$. Which value of $\theta$ in @cor:hypc-anticoncentration gives the same bound? Compare with @lem:dsen-nonzero.
:::

::: exercise exr:hypc-triangles {level=2}
Let $m \ge 3$. Give each edge $e$ of the complete graph on $m$ vertices an independent uniform sign $x_e$, and let $f$ be the sum of $x_{ij} x_{jk} x_{ik}$ over all triangles $\{i, j, k\}$. Show that $f$ has degree $3$ and $\mathbb{E}[f^2] = \binom{m}{3}$. Use @prop:hypc-tail to bound $\Pr[\lvert f \rvert \ge 100 \binom{m}{3}^{1/2}]$, and compare with the inequality of Chebyshev.
:::

::: exercise exr:hypc-duality {level=2}
Let $1 < q < \infty$ and $\rho \in \mathbb{R}$. Show that $\lVert T_\rho f \rVert_q \le \lVert f \rVert_2$ for all $f$ if and only if $\lVert T_\rho g \rVert_2 \le \lVert g \rVert_{q'}$ for all $g$. Deduce the pair $(\frac{3}{2}, 2)$ with $\rho = 1/\sqrt{2}$ from the pair $(2, 3)$.
:::

::: exercise exr:hypc-leave-set {level=2}
Let $\mu(A) = 2^{-20}$, let $x$ be uniform in $A$, and let $y$ be a $\rho$-correlated copy of $x$. Bound $\Pr[y \in A]$ for $\rho = \frac{1}{2}$ with @prop:hypc-small-set. For which $\rho$ is the bound at most $\frac{1}{2}$? With what probability does each bit flip then?
:::

::: exercise exr:hypc-unbounded {level=3}
Let $1 < p < q$ and $\rho > \sqrt{(p - 1)/(q - 1)}$. Show that there is no constant $C$ with $\lVert T_\rho f \rVert_q \le C \lVert f \rVert_p$ for all $n$ and all $f$ on $\{-1, 1\}^n$. Use products $\prod_{i \le n} (1 + \varepsilon x_i)$. For $p = 2$, $q = 4$, $\rho = 0.7$ and $\varepsilon = 0.2$, how large is the ratio for $n = 1000$?
:::

::: exercise exr:hypc-three-k {level=3}
Show that $\lVert f \rVert_2 \le 3^k \lVert f \rVert_1$ for every $f$ of degree at most $k$, with no tool but @lem:hypc-bonami and Hölder's inequality. Hint: write $f^2 = \lvert f \rvert^{2/3} \lvert f \rvert^{4/3}$ and use Hölder's inequality. Compute both norms for $\prod_{i \le k} (1 + x_i)$.
:::

::: exercise exr:hypc-reverse {level=4 source=odonnell2014}
This exercise proves a reverse form of the two-point inequality. For $0 < r \le 1$ and $f \ge 0$ put $\lVert f \rVert_r = \mathbb{E}[f^r]^{1/r}$, which is not a norm for $r < 1$.

1. For $0 < r < 1$ and $j \ge 1$, show that $\binom{r}{2j} = -r (1 - r) B_j(r)/(2j)!$ with $B_j(r) = \prod_{i=2}^{2j-1} (i - r) > 0$.
2. Let $0 < q < p < 1$ and $\rho = \sqrt{(1 - p)/(1 - q)}$. Show that $\lVert a + \rho b x \rVert_q \ge \lVert a + b x \rVert_p$ for $a > \lvert b \rvert$. Hint: raise to the power $p$, use $(1 + u)^\theta \ge 1 + \theta u$ for $\theta \ge 1$ and $u \ge -1$, and show that $(i - r)/\sqrt{1 - r}$ increases on $[0, 1)$ for $i \ge 2$.
3. Take as given the form for $n$ bits [@odonnell2014, Exercise 10.6]: for $f, g \ge 0$, $-1 < r, s \le 0$ and $0 \le \rho \le \sqrt{r s}$, $\mathbb{E}[f(x) g(y)] \ge \lVert f \rVert_{1+r} \lVert g \rVert_{1+s}$ for a $\rho$-correlated pair. Deduce $\Pr[x \in A, \ y \in B] \ge (\alpha \beta)^{1/(1 - \rho)}$ for $0 \le \rho < 1$.
:::

::: exercise exr:hypc-lean-one-bit {level=2 lean=true}
Prove in Lean the lemma of Bonami for one bit and degree $1$. The values of $a + b x$ are $a + b$ and $a - b$. Show that the mean of the fourth power is at most $9$ times the square of the mean of the second power.

```lean
import Mathlib.Tactic

theorem bonami_one_bit (a b : ℝ) :
    ((a + b) ^ 4 + (a - b) ^ 4) / 2 ≤ 9 * (((a + b) ^ 2 + (a - b) ^ 2) / 2) ^ 2 := by
  sorry
```
:::

## Talk about it

- A friend says that the lemma of Bonami is useless for Boolean functions, since $f^4 = f^2$ for them. Use @pit:hypc-boolean and the proof of @thm:hypc-fkn to answer.
- The constant $14$ of @thm:hypc-fkn is far from the best value $\frac{1}{4}$. When does a constant matter, and when does only the form $O(\varepsilon)$ matter?
- *Teach it.* Explain at a blackboard in ten minutes why $\rho = 1/\sqrt{3}$ is the right number for the pair $(2, 4)$. Do it first on one bit with $f = 1 + b x$, then by the induction of @thm:hypc-two-four.
