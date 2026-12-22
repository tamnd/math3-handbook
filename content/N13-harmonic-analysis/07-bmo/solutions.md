---
title: Solutions
---

## Check your understanding

::: answer chk:hbm-opening
1. The mean is $\frac r2$, and the mean distance is $\frac2r \int_0^{r/2} (\frac r2 - x) \, dx = \frac r4$. It is not bounded in $r$.
2. For $0 < t < 1$ also $\log x + 1 > t$ has solutions, namely $x > e^{t-1}$. So the measure is $e^{-1-t} + 1 - e^{t-1}$.
3. $\frac6e$. The factor $3$ multiplies the distance, and the constant $5$ does not matter.
:::

::: answer chk:hbm-space
1. $8 = 2^3$, so by at most $3 \cdot 2^n$.
2. The right side of @eq:hbm-any-constant without the factor $2$ is the result of the constant $c$. This holds for the best $c$ too.
3. Yes. A dyadic interval lies in $[0, \infty)$ or in $(-\infty, 0)$. So on it the function is $\log |x|$ or $0$.
:::

::: answer chk:hbm-john-nirenberg
1. The right side is below $1$ if $\frac{\alpha}{2e} > 1$, that is, for $\alpha > 2e = 5.44$.
2. In @eq:hbm-jn-measure for $R = R_j$. The proof repeats the first step in the cubes $R_j$, and for this the function $F$ is a supremum over all cubes in $\mathcal{D}(Q)$.
3. With $x = e^{-1-s}$ or by $\int_0^1 \log^2 x \, dx = 2$ the mean is $2 - 2 + 1 = 1$. This is larger than $(\frac2e)^2 = 0.541$, as Hölder's inequality says.
:::

::: answer chk:hbm-singular
1. $T$ is a bounded operator on $L^2$, and $f 1_{Q^*} \in L^2$, because $f$ is bounded and $Q^*$ has finite measure.
2. Condition 3 gives @eq:hbm-far-part: the convergence of @eq:hbm-local, and the bound of the far part in part 3. Condition 1 gives the finite constant in @eq:hbm-constant and the convergence of the last integral in part 2.
3. Let $Q = [-r, r]$, so $Q^* = [-2r, 2r]$. The first term of $F_Q$ is $\frac1\pi \log \frac{2r + x}{2r - x}$. The second is $\frac1\pi \int_{2r}^\infty \big( \frac{1}{x - y} + \frac{1}{x + y} \big) \, dy = - \frac1\pi \log \frac{2r + x}{2r - x}$. So $F_Q = 0$, and $H1$ is the class of the constants.
:::

