---
title: "The theorem of Mikhlin and Hörmander"
---

In $\mathbb{R}^n$ an octave $2^j \le |\xi| < 2^{j+1}$ is a shell, and an analogue of variation needs derivatives of $m$. How many? We cut $m$ into pieces, one for each octave. The kernels of the pieces must be integrable, with one bound for all octaves. A function $K$ on $\mathbb{R}^n$ is integrable at infinity if $|x|^k K \in L^2$ with $k > \frac n2$, by the Cauchy-Schwarz inequality. By Plancherel's theorem this asks for $k$ derivatives of $m$ in $L^2$. The least integer above $\frac n2$ is $[\frac n2] + 1$.

::: theorem thm:hml-mikhlin (Mikhlin and Hörmander) {lean="none: new; Mathlib has no singular integrals"}
Let $k = [\frac n2] + 1$, let $m$ have continuous derivatives of order at most $k$ on $\mathbb{R}^n \setminus \{0\}$, and let $A \ge 0$. Suppose that $|m| \le A$ and
$$ \sup_{R > 0} \, R^{2|\beta| - n} \int_{R < |\xi| < 2R} |\partial^\beta m(\xi)|^2 \, d\xi \le A^2 \qquad (1 \le |\beta| \le k) . $$ {#eq:hml-octave-condition}
Then for $1 < p < \infty$ we have $m \in \mathcal{M}_p(\mathbb{R}^n)$ with $\lVert m \rVert_{\mathcal{M}_p} \le C_n \max(p, p') A$. For $f \in L^1 \cap L^2$ and $\alpha > 0$ we have $|\{|T_m f| > \alpha\}| \le \frac{C_n A}{\alpha} \lVert f \rVert_1$. The constant $C_n$ depends only on $n$. In particular these bounds hold, with another $C_n$, if
$$ |\partial^\beta m(\xi)| \le A \, |\xi|^{-|\beta|} \qquad (\xi \ne 0, \; |\beta| \le k) . $$ {#eq:hml-mikhlin}
:::

This is the **Mikhlin multiplier theorem**. Mikhlin proved a theorem with a condition of this form in 1956 [@mikhlin1956]. Hörmander's version of 1960 has the order $[\frac n2] + 1$, and the mean square over each octave takes the place of the supremum [@hormander1960]. The shell $R < |\xi| < 2R$ has a measure of size $R^n$, so @eq:hml-mikhlin implies @eq:hml-octave-condition with $A$ replaced by $C_n A$. Both conditions do not change if $m(\xi)$ is replaced by $m(t\xi)$.

The idea of the proof is to show that the kernel of $T_m$ satisfies Hörmander's condition @eq:hcz-hormander. The kernel of $m$ itself is only a distribution. So we cut $m$ into smooth pieces $m_j$, one for each octave, and estimate each kernel $K_j$ in $L^1$.

::: proof
Let $\hat\psi$ be the function of @eq:hlp-cutoff. It is smooth, it is $0$ outside $\frac12 \le |\xi| \le 2$, it has values in $[0, 1]$, and $\sum_{j \in \mathbb{Z}} \hat\psi(2^{-j} \xi) = 1$ for $\xi \ne 0$ by @eq:hlp-telescope. Let $m_j(\xi) = m(\xi) \, \hat\psi(2^{-j} \xi)$, and let $K_j$ be the inverse transform of $m_j$.

*Step 1: derivatives in $L^2$.* By the product rule $\partial^\beta m_j$ is a sum of constants times $\partial^\gamma m(\xi) \; 2^{-j|\beta - \gamma|} (\partial^{\beta - \gamma} \hat\psi)(2^{-j}\xi)$ with $\gamma \le \beta$. The support of $m_j$ is covered by the closures of two shells of @eq:hml-octave-condition, with $R = 2^{j-1}$ and $R = 2^j$. For $\gamma \ne 0$ the norm of $\partial^\gamma m$ in $L^2$ over them is at most $C A \, 2^{j(n/2 - |\gamma|)}$. For $\gamma = 0$ this follows from $|m| \le A$. Hence
$$ \lVert \partial^\beta m_j \rVert_2 \le C A \, 2^{j(n/2 - |\beta|)} \qquad (|\beta| \le k) . $$ {#eq:hml-pieces}
Here all derivatives of $m$ enter through the integrals over octaves.

*Step 2: kernels in $L^1$.* The function $m_j$ has compact support and continuous derivatives up to the order $k$. So $\partial^\beta m_j$ is the transform of $(-2\pi i x)^\beta K_j$. Since $|x|^{2k} \le C \sum_{|\beta| = k} |x^\beta|^2$, Plancherel's theorem and @eq:hml-pieces for $|\beta| = k$ and $\beta = 0$ give
$$ \int |x|^{2k} |K_j|^2 \, dx \le C A^2 \, 2^{j(n - 2k)} , \qquad \int |K_j|^2 \, dx \le C A^2 \, 2^{jn} . $$ {#eq:hml-kernel-l2}
We have $2k > n$, so $\int_{|x| > r} |x|^{-2k} dx = C r^{n - 2k}$ (@prop:cvar-power-integrable). By the Cauchy-Schwarz inequality
$$ \int_{|x| > r} |K_j| \, dx \le C r^{\frac n2 - k} \cdot A \, 2^{j(\frac n2 - k)} = C A \, (2^j r)^{\frac n2 - k} \qquad (r > 0) . $$ {#eq:hml-kernel-tail}
The integral over $|x| \le 2^{-j}$ is at most $C 2^{-jn/2} \lVert K_j \rVert_2 \le CA$. With $r = 2^{-j}$ we get $\lVert K_j \rVert_1 \le CA$.

The transform of $\partial_l K_j$ is $2\pi i \xi_l m_j$. On the support of $m_j$ we have $|\xi_l| \le 2^{j+1}$, so the same steps give one more factor $2^j$. Hence $\lVert \nabla K_j \rVert_1 \le C A \, 2^j$.

*Step 3: Hörmander's condition.* Let $J \ge 1$, $m^J = \sum_{|j| \le J} m_j$ and $K^J = \sum_{|j| \le J} K_j$. Then $|m^J| \le |m| \le A$. For $y \ne 0$ we claim
$$ \int_{|x| > 2|y|} |K^J(x - y) - K^J(x)| \, dx \le C A , $$ {#eq:hml-hormander}
with $C$ independent of $J$ and $y$. For one $j$ there are two bounds. If $|x| > 2|y|$, then $|x - y| > |y|$, so by @eq:hml-kernel-tail the integral of $|K_j(x - y) - K_j(x)|$ is at most $CA (2^j |y|)^{\frac n2 - k}$. Since $K_j(x - y) - K_j(x) = -\int_0^1 y \cdot \nabla K_j(x - sy) \, ds$, the integral is also at most $|y| \, \lVert \nabla K_j \rVert_1 \le CA \, 2^j |y|$. We use the second bound for $2^j |y| \le 1$ and the first for $2^j |y| > 1$. Since $\frac n2 - k \le -\frac12$, both sums over $j$ are dominated by geometric series, and @eq:hml-hormander follows.

*Step 4: the bounds.* Since $K^J \in L^1 \cap L^2$, we have $T_{m^J} f = f * K^J$ for $f \in L^2$, with the kernel $K^J(x - y)$ and the bound $A$ on $L^2$. After a translation @eq:hml-hormander is the condition @eq:hcz-hormander. The transposed kernel $K^J(y - x)$ belongs to the symbol $m^J(-\xi)$, which satisfies the same hypotheses. So @thm:hcz-weak gives both claims for $m^J$, with constants independent of $J$. Finally $m^J \to m$ for $\xi \ne 0$. Rule 5 gives $\lVert m \rVert_{\mathcal{M}_p} \le C_n \max(p, p') A$. For the weak bound let $f \in L^1 \cap L^2$. Then $T_{m^J} f \to T_m f$ in $L^2$ and almost everywhere for a subsequence. So the indicator function of $\{|T_m f| > \alpha\}$ is at most the lower limit of those of $\{|T_{m^J} f| > \alpha\}$, and Fatou's lemma gives the bound.
:::

The orders $|\beta| \le k$ enter only through @eq:hml-pieces, and $2k > n$ enters twice: in the integral of $|x|^{-2k}$, and in the sum over the octaves with $2^j |y| > 1$. For $n = 1$ we have $k = 1$. The number of derivatives cannot be smaller than $\frac n2$, as @exr:hml-sharp shows. For $n = 1$ the condition @eq:hml-line-condition is @eq:hml-mikhlin.

::: example ex:hml-mikhlin (Homogeneous symbols and imaginary powers)
1. Let $m$ be smooth on $\mathbb{R}^n \setminus \{0\}$ with $m(t\xi) = m(\xi)$ for $t > 0$. Then $\partial^\beta m(t\xi) = t^{-|\beta|} \partial^\beta m(\xi)$. So @eq:hml-mikhlin holds, where $A$ is the largest value of the $|\partial^\beta m|$ on the unit sphere. Examples are the symbols $-i \xi_j / |\xi|$ of the Riesz transforms and $\xi_i \xi_j / |\xi|^2$. No formula for the kernel is necessary.
2. Let $m(\xi) = |\xi|^{is}$ with $s \in \mathbb{R}$. By induction $\partial^\beta m = |\xi|^{is - 2|\beta|} P_\beta(s, \xi)$, where $P_\beta$ is a homogeneous polynomial of degree $|\beta|$ in $\xi$, and its coefficients are polynomials in $s$ of degree at most $|\beta|$. So @eq:hml-mikhlin holds with $A = C (1 + |s|)^k$, and
$$ \lVert \, |\xi|^{is} \rVert_{\mathcal{M}_p} \le C_n \max(p, p') (1 + |s|)^{[n/2] + 1} . $$ {#eq:hml-imaginary}
The operator is written $(-\Delta)^{is/2}$, up to the factor $(2\pi)^{is}$ of modulus $1$. Its norm on $L^2$ is $1$ for all $s$. @exr:hml-imaginary has the proof, and a smaller power of $1 + |s|$ for $p$ near $2$.
:::

::: pitfall
The condition must hold near $0$ and near infinity with one constant. The symbol $\frac{\xi_1}{1 + |\xi|^2}$ is smooth and satisfies it. The smooth symbol $e^{i\xi_1}$ does not: its derivative does not decrease for $|\xi| \to \infty$. It is a multiplier with the norm $1$ for all $p$, because $T_m$ is a translation, but the theorem does not see this.
:::

::: check chk:hml-mikhlin
1. How many derivatives does @thm:hml-mikhlin need in dimension $1$, $2$, $3$ and $4$?
2. Check the condition @eq:hml-mikhlin for $m(\xi) = \frac{|\xi|^2}{1 + |\xi|^2}$ and $|\beta| = 1$.
3. Where would the proof fail with $k = \frac n2$ for even $n$?
:::
