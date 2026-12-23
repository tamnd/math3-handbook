---
title: Weakly mixing extensions
---

A system is weakly mixing exactly if $T \times T$ is ergodic for $\mu \times \mu$ (@thm:wmx-forms). Relative to a factor we choose the two points on the same fiber. Let $\mathcal{Y}$ be an invariant σ-algebra. It belongs to a factor (@thm:edc-factors), so the measure $\lambda = \mu \times_{\mathcal{Y}} \mu$ of @def:edc-relative is defined. By @eq:edc-relative-integral it depends only on $\mathcal{Y}$, and $T \times T$ keeps it.

::: definition def:fmr-weakly-mixing-extension (Weakly mixing extension)
The system $(X, \mathcal{B}, \mu, T)$ is a **weakly mixing extension** of $\mathcal{Y}$, or of the factor that belongs to $\mathcal{Y}$, if $T \times T$ is ergodic for $\mu \times_{\mathcal{Y}} \mu$.
:::

Since $T$ is ergodic here, there is a second form: *each bounded $H$ on $X \times X$ that is invariant under $T \times T$ almost everywhere for $\lambda$ is a function of the factor*. This means that $H(x, x') = h(x)$ almost everywhere with a $\mathcal{Y}$-measurable $h$. If $T \times T$ is ergodic, then $H$ is constant. Conversely let $H(x, x') = h(x)$ be invariant. The first projection of $\lambda$ is $\mu$, so $h \circ T = h$ almost everywhere for $\mu$, and $h$ is constant. The second form is the right one for a map $T$ that is not ergodic.

Two extreme cases: over the trivial σ-algebra this is weak mixing. For $\mathcal{Y} = \mathcal{B}$ the measure $\lambda$ lives on the diagonal, so $\mathcal{B}$ is a weakly mixing extension of itself.

::: example ex:fmr-product (A rotation times a coin shift)
Let $R$ be the rotation of the circle by an irrational $\alpha$, and let $\sigma$ be the shift on $\{0, 1\}^{\mathbb{Z}}$ with the fair coin measure. Let $T = R \times \sigma$, and let $\mathcal{Y}$ be the σ-algebra of the first coordinate. By @exr:fmr-product $T$ is a weakly mixing extension of $\mathcal{Y}$. Let $A$ be the set of the $(x, y)$ with $x \in [0, 0.1)$ and $y_0 = 1$. For $n \ge 1$ the symbols $y_0, y_n, y_{2n}$ are independent. So with $c$ from @eq:fmr-rotation
$$ \mu(A \cap T^{-n}A \cap T^{-2n}A) = \tfrac18 \, c(n\alpha) , \qquad \text{and the means tend to } \tfrac18 \cdot 0.005 = 0.000625 . $$
We have $\mathbb{E}[1_A \mid \mathcal{Y}] = \frac12 1_{[0, 0.1)}(x)$. If we put this function in place of $1_A$, we get the same numbers $\frac18 c(n\alpha)$. The cube of $\mu(A) = 0.05$ is only $0.000125$.
:::

The example shows what is true in general: in the averages we may replace each function by its conditional expectation. First we need the case of two functions, on the fibers.

::: lemma lem:fmr-fiber-correlations (Correlations on the fibers)
Let $(X, \mathcal{B}, \mu, T)$ be a weakly mixing extension of $\mathcal{Y}$, let $f$ and $g$ be bounded, and let $\mathbb{E}[f \mid \mathcal{Y}] = 0$. Then
$$ \frac1N \sum_{n=0}^{N-1} \int \big\lvert \mathbb{E}[g \cdot U^n f \mid \mathcal{Y}] \big\rvert^2 \, d\mu \to 0 . $$ {#eq:fmr-fiber-correlations}
:::

::: proof
Let $F(x, x') = f(x) \overline{f(x')}$ and $G(x, x') = g(x) \overline{g(x')}$. By @eq:edc-correlation the integral is $\int G \cdot F \circ (T \times T)^n \, d\lambda$. Since $T \times T$ is ergodic for $\lambda$, the mean ergodic theorem says that the means tend to $\int G \, d\lambda \int F \, d\lambda$. By @eq:edc-relative-integral $\int F \, d\lambda = \int \lvert \mathbb{E}[f \mid \mathcal{Y}] \rvert^2 \, d\mu = 0$.
:::

::: theorem thm:fmr-weak-mixing-extension (Weakly mixing extensions)
Let $(X, \mathcal{B}, \mu, T)$ be standard, invertible and ergodic, and a weakly mixing extension of the invariant σ-algebra $\mathcal{Y}$.

