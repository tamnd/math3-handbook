---
title: Sharp cuts
---

On the line we can also divide the frequencies without overlap. For an interval $I \subset \mathbb{R}$ let $S_I$ be the operator with the symbol $1_I$. For $I$ with the end points $a < b$ the modulation $M_a f(x) = e^{2\pi i a x} f(x)$ and the Hilbert transform give, as in @eq:hht-modulation,
$$ S_I = \frac i2 \big( M_a H M_{-a} - M_b H M_{-b} \big) . $$ {#eq:hlp-interval}
By @thm:hht-riesz the right side is a bounded operator on $L^p(\mathbb{R})$ for $1 < p < \infty$, and it defines $S_I$ there. For one interval this is all we need. For a list of intervals we need one bound for the whole list. The factors $M_a$ change neither $|f|$ nor $|Hf|$, so all intervals lead to the same operator $H$.

::: lemma lem:hlp-intervals (A list of intervals) {lean="none: new; Mathlib has no bound for the Hilbert transform on Lp"}
Let $1 < p < \infty$. There is $C_p$ such that for all bounded intervals $I_1, \dots, I_N$ and all $f_1, \dots, f_N \in L^p(\mathbb{R})$
$$ \Big\lVert \Big( \sum_{j=1}^N |S_{I_j} f_j|^2 \Big)^{1/2} \Big\rVert_p \le C_p \Big\lVert \Big( \sum_{j=1}^N |f_j|^2 \Big)^{1/2} \Big\rVert_p . $$ {#eq:hlp-intervals}
:::

::: proof
Let $a_j < b_j$ be the end points of $I_j$. By @eq:hlp-interval $|S_{I_j} f_j| \le \frac12 |H M_{-a_j} f_j| + \frac12 |H M_{-b_j} f_j|$. We apply @prop:hlp-marcinkiewicz-zygmund with $T = H$ to the list $(M_{-a_j} f_j)_j$, and then to the list $(M_{-b_j} f_j)_j$. In both cases the right side of @eq:hlp-marcinkiewicz-zygmund is that of @eq:hlp-intervals. So $C_p = \frac{B_p}{A_p} N_p$ is enough, with the norm $N_p$ of $H$.
:::

::: theorem thm:hlp-sharp (Sharp pieces) {lean="none: new; Mathlib has no bound for the Hilbert transform on Lp"}
Let $1 < p < \infty$, and for $j \in \mathbb{Z}$ let $D_j$ be the operator on $L^p(\mathbb{R})$ with the symbol $1_{\{2^j \le |\xi| < 2^{j+1}\}}$. There are $c_p, C_p > 0$ with
$$ c_p \lVert f \rVert_p \le \Big\lVert \Big( \sum_{j \in \mathbb{Z}} |D_j f|^2 \Big)^{1/2} \Big\rVert_p \le C_p \lVert f \rVert_p \qquad (f \in L^p(\mathbb{R})) . $$ {#eq:hlp-sharp}
:::

The smooth pieces help us here. The operator $D_j$ sees only $\Delta_j f$ and $\Delta_{j+1} f$, so the sharp cuts act on a list whose size we know.

::: proof
*Upper bound.* For $2^j \le |\xi| < 2^{j+1}$ the symbols of $\Delta_j$ and $\Delta_{j+1}$ have the sum $1$, by @eq:hlp-telescope. So $D_j f = D_j (\Delta_j f + \Delta_{j+1} f)$ for $f \in L^2 \cap L^p$, and for $f \in L^p$ because all these operators are bounded on $L^p$. The operator $D_j$ is a sum of $S_I$ for two intervals. For $|j| \le J$ we get from @lem:hlp-intervals
$$ \Big\lVert \Big( \sum_{|j| \le J} |D_j f|^2 \Big)^{1/2} \Big\rVert_p \le 2 C_p \Big\lVert \Big( \sum_{|j| \le J} |\Delta_j f + \Delta_{j+1} f|^2 \Big)^{1/2} \Big\rVert_p \le 4 C_p \lVert Sf \rVert_p , $$
and @thm:hlp-littlewood-paley bounds the right side. Let $J \to \infty$.

*Lower bound.* Let $D f$ be the square root in @eq:hlp-sharp. Let $f \in L^2 \cap L^p$, and let $h$ be a simple function that is $0$ outside a set of finite measure. The supports of the symbols are disjoint and cover all $\xi \ne 0$, so Plancherel's theorem gives
$$ \int f \, \overline{h} \, dx = \sum_j \int D_j f \, \overline{D_j h} \, dx , \qquad \Big| \int f \, \overline{h} \, dx \Big| \le \int Df \, Dh \, dx \le \lVert Df \rVert_p \, C_{p'} \lVert h \rVert_{p'} . $$
By @lem:hip-converse $\lVert f \rVert_p \le C_{p'} \lVert Df \rVert_p$. For $f \in L^p$ take $f_i \in L^2 \cap L^p$ with $f_i \to f$ in $L^p$. Then
$$ \lVert f_i \rVert_p \le C_{p'} \lVert Df_i \rVert_p \le C_{p'} \lVert Df \rVert_p + C_{p'} C_p \lVert f_i - f \rVert_p , $$
because $Df_i \le Df + D(f_i - f)$. For $i \to \infty$ the claim follows.
:::

For $p = 1$ the upper bound fails, and a single piece $D_0 f$ can have an infinite norm (@exr:hlp-sharp-endpoint). In $\mathbb{R}^n$ with $n \ge 2$ the operator with the symbol $1_{\{1 \le |\xi| < 2\}}$ is bounded on $L^p$ only for $p = 2$. This follows from a theorem of Fefferman, which Chapter 10 proves.

In @thm:hlp-sharp the intervals grow like powers of $2$. What happens for other intervals?

::: remark rem:hlp-rubio (Arbitrary intervals)
Let $I_1, I_2, \dots$ be any disjoint intervals of $\mathbb{R}$, and let $2 \le p < \infty$. The theorem of Rubio de Francia says that
$$ \Big\lVert \Big( \sum_j |S_{I_j} f|^2 \Big)^{1/2} \Big\rVert_p \le C_p \lVert f \rVert_p \qquad (f \in L^p(\mathbb{R})) $$ {#eq:hlp-rubio}
with a constant that does not depend on the intervals [@rubiodefrancia1985]. For $p = 2$ this is Plancherel's theorem. For $1 < p < 2$ it is false, and the intervals $[j, j + 1)$ show it. For these intervals @exr:hlp-arbitrary-intervals proves @eq:hlp-rubio for $p \ge 2$ and gives the counterexample for $p < 2$.
:::

::: check chk:hlp-sharp
1. Write $S_I$ for $I = [a, \infty)$ with $H$, and check the formula on the symbols.
2. Why does @eq:hlp-rubio have no lower bound for $p = 2$ in general? When does it have one?
3. Which step of the proof of @thm:hlp-sharp fails for pieces with the symbols $1_{[j, j+1)}$?
:::
