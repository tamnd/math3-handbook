---
title: The Calderón-Zygmund theorem
---

@thm:hcz-weak starts from a bound on $L^2$. For a convolution we now find this bound from the kernel itself. Let $K$ be a Borel function on $\mathbb{R}^n \setminus \{0\}$, and let $A > 0$. We use three conditions.
$$ |K(x)| \le A \, |x|^{-n} \qquad (x \ne 0) , $$ {#eq:hcz-size}
$$ \int_{|x| > 2|y|} |K(x - y) - K(x)| \, dx \le A \qquad (y \in \mathbb{R}^n) , $$ {#eq:hcz-smooth}
$$ \bigg| \int_{r < |x| < R} K(x) \, dx \bigg| \le A \qquad (0 < r < R) . $$ {#eq:hcz-cancel}
The first bounds the size, and the second is Hörmander's condition. The third is the condition of cancellation. By @eq:hcz-log it fails for $|x|^{-n}$, and it holds if $K$ has mean $0$ on each sphere around $0$.

The integral of $K(y) f(x - y)$ does not converge absolutely, so we cut out a ball around $0$. For $0 < \varepsilon < R$ let
$$ T_{\varepsilon,R} f(x) = \int_{\varepsilon < |y| < R} K(y) f(x - y) \, dy , \qquad T_\varepsilon f(x) = \int_{|y| > \varepsilon} K(y) f(x - y) \, dy . $$ {#eq:hcz-truncation}
These are the truncations of the convolution with $K$. The kernel of $T_{\varepsilon,R}$ is in $L^1$, so $T_{\varepsilon,R}$ maps each $L^p$ to itself. The norm that Young's inequality gives grows like $\log \frac R\varepsilon$. For $f \in L^p$ with $1 \le p < \infty$, $T_\varepsilon f(x)$ converges absolutely for each $x$ by Hölder's inequality, because $|y|^{-n} 1_{\{|y| > \varepsilon\}}$ is bounded and in $L^{p'}$.

## The bound on $L^2$

A cut makes a jump of the kernel. The jump costs only a constant, because it lies in shells whose radii have a bounded ratio.

::: lemma lem:hcz-truncated (Truncated kernels) {lean="none: new; Mathlib has no conditions on singular kernels"}
Let $K$ satisfy @eq:hcz-size and @eq:hcz-smooth, and let $k = K 1_{\{\varepsilon < |x| < R\}}$ with $0 < \varepsilon < R$. Then
$$ \int_{|x| > 2|y|} |k(x - y) - k(x)| \, dx \le (1 + 2 n \omega_n \log 3) \, A \qquad (y \in \mathbb{R}^n) . $$
:::

::: proof
Let $|x| > 2|y|$, so $\frac12 |x| < |x - y| < \frac32 |x|$. If both $x$ and $x - y$ lie in the shell $S = \{\varepsilon < |x| < R\}$, then the integrand is $|K(x - y) - K(x)|$, and these $x$ contribute at most $A$. If neither is in $S$, the integrand is $0$.

Let only $x$ be in $S$. Then $|x - y| \le \varepsilon$ or $|x - y| \ge R$, so $\varepsilon < |x| < 2 \varepsilon$ or $\frac23 R < |x| < R$. By @eq:hcz-size and @eq:hcz-log these $x$ contribute at most $A n \omega_n (\log 2 + \log \frac32) = A n \omega_n \log 3$. Let only $w = x - y$ be in $S$. Then $|x| \le \varepsilon$ or $|x| \ge R$, so $\varepsilon < |w| < \frac32 \varepsilon$ or $\frac12 R < |w| < R$. The contribution is again at most $A n \omega_n \log 3$.
:::

::: lemma lem:hcz-l2 (The truncations on $L^2$) {lean="none: new; Mathlib has no singular integrals"}
Let $K$ satisfy @eq:hcz-size, @eq:hcz-smooth and @eq:hcz-cancel. Then for all $0 < \varepsilon < R$ and $\xi \in \mathbb{R}^n$
$$ \bigg| \int_{\varepsilon < |x| < R} K(x) \, e^{-2\pi i x \cdot \xi} \, dx \bigg| \le C_n A . $$ {#eq:hcz-l2}
So $\lVert T_{\varepsilon,R} f \rVert_2 \le C_n A \lVert f \rVert_2$ for all $f \in L^2(\mathbb{R}^n)$.
:::

The proof is @exr:hcz-l2, and here is its idea. The integral at $\xi$ is split at $|x| = \frac{1}{|\xi|}$, the length of one period of the wave. For smaller $|x|$ the wave is almost $1$. So we replace it by $1$, which is allowed by @eq:hcz-cancel, and the error is at most $2\pi |x| |\xi|$ times $A |x|^{-n}$, which is integrable near $0$. For larger $|x|$ the wave oscillates. With $z = \frac{\xi}{2 |\xi|^2}$ we have $e^{-2\pi i z \cdot \xi} = -1$, so a shift by $z$ changes the sign of the wave. The integral is therefore half of an integral with $k(x) - k(x - z)$, and @lem:hcz-truncated bounds it. Each of the three conditions is used once.

The bound on $L^2$ follows from Plancherel's theorem, since $T_{\varepsilon,R}$ has the multiplier in @eq:hcz-l2. Conversely, the norm of $T_{\varepsilon,R}$ on $L^2$ is the largest absolute value of this multiplier (@exr:fpde-multiplier-norm), and its value at $\xi = 0$ is the integral in @eq:hcz-cancel. So if the truncations are bounded on $L^2$ by one constant $A$, then @eq:hcz-cancel holds. The condition of cancellation is necessary.

## The theorem

::: theorem thm:hcz-main (Calderón-Zygmund theorem) {lean="none: new; the Carleson project bounds truncated operators, but Mathlib has no singular integrals"}
Let $K$ be a Borel function on $\mathbb{R}^n \setminus \{0\}$ that satisfies @eq:hcz-size, @eq:hcz-smooth and @eq:hcz-cancel with the constant $A$.

1. For all $\varepsilon > 0$, $\alpha > 0$ and $1 < p < \infty$,
$$ \lVert T_\varepsilon f \rVert_p \le C_n \, A \max(p, p') \, \lVert f \rVert_p \quad (f \in L^p) , \qquad |\{|T_\varepsilon f| > \alpha\}| \le \frac{C_n A}{\alpha} \lVert f \rVert_1 \quad (f \in L^1) . $$ {#eq:hcz-main}
The same bounds hold for $T_{\varepsilon,R}$ with $0 < \varepsilon < R$.
2. Suppose that the limit $L = \lim_{\varepsilon \to 0} \int_{\varepsilon < |x| < 1} K(x) \, dx$ exists. Then there is a linear operator $T$ on the sum of all $L^p(\mathbb{R}^n)$ with $1 \le p < \infty$ such that $T_\varepsilon f \to Tf$ in $L^p$ for $f \in L^p$, $1 < p < \infty$, and $T_\varepsilon f \to Tf$ in measure for $f \in L^1$. It satisfies the bounds @eq:hcz-main.
3. Under the condition of part 2, $T$ has the kernel $K(x - y)$ off the diagonal, and $T(f(\cdot - h))(x) = (Tf)(x - h)$ for $h \in \mathbb{R}^n$. For $f \in C^1(\mathbb{R}^n)$ with compact support $T_\varepsilon f(x)$ converges at each $x$, uniformly in $x$.
:::

::: proof
*Part 1.* The operator $T_{\varepsilon,R}$ has the kernel $k(x - y)$ with $k = K 1_{\{\varepsilon < |x| < R\}}$, which is bounded. By @lem:hcz-truncated and @lem:hcz-l2 the hypotheses of @thm:hcz-weak hold with the constant $C_n A$. The kernel $k(y - x)$ belongs to the function $k(-x)$, which satisfies the same conditions, so part 3 of that theorem applies too. By Young's inequality $T_{\varepsilon,R}$ is continuous on each $L^p$, $1 \le p < \infty$. So it is the extension that @thm:hcz-weak speaks of, and it has the bounds @eq:hcz-main.

For $f \in L^p$ and $R \to \infty$ we have $T_{\varepsilon,R} f(x) \to T_\varepsilon f(x)$ at each $x$. Fatou's lemma for $|T_{\varepsilon,R} f|^p$ gives the strong bound for $T_\varepsilon$. Where $|T_\varepsilon f(x)| > \alpha$ we have $|T_{\varepsilon,R} f(x)| > \alpha$ for all large $R$. So Fatou's lemma for the indicator functions gives the weak bound.

*Part 2, nice functions.* Let $f \in C^1(\mathbb{R}^n)$ have compact support, and let $0 < \varepsilon < 1$. Then
$$ T_\varepsilon f(x) = \int_{|y| \ge 1} K(y) f(x - y) \, dy + \int_{\varepsilon < |y| < 1} K(y) \big( f(x - y) - f(x) \big) \, dy + f(x) \int_{\varepsilon < |y| < 1} K(y) \, dy . $$ {#eq:hcz-three-parts}
In the second integral the integrand is at most $A \sup |\nabla f| \, |y|^{1-n}$, which is integrable on $\{|y| < 1\}$. So for $\varepsilon \to 0$ the second and the third term converge, uniformly in $x$. They are $0$ if $x$ has a distance of at least $1$ from the support of $f$. Therefore $T_\varepsilon f$ converges at each $x$, uniformly in $x$, and the differences $T_\varepsilon f - T_{\varepsilon'} f$ tend to $0$ in each $L^p$ with $1 \le p \le \infty$. Let $Tf$ be the limit. By @eq:hcz-main and Fatou's lemma $Tf$ satisfies the same bounds.

*Part 2, all functions.* Let $1 < p < \infty$, $f \in L^p$ and $s > 0$. By @prop:lsp-mollify and @thm:lsp-dense there is a function $h \in C^1$ with compact support and $\lVert f - h \rVert_p < s$. Then
$$ \lVert T_\varepsilon f - T_{\varepsilon'} f \rVert_p \le 2 C_n A \max(p, p') \, s + \lVert T_\varepsilon h - T_{\varepsilon'} h \rVert_p . $$
So $T_\varepsilon f$ is a Cauchy family in $L^p$, and it has a limit $Tf$ in $L^p$. The bound carries over.

For $p = 1$ the operator $T$ satisfies the weak bound on $L^1 \cap L^2$: for $f$ in this space $T_\varepsilon f \to Tf$ in $L^2$, so a subsequence converges almost everywhere, and we use Fatou's lemma as before. By @lem:hcz-extension it extends to $L^1$. For $f \in L^1$, $s > 0$ and $h$ as above with $\lVert f - h \rVert_1 < s$, the set where $|T_\varepsilon f - Tf| > 3\alpha$ has measure at most
$$ |\{|T_\varepsilon (f - h)| > \alpha\}| + |\{|T_\varepsilon h - Th| > \alpha\}| + |\{|T(h - f)| > \alpha\}| \le \frac{2 C_n A}{\alpha} s + |\{|T_\varepsilon h - Th| > \alpha\}| . $$
The last term tends to $0$ for $\varepsilon \to 0$. So $T_\varepsilon f \to Tf$ in measure. For a sum $f = \sum_j f_j$ of functions from finitely many $L^{p_j}$ let $Tf = \sum_j Tf_j$. This is the limit in measure of $T_\varepsilon f = \sum_j T_\varepsilon f_j$ on each set of finite measure, so it does not depend on the choice of the $f_j$.

*Part 3.* Let $f \in L^2$ be $0$ outside the compact set $E$, and let $x \notin E$. For each $\varepsilon$ below the distance of $x$ from $E$ we have $T_\varepsilon f(x) = \int K(x - y) f(y) \, dy$. A subsequence of $T_\varepsilon f$ converges to $Tf$ almost everywhere, and this gives @eq:hcz-off-diagonal. Each $T_\varepsilon$ commutes with translations, so $T$ does so too.
:::

This is the **Calderón-Zygmund theorem**. The operators $T_\varepsilon$ and $T$ are called singular integrals. If $K(x - y)$ is a Calderón-Zygmund kernel, then @eq:hcz-size and @eq:hcz-smooth hold with a larger constant by @eq:hcz-kernel-hormander. So such a $K$ with @eq:hcz-cancel and a limit $L$ gives a Calderón-Zygmund operator. All constants depend only on $n$, $A$ and $p$, and $A$ enters as a factor.

For $n = 1$ and $K(x) = \frac{1}{\pi x}$ the integral in @eq:hcz-cancel is $0$. For $f \in C^1(\mathbb{R})$ with compact support the limit of $T_\varepsilon f(x)$ is $Hf(x)$ for almost every $x$, by @prop:plch-principal-value. Both $T$ and $H$ are continuous on $L^2$, so $T = H$. We get the theorem of M. Riesz (@thm:hht-riesz) again, with a proof that uses no analytic functions, and one more fact that we need in the next section:
$$ H_\varepsilon f(x) = \frac1\pi \int_{|y| > \varepsilon} \frac{f(x - y)}{y} \, dy \ \to \ Hf \quad \text{in } L^p(\mathbb{R}) , \qquad \lVert H_\varepsilon f \rVert_p \le h_p \lVert f \rVert_p , $$ {#eq:hcz-hilbert}
for $1 < p < \infty$, with a constant $h_p$ that does not depend on $\varepsilon$ and $f$.

## When the truncations do not converge

The bound @eq:hcz-cancel does not say that the integrals have a limit.

::: example ex:hcz-imaginary-power (An imaginary power)
Let $s \ne 0$ be real and $K(x) = |x|^{-n + is}$ on $\mathbb{R}^n$. Then $|K(x)| = |x|^{-n}$ and $|\nabla K(x)| = |{-n} + is| \, |x|^{-n-1}$, so the first two conditions hold (@exr:hcz-gradient). By polar coordinates
$$ \int_{r < |x| < R} |x|^{-n + is} \, dx = n \omega_n \int_r^R t^{is - 1} \, dt = \frac{n \omega_n}{is} \big( R^{is} - r^{is} \big) . $$ {#eq:hcz-imaginary}
This is at most $\frac{2 n \omega_n}{|s|}$ in absolute value. So the truncations are bounded on each $L^p$, $1 < p < \infty$. But $\varepsilon^{is} = e^{is \log \varepsilon}$ goes around the unit circle for $\varepsilon \to 0$, and it has no limit. In @eq:hcz-three-parts the last term is $\frac{n \omega_n}{is} (1 - \varepsilon^{is}) f(x)$, and the other two terms converge. So $T_\varepsilon f(x)$ converges for no $x$ with $f(x) \ne 0$: it approaches a circle of radius $\frac{n \omega_n}{|s|} |f(x)|$, and turns on it. @fig:hcz-truncations shows this.
:::

::: figure fig:hcz-truncations {fig=n13-hcz-truncations width=0.95}
The truncations $T_\varepsilon f(0) = \int_{\varepsilon < |y| < 1} |y|^{-1 + is} dy$ for $n = 1$, $s = 1$ and $f = 1_{[-1, 1]}$. Left: the real part (solid) and the imaginary part (dashed) against $\log \frac1\varepsilon$, both with the period $2\pi$. Right: the same values in the complex plane, on the circle with the center $-2i$ and the radius $2$. The four points are at $\log \frac1\varepsilon = 0$, $\frac\pi2$, $\pi$ and $\frac{3\pi}{2}$, and then the values repeat.
:::

For such a kernel one can still choose a sequence $\varepsilon_j \to 0$ along which the truncations converge (@exr:hcz-sequence). Different sequences can give different operators, and their difference is a multiple of the identity.

::: check chk:hcz-main
1. Which of the three conditions fails for $|x|^{-n}$, and which for $|x|^{-n} \sin |x|$?
2. Let $K$ satisfy the three conditions with the constant $A$. Show that $K_t(x) = t^{-n} K(x / t)$ does so too, for each $t > 0$.
3. Let $K(-x) = -K(x)$. Show that @eq:hcz-cancel holds and that $L = 0$.
:::