1. For $m \ge 1$ and bounded $f_1, \dots, f_m$
$$ \frac1N \sum_{n=0}^{N-1} \Big( \prod_{j=1}^{m} U^{jn} f_j - \prod_{j=1}^{m} U^{jn} \mathbb{E}[f_j \mid \mathcal{Y}] \Big) \to 0 \quad \text{in } L^2(\mu) . $$ {#eq:fmr-replace}
2. If $\mathcal{Y}$ is SZ, then $\mathcal{B}$ is SZ.
:::

::: proof
*Part 1, one function without a mean on the fibers.* We consider the following claim for $m \ge 1$: if $\mathbb{E}[f_i \mid \mathcal{Y}] = 0$ for one $i \le m$, then the means of $u_n = \prod_{j \le m} U^{jn} f_j$ tend to $0$ in $L^2(\mu)$. The claim for $m$ implies part 1 for $m$. For the difference in @eq:fmr-replace is a sum of $m$ products of the same form, as in the proof of @lem:fmr-telescope. Each of them has a factor $U^{jn}(f_j - \mathbb{E}[f_j \mid \mathcal{Y}])$. We prove the claim by induction on $m$. We may suppose that $\lvert f_j \rvert \le 1$ for all $j$.

*One factor.* For $m = 1$ we have $\int f_1 \, d\mu = \int \mathbb{E}[f_1 \mid \mathcal{Y}] \, d\mu = 0$. Since $T$ is ergodic, the means of $U^n f_1$ tend to $0$ by the mean ergodic theorem.

*Differences.* Let $m \ge 2$, and suppose that the claim holds for $m - 1$ factors. Let $h \ge 0$ and $F_j = U^{jh} f_j \cdot \overline{f_j}$. Then $u_{n+h} \overline{u_n} = \prod_j U^{jn} F_j$. The map $T^n$ keeps the integral, so
$$ \langle u_{n+h}, u_n \rangle = \int F_1 \cdot \prod_{j=2}^{m} U^{(j-1)n} F_j \, d\mu . $$ {#eq:fmr-extension-differences}
The product has $m - 1$ factors, at the times $n, 2n, \dots, (m-1)n$. By part 1 for $m - 1$ we may replace $F_2, \dots, F_m$ by $F'_j = \mathbb{E}[F_j \mid \mathcal{Y}]$: this changes the means over $n$ only by a sequence that tends to $0$. The new product is $\mathcal{Y}$-measurable, so then we may also replace $F_1$ by $F'_1 = \mathbb{E}[F_1 \mid \mathcal{Y}]$, and the integral does not change. All these functions are at most $1$ in absolute value. So the new integral is at most $\int \lvert F'_i \rvert \, d\mu \le \lVert F'_i \rVert$ in absolute value, for each $n$. Hence the number $\gamma_h$ of @lem:wmx-van-der-corput satisfies
$$ \gamma_h \le b_{ih}^{1/2} \qquad \text{with} \qquad b_l = \int \big\lvert \mathbb{E}[\overline{f_i} \cdot U^l f_i \mid \mathcal{Y}] \big\rvert^2 \, d\mu . $$ {#eq:fmr-gamma}

*Means over the differences.* By @lem:fmr-fiber-correlations the means of $b_l$ tend to $0$. The numbers $b_l$ are not negative. With the inequality of Cauchy and Schwarz
$$ \frac1H \sum_{h=0}^{H-1} b_{ih}^{1/2} \le \Big( \frac1H \sum_{h=0}^{H-1} b_{ih} \Big)^{1/2} \le \Big( i \cdot \frac{1}{iH} \sum_{l=0}^{iH-1} b_l \Big)^{1/2} \to 0 \qquad (H \to \infty) . $$
So @lem:wmx-van-der-corput gives the claim for $m$.

*Part 2.* Let $\mu(A) > 0$ and $f = \mathbb{E}[1_A \mid \mathcal{Y}]$. Then $0 \le f \le 1$ and $\int f \, d\mu = \mu(A) > 0$. For $k = 1$ there is nothing to prove. For $k \ge 2$ take part 1 with $m = k - 1$ and $f_j = 1_A$ for all $j$, and take the scalar product with $1_A$. The difference of the means of
$$ \mu\big( A \cap T^{-n}A \cap \dots \cap T^{-(k-1)n}A \big) \qquad \text{and of} \qquad \int 1_A \cdot U^n f \cdots U^{(k-1)n} f \, d\mu $$
tends to $0$. The product $U^n f \cdots U^{(k-1)n} f$ is $\mathcal{Y}$-measurable, so the last integral is $\int f \cdot U^n f \cdots U^{(k-1)n} f \, d\mu$. By @eq:fmr-sz-functions the lower limit of its means is positive.
:::

For the trivial $\mathcal{Y}$ part 1 is @thm:wmx-multiple.

::: check chk:fmr-weak-mixing-extensions
1. Is the skew product $F(x, y) = (x + \alpha, y + x)$ a weakly mixing extension of its first coordinate?
2. Why does part 1 not follow at once from @lem:fmr-fiber-correlations for $m = 2$?
3. The proof needs $\gamma_h$ along the multiples of $i$. Where does the number $i$ come from?
:::
