---
title: The inequality of Eilenberg
---

A set of area $1$ in the plane can have some long slices, but not many. The area of a set bounds the integral of the lengths of its slices. Eilenberg's inequality says this for sets of any dimension $s$, whole or not, and for slices by the level sets of any Lipschitz map. The set is arbitrary, so we need an integral for functions that may fail to be measurable. For $g \colon \mathbb{R}^k \to [0, \infty]$ the *upper integral* is
$$ \int^* g(y) \, dy = \inf \Big\{ \int h(y) \, dy : h \ge g , \ h \text{ measurable} \Big\} . $$ {#eq:arco-upper-integral}
For measurable $g$ it is the integral.

::: theorem thm:arco-eilenberg (Eilenberg's inequality)
Let $k \ge 1$ be a whole number and $s \ge k$ a real number. Let $A \subset \mathbb{R}^n$ be any set, and let $f \colon A \to \mathbb{R}^k$ be Lipschitz. Then
$$ \int^*_{\mathbb{R}^k} \mathcal{H}^{s-k} \big( A \cap f^{-1}(y) \big) \, dy \le \frac{\omega_{s-k} \, \omega_k}{\omega_s} \operatorname{Lip}(f)^k \, \mathcal{H}^s(A) . $$ {#eq:arco-eilenberg}
:::

This is **Eilenberg's inequality**. For $s = k$ the measure $\mathcal{H}^0$ counts points, and $\omega_0 = 1$, so the constant is $1$. On the right we use $0 \cdot \infty = 0$.

::: proof
Let $L = \operatorname{Lip}(f)$. If $L = 0$, then $f$ is constant, and the slice is empty for all $y$ but one. Both sides are $0$. If $L > 0$ and $\mathcal{H}^s(A) = \infty$, there is nothing to prove. So let $L > 0$ and $\mathcal{H}^s(A) < \infty$.

For $j \in \mathbb{N}$ cover $A$ by countably many sets $U_1, U_2, \dots$ with diameters at most $\frac1j$ and with
$$ \frac{\omega_s}{2^s} \sum_i (\operatorname{diam} U_i)^s \le \mathcal{H}^s(A) + \frac1j . $$ {#eq:arco-eilenberg-cover}
We may leave out the sets that do not meet $A$. Let $V_i$ be the closure of $f(A \cap U_i)$ in $\mathbb{R}^k$ (@fig:arco-eilenberg). It is compact, and $\operatorname{diam} V_i \le L \operatorname{diam} U_i$. Put
$$ g_j(y) = \frac{\omega_{s-k}}{2^{s-k}} \sum_i (\operatorname{diam} U_i)^{s-k} \, 1_{V_i}(y) , $$ {#eq:arco-eilenberg-function}
a Borel function on $\mathbb{R}^k$. For fixed $y$ the slice $A \cap f^{-1}(y)$ is covered by those $U_i$ with $y \in V_i$. So $\mathcal{H}^{s-k}_{1/j}(A \cap f^{-1}(y)) \le g_j(y)$, and for $j \to \infty$
$$ \mathcal{H}^{s-k}(A \cap f^{-1}(y)) \le \liminf_{j \to \infty} g_j(y) . $$
The right side is a Borel function of $y$. By Fatou's lemma (@thm:mct-fatou) the upper integral is at most $\liminf_j \int g_j$.

The set $V_i$ lies in $\mathbb{R}^k$. The isodiametric inequality (@thm:hcov-isodiametric) gives $|V_i| \le \omega_k 2^{-k} (L \operatorname{diam} U_i)^k$. So
$$ \int g_j \, dy \le \frac{\omega_{s-k} \, \omega_k}{2^s} L^k \sum_i (\operatorname{diam} U_i)^s \le \frac{\omega_{s-k} \, \omega_k}{\omega_s} L^k \Big( \mathcal{H}^s(A) + \frac1j \Big) . $$
For $j \to \infty$ we get @eq:arco-eilenberg.
:::

::: figure fig:arco-eilenberg {fig=n20-arco-eilenberg width=0.8}
The idea of the proof for $f(x, y) = x$. The sets $U_i$ cover the curve $A$, and the bars are the shadows $V_i$ of the pieces $A \cap U_i$. The dashed line over a point $y$ meets $A$ only in sets $U_i$ with $y \in V_i$. So these sets cover the slice, and their number is the number of the shadows over $y$.
:::

The proof counts each covering set in the integral with the size of its shadow. We use two consequences.

- If $\mathcal{H}^s(A) = 0$, then $\mathcal{H}^{s-k}(A \cap f^{-1}(y)) = 0$ for almost every $y$.
- If $\mathcal{H}^s(A) < \infty$, then $\mathcal{H}^{s-k}(A \cap f^{-1}(y)) < \infty$ for almost every $y$.

So a set of dimension $s$ has slices of dimension at most $s - k$ over almost every $y$. For a single $y$ this can fail: a segment has dimension $1$, and one of its slices by parallel lines can be the whole segment.

::: example ex:arco-circle-slices (Points of a circle over a line)
Let $A$ be the unit circle and $f(x, y) = x$, with $s = k = 1$. For $|x| < 1$ the slice has two points. The left side of @eq:arco-eilenberg is $2 \cdot 2 = 4$, and the right side is $2\pi$. The inequality is strict, because $f$ shortens the parts of the circle that are not horizontal. In general a curve of length $\ell$ meets the vertical lines over an interval of length $w$ in at most $\frac{\ell}{w}$ points on average.
:::

::: example ex:arco-nonmeasurable (Why an upper integral)
Let $E \subset [0, 1]$ be a set that is not Lebesgue measurable, and $A = E \times \{0\} \subset \mathbb{R}^2$. For $f(x, y) = x$ and $s = k = 1$ the slice function is $1_E$, which is not measurable. The upper integral is the outer measure of $E$. The right side has the same value. So equality holds in @eq:arco-eilenberg.
:::

For a measurable set $A \subset \mathbb{R}^n$ and $s = n$ the coarea formula of the next section gives a better constant, $1$ in place of $\frac{\omega_{n-k} \omega_k}{\omega_n}$. The proof of that formula needs Eilenberg's inequality, but not its exact constant.

::: check chk:arco-eilenberg
1. Where does the proof use that the target is $\mathbb{R}^k$ and not a larger space?
2. Let $A \subset \mathbb{R}^2$ have $\mathcal{H}^{3/2}(A) < \infty$. What do you know about the intersections of $A$ with the lines $x_1 = c$?
3. What does the theorem say about $f(A)$ for $s = k$?
:::
