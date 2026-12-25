---
title: The weak bound
---

The transforms of integrable functions have no common bound in $L^1$, not even over a bounded set. Let $f(y) = \frac{1}{y \log^2 y}$ on $(0, \frac12)$ and $f = 0$ elsewhere. Then $\int_0^x f \, dy = \frac{1}{|\log x|}$ for $0 < x < \frac12$, so $f \in L^1$. Let $f_\delta = f$ on $(\delta, \frac12)$ and $f_\delta = 0$ elsewhere. These functions are in $L^1 \cap L^2$, and @lem:hht-away gives for $\delta < x < \frac12$
$$ |H f_\delta(-x)| = \frac1\pi \int_\delta^{1/2} \frac{f(y)}{x + y} \, dy \ge \frac{1}{2 \pi x} \int_\delta^x f(y) \, dy = \frac{1}{2 \pi x} \Big( \frac{1}{|\log x|} - \frac{1}{|\log \delta|} \Big) . $$ {#eq:hht-not-integrable}
For $\delta \to 0$ the right side increases to $\frac{1}{2 \pi x |\log x|}$, which is not integrable near $0$. So the integral of $|H f_\delta|$ over $(-\frac12, 0)$ tends to $\infty$, while $\lVert f_\delta \rVert_1 \le \lVert f \rVert_1$. At $p = 1$ we therefore look for a bound in weak $L^1$ (@def:hmx-weak-lp). First we need the kernel away from the support.

::: lemma lem:hht-away (Values away from the support) {lean="none: Mathlib has no Hilbert transform"}
Let $1 < p < \infty$, let $f \in L^p(\mathbb{R})$, and let $f = 0$ almost everywhere on an open set $J$. Then
$$ Hf(x) = \frac1\pi \int_{\mathbb{R}} \frac{f(y)}{x - y} \, dy \qquad \text{for almost every } x \in J . $$ {#eq:hht-away}
The integral converges absolutely for every $x \in J$.
:::

::: proof
Let $x \in J$, and let $(x - \delta, x + \delta) \subseteq J$. On the set $|x - y| \ge \delta$ the function $\frac{1}{x - y}$ is in $L^{p'}$. So the integral converges by Hölder's inequality, and it depends continuously on $f$ in $L^p$.

Let first $f \in L^1 \cap L^2$. For $\varepsilon < \delta$ the truncated integral of @prop:plch-principal-value at $x$ is the integral @eq:hht-away over $|x - y| < \frac1\varepsilon$. So it converges to the full integral for every $x \in J$. It also converges to $Hf$ in $L^2$, so a subsequence converges to $Hf$ almost everywhere.

In general let $f_k = f$ where $|f| \le k$ and $|x| \le k$, and $f_k = 0$ elsewhere. Then $f_k \to f$ in $L^p$. The integrals converge for every $x \in J$, and $Hf_k \to Hf$ in $L^p$, so again almost everywhere for a subsequence.
:::

## Kolmogorov's theorem

::: theorem thm:hht-kolmogorov (Kolmogorov) {lean="none: Mathlib has no weak bound for the Hilbert transform"}
1. For all complex $f \in L^1(\mathbb{R}) \cap L^2(\mathbb{R})$ and $\alpha > 0$
$$ |\{ |Hf| > \alpha \}| \le \frac{9}{\alpha} \, \lVert f \rVert_1 . $$ {#eq:hht-weak}
2. There is exactly one linear operator $H$ from $L^1(\mathbb{R})$ to the measurable functions that satisfies @eq:hht-weak for all $f \in L^1(\mathbb{R})$ and agrees with the Hilbert transform on $L^1 \cap L^2$. It agrees with the operator of @thm:hht-riesz on $L^1 \cap L^p$ for $1 < p < \infty$, and @lem:hht-away holds for $p = 1$ too.
:::

The idea is to divide $f$ into a good part $g$ and a bad part $b$. The good part is bounded by $\alpha$, and the $L^2$ norm controls it. The bad part lives on a small set, a union of intervals, and it has the integral $0$ over each of them. The integral $0$ makes the transform of each piece small at a distance from its interval.

::: proof
*Step 1: the parts.* We apply the rising sun lemma (@lem:hmx-rising-sun) to $f$ and $\alpha$. It gives disjoint bounded open intervals $I_j$ with union $E$ and
$$ \frac{1}{|I_j|} \int_{I_j} |f| \, dx = \alpha , \qquad |E| = \sum_j |I_j| \le \frac1\alpha \lVert f \rVert_1 . $$
Here $E = \{ M_+ f > \alpha \}$, and $M_+ f(x)$ is the supremum of the means of $|f|$ over the intervals $(x, x + h)$ with $h > 0$. Outside $E$ we have $M_+ f \le \alpha$, so $|f| \le \alpha$ almost everywhere there, by @thm:ldiff-lebesgue-differentiation. Let $m_j$ be the mean of $f$ over $I_j$, so $|m_j| \le \alpha$. Put
$$ g = f \text{ outside } E , \quad g = m_j \text{ on } I_j , \qquad b_j = (f - m_j) 1_{I_j} , \quad b = \sum_j b_j = f - g . $$
Then $|g| \le \alpha$ and $\lVert g \rVert_1 \le \lVert f \rVert_1$. Also $\int b_j = 0$ and $\lVert b_j \rVert_1 \le 2 \int_{I_j} |f|$. @fig:hht-pieces shows an example. As $f$ and $g$ are in $L^2$ and the intervals are disjoint, the series of the $b_j$ converges in $L^2$. If $|Hf| > \alpha$, then $|Hg| > \frac\alpha2$ or $|Hb| > \frac\alpha2$.

*Step 2: the good part.* By Markov's inequality
$$ |\{ |Hg| > \tfrac\alpha2 \}| \le \frac{4}{\alpha^2} \lVert Hg \rVert_2^2 = \frac{4}{\alpha^2} \lVert g \rVert_2^2 \le \frac{4}{\alpha^2} \, \alpha \lVert g \rVert_1 \le \frac4\alpha \lVert f \rVert_1 . $$

*Step 3: the bad part.* Let $c_j$ be the center of $I_j$, $2 r_j$ its length, and $2 I_j$ the interval with the center $c_j$ and the length $4 r_j$. The union of the $2 I_j$ has measure at most $2 |E| \le \frac2\alpha \lVert f \rVert_1$. For almost every $x \notin 2 I_j$ we have, by @lem:hht-away and $\int b_j = 0$,
$$ |H b_j(x)| = \Big| \frac1\pi \int_{I_j} b_j(y) \Big( \frac{1}{x - y} - \frac{1}{x - c_j} \Big) dy \Big| \le \frac1\pi \int_{I_j} |b_j(y)| \frac{|y - c_j|}{|x - y| \, |x - c_j|} \, dy \le \frac{2 r_j}{\pi |x - c_j|^2} \lVert b_j \rVert_1 , $$ {#eq:hht-cancel}
because $|y - c_j| < r_j$ and $|x - y| \ge \frac12 |x - c_j|$. The integral of $2 r_j |x - c_j|^{-2}$ over $|x - c_j| > 2 r_j$ is $2$. So
$$ \int_{\mathbb{R} \setminus 2 I_j} |H b_j| \, dx \le \frac2\pi \lVert b_j \rVert_1 \le \frac4\pi \int_{I_j} |f| \, dx . $$
The series of the $b_j$ converges to $b$ in $L^2$, so the partial sums of $\sum H b_j$ have a subsequence that converges to $Hb$ almost everywhere. So $|Hb| \le \sum_j |H b_j|$ almost everywhere, and the integral of $|Hb|$ outside $\bigcup_j 2 I_j$ is at most $\frac4\pi \lVert f \rVert_1$. Markov's inequality gives
$$ |\{ |Hb| > \tfrac\alpha2 \}| \le \frac2\alpha \lVert f \rVert_1 + \frac{8}{\pi \alpha} \lVert f \rVert_1 . $$
The sum of all terms is $\big( 6 + \frac8\pi \big) \frac1\alpha \lVert f \rVert_1$, and $6 + \frac8\pi < 9$.

*Step 4: the extension.* Let $f \in L^1$, and let $f_n \in L^1 \cap L^2$ with $\lVert f_{n+1} - f_n \rVert_1 \le 4^{-n}$ and $f_n \to f$ in $L^1$. By part 1 the set where $|H f_{n+1} - H f_n| > 2^{-n}$ has measure at most $9 \cdot 2^{-n}$. So by @prop:mct-borel-cantelli the sequence $H f_n$ converges almost everywhere to a function $Hf$. Outside a set of measure at most $18 \cdot 2^{-n}$ we have $|Hf - H f_n| \le 2^{1-n}$, so it converges in measure too. If $f_n'$ is another sequence of this kind, $H(f_n - f_n') \to 0$ in measure by part 1, so $Hf$ does not depend on the sequence, and $H$ is linear. For $0 < \delta < \alpha$
$$ |\{ |Hf| > \alpha \}| \le |\{ |H f_n| > \alpha - \delta \}| + |\{ |Hf - H f_n| > \delta \}| . $$
We let $n \to \infty$ and then $\delta \to 0$, and obtain @eq:hht-weak. An operator with the properties of part 2 satisfies $H f_n \to Hf$ in measure, so it is unique.

For $f \in L^1 \cap L^p$ and for the claim of @lem:hht-away we use the functions $f_k$ from the proof of that lemma. They converge to $f$ in $L^1$, and in $L^p$ if $f \in L^p$. For $x \in J$ the kernel $\frac{1}{x - y}$ is bounded on $|x - y| \ge \delta$, so the integrals converge.
:::

::: figure fig:hht-pieces {fig=n13-hht-pieces width=0.95}
The two parts at the height $\alpha = 2$. Left: the step function $f$ with the values $0, 0, 1, 4, 0, 0, 3, 0$ on $[0, 8)$, and the intervals $(1.5, 4)$ and $(5.5, 7)$ of the rising sun lemma (thick on the axis). Middle: the good part, with $\lVert g \rVert_2^2 = 16 = \alpha \lVert f \rVert_1$. Right: the bad part. Its integral over each interval is $0$.
:::

::: remark rem:hht-l1 (What is left in $L^1$)
For $f \in L^1$ the function $Hf$ is finite almost everywhere, and by @prop:hmx-kolmogorov the power $|Hf|^q$ is integrable over each bounded set for $0 < q < 1$. For the function $f$ of @eq:hht-not-integrable, $|Hf(-x)| \ge \frac{1}{2 \pi x |\log x|}$ near $0$, so $q = 1$ is not allowed. $H$ is of weak type $(1, 1)$ and of strong type $(2, 2)$. So @thm:hip-marcinkiewicz proves @thm:hht-riesz again for $1 < p < 2$, and duality gives $p > 2$. Chapter 4 follows this way in $\mathbb{R}^n$, where there is no identity for the square.
:::

::: check chk:hht-weak
1. Where does the proof use that $\int b_j = 0$?
2. Use the block $1_{[0,1]}$ to show that the number $9$ in @eq:hht-weak cannot be replaced by a number below $\frac2\pi$.
3. In the proof the function $f$ may be complex. Which function does the rising sun lemma see?
:::