::: answer chk:hbm-sharp
1. For $r \ne 0$ let $Q_r = \{ry : y \in Q\}$. The cubes that contain $rx$ are the cubes $Q_r$ with $x \in Q$, and the mean oscillation of $f$ over $Q_r$ is that over $Q$. So $f^\#$ has one value on $\{x \ne 0\}$. As $\lVert f^\# \rVert_\infty = \lVert f \rVert_{\mathrm{BMO}}$, this value is $\lVert f \rVert_{\mathrm{BMO}}$. The function $f$ is in no $L^{p_0}(\mathbb{R})$, and the right side of @eq:hbm-fefferman-stein is infinite.
2. In $|f_{Q_j'}| \le \alpha$. The mean of $|f|$ over $Q_j$ itself is above $\alpha$, and it can be almost $2^n \alpha$. Then a mean above $2 \alpha$ over $R$ gives no lower bound for the mean of $|f - f_{Q_j}|$.
3. By @eq:hbm-bounded the hypotheses hold with $A_2 = A_\infty = 1$. The bound is $\lVert f \rVert_p \le C \lVert f \rVert_p$, which says nothing new.
:::

::: answer chk:hbm-carleson
1. For no $a$. If $a \le -1$, the measure of each tent is infinite. If $a > -1$, the substitution $(y, t) \mapsto (ry, rt)$ shows that the tent over $B_r$ has the measure $c \, r^{n + a + 1}$. This is not at most $C r^n$ for large $r$.
2. For the bound of $t$ on $E$, so that $R_1 < \infty$, and for $t_k \to 0$, so that each point of $E$ is removed at some step.
3. No. Let $f(x) = |x|^{-n/4}$ for $|x| < 1$ and $f = 0$ elsewhere. Then $f \in L^2$. If the measure were a Carleson measure, $f$ would be in BMO by the converse, and so in $L^4$ of each cube. But $\int_{|x| < 1} |x|^{-n} \, dx = \infty$.
:::

::: answer chk:hbm-paraproduct
1. $\int \psi \, dx = 0$, that is, $\hat\psi(0) = 0$.
2. The frequencies of $\Delta_j b \cdot \Delta_{j+i} f$ fill a ball around $0$, as on the right of @fig:hbm-paraproduct. A point $\xi$ lies in infinitely many of these balls, so there is no factor like $5$.
3. Both are. As $\operatorname{sgn} \in \mathrm{BMO}$, @thm:hbm-paraproduct gives the first. As $\operatorname{sgn}$ is bounded, $\Pi_f b$ is defined, and the bound after @prop:hbm-product gives the second.
:::

::: answer chk:hbm-commutator
1. It is $b f - b f = 0$. The identity is a Calderón-Zygmund operator with the kernel $0$, and @eq:hbm-commutator-sharp says $0 \le \dots$, which is true.
2. @thm:hbm-fefferman-stein needs that $[b, T] f$ is in some $L^{p_0}$ with $p_0 \le p$. For bounded $b$ we know this from the bounds of $T$.
3. For $b \in \mathrm{VMO}$ the mean oscillation over $(0, r)$ tends to $0$ for $r \to 0$. For $\log |x|$ it is $\frac2e$ for all $r$ by @eq:hbm-log-scaling.
:::

::: answer chk:hbm-computing
1. For $s = 2$ the blocks have the mean oscillations $0$ and $\frac12$. For $s = 4$ the mean is $\frac14$, and the mean oscillation is $\frac14 (3 \cdot \frac14 + \frac34) = \frac38$. The result is $\frac12$.
2. $A_m \to \infty$. The first two cells have the means $2 \cdot 2^{m/2}$ and $2 (\sqrt2 - 1) 2^{m/2}$. Half their difference is $(2 - \sqrt2) \, 2^{m/2}$. So $A_m$ is at least this number, and $f$ is not in $\mathrm{BMO}_d$.
3. In $\Pi_f b$, because $\Delta_{<j-2} b$ contains it, and in $R(b, f)$, in the product of the means. It is not in $\Pi_b f$.
:::

## Exercises

::: solution exr:hbm-half-space
We have $f_Q = \theta$. On the share $\theta$ of $Q$ the distance from the mean is $1 - \theta$, and on the share $1 - \theta$ it is $\theta$. The sum is $2 \theta (1 - \theta) \le \frac12$, with equality for $\theta = \frac12$. The cubes with the center $0$ have $\theta = \frac12$. So $\lVert f \rVert_{\mathrm{BMO}} = \frac12$.
:::

::: solution exr:hbm-dilation
Let $Q_r = \{ry : y \in Q\}$. The substitution $y = rx$ gives $g_Q = f_{Q_r}$, and the mean of $|g - g_Q|$ over $Q$ is the mean of $|f - f_{Q_r}|$ over $Q_r$. If $Q$ runs through all cubes, so does $Q_r$. In $L^p$ we have $\lVert g \rVert_p = r^{-n/p} \lVert f \rVert_p$. So BMO behaves like $L^\infty$ under a change of scale.
:::

::: solution exr:hbm-linear
Over an interval of the length $r$ the mean is the value at the center, and the mean oscillation is $\frac2r \int_0^{r/2} s \, ds = \frac r4$. This has no bound, so $f \notin \mathrm{BMO}(\mathbb{R})$.
:::

::: solution exr:hbm-bounded
Let $c = \frac{a + b}{2}$. The mean $m = f_Q$ is the constant with the smallest mean of $(f - m)^2$ over $Q$. By the Cauchy-Schwarz inequality
$$ \Big( \frac{1}{|Q|} \int_Q |f - f_Q| \, dx \Big)^2 \le \frac{1}{|Q|} \int_Q (f - f_Q)^2 \, dx \le \frac{1}{|Q|} \int_Q (f - c)^2 \, dx \le \Big( \frac{b - a}{2} \Big)^2 . $$
With $b = -a = \lVert f \rVert_\infty$ we get the second claim. For $\operatorname{sgn}$ and $Q = [-1, 1]$ the mean is $0$ and the mean oscillation is $1 = \lVert \operatorname{sgn} \rVert_\infty$.
:::

::: solution exr:hbm-absolute
As $\big| |f| - |f_Q| \big| \le |f - f_Q|$, @eq:hbm-any-constant for $|f|$ and $c = |f_Q|$ gives the bound. Let $f(x) = \operatorname{sgn}(x) \log |x|$. Then $|f| = \big| \log |x| \big|$ is in BMO by the first part. Over $[-r, r]$ with $r < 1$ the mean of $f$ is $0$, because $f$ is odd. The mean of $|f|$ is $\frac1r \int_0^r \log \frac1x \, dx = 1 + \log \frac1r$, and this has no bound.
:::

::: solution exr:hbm-max
We have $\max(f, g) = \frac12 (f + g + |f - g|)$. By @exr:hbm-absolute $\lVert \, |f - g| \, \rVert_{\mathrm{BMO}} \le 2 \lVert f - g \rVert_{\mathrm{BMO}} \le 2 \lVert f \rVert_{\mathrm{BMO}} + 2 \lVert g \rVert_{\mathrm{BMO}}$. The triangle inequality gives the factor $\frac12 (1 + 2) = \frac32$.
:::

::: solution exr:hbm-drift
Let $k \ge 0$ be the integer part of $\log_2 \frac{\ell(R)}{\ell(Q)}$. In each coordinate an interval in a longer one can grow inside it to any length up to that of the longer one. So there are cubes $Q = Q_0 \subset Q_1 \subset \dots \subset Q_k \subseteq R$ with $\ell(Q_i) = 2^i \ell(Q)$. For each step $|f_{Q_{i-1}} - f_{Q_i}| \le 2^n \lVert f \rVert_{\mathrm{BMO}}$ by part 3 of @prop:hbm-equivalent. As $\ell(R) < 2 \ell(Q_k)$, the last step from $Q_k$ to $R$ has the same bound. The sum is $2^n (k + 1) \lVert f \rVert_{\mathrm{BMO}}$.

Let $f = \log |x|$, $R = [-1, 1]^n$ and $Q = rR$ with $r < 1$. Then $f_R - f_Q = \log \frac1r = \log 2 \cdot \log_2 \frac{\ell(R)}{\ell(Q)}$.
:::

::: solution exr:hbm-complete
Let $Q_0$ be the cube with the center $0$ and the side $1$, and let $Q_N = 2^N Q_0$. Let the classes of $f_1, f_2, \dots$ be a Cauchy sequence. Subtract constants, so that $(f_k)_{Q_0} = 0$ for all $k$. By @eq:hbm-drift the mean of $f_k - f_l$ over $Q_N$ is at most $2^n N \lVert f_k - f_l \rVert_{\mathrm{BMO}}$, so
$$ \frac{1}{|Q_N|} \int_{Q_N} |f_k - f_l| \, dx \le (1 + 2^n N) \, \lVert f_k - f_l \rVert_{\mathrm{BMO}} . $$
Hence $(f_k)$ converges in $L^1(Q_N)$ for each $N$, by @thm:lsp-riesz-fischer. The limits for different $N$ agree almost everywhere on the smaller cube. So there is one $f \in L^1_{\mathrm{loc}}$ with $f_k \to f$ in $L^1(Q)$ for each cube $Q$.

Let $\varepsilon > 0$, and let $\lVert f_k - f_l \rVert_{\mathrm{BMO}} \le \varepsilon$ for $k, l \ge K$. For a fixed cube and $l \to \infty$ the mean oscillation of $f_k - f_l$ tends to that of $f_k - f$. So $\lVert f_k - f \rVert_{\mathrm{BMO}} \le \varepsilon$ for $k \ge K$. Therefore $f = f_K - (f_K - f) \in \mathrm{BMO}$ and $f_k \to f$.
:::

::: solution exr:hbm-growth
Let $Q_0$ be as in the last solution. By @eq:hbm-drift the mean of $|f|$ over $2^{j+1} Q_0$ is at most $|f_{Q_0}| + (1 + 2^n (j + 1)) \lVert f \rVert_{\mathrm{BMO}} \le C (j + 1)$ for $j \ge 0$. On $2^{j+1} Q_0 \setminus 2^j Q_0$ we have $|x| \ge 2^{j-1}$. So there $(1 + |x|)^n \ge 2^{(j-1)n}$, and $\log(2 + |x|) \ge c \, (j + 1)$ with some $c > 0$. The integral over this set is at most
$$ C (j + 1) \, 2^{(j+1)n} \cdot 2^{-(j-1)n} (c (j + 1))^{-s} = C' (j + 1)^{1-s} , $$
and the sum over $j$ converges for $s > 2$. Over $Q_0$ the integral is finite, since $f$ is locally integrable.

Let $s = 2$ and $f = \log |x|$. For $|x| \ge 2$ we have $1 + |x| \le 2|x|$ and $\log(2 + |x|) \le \log |x|^2 = 2 \log |x|$. So the integral over $|x| \ge 2$ is at least $c \int_2^\infty \frac{dr}{r \log r} = \infty$.

For $f = |x|^a$ with $a > 0$ and $s = 3$ the integral is infinite. So $f \notin \mathrm{BMO}$.
:::

::: solution exr:hbm-polynomial
Write $P(x) = c \prod_{i=1}^d (x - z_i)$ with complex zeros. Then $\log |P| = \log |c| + \sum_i \log |x - z_i|$, so it is enough to bound the seminorm of $\log |x - z|$ for $z = \alpha + i \beta$. A translation makes $\alpha = 0$. For $\beta = 0$ the function is $\log |x|$. For $\beta \ne 0$ the dilation $x \mapsto \beta x$ gives $\log |\beta| + \log |x - i|$. So we may take $z = i$ and
$$ \log |x - i| = \tfrac12 \log (1 + x^2) = \max(\log |x|, 0) + g(x) , \qquad 0 \le g(x) \le \tfrac12 \log 2 . $$
For $|x| \le 1$ we have $g = \frac12 \log (1 + x^2)$, and for $|x| > 1$ we have $g = \frac12 \log (1 + x^{-2})$. By @eq:hbm-lipschitz with $\varphi(s) = \max(\operatorname{Re} s, 0)$ the first term has a seminorm of at most $2 \lVert \log |x| \, \rVert_{\mathrm{BMO}}$. By @exr:hbm-bounded that of $g$ is at most $\frac14 \log 2$. Add the $d$ bounds.
:::

::: solution exr:hbm-distance
*Part 1.* Suppose that $\lVert f - g \rVert_{\mathrm{BMO}} < \frac{1}{2^n e \, c}$ for a bounded $g$. By part 2 of @cor:hbm-lp-norms $e^{c|f - g|}$ is integrable over each cube. If the seminorm is $0$, then $f - g$ is constant and this is true too. As $e^{c|f|} \le e^{c \lVert g \rVert_\infty} e^{c|f - g|}$, the function $e^{c|f|}$ is integrable over each cube. This is a contradiction.

*Part 2.* Near $0$ we have $e^{c|f|} = |x|^{-c}$, and away from $0$ the function is bounded on bounded sets. So it is integrable over each cube exactly for $c < n$ (@prop:cvar-power-integrable). Part 1 with $c = n$ says that each bounded function has at least the distance $\frac{1}{2^n e n}$ from $\log |x|$ in BMO. So $\log |x|$ is not in the closure of $L^\infty$.

Garnett and Jones proved a converse for each $f \in \mathrm{BMO}$. Let $c_0$ be the supremum of the $c$ for which the means of $e^{c|f - f_Q|}$ over all cubes have a common bound. Then the distance from $f$ to $L^\infty$ is at most a constant times $\frac{1}{c_0}$ [@garnettjones1978].
:::

::: solution exr:hbm-dyadic
*Part 1.* A dyadic interval lies in $[0, \infty)$ or in $(-\infty, 0)$. In the first case $f = \log |x|$ on it, in the second $f = 0$. So its mean oscillation is at most $\lVert \log |x| \, \rVert_{\mathrm{BMO}}$. By @eq:hbm-cut $f \notin \mathrm{BMO}$.

*Part 2.* Let $Q$ be a cube. By @lem:hmx-shifted-grids there are $\tau$ and $Q' \in \mathcal{D}^\tau$ with $Q \subseteq Q'$ and $\ell(Q') \le 6 \ell(Q)$. So
$$ \frac{1}{|Q|} \int_Q |f - f_{Q'}| \, dx \le \frac{|Q'|}{|Q|} \cdot \frac{1}{|Q'|} \int_{Q'} |f - f_{Q'}| \, dx \le 6^n \lVert f \rVert_\tau . $$
Now use @eq:hbm-any-constant. So $f$ is in BMO if the seminorms for the $2^n$ grids are finite.
:::

::: solution exr:hbm-commutator-converse
Let $h \in L^1(\mathbb{R})$ be $0$ outside a bounded set. By part 2 of @cor:hht-pointwise for $h$ and for $yh$ we get, as in @eq:hbm-commutator-x, $x \, Hh(x) - H(yh)(x) = \frac1\pi \int h \, dy$ for almost every $x$. We use this for $h = 1_I$ and for $h = b 1_I$. For almost every $x \in I$
$$ x \, S(1_I) - S(y 1_I) = b(x) \big( x \, H1_I - H(y 1_I) \big) - \big( x \, H(b 1_I) - H(y b 1_I) \big) = \frac1\pi \Big( b(x) \, \ell - \int_I b \, dy \Big) . $$
This is @eq:hbm-converse.

On $I$ we integrate the absolute values. By the Cauchy-Schwarz inequality and the bound of $S$
$$ \frac\ell\pi \int_I |b - b_I| \, dx \le \lVert x 1_I \rVert_2 \, \lVert S(1_I) \rVert_2 + \ell^{1/2} \lVert S(y 1_I) \rVert_2 \le 2 B_0 \ell^{1/2} \Big( \frac{\ell^3}{12} \Big)^{1/2} = \frac{B_0 \ell^2}{\sqrt3} . $$
So the mean oscillation over $I$ is at most $\frac{\pi}{\sqrt3} B_0$. For an interval with another center we translate $b$. The operator $H$ commutes with translations, so the translated function satisfies the hypothesis with the same $B_0$.
:::

::: solution exr:hbm-maximal
As $Mf = M|f|$ and $\lVert \, |f| \, \rVert_{\mathrm{BMO}} \le 2 \lVert f \rVert_{\mathrm{BMO}}$, we may assume $f \ge 0$. If $B \subseteq B'$ are balls or cubes, then $|f_B - f_{B'}| \le C \frac{|B'|}{|B|} \lVert f \rVert_{\mathrm{BMO}}$ by part 2 of @prop:hbm-equivalent.

*Finite values.* Let $r \ge 1$ and $x \in \mathbb{R}^n$. As $B_r(x) \subseteq B_{r + |x - x_0|}(x_0)$, the mean of $f$ over $B_r(x)$ is at most $(1 + |x - x_0|)^n Mf(x_0)$. Now let $R > 0$ and $|x| < R$. For $r < 1$ the mean is at most $M(f 1_{B_{R+1}(0)})(x)$, and this is finite for almost every such $x$ by the weak bound @thm:ldiff-maximal-inequality. So $Mf < \infty$ almost everywhere.

Now let $Q$ be a cube, $\ell = \ell(Q)$ and $c = \inf_Q Mf < \infty$. Let $M_1 f$ be the supremum over the radii $r \le \ell$, and $M_2 f$ over $r > \ell$. So $Mf = \max(M_1 f, M_2 f)$.

*Large balls.* Let $x, x' \in Q$ and $r > \ell$. Then $B_r(x) \subseteq B_{r + \sqrt n \ell}(x')$, and the quotient of the measures is at most $(1 + \sqrt n)^n$. So the mean over $B_r(x)$ is at most $Mf(x') + C \lVert f \rVert_{\mathrm{BMO}}$. Hence $M_2 f(x) \le c + C \lVert f \rVert_{\mathrm{BMO}}$.

*Small balls.* Let $g = (f - f_{3Q}) 1_{3Q}$. For $r \le \ell$ and $x \in Q$ we have $B_r(x) \subseteq 3Q$, so $M_1 f(x) \le f_{3Q} + Mg(x)$. The cube $3Q$ lies in $B_{2 \sqrt n \ell}(x')$ for each $x' \in Q$. So $f_{3Q} \le Mf(x') + C \lVert f \rVert_{\mathrm{BMO}}$, and $f_{3Q} \le c + C \lVert f \rVert_{\mathrm{BMO}}$.

Together $c \le Mf \le c + C \lVert f \rVert_{\mathrm{BMO}} + Mg$ on $Q$. By @prop:ldiff-maximal-lp and @cor:hbm-lp-norms with $p = 2$
$$ \frac{1}{|Q|} \int_Q |Mf - c| \, dx \le C \lVert f \rVert_{\mathrm{BMO}} + C' |Q|^{-1/2} \lVert g \rVert_2 \le C'' \lVert f \rVert_{\mathrm{BMO}} . $$
So $Mf$ is locally integrable, and @eq:hbm-any-constant gives the claim.
:::

::: solution exr:hbm-compact-converse
Let $S$ be the extension of $[b, H]$ to $L^2(\mathbb{R})$, let $z_k$ be the center of $I_k$ and
$$ f_k = |I_k|^{-1/2} 1_{I_k} , \qquad g_k(y) = \frac{y - z_k}{|I_k|} \, f_k(y) . $$
Then $\lVert f_k \rVert_2 = 1$ and $\lVert g_k \rVert_2 = \frac{1}{\sqrt{12}}$. After a translation @eq:hbm-converse holds for $I_k$ with $x - z_k$ and $y - z_k$ in place of $x$ and $y$. We divide it by $|I_k|$. So on $I_k$
$$ |b - b_{I_k}| \le \pi |I_k|^{1/2} \big( \tfrac12 |S f_k| + |S g_k| \big) . $$
The Cauchy-Schwarz inequality gives for the mean oscillation
$$ \frac{1}{|I_k|} \int_{I_k} |b - b_{I_k}| \, dx \le \pi \big( \tfrac12 \lVert S f_k \rVert_2 + \lVert S g_k \rVert_2 \big) . $$

We show that $f_k$ and $g_k$ tend to $0$ weakly. Let $\varphi \in L^2(\mathbb{R})$. If $|I_k| \to 0$, or if the intervals of bounded length move to infinity, then $|\langle f_k, \varphi \rangle| \le \lVert \varphi 1_{I_k} \rVert_2 \to 0$. In the first case this is the absolute continuity of the integral of $|\varphi|^2$. In the second it holds because the part of this integral outside $(-R, R)$ tends to $0$ for $R \to \infty$. If $|I_k| \to \infty$, then $|\langle f_k, \varphi \rangle| \le |I_k|^{-1/2} \lVert \varphi \rVert_1 \to 0$ for $\varphi \in L^1 \cap L^2$. Such functions are dense in $L^2$ and $\lVert f_k \rVert_2 = 1$, so the limit is $0$ for all $\varphi$. As $|g_k| \le f_k$, the same proof works for $g_k$.

A compact operator maps weakly convergent sequences to convergent ones (@prop:fred-weak-to-norm). So $\lVert S f_k \rVert_2 \to 0$ and $\lVert S g_k \rVert_2 \to 0$, and the last bound for the mean oscillation gives the claim.
:::

::: solution exr:hbm-small-cubes
*From the approximation to small cubes.* Let $g$ be uniformly continuous. Over a cube with $\ell(Q) \le a$ its mean oscillation is at most $\sup \{ |g(x) - g(y)| : |x - y| \le \sqrt n \, a \}$, and this tends to $0$ for $a \to 0$. So $\eta(a) \le \lVert f - g \rVert_{\mathrm{BMO}} + o(1)$. Choose $g$ close to $f$.

*From small cubes to the approximation.* Let $\varphi \ge 0$ be in $C_c^\infty$, $0$ outside $[-\frac12, \frac12]^n$, with the integral $1$. Let $\varphi_\varepsilon(x) = \varepsilon^{-n} \varphi(\frac x\varepsilon)$ and $f_\varepsilon = f * \varphi_\varepsilon$. This function is in BMO, because it is a mean of translates of $f$, and its seminorm is at most $\lVert f \rVert_{\mathrm{BMO}}$. Let $P$ be the cube with the center $x$ and the side $\varepsilon$. As $\int \nabla \varphi_\varepsilon = 0$,
$$ |\nabla f_\varepsilon(x)| = \Big| \int_P \nabla \varphi_\varepsilon(x - y) \, (f(y) - f_P) \, dy \Big| \le \frac C\varepsilon \lVert f \rVert_{\mathrm{BMO}} . $$
So $f_\varepsilon$ is uniformly continuous. We show that $\lVert f - f_\varepsilon \rVert_{\mathrm{BMO}} \le C \eta(3 \varepsilon)$.

Let $\ell(Q) \le \varepsilon$. The mean oscillation of $f_\varepsilon$ over $Q$ is at most the supremum of those of $f$ over the translates of $Q$. So the mean oscillation of $f - f_\varepsilon$ over $Q$ is at most $2 \eta(\varepsilon)$.

Let $\ell(Q) > \varepsilon$. Cover $Q$ by cubes $P_i$ of side $\varepsilon$ that are disjoint up to null sets and have the total measure at most $2^n |Q|$. For $x \in P_i$ the values of $f$ in $f_\varepsilon(x)$ come from $3 P_i$, so
$$ |f_\varepsilon(x) - f_{3P_i}| \le \int \varphi_\varepsilon(x - y) \, |f(y) - f_{3P_i}| \, dy \le \frac{C}{|3P_i|} \int_{3 P_i} |f - f_{3P_i}| \, dy \le C \eta(3 \varepsilon) . $$
The mean of $|f - f_{3P_i}|$ over $P_i$ is at most $3^n \eta(3 \varepsilon)$. So the integral of $|f - f_\varepsilon|$ over $P_i$ is at most $C \eta(3 \varepsilon) |P_i|$. The sum over $i$ shows that the mean of $|f - f_\varepsilon|$ over $Q$ is at most $2^n C \eta(3 \varepsilon)$. Now use @eq:hbm-any-constant with $c = 0$.
:::

::: solution exr:hbm-compute-levels
For one choice of the random values (see `TestHilbertLevels`) the program finds the dyadic seminorm $0.8377$ and

| $\alpha$ | $1$ | $2$ | $3$ | $4$ |
|---|---|---|---|---|
| share of $\lvert Hf \rvert > \alpha$ | $0.2605$ | $0.0549$ | $0.0113$ | $0.0023$ |

The bound @eq:hbm-john-nirenberg with $A = 0.8377$ is below $1$ only for $\alpha > 2eA = 4.554$, so it says nothing about these $\alpha$. Each step of the length $1$ divides the share by almost $5$. The reason is in @eq:hbm-sgn. At a jump of $f$ by $2$ at the point $a$ the function $Hf$ behaves like $\frac2\pi \log |x - a|$ plus a bounded function, up to the sign. So $|Hf| > \alpha$ for $|x - a| < c e^{-\pi \alpha / 2}$. This is a factor $e^{-\pi/2} = 0.208$ for each step.
:::

::: solution exr:hbm-lean
The proof is that of part 1 of @prop:hbm-equivalent.

```lean
import Mathlib.MeasureTheory.Integral.Average

open MeasureTheory

theorem osc_le {α : Type*} [MeasurableSpace α] {μ : Measure α} [IsFiniteMeasure μ]
    {f : α → ℝ} (hf : Integrable f μ) (c : ℝ) :
    ∫ x, |f x - ⨍ y, f y ∂μ| ∂μ ≤ 2 * ∫ x, |f x - c| ∂μ := by
  set m := ⨍ y, f y ∂μ with hm
  have e : μ.real Set.univ * (c - m) = ∫ x, (c - f x) ∂μ := by
    have h := measure_smul_average μ f
    rw [integral_sub (integrable_const c) hf, integral_const, ← h]
    simp only [smul_eq_mul, mul_sub, hm]
  have h1 : μ.real Set.univ * |c - m| ≤ ∫ x, |f x - c| ∂μ := by
    calc μ.real Set.univ * |c - m| = |∫ x, (c - f x) ∂μ| := by
          rw [← e, abs_mul, abs_of_nonneg measureReal_nonneg]
      _ ≤ ∫ x, |c - f x| ∂μ := abs_integral_le_integral_abs
      _ = ∫ x, |f x - c| ∂μ := by simp_rw [abs_sub_comm c]
  have hc : Integrable (fun x => |f x - c|) μ := (hf.sub (integrable_const c)).abs
  calc ∫ x, |f x - m| ∂μ ≤ ∫ x, (|f x - c| + |c - m|) ∂μ :=
        integral_mono (hf.sub (integrable_const m)).abs (hc.add (integrable_const _))
          fun x => abs_sub_le (f x) c m
    _ = ∫ x, |f x - c| ∂μ + μ.real Set.univ * |c - m| := by
        rw [integral_add hc (integrable_const _), integral_const, smul_eq_mul]
    _ ≤ 2 * ∫ x, |f x - c| ∂μ := by linarith
```

The condition $\mu \ne 0$ is not needed. For $\mu = 0$ both sides are $0$.

The code was checked with Lean 4.36.0 and Mathlib.
:::
